#!/usr/bin/env python3
"""
Build per-book public-domain KJV + WLC Masoretic Hebrew parallel files (mt/<slug>.json)
and a lightweight omitted-in-LXX lookup (mt/omitted.json) aligned 1-to-1 to EMMAUS codex verse numbers.

Sources (all public domain / CC-BY-4.0 OpenScriptures):
  - tools/versification_src/eng-kjv_vpl.txt (eBible.org public-domain KJV)
  - tools/lexicons/morphhb/morphhb-master/wlc/*.xml (OpenScriptures WLC Hebrew)
  - versification.js (DATA.codexKjv + DATA.codexLxx tables)

Usage: python tools/build_mt_parallel.py
"""
import collections
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'mt')
KJV_PATH = os.path.join(ROOT, 'tools', 'versification_src', 'eng-kjv_vpl.txt')
WLC_DIR = os.path.join(ROOT, 'tools', 'lexicons', 'morphhb', 'morphhb-master', 'wlc')

# (slug, kjv_code, wlc_filename)
OT_BOOKS = [
    ('genesis', 'GEN', 'Gen.xml'),
    ('exodus', 'EXO', 'Exod.xml'),
    ('leviticus', 'LEV', 'Lev.xml'),
    ('numbers', 'NUM', 'Num.xml'),
    ('deuteronomy', 'DEU', 'Deut.xml'),
    ('joshua', 'JOS', 'Josh.xml'),
    ('judges', 'JDG', 'Judg.xml'),
    ('ruth', 'RUT', 'Ruth.xml'),
    ('1_samuel', '1SA', '1Sam.xml'),
    ('2_samuel', '2SA', '2Sam.xml'),
    ('1_kings', '1KI', '1Kgs.xml'),
    ('2_kings', '2KI', '2Kgs.xml'),
    ('1_chronicles', '1CH', '1Chr.xml'),
    ('2_chronicles', '2CH', '2Chr.xml'),
    ('ezra', 'EZR', 'Ezra.xml'),
    ('nehemiah', 'NEH', 'Neh.xml'),
    ('esther', 'EST', 'Esth.xml'),
    ('job', 'JOB', 'Job.xml'),
    ('psalm', 'PSA', 'Ps.xml'),
    ('proverbs', 'PRO', 'Prov.xml'),
    ('ecclesiastes', 'ECC', 'Eccl.xml'),
    ('song_of_solomon', 'SOL', 'Song.xml'),
    ('isaiah', 'ISA', 'Isa.xml'),
    ('jeremiah', 'JER', 'Jer.xml'),
    ('lamentations', 'LAM', 'Lam.xml'),
    ('ezekiel', 'EZE', 'Ezek.xml'),
    ('daniel', 'DAN', 'Dan.xml'),
    ('hosea', 'HOS', 'Hos.xml'),
    ('joel', 'JOE', 'Joel.xml'),
    ('amos', 'AMO', 'Amos.xml'),
    ('obadiah', 'OBA', 'Obad.xml'),
    ('jonah', 'JON', 'Jonah.xml'),
    ('micah', 'MIC', 'Mic.xml'),
    ('nahum', 'NAH', 'Nah.xml'),
    ('habakkuk', 'HAB', 'Hab.xml'),
    ('zephaniah', 'ZEP', 'Zeph.xml'),
    ('haggai', 'HAG', 'Hag.xml'),
    ('zechariah', 'ZEC', 'Zech.xml'),
    ('malachi', 'MAL', 'Mal.xml'),
]

CANTILLATION_RE = re.compile(r'[\u0591-\u05AF\u05BD\u05C0\u05C3\u05C6]')


def load_versification_data():
    js = open(os.path.join(ROOT, 'versification.js'), encoding='utf-8').read()
    s = js.index('/*@@VERSIFICATION_DATA_START@@*/') + len('/*@@VERSIFICATION_DATA_START@@*/')
    e = js.index('/*@@VERSIFICATION_DATA_END@@*/')
    return json.loads(js[s:e])


def lookup_run(runs, c, v):
    if not runs:
        return (c, v)
    for r in runs:
        if r[0] == c and r[1] <= v <= r[2]:
            return (r[3], r[4] + (v - r[1]))
    return (c, v)


def load_kjv():
    out = collections.defaultdict(dict)
    vpl_re = re.compile(r'^(\S+) (\d+):(\d+) (.*)$')
    with open(KJV_PATH, encoding='utf-8-sig') as f:
        for line in f:
            m = vpl_re.match(line.rstrip('\n'))
            if m:
                code, c, v, txt = m.groups()
                # Strip KJV paragraph pilcrow markers for crisp display
                out[code][(int(c), int(v))] = txt.lstrip('¶ ').strip()
    return out


def clean_hebrew_word(text):
    t = (text or '').replace('/', '')
    t = CANTILLATION_RE.sub('', t)
    return t


def load_wlc_book(filename):
    path = os.path.join(WLC_DIR, filename)
    if not os.path.exists(path):
        return {}
    tree = ET.parse(path)
    root = tree.getroot()
    ns = {'o': 'http://www.bibletechnologies.net/2003/OSIS/namespace'}
    verses = {}
    for v_el in root.findall('.//o:verse', ns):
        osis_id = v_el.attrib.get('osisID', '')
        parts = osis_id.split('.')
        if len(parts) < 3:
            continue
        try:
            c, v = int(parts[1]), int(parts[2])
        except ValueError:
            continue
        words = []
        for elem in v_el:
            tag = elem.tag.split('}')[-1]
            if tag == 'w':
                w = clean_hebrew_word(''.join(elem.itertext()))
                if w:
                    words.append(w)
            elif tag == 'seg':
                seg = clean_hebrew_word(''.join(elem.itertext()))
                if seg == '\u05BE' and words:  # maqqef joins directly without space
                    words[-1] += '\u05BE'
            elif tag == 'rdg':
                pass
        # Join words, removing space right after maqqef
        joined = ' '.join(words).replace('\u05BE ', '\u05BE').strip()
        if joined:
            verses[(c, v)] = joined
    return verses


def map_kjv_to_wlc(slug, kc, kv, wlc_verses, kjv_ch_counts, wlc_ch_counts):
    """Map a KJV (chapter, verse) to WLC Hebrew (chapter, verse) accurately across MT/KJV shifts."""
    if (kc, kv) in wlc_verses:
        # Check if this chapter has a known MT-vs-KJV offset (e.g. Psalm superscriptions, Joel 2:28->3:1, Mal 4->3:19)
        pass
    # Specific canonical MT vs KJV chapter/verse differences (standard Biblia Hebraica / WLC vs KJV):
    if slug == 'psalm':
        # WLC includes superscriptions as v.1 (or vv.1-2 in Ps 51, 52, 54, 60) -> offset = wlc_max - kjv_max
        kmax = kjv_ch_counts.get(kc, 0)
        wmax = wlc_ch_counts.get(kc, 0)
        off = wmax - kmax
        if off > 0 and (kc, kv + off) in wlc_verses:
            return (kc, kv + off)
    elif slug == 'joel':
        if kc == 2 and kv >= 28:
            return (3, kv - 27)
        if kc == 3:
            return (4, kv)
    elif slug == 'malachi':
        if kc == 4:
            return (3, kv + 18)
    elif slug == 'jonah':
        if kc == 1 and kv == 17:
            return (2, 1)
        if kc == 2:
            return (2, kv + 1)
    elif slug == 'micah':
        if kc == 5 and kv == 1:
            return (4, 14)
        if kc == 5 and kv >= 2:
            return (5, kv - 1)
    elif slug == 'isaiah':
        if kc == 9 and kv == 1:
            return (8, 23)
        if kc == 9 and kv >= 2:
            return (9, kv - 1)
        if kc == 64 and kv == 1:
            return (63, 19)
        if kc == 64 and kv >= 2:
            return (64, kv - 1)
    elif slug == 'hosea':
        if kc == 1 and kv >= 10:
            return (2, kv - 9)
        if kc == 2:
            return (2, kv + 2)
        if kc == 11 and kv == 12:
            return (12, 1)
        if kc == 12:
            return (12, kv + 1)
        if kc == 13 and kv == 16:
            return (14, 1)
        if kc == 14:
            return (14, kv + 1)
    elif slug == 'daniel':
        if kc == 4 and kv <= 3:
            return (3, kv + 30)
        if kc == 4 and kv >= 4:
            return (4, kv - 3)
        if kc == 5 and kv == 31:
            return (6, 1)
        if kc == 6:
            return (6, kv + 1)
    elif slug == 'genesis':
        if kc == 31 and kv == 55:
            return (32, 1)
        if kc == 32:
            return (32, kv + 1)
    elif slug == 'exodus':
        if kc == 8 and kv <= 4:
            return (7, kv + 25)
        if kc == 8 and kv >= 5:
            return (8, kv - 4)
        if kc == 22 and kv == 1:
            return (21, 37)
        if kc == 22 and kv >= 2:
            return (22, kv - 1)
    elif slug == 'leviticus':
        if kc == 6 and kv <= 7:
            return (5, kv + 19)
        if kc == 6 and kv >= 8:
            return (6, kv - 7)
    elif slug == 'numbers':
        if kc == 16 and kv >= 36:
            return (17, kv - 35)
        if kc == 17:
            return (17, kv + 15)
        if kc == 29 and kv == 40:
            return (30, 1)
        if kc == 30:
            return (30, kv + 1)
    elif slug == 'deuteronomy':
        if kc == 12 and kv == 32:
            return (13, 1)
        if kc == 13:
            return (13, kv + 1)
        if kc == 22 and kv == 30:
            return (23, 1)
        if kc == 23:
            return (23, kv + 1)
    elif slug == '1_samuel':
        if kc == 20 and kv == 42:
            return (20, 42)
        if kc == 23 and kv == 29:
            return (24, 1)
        if kc == 24:
            return (24, kv + 1)
    elif slug == '2_samuel':
        if kc == 18 and kv == 33:
            return (19, 1)
        if kc == 19:
            return (19, kv + 1)
    elif slug == '1_kings':
        if kc == 4 and kv >= 21:
            return (5, kv - 20)
        if kc == 5:
            return (5, kv + 14)
    elif slug == '2_kings':
        if kc == 11 and kv == 21:
            return (12, 1)
        if kc == 12:
            return (12, kv + 1)
    elif slug == '1_chronicles':
        if kc == 6 and kv <= 15:
            return (5, kv + 26)
        if kc == 6 and kv >= 16:
            return (6, kv - 15)
    elif slug == '2_chronicles':
        if kc == 2 and kv == 1:
            return (1, 18)
        if kc == 2 and kv >= 2:
            return (2, kv - 1)
        if kc == 14 and kv == 1:
            return (13, 23)
        if kc == 14 and kv >= 2:
            return (14, kv - 1)
    elif slug == 'nehemiah':
        if kc == 4 and kv <= 6:
            return (3, kv + 32)
        if kc == 4 and kv >= 7:
            return (4, kv - 6)
        if kc == 9 and kv == 38:
            return (10, 1)
        if kc == 10:
            return (10, kv + 1)
    elif slug == 'job':
        if kc == 41 and kv <= 8:
            return (40, kv + 24)
        if kc == 41 and kv >= 9:
            return (41, kv - 8)
    elif slug == 'ecclesiastes':
        if kc == 5 and kv == 1:
            return (4, 17)
        if kc == 5 and kv >= 2:
            return (5, kv - 1)
    elif slug == 'song_of_solomon':
        if kc == 6 and kv == 13:
            return (7, 1)
        if kc == 7:
            return (7, kv + 1)
    elif slug == 'jeremiah':
        if kc == 9 and kv == 1:
            return (8, 23)
        if kc == 9 and kv >= 2:
            return (9, kv - 1)
    elif slug == 'ezekiel':
        if kc == 20 and kv >= 45:
            return (21, kv - 44)
        if kc == 21:
            return (21, kv + 5)
    elif slug == 'nahum':
        if kc == 1 and kv == 15:
            return (2, 1)
        if kc == 2:
            return (2, kv + 1)
    elif slug == 'zechariah':
        if kc == 1 and kv >= 18:
            return (2, kv - 17)
        if kc == 2:
            return (2, kv + 4)

    return (kc, kv)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    vdata = load_versification_data()
    kjv_all = load_kjv()
    omitted_map = {}
    total_verses = 0
    total_bytes = 0

    for slug, kcode, wlc_file in OT_BOOKS:
        kjv_book = kjv_all.get(kcode, {})
        wlc_book = load_wlc_book(wlc_file)
        kjv_counts = collections.defaultdict(int)
        for (c, v) in kjv_book:
            if v > kjv_counts[c]:
                kjv_counts[c] = v
        wlc_counts = collections.defaultdict(int)
        for (c, v) in wlc_book:
            if v > wlc_counts[c]:
                wlc_counts[c] = v

        codex_kjv_runs = vdata.get('codexKjv', {}).get(slug)
        book_k = {}
        book_h = {}
        book_r = {}  # codex -> kjv ref label when shifted

        ch = 1
        while True:
            ch_path = os.path.join(ROOT, 'chapters', f'{slug}_{ch}.json')
            if not os.path.exists(ch_path):
                break
            d = json.load(open(ch_path, encoding='utf-8'))
            ck = {}
            ch_h = {}
            cr = {}
            for vobj in d.get('verses', []):
                vn = int(vobj['verse'])
                txt = vobj.get('text') or ''
                is_omit = '[Omitted in the Septuagint]' in txt
                kc, kv = lookup_run(codex_kjv_runs, ch, vn)
                # For omitted slots in English-numbered chapters, (ch, vn) itself is usually the KJV ref
                if is_omit and (ch, vn) in kjv_book and (kc, kv) != (ch, vn):
                    if (ch, vn) not in {lookup_run(codex_kjv_runs, ch, x['verse']) for x in d['verses'] if '[Omitted in the Septuagint]' not in (x.get('text') or '')}:
                        kc, kv = ch, vn
                k_text = kjv_book.get((kc, kv), '')
                wc, wv = map_kjv_to_wlc(slug, kc, kv, wlc_book, kjv_counts, wlc_counts)
                h_text = wlc_book.get((wc, wv), '')
                if k_text:
                    ck[str(vn)] = k_text
                    total_verses += 1
                if h_text:
                    ch_h[str(vn)] = h_text
                if (kc, kv) != (ch, vn):
                    cr[str(vn)] = f'{kc}:{kv}' if kc != ch else str(kv)
                if is_omit and k_text:
                    entry = {'k': k_text}
                    if h_text:
                        entry['h'] = h_text
                    if (kc, kv) != (ch, vn):
                        entry['r'] = f'{kc}:{kv}'
                    omitted_map[f'{slug}_{ch}:{vn}'] = entry
            if ck:
                book_k[str(ch)] = ck
            if ch_h:
                book_h[str(ch)] = ch_h
            if cr:
                book_r[str(ch)] = cr
            ch += 1

        payload = {'k': book_k, 'h': book_h}
        if book_r:
            payload['r'] = book_r
        out_path = os.path.join(OUT_DIR, f'{slug}.json')
        with open(out_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(payload, f, ensure_ascii=False, separators=(',', ':'))
        total_bytes += os.path.getsize(out_path)

    omit_path = os.path.join(OUT_DIR, 'omitted.json')
    with open(omit_path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(omitted_map, f, ensure_ascii=False, separators=(',', ':'))

    print(f'Built {len(OT_BOOKS)} MT/KJV+Hebrew book files ({total_verses} verses, {total_bytes // 1024} KB total)')
    print(f'Built mt/omitted.json ({len(omitted_map)} omitted-in-LXX verses, {os.path.getsize(omit_path) // 1024} KB)')

    # Spot checks
    for check in [('proverbs', '23', '7'), ('isaiah', '42', '21'), ('micah', '5', '1'), ('joel', '3', '1'), ('psalm', '37', '11')]:
        b = json.load(open(os.path.join(OUT_DIR, f'{check[0]}.json'), encoding='utf-8'))
        print(f'  CHECK {check[0]} {check[1]}:{check[2]} -> KJV: {b["k"][check[1]][check[2]][:85]}')
        print(f'    HEB: {b["h"][check[1]].get(check[2], "")[:65]}')
    for ok in ['jeremiah_10:10', 'jeremiah_51:45', 'proverbs_11:4', 'genesis_35:21']:
        print(f'  OMITTED {ok} -> {omitted_map.get(ok, {}).get("k", "MISSING")[:85]}')


if __name__ == '__main__':
    main()
