#!/usr/bin/env python3
"""
Build compact client-side search indexes for EMMAUS Global Concordance Search (Ctrl+K / '/'):
  - search/decoder-index.json : all Decoder highlights (phrase, preview, Hebrew/Greek) + Exhibits
  - search/verses-nt.json     : all 260 NT chapters (KJV verses)
  - search/verses-ot.json     : all 930 OT chapters (Brenton LXX verses)
  - search/verses-st.json     : all 479 Second Temple chapters

Usage: python tools/build_search_index.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'search')
STRIP_MD = re.compile(r'[*`_]+')


def clean(s, max_len=0):
    t = STRIP_MD.sub('', (s or '').replace('\n', ' '))
    t = re.sub(r'\s+', ' ', t).strip()
    if max_len and len(t) > max_len:
        t = t[:max_len - 1].rstrip() + '…'
    return t


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    manifest = json.load(open(os.path.join(ROOT, 'chapters', 'manifest.json'), encoding='utf-8'))['chapters']

    highlights = []  # [chapterId, label, verse, type, phrase, preview, orig]
    exhibits = []    # [chapterId, label, title, subtitle, firstVerse]
    verses_by_t = {'OT': {}, 'NT': {}, 'ST': {}}
    counts = {'OT': 0, 'NT': 0, 'ST': 0}

    for m in manifest:
        cid = m['id']
        label = m['label']
        t = m.get('testament', 'OT')
        d = json.load(open(os.path.join(ROOT, m['file']), encoding='utf-8'))
        vlist = []
        for v in d.get('verses', []):
            vn = int(v['verse'])
            txt = (v.get('text') or '').strip()
            if txt:
                vlist.append([vn, txt])
                counts[t] += 1
            for h in v.get('highlights', []):
                orig = ' '.join(x for x in (h.get('hebrew', ''), h.get('lxx_greek', '')) if x)
                highlights.append([
                    cid,
                    label,
                    vn,
                    h.get('type', 'lxx_bridge'),
                    clean(h.get('phrase', ''), 120),
                    clean(h.get('preview', ''), 200),
                    clean(orig, 180)
                ])
        verses_by_t[t][cid] = [label, vlist]
        for ex in d.get('exhibits', []):
            ex_vs = ex.get('verses') or []
            exhibits.append([
                cid,
                label,
                clean(ex.get('title', ''), 140),
                clean(ex.get('subtitle', ''), 180),
                int(ex_vs[0]) if ex_vs else 1
            ])

    files = [
        ('decoder-index.json', {'h': highlights, 'e': exhibits}),
        ('verses-nt.json', verses_by_t['NT']),
        ('verses-ot.json', verses_by_t['OT']),
        ('verses-st.json', verses_by_t['ST']),
    ]
    for fname, obj in files:
        p = os.path.join(OUT_DIR, fname)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
        print(f'  search/{fname}: {os.path.getsize(p) // 1024} KB')

    print(f'Indexed {len(highlights)} highlights, {len(exhibits)} exhibits, '
          f'{counts["OT"]} OT + {counts["NT"]} NT + {counts["ST"]} ST verses '
          f'({sum(counts.values())} total verses).')


if __name__ == '__main__':
    main()
