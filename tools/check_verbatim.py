#!/usr/bin/env python3
"""
Check "verbatim" / "word-for-word" / "letter for letter" claims in the study notes against the Greek texts.

For each claim, the OT side is the Septuagint passage linked next to the claim (or the verse the note belongs to, in an
OT chapter) and the NT side is the linked NT verse (or the note's own verse, in an NT chapter). Both Greek texts come
from greek/<chapter>.json (Brenton's LXX and the Textus Receptus, built by tools/build_greek.py). The check measures
the longest run of identical words (accents ignored; inflected forms with the same 5-letter stem count as equal).

  verbatim   longest shared run ≥ 4 words
  close      2–3 words in a row (wording echoed but not reproduced word for word)
  weak       ≤ 1 word (the claim is not borne out by these Greek texts)

Usage:
  python tools/check_verbatim.py              # summary + every close/weak claim
  python tools/check_verbatim.py --json out   # also write all claims as JSON
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAIM_RE = re.compile(r'verbatim|word[- ]for[- ]word|letter[- ]for[- ]letter', re.I)
NT_BOOKS = {'matthew', 'mark', 'luke', 'john', 'acts', 'romans', '1_corinthians', '2_corinthians', 'galatians', 'ephesians',
            'philippians', 'colossians', '1_thessalonians', '2_thessalonians', '1_timothy', '2_timothy', 'titus', 'philemon',
            'hebrews', 'james', '1_peter', '2_peter', '1_john', '2_john', '3_john', 'jude', 'revelation'}
TAG_RE = re.compile(r'<[^>]+>')


def gwords(s):
    s = unicodedata.normalize('NFD', re.sub(r'⟦[^⟧]*⟧', ' ', s or ''))
    s = ''.join(ch for ch in s if not unicodedata.combining(ch)).lower().replace('ς', 'σ')
    return re.findall(r'[α-ω]+', s)


def same(a, b):
    return a == b or (len(a) >= 5 and len(b) >= 5 and a[:5] == b[:5])


def longest_run(a, b):
    best = 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if same(a[i - 1], b[j - 1]):
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


greek_cache = {}


def greek(chapter_id, start, end):
    if chapter_id not in greek_cache:
        p = os.path.join(ROOT, 'greek', chapter_id + '.json')
        greek_cache[chapter_id] = json.load(open(p, encoding='utf-8'))['v'] if os.path.exists(p) else {}
    v = greek_cache[chapter_id]
    return ' '.join(v.get(str(n), '') for n in range(start, min(end, start + 6) + 1))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, 'rows.json')
        subprocess.run(['node', os.path.join(ROOT, 'tools', 'audit_verse_refs.js'), '--json', out, '--with-html'],
                       check=True, stdout=subprocess.DEVNULL)
        rows = json.load(open(out, encoding='utf-8'))
    # group links by the note string they sit in
    by_string = {}
    for r in rows:
        by_string.setdefault((r['file'], r['path']), []).append(r)
    chapters = {}
    claims = []
    for (fn, path), links in by_string.items():
        html = links[0]['html']
        plain = TAG_RE.sub('', html)
        cid = fn[:-5]
        slug = re.sub(r'_\d+$', '', cid)
        for m in CLAIM_RE.finditer(plain):
            if re.search(r'(not|never|no)[^.;:]{0,25}$', plain[max(0, m.start() - 40):m.start()], re.I):
                continue  # “not found verbatim in the Gospels” is a negative claim
            vm = re.match(r'\.?verses\[(\d+)\]', path)
            own = None
            if vm:
                if cid not in chapters:
                    chapters[cid] = json.load(open(os.path.join(ROOT, 'chapters', fn), encoding='utf-8'))
                own = chapters[cid]['verses'][int(vm.group(1))]['verse']
            # Candidates: passages linked within ~300 characters of the claim (incl. “v. N” links to this chapter), the
            # note's own verse, and — since the quoting/quoted verse is usually in the chapter being annotated — every
            # verse of this chapter. A verbatim claim is read charitably as its best-matching pair of distinct passages.
            linked = []
            for r in links:
                at = len(TAG_RE.sub('', html[:r['htmlIndex']]))
                if abs(at - m.start()) <= 300:
                    linked.append((r['chapterId'], r['start'], r['end'], r['label']))
            if not linked:
                continue
            if cid not in chapters:
                chapters[cid] = json.load(open(os.path.join(ROOT, 'chapters', fn), encoding='utf-8'))
            if own:
                here = [(cid, own, own, f'{cid} v{own} (this note)')]
            else:
                here = [(cid, v['verse'], v['verse'], f"{cid} v{v['verse']}") for v in chapters[cid].get('verses', [])]
            best = None
            pairs = [(x, y) for x in linked[:8] for y in here]
            pairs += [(x, y) for i, x in enumerate(linked[:8]) for y in linked[i + 1:8] if x[0] != y[0]]
            have_greek = False
            for x, y in pairs:
                ga, gb = gwords(greek(*x[:3])), gwords(greek(*y[:3]))
                if not ga or not gb:
                    continue
                have_greek = True
                run = longest_run(ga, gb)
                if best is None or run > best[0]:
                    best = (run, x, y)
            if not have_greek:
                claims.append({'file': fn, 'path': path, 'claim': m.group(0), 'ot': linked[0][3], 'nt': '—', 'run': None,
                               'verdict': 'unverifiable', 'start': m.start(),
                               'context': plain[max(0, m.start() - 110):m.end() + 110].replace('\n', ' ')})
                continue
            run, o, n = best
            verdict = 'verbatim' if run >= 4 else 'close' if run >= 2 else 'weak'
            claims.append({'file': fn, 'path': path, 'claim': m.group(0), 'ot': o[3], 'nt': n[3], 'run': run,
                           'verdict': verdict, 'start': m.start(),
                           'greek_a': greek(*o[:3]), 'greek_b': greek(*n[:3]),
                           'context': plain[max(0, m.start() - 110):m.end() + 110].replace('\n', ' ')})
    counts = Counter(c['verdict'] for c in claims)
    print(f"Verbatim claims checked: {len(claims)} — verbatim {counts['verbatim']}, close {counts['close']}, weak {counts['weak']}, "
          f"unverifiable (no Greek for one side) {counts['unverifiable']}")
    for c in sorted(claims, key=lambda c: (c['verdict'] != 'weak', c['run'] or 0, c['file'])):
        if c['verdict'] in ('weak', 'close'):
            print(f"  {c['verdict']:5s} run={c['run']} {c['file']} {c['path']}: {c['ot']} ⇄ {c['nt']}\n        … {c['context']} …")
    if '--json' in sys.argv:
        json.dump(claims, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
