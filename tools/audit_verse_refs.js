#!/usr/bin/env node
/*
 * Audit every inline verse reference in chapters/*.json exactly the way app.js links it.
 *
 * It lifts the real linkify / resolver functions out of app.js and runs them with versification.js,
 * then reports:
 *   - how many OT references open a different codex verse than their written number (English/LXX fixes)
 *   - "LXX …"-prefixed references whose English and LXX readings differ and are decided ONLY by the
 *     prefix (no bracketed alternate, both verses exist) — worth a human glance when writing new notes
 *   - references to English verses that have no counterpart in Brenton's LXX
 *
 * Usage:
 *   node tools/audit_verse_refs.js                 # summary + review list
 *   node tools/audit_verse_refs.js --json out.json # also dump every resolved reference
 *   node tools/audit_verse_refs.js --file 1_john_1 # only chapters whose file name starts with this
 *   node tools/audit_verse_refs.js --strict        # exit 1 if any link points at a chapter missing from the manifest (CI)
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const argVal = (flag) => {
  const i = args.indexOf(flag);
  return i >= 0 ? args[i + 1] : null;
};
const jsonOut = argVal('--json');
const fileFilter = argVal('--file');

// ---------------------------------------------------------------- lift functions out of app.js
const appSrc = fs.readFileSync(path.join(ROOT, 'app.js'), 'utf8');

function sliceBalanced(src, startIdx, open, close) {
  let depth = 0;
  for (let i = src.indexOf(open, startIdx); i < src.length; i++) {
    const ch = src[i];
    if (ch === open) depth++;
    else if (ch === close) {
      depth--;
      if (depth === 0) return src.slice(startIdx, i + 1);
    }
  }
  throw new Error('unbalanced source slice');
}

function liftConst(name) {
  const start = appSrc.indexOf(`const ${name} =`);
  if (start < 0) throw new Error(`const ${name} not found in app.js`);
  const eq = appSrc.indexOf('=', start);
  const after = appSrc.slice(eq + 1).trimStart()[0];
  if (after === '{' || after === '[') {
    return sliceBalanced(appSrc, start, after, after === '{' ? '}' : ']') + ';';
  }
  const endMatch = /;\r?\n/.exec(appSrc.slice(start));
  return appSrc.slice(start, start + endMatch.index + 1);
}

function liftFunction(name) {
  const start = appSrc.indexOf(`function ${name}(`);
  if (start < 0) throw new Error(`function ${name} not found in app.js`);
  const bodyStart = appSrc.indexOf(') {', start) + 2;
  return appSrc.slice(start, bodyStart) + sliceBalanced(appSrc, bodyStart, '{', '}').slice(0);
}

const lifted = [
  liftConst('BOOK_ALIASES'),
  liftConst('PATRIARCH_CHAPTER_MAP'),
  liftConst('CANON_66'),
  liftConst('SECOND_TEMPLE_23'),
  liftConst('ALL_BOOKS'),
  liftConst('BOOK_META_BY_NAME'),
  liftConst('SINGLE_CHAPTER_BOOK_SET'),
  liftFunction('escapeHtml'),
  liftFunction('buildInlineVerseRefRegex'),
  liftConst('INLINE_VERSE_REF_REGEX'),
  liftFunction('mapToCodexVerse'),
  liftFunction('englishVerseNumber'),
  liftFunction('chapterUsesLxxVerseNumbers'),
  liftFunction('resolveInlineVerseMatch'),
  liftFunction('decodeBasicEntities'),
  liftFunction('textBeforePart'),
  liftFunction('textAfterPart'),
  liftFunction('linkifyVerseRefsInHtml'),
  liftFunction('verseRefAnchor'),
  liftConst('REF_CONTINUATION_RE'),
  liftConst('LOCAL_VERSE_RE'),
  liftFunction('isBookNumberPrefix'),
  liftFunction('resolveLocalVerseRef'),
  liftFunction('linkifyTextPart'),
  liftFunction('formatInlineMarkdown'),
  liftFunction('parseVerseReference')
].join('\n\n');

const V = require(path.join(ROOT, 'versification.js'));
// `state` stands in for the app state: bare “v. N” refs link to the chapter currently being scanned
const sandbox = { window: { EmmausVersification: V }, console, state: { chapterData: null, currentId: null } };
vm.createContext(sandbox);
vm.runInContext(`${lifted}\nthis.formatInlineMarkdown = formatInlineMarkdown;\nthis.parseVerseReference = parseVerseReference;`, sandbox);

// ---------------------------------------------------------------- walk chapter JSON
function* strings(obj, p = '') {
  if (typeof obj === 'string') yield [p, obj];
  else if (Array.isArray(obj)) for (let i = 0; i < obj.length; i++) yield* strings(obj[i], `${p}[${i}]`);
  else if (obj && typeof obj === 'object') for (const [k, v] of Object.entries(obj)) yield* strings(v, `${p}.${k}`);
}

const ANCHOR_RE = /<a href="#([^"]+)" class="([^"]+)" data-ref-chapter="([^"]+)" data-ref-start="(\d+)" data-ref-end="(\d+)" data-ref-label="([^"]*)"(?: data-ref-note="([^"]*)")?>([^<]*)<\/a>/g;
const manifest = JSON.parse(fs.readFileSync(path.join(ROOT, 'chapters', 'manifest.json'), 'utf8')).chapters;
const otSlugs = new Set(manifest.filter((m) => m.testament === 'OT').map((m) => m.book.toLowerCase().replace(/\s+/g, '_')));
const chapterIds = new Set(manifest.map((m) => m.id));

const rows = [];
const files = fs
  .readdirSync(path.join(ROOT, 'chapters'))
  .filter((f) => f.endsWith('.json') && f !== 'manifest.json' && (!fileFilter || f.startsWith(fileFilter)))
  .sort();

for (const file of files) {
  const data = JSON.parse(fs.readFileSync(path.join(ROOT, 'chapters', file), 'utf8'));
  sandbox.state.chapterData = data;
  sandbox.state.currentId = file.replace(/\.json$/, '');
  for (const [p, s] of strings(data)) {
    if (!/\d/.test(s)) continue;
    const html = sandbox.formatInlineMarkdown(s);
    let m;
    ANCHOR_RE.lastIndex = 0;
    while ((m = ANCHOR_RE.exec(html))) {
      const [, , , chapterId, start, end, label, note, text] = m;
      const slug = chapterId.replace(/_\d+$/, '');
      rows.push({
        file,
        path: p,
        text: text.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&'),
        chapterId,
        start: +start,
        end: +end,
        label: label.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&'),
        note: note || '',
        ot: otSlugs.has(slug),
        exists: chapterIds.has(chapterId),
        htmlIndex: m.index,
        html
      });
    }
  }
}

// ---------------------------------------------------------------- analyse
const ot = rows.filter((r) => r.ot);
const plainOf = (html) => html.replace(/<[^>]+>/g, '');
const review = [];
let remapped = 0;
let lxxScheme = 0;
for (const r of ot) {
  const written = r.text.match(/(\d{1,3})(?::(\d{1,3}))?(?:\s*[-–—]\s*(\d{1,3}))?\s*$/);
  const wc = written && written[2] ? +written[1] : null;
  const wv = written && written[2] ? +written[2] : null;
  const codexC = +r.chapterId.match(/_(\d+)$/)[1];
  if (wc != null && (codexC !== wc || r.start !== wv)) remapped++;
  if (r.label.startsWith('LXX ')) lxxScheme++;
  // reconstruct the context the resolver saw, to report how the scheme was decided
  const before = plainOf(r.html.slice(0, r.htmlIndex)).slice(-24);
  const restHtml = r.html.slice(r.htmlIndex);
  const after = plainOf(restHtml.slice(restHtml.indexOf('</a>') + 4)).slice(0, 64);
  const slug = r.chapterId.replace(/_\d+$/, '');
  if (wc != null) {
    const ex = V.explain(slug, wc, wv, before, after);
    r.reason = ex.reason;
    if (ex.reason === 'prefix') {
      const k = V.toCodex(slug, wc, wv, 'kjv');
      const l = V.toCodex(slug, wc, wv, 'lxx');
      if (k.c !== l.c || k.v !== l.v) review.push(r);
    }
  }
}

const notInLxx = ot.filter((r) => r.note);
const missingChapter = rows.filter((r) => !r.exists);
console.log(`References linked: ${rows.length} (OT ${ot.length})`);
console.log(`OT references opening a different codex verse than their written number: ${remapped}`);
console.log(`OT references read with LXX numbering: ${lxxScheme}`);
console.log(`OT references to English verses with no LXX counterpart (nearest verse shown): ${notInLxx.length}`);
console.log(`Links to chapters missing from the manifest: ${missingChapter.length}`);
console.log(`\n"LXX"-prefixed refs decided only by the prefix (English and LXX readings differ) — review: ${review.length}`);
for (const r of review) {
  const ctx = plainOf(r.html);
  const i = ctx.indexOf(r.text);
  const snip = ctx.slice(Math.max(0, i - 40), i + r.text.length + 60).replace(/\s+/g, ' ');
  console.log(`  ${r.file.padEnd(28)} ${r.label.padEnd(40)} … ${snip}`);
}
// --strict (used by CI): fail on links that cannot open — a chapter missing from the manifest
if (args.includes('--strict') && missingChapter.length) {
  console.error(`\nFAIL: ${missingChapter.length} reference(s) link to chapters missing from the manifest:`);
  for (const r of missingChapter.slice(0, 40)) console.error(`  ${r.file} ${r.path}: “${r.text}” → ${r.chapterId}`);
  process.exitCode = 1;
}
if (jsonOut) {
  const keepHtml = args.includes('--with-html');
  fs.writeFileSync(jsonOut, JSON.stringify(keepHtml ? rows : rows.map(({ html, htmlIndex, ...rest }) => rest), null, 1));
  console.log(`\nWrote ${rows.length} rows to ${jsonOut}`);
}
