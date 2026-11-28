#!/usr/bin/env python3
"""
Build per-chapter Greek text files (greek/<chapterId>.json) aligned to the codex verse numbers, so verse-reference
popovers can show — and highlight — the Greek wording a note quotes.

  OT + Septuagint books : Brenton's Greek LXX (eBible grcbrent, public domain). Each codex verse is lined up with
                          Brenton's numbering through its English text (Brenton's English LXX), so English-numbered
                          chapters (Psalms, Jeremiah …) and lettered verses (“⟦7a⟧ …”) come out right.
  New Testament         : Textus Receptus (eBible grctr, public domain), same verse numbering as the KJV codex.

Output per chapter: {"v": {"<codex verse>": "<Greek text>", ...}}. Sources download once into tools/versification_src/.

Usage:  python tools/build_greek.py
"""
import collections
import io
import json
import os
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build_versification as bv  # noqa: E402  (shared loaders / normaliser)

OUT = os.path.join(ROOT, 'greek')
GREEK_SOURCES = {
    'grcbrent_vpl.txt': ('https://ebible.org/Scriptures/grcbrent_vpl.zip', 'grcbrent_vpl.txt'),
    'grctr_vpl.txt': ('https://ebible.org/Scriptures/grctr_vpl.zip', 'grctr_vpl.txt'),
}
# Septuagint books outside the English-versification table: codex slug -> Brenton code
EXTRA_LXX = {'3_maccabees': '3MA', '4_maccabees': '4MA', 'letter_of_jeremiah': 'EPJ',
             'prayer_of_azariah': 'DNG', 'psalm_151': 'PSA'}
NT = {'matthew': 'MAT', 'mark': 'MAR', 'luke': 'LUK', 'john': 'JOH', 'acts': 'ACT', 'romans': 'ROM',
      '1_corinthians': '1CO', '2_corinthians': '2CO', 'galatians': 'GAL', 'ephesians': 'EPH', 'philippians': 'PHI',
      'colossians': 'COL', '1_thessalonians': '1TH', '2_thessalonians': '2TH', '1_timothy': '1TI', '2_timothy': '2TI',
      'titus': 'TIT', 'philemon': 'PHM', 'hebrews': 'HEB', 'james': 'JAM', '1_peter': '1PE', '2_peter': '2PE',
      '1_john': '1JO', '2_john': '2JO', '3_john': '3JO', 'jude': 'JUD', 'revelation': 'REV'}


def ensure():
    bv.ensure_sources()
    for name, (url, member) in GREEK_SOURCES.items():
        dest = os.path.join(bv.SRC, name)
        if os.path.exists(dest):
            continue
        print(f'  downloading {url}')
        req = urllib.request.Request(url, headers={'User-Agent': 'emmaus-greek-builder'})
        data = urllib.request.urlopen(req, timeout=120).read()
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            open(dest, 'wb').write(z.read(member))


def chapter_files():
    """{slug: [(chapter, path), ...]} for every codex chapter file listed in the manifest."""
    man = json.load(open(os.path.join(ROOT, 'chapters', 'manifest.json'), encoding='utf-8'))['chapters']
    out = collections.defaultdict(list)
    for e in man:
        out[e['book'].lower().replace(' ', '_')].append((int(e['chapter']), os.path.join(ROOT, e['file'])))
    return out


def main():
    print('EMMAUS Greek builder')
    ensure()
    eng = bv.load_vpl(os.path.join(bv.SRC, 'eng-Brenton_vpl.txt'))
    grc = bv.load_vpl(os.path.join(bv.SRC, 'grcbrent_vpl.txt'))
    tr = bv.load_vpl(os.path.join(bv.SRC, 'grctr_vpl.txt'))
    lxx_code = {b[1]: b[3] for b in bv.BOOKS}
    lxx_code.update(EXTRA_LXX)
    os.makedirs(OUT, exist_ok=True)
    stats = collections.Counter()
    for slug, chapters in sorted(chapter_files().items()):
        if slug in NT:
            src, mode = tr.get(NT[slug], {}), 'nt'
        elif slug in lxx_code:
            code = lxx_code[slug]
            src, mode = grc.get(code, {}), 'lxx'
            by_norm = collections.defaultdict(list)
            for key, t in eng.get(code, {}).items():
                by_norm[bv.norm(t)].append(key)
        else:
            continue  # 1 Enoch, Jubilees … : no Greek source here
        for ch, path in sorted(chapters):
            d = json.load(open(path, encoding='utf-8'))
            verses = {}
            for v in d.get('verses', []):
                num = int(v['verse'])
                parts = bv.LETTERED_RE.split(v.get('text', '') or '')
                base, segs = parts[0], [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
                if mode == 'nt':
                    g = src.get((ch, num, ''))
                    if g:
                        verses[str(num)] = g
                        stats['nt'] += 1
                    continue
                out = []
                if base.strip() and not bv.omitted(base):
                    cands = by_norm.get(bv.norm(base), [])
                    # prefer the same chapter:verse, then the same chapter, then the nearest verse
                    key = min(cands, key=lambda k: (k[2] != '', (k[0], k[1]) != (ch, num), k[0] != ch, abs(k[1] - num)),
                              default=None)
                    if key and src.get(key):
                        out.append(src[key])
                    else:
                        stats['lxx_unmatched'] += 1
                for sid, stext in segs:
                    lk = next((k for k in by_norm.get(bv.norm(stext), []) if k[2]), None)
                    if lk and src.get(lk):
                        out.append(f'⟦{sid}⟧ {src[lk]}')
                if out:
                    verses[str(num)] = ' '.join(out)
                    stats['lxx'] += 1
            if verses:
                cid = os.path.splitext(os.path.basename(path))[0]
                with open(os.path.join(OUT, cid + '.json'), 'w', encoding='utf-8', newline='\n') as f:
                    json.dump({'v': verses}, f, ensure_ascii=False, separators=(',', ':'))
                stats['files'] += 1
    size = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(f"  wrote {stats['files']} chapter files ({size // 1024} KB): {stats['lxx']} LXX verses, {stats['nt']} NT verses,"
          f" {stats['lxx_unmatched']} codex verses without a Greek match")


if __name__ == '__main__':
    sys.exit(main())
