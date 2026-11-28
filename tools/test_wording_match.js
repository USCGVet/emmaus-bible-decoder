#!/usr/bin/env node
/*
 * Corpus + regression test for ../wording-match.js (EmmausWordingMatch.findCluster).
 *
 *   node tools/test_wording_match.js <rows_html.json> [samples=20] [seed=1]
 *
 * <rows_html.json>: array of linked references { text, chapterId, start, end, label, html, htmlIndex }.
 * Nearby quotes are collected the way app.js (collectNearbyQuotes) does: English “…”/"…" quotations and runs of ≥ 2
 * Greek words overlapping a window from 120 characters before to 240 after the link, nearest first, at most 8.
 * English quotes are matched against chapters/<chapterId>.json verses, Greek runs against greek/<chapterId>.json,
 * over the previewed verses (start .. min(end, start + 7)); the best-scoring verse wins, as in the popover.
 * Prints coverage for English and Greek separately, random matched samples, then the fixed regression cases
 * (exit code 1 if any regression fails). Without a corpus path only the regression cases run.
 */
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const M = require(path.join(ROOT, 'wording-match.js'));

// ───────────────────────── helpers ─────────────────────────
const chapterCache = {};
function loadJson(file) {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8'));
  } catch (e) {
    return null;
  }
}
function englishVerses(chapterId) {
  const key = `en:${chapterId}`;
  if (!(key in chapterCache)) {
    const c = loadJson(path.join(ROOT, 'chapters', `${chapterId}.json`));
    const map = {};
    if (c && Array.isArray(c.verses)) for (const v of c.verses) map[v.verse] = v.text || '';
    chapterCache[key] = map;
  }
  return chapterCache[key];
}
function greekVerses(chapterId) {
  const key = `gr:${chapterId}`;
  if (!(key in chapterCache)) {
    const g = loadJson(path.join(ROOT, 'greek', `${chapterId}.json`));
    chapterCache[key] = g && g.v ? g.v : {};
  }
  return chapterCache[key];
}

function plain(html) {
  return html
    .replace(/<[^>]+>/g, '')
    .replace(/&#(\d+);/g, (m, d) => String.fromCharCode(+d))
    .replace(/&#x([0-9a-f]+);/gi, (m, h) => String.fromCharCode(parseInt(h, 16)))
    .replace(/&nbsp;/g, ' ')
    .replace(/&quot;/g, '"')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&');
}

const GREEK_LETTER_RE = /[Ͱ-Ͽἀ-῿]/g;
function isMostlyGreek(str) {
  return (str.match(GREEK_LETTER_RE) || []).length > (str.match(/[A-Za-z]/g) || []).length;
}
const GW = "[\\u0370-\\u03FF\\u1F00-\\u1FFF][\\u0370-\\u03FF\\u1F00-\\u1FFF\\u0300-\\u036f’'᾽ʼ]*";
const GREEK_RUN_RE = new RegExp(`${GW}(?:[\\s,·;.]+${GW})+`, 'g');

/** mirror of app.js collectNearbyQuotes on a plain-text block: [{ text, greek }] nearest first, max 8 */
function nearbyQuotes(full, at, linkLen) {
  const lo = Math.max(0, at - 120);
  const hi = Math.min(full.length, at + linkLen + 240);
  const out = [];
  const push = (text, start, greek) => {
    const end = start + text.length;
    if (end < lo || start > hi || text.trim().length < 5) return;
    out.push({ text, greek, dist: start >= at ? start - at : at - end });
  };
  let m;
  const enRe = /[“"]([^”"]{5,240})[”"]/g;
  while ((m = enRe.exec(full))) if (!isMostlyGreek(m[1])) push(m[1], m.index + 1, false);
  GREEK_RUN_RE.lastIndex = 0;
  while ((m = GREEK_RUN_RE.exec(full))) push(m[0], m.index, true);
  out.sort((a, b) => a.dist - b.dist);
  return out.slice(0, 8);
}

function bestInVerses(verses, quotes) {
  let best = null;
  for (const v of verses) {
    if (!v.text) continue;
    const r = M.findCluster(v.text, quotes);
    if (r && (!best || r.score > best.score)) best = Object.assign({ verse: v.verse, text: v.text }, r);
  }
  return best;
}

function rng(seed) {
  let s = seed % 2147483647 || 1;
  return () => (s = (s * 16807) % 2147483647) / 2147483647;
}
const clip = (s, n) => (s.length > n ? `${s.slice(0, n - 1)}…` : s);

// ───────────────────────── corpus run ─────────────────────────
function runCorpus(file, nSamples, seed) {
  const rows = JSON.parse(fs.readFileSync(file, 'utf8'));
  const stats = {
    en: { refs: 0, withQuote: 0, matched: 0, samples: [] },
    gr: { refs: 0, withQuote: 0, matched: 0, samples: [] }
  };
  const seen = new Set();
  let total = 0;
  let dup = 0;
  const t0 = Date.now();
  let calls = 0;
  for (const r of rows) {
    if (!r || !r.html || /^vv?\./.test(r.text || '')) continue;
    total++;
    const full = plain(r.html);
    const at = plain(r.html.slice(0, r.htmlIndex)).length;
    const quotes = nearbyQuotes(full, at, (r.text || '').length);
    if (!quotes.length) continue;
    // the same note string is rendered in several places — count each (note, link) once
    const key = `${r.chapterId}|${r.start}|${r.end}|${quotes.map((q) => q.text).join('|')}`;
    if (seen.has(key)) {
      dup++;
      continue;
    }
    seen.add(key);
    const vStart = Math.max(1, +r.start || 1);
    const vEnd = Math.min(Math.max(vStart, +r.end || vStart), vStart + 7);
    for (const lang of ['en', 'gr']) {
      const qs = quotes.filter((q) => q.greek === (lang === 'gr')).map((q) => q.text);
      if (!qs.length) continue;
      const map = lang === 'en' ? englishVerses(r.chapterId) : greekVerses(r.chapterId);
      const verses = [];
      for (let v = vStart; v <= vEnd; v++) if (map[v]) verses.push({ verse: v, text: map[v] });
      if (!verses.length) continue;
      const S = stats[lang];
      S.withQuote++;
      calls += verses.length;
      const best = bestInVerses(verses, qs);
      if (best) {
        S.matched++;
        S.samples.push({ label: r.label, quote: qs[best.quoteIndex], best });
      }
    }
  }
  const ms = Date.now() - t0;
  console.log(`corpus: ${rows.length} rows, ${total} references (v./vv. skipped), ${dup} repeated note renderings skipped`);
  console.log(`findCluster calls: ${calls} in ${ms} ms (${((1000 * ms) / Math.max(1, calls)).toFixed(0)} µs per verse)\n`);
  const rand = rng(seed);
  for (const [lang, name] of [
    ['en', 'English (Brenton / KJV / Charles verse text)'],
    ['gr', 'Greek (greek/<chapter>.json: Brenton LXX / Textus Receptus)']
  ]) {
    const S = stats[lang];
    const pct = S.withQuote ? ((100 * S.matched) / S.withQuote).toFixed(1) : '0';
    console.log(`== ${name}`);
    console.log(`   references with a nearby ${lang === 'en' ? 'quotation' : 'Greek run'}: ${S.withQuote}`);
    console.log(`   matched (highlight shown): ${S.matched} (${pct}%)`);
    const pool = S.samples.slice();
    const n = Math.min(nSamples, pool.length);
    for (let i = 0; i < n; i++) {
      const k = Math.floor(rand() * pool.length);
      const s = pool.splice(k, 1)[0];
      const t = s.best.text;
      const a = Math.max(0, s.best.start - 25);
      const b = Math.min(t.length, s.best.end + 15);
      console.log(`   ${i + 1}. ${s.label} (v. ${s.best.verse}, score ${s.best.score})`);
      console.log(`      quote: “${clip(s.quote, 120)}”`);
      console.log(
        `      verse: ${a > 0 ? '…' : ''}${t.slice(a, s.best.start)}«${t.slice(s.best.start, s.best.end)}»${t.slice(s.best.end, b)}${
          b < t.length ? '…' : ''
        }`
      );
    }
    console.log('');
  }
}

// ───────────────────────── regression cases ─────────────────────────
// expect: exact highlighted text, or null for "no highlight"
const en = (id, v) => englishVerses(id)[v] || '';
const gr = (id, v) => greekVerses(id)[v] || '';
const CASES = [
  {
    name: 'Genesis 4:26 — word order + function words beat "called his name"',
    verse: () => en('genesis_4', 26),
    quotes: ['CALL UPON THE NAME OF JESUS'],
    expect: 'call on the name of the Lord'
  },
  {
    name: 'Micah 5:2 (LXX 5:1) — English, Greek parenthesis ignored, [even] inside span',
    verse: () => en('micah_5', 1),
    quotes: ['goings forth FROM THE BEGINNING (ἀπ’ ἀρχῆς), from the days of eternity'],
    expect: 'goings forth were from the beginning, [even] from eternity'
  },
  {
    name: 'LXX Psalm 33:9 (Eng. 34:8) — Greek',
    verse: () => gr('psalm_34', 8),
    quotes: ['γεύσασθε καὶ ἴδετε ὅτι χρηστὸς ὁ κύριος'],
    expect: 'Γεύσασθε καὶ ἴδετε ὅτι χρηστὸς ὁ Κύριος'
  },
  {
    name: 'Micah 5:1 LXX — Greek, elided ἀπ’ vs ἀπʼ',
    verse: () => gr('micah_5', 1),
    quotes: ['αἱ ἔξοδοι αὐτοῦ ἀπ’ ἀρχῆς ἐξ ἡμερῶν αἰῶνος'],
    expect: 'ἔξοδοι αὐτοῦ ἀπʼ ἀρχῆς ἐξ ἡμερῶν αἰῶνος'
  },
  {
    name: 'Genesis 4:10 — modern vs archaic (your/thy, from/out of), possessive',
    verse: () => en('genesis_4', 10),
    quotes: ["the voice of your brother's blood cries to Me from the ground"],
    expect: "the voice of thy brother's blood cries to me out of the ground"
  },
  {
    name: 'Haggai 1:12 — matched edge words stay; literal "Jesus" (Joshua the high priest) counts',
    verse: () => en('haggai_1', 12),
    quotes: ['Jesus the son of Josedec'],
    expect: 'Jesus the son of Josedec'
  },
  {
    name: 'Psalm 24:1 (LXX 23:1) — Greek, matched article / divine name / pronoun at the edges stay',
    verse: () => gr('psalm_24', 1),
    quotes: ['Τοῦ Κυρίου ἡ γῆ καὶ τὸ πλήρωμα αὐτῆς'],
    expect: 'Τοῦ Κυρίου ἡ γῆ καὶ τὸ πλήρωμα αὐτῆς'
  },
  {
    name: 'Romans 12:19 — Greek, the stressed pronoun Ἐμοὶ is kept',
    verse: () => gr('romans_12', 19),
    quotes: ['Ἐμοὶ ἐκδίκησις, ἐγὼ ἀνταποδώσω'],
    expect: 'Ἐμοὶ ἐκδίκησις, ἐγὼ ἀνταποδώσω'
  },
  {
    name: 'Luke 10:7 — matched "of his" is not left dangling at the end',
    verse: () => en('luke_10', 7),
    quotes: ['The laborer is worthy of his wages'],
    expect: 'the labourer is worthy'
  },
  {
    name: 'Proverbs 27:6 — quote of the whole verse → no highlight',
    verse: () => en('proverbs_27', 6),
    quotes: ['The wounds of a friend are more to be trusted than the spontaneous kisses of an enemy'],
    expect: null
  },
  {
    name: 'Hebrews 13:16 — alias share ~ communicate',
    verse: () => en('hebrews_13', 16),
    quotes: ['to do good and to share, forget not'],
    expect: 'to do good and to communicate forget not'
  },
  {
    name: 'quoteIndex points at the quote that matched',
    verse: () => en('genesis_4', 26),
    quotes: ['a SECOND time', 'hoped to call on the name of the Lord God'],
    expect: 'hoped to call on the name of the Lord God',
    quoteIndex: 1
  },
  {
    name: '1 Kings 6:36 — lettered-verse marker ⟦36a⟧ may sit inside, never at an edge',
    verse: () => en('1_kings_6', 36),
    quotes: ['a row of wrought cedar round about, and he made the curtain of the court'],
    expect: 'a row of wrought cedar round about, ⟦36a⟧ and he made the curtain of the court'
  },
  {
    name: '1 Chronicles 16:24 — span starts after a leading ⟦23a⟧ marker',
    verse: () => en('1_chronicles_16', 24),
    quotes: ['Declare his glory among the nations, his wondrous deeds'],
    expect: 'Declare among the nations his glory, his wondrous deeds'
  },
  {
    name: 'two very common words only → no highlight',
    verse: () => en('genesis_4', 26),
    quotes: ['the son of a man who was called'],
    expect: null
  },
  {
    name: 'long quote with scattered common words → no highlight',
    verse: () => en('micah_5', 1),
    quotes: ['the king of Israel shall come forth to the house of the Lord in those days and rule the people'],
    expect: null
  },
  {
    name: 'Greek quote never matches English verse text',
    verse: () => en('micah_5', 1),
    quotes: ['ἔξοδοι αὐτοῦ ἀπ’ ἀρχῆς ἐξ ἡμερῶν αἰῶνος'],
    expect: null
  },
  {
    name: 'English quote never matches Greek verse text',
    verse: () => gr('psalm_34', 8),
    quotes: ['Taste and see that the Lord is good'],
    expect: null
  },
  {
    name: 'Psalm 34:8 English — the same quote in English',
    verse: () => en('psalm_34', 8),
    quotes: ['O taste and see that the LORD is good: blessed is the man that trusteth in him'],
    expect: 'Taste and see that the Lord is good: blessed is the man'
  },
  {
    name: 'detectScript',
    run: () =>
      [M.detectScript('ἀπ’ ἀρχῆς'), M.detectScript('from the beginning'), M.detectScript('שָׁלוֹם'), M.detectScript('123')].join(','),
    expect: 'greek,latin,other,other'
  }
];

function runRegressions() {
  console.log('== Regression cases');
  let fail = 0;
  for (const c of CASES) {
    let got;
    let ok;
    let extra = '';
    if (c.run) {
      got = c.run();
      ok = got === c.expect;
    } else {
      const text = c.verse();
      if (!text) {
        console.log(`   SKIP  ${c.name} (verse text not found)`);
        continue;
      }
      const r = M.findCluster(text, c.quotes);
      got = r ? text.slice(r.start, r.end) : null;
      ok = got === c.expect && (!r || c.quoteIndex === undefined || r.quoteIndex === c.quoteIndex);
      if (r) {
        extra = ` [quoteIndex ${r.quoteIndex}, score ${r.score}]`;
        const inMarker = (pos) => {
          const open = text.lastIndexOf('⟦', pos - 1);
          return open >= 0 && text.indexOf('⟧', open) >= pos;
        };
        if (inMarker(r.start) || inMarker(r.end)) {
          ok = false;
          extra += ' (span edge inside a ⟦…⟧ marker!)';
        }
      }
    }
    if (!ok) fail++;
    console.log(`   ${ok ? 'PASS' : 'FAIL'}  ${c.name}`);
    console.log(`         → ${got === null ? 'null' : `«${got}»`}${extra}${ok ? '' : `   expected ${c.expect === null ? 'null' : `«${c.expect}»`}`}`);
  }
  console.log(`   ${CASES.length - fail}/${CASES.length} passed`);
  return fail;
}

// ───────────────────────── main ─────────────────────────
const corpus = process.argv[2];
const nSamples = Math.max(0, parseInt(process.argv[3] || '20', 10) || 0);
const seed = parseInt(process.argv[4] || '1', 10) || 1;
if (corpus) runCorpus(corpus, nSamples, seed);
else console.log('(no corpus path given — running regression cases only)\n');
const failures = runRegressions();
process.exitCode = failures ? 1 : 0;
