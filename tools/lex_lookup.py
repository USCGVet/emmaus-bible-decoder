"""
EMMAUS Local Scholarly Lexicon & Original-Language Tool (100% Local, Zero Memory Guesswork)

Backed by verified local Public Domain / open-source scholarly databases in tools/lexicons/:
  - Brown-Driver-Briggs (BDB 1906) Hebrew & Aramaic Lexicon (openscriptures/HebrewLexicon)
  - Strong's Hebrew Dictionary (openscriptures/HebrewLexicon)
  - G. Abbott-Smith Manual Greek Lexicon of the NT (1922, Public Domain)
  - Westminster Leningrad Codex (WLC) Morphologically Tagged Hebrew Bible (openscriptures/morphhb)
  - SBLGNT Morphologically Tagged Greek New Testament (morphgnt/sblgnt)

Usage:
  python tools/lex_lookup.py hebrew <word|H####>
  python tools/lex_lookup.py greek <word|G####>
  python tools/lex_lookup.py mt <Book> <Ch>:<V>        (e.g. mt 1Chr 29:29)
  python tools/lex_lookup.py gnt <Book> <Ch>:<V>       (e.g. gnt Heb 1:3)
  python tools/lex_lookup.py gloss-hebrew "<hebrew text>"
"""
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEX_DIR = ROOT / "tools" / "lexicons"
STRONG_HEB = LEX_DIR / "HebrewLexicon" / "HebrewLexicon-master" / "HebrewStrong.xml"
BDB_XML = LEX_DIR / "HebrewLexicon" / "HebrewLexicon-master" / "BrownDriverBriggs.xml"
ABBOTT_XML = LEX_DIR / "Abbott-Smith" / "Abbott-Smith-master" / "abbott-smith.tei.xml"
WLC_DIR = LEX_DIR / "morphhb" / "morphhb-master" / "wlc"
SBLGNT_DIR = LEX_DIR / "sblgnt" / "sblgnt-master"

HEB_PREFIXES = ("ו", "ה", "ב", "כ", "ל", "מ", "ש", "וב", "וה", "ול", "ומ", "וכ", "בה", "לה", "מה", "כש")

GNT_BOOK_FILES = {
    "mt": "61-Mt-morphgnt.txt", "matt": "61-Mt-morphgnt.txt", "matthew": "61-Mt-morphgnt.txt",
    "mk": "62-Mk-morphgnt.txt", "mark": "62-Mk-morphgnt.txt",
    "lk": "63-Lk-morphgnt.txt", "luke": "63-Lk-morphgnt.txt",
    "jn": "64-Jn-morphgnt.txt", "john": "64-Jn-morphgnt.txt",
    "ac": "65-Ac-morphgnt.txt", "acts": "65-Ac-morphgnt.txt",
    "ro": "66-Ro-morphgnt.txt", "rom": "66-Ro-morphgnt.txt", "romans": "66-Ro-morphgnt.txt",
    "1co": "67-1Co-morphgnt.txt", "1cor": "67-1Co-morphgnt.txt",
    "2co": "68-2Co-morphgnt.txt", "2cor": "68-2Co-morphgnt.txt",
    "ga": "69-Ga-morphgnt.txt", "gal": "69-Ga-morphgnt.txt", "galatians": "69-Ga-morphgnt.txt",
    "eph": "70-Eph-morphgnt.txt", "ephesians": "70-Eph-morphgnt.txt",
    "php": "71-Php-morphgnt.txt", "phil": "71-Php-morphgnt.txt", "philippians": "71-Php-morphgnt.txt",
    "col": "72-Col-morphgnt.txt", "colossians": "72-Col-morphgnt.txt",
    "1th": "73-1Th-morphgnt.txt", "1thess": "73-1Th-morphgnt.txt",
    "2th": "74-2Th-morphgnt.txt", "2thess": "74-2Th-morphgnt.txt",
    "1ti": "75-1Ti-morphgnt.txt", "1tim": "75-1Ti-morphgnt.txt",
    "2ti": "76-2Ti-morphgnt.txt", "2tim": "76-2Ti-morphgnt.txt",
    "tit": "77-Tit-morphgnt.txt", "titus": "77-Tit-morphgnt.txt",
    "phm": "78-Phm-morphgnt.txt", "philemon": "78-Phm-morphgnt.txt",
    "heb": "79-Heb-morphgnt.txt", "hebrews": "79-Heb-morphgnt.txt",
    "jas": "80-Jas-morphgnt.txt", "james": "80-Jas-morphgnt.txt",
    "1pe": "81-1Pe-morphgnt.txt", "1pet": "81-1Pe-morphgnt.txt",
    "2pe": "82-2Pe-morphgnt.txt", "2pet": "82-2Pe-morphgnt.txt",
    "1jn": "83-1Jn-morphgnt.txt", "1john": "83-1Jn-morphgnt.txt",
    "2jn": "84-2Jn-morphgnt.txt", "2john": "84-2Jn-morphgnt.txt",
    "3jn": "85-3Jn-morphgnt.txt", "3john": "85-3Jn-morphgnt.txt",
    "jud": "86-Jud-morphgnt.txt", "jude": "86-Jud-morphgnt.txt",
    "re": "87-Re-morphgnt.txt", "rev": "87-Re-morphgnt.txt", "revelation": "87-Re-morphgnt.txt",
}


def strip_hebrew_marks(s: str) -> str:
    """Strip Hebrew niqqud vowels and cantillation marks, keeping pure consonants."""
    out = []
    for ch in s:
        cp = ord(ch)
        if 0x05D0 <= cp <= 0x05EA:  # Aleph..Tav
            out.append(ch)
    return "".join(out)


def strip_greek_marks(s: str) -> str:
    """Strip polytonic Greek accents/breathings and lowercase cleanly (preserving final sigma normalization)."""
    nfd = unicodedata.normalize("NFD", s.lower())
    bare = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return bare.replace("ς", "σ")


def load_strong_hebrew() -> tuple[dict[str, dict], dict[str, list[dict]]]:
    by_id: dict[str, dict] = {}
    by_cons: dict[str, list[dict]] = {}
    for _, el in ET.iterparse(STRONG_HEB, events=("end",)):
        if el.tag.endswith("entry"):
            sid = el.attrib.get("id", "")
            w_el = next((c for c in el if c.tag.endswith("w")), None)
            m_el = next((c for c in el if c.tag.endswith("meaning")), None)
            u_el = next((c for c in el if c.tag.endswith("usage")), None)
            word = (w_el.text or "").strip() if w_el is not None else ""
            xlit = w_el.attrib.get("xlit", "") if w_el is not None else ""
            pos = w_el.attrib.get("pos", "") if w_el is not None else ""
            meaning = re.sub(r"\s+", " ", "".join(m_el.itertext())).strip() if m_el is not None else ""
            usage = re.sub(r"\s+", " ", "".join(u_el.itertext())).strip() if u_el is not None else ""
            rec = {"id": sid, "word": word, "cons": strip_hebrew_marks(word), "xlit": xlit, "pos": pos, "meaning": meaning, "usage": usage}
            if sid:
                by_id[sid] = rec
            if rec["cons"]:
                by_cons.setdefault(rec["cons"], []).append(rec)
            el.clear()
    return by_id, by_cons


def lookup_bdb(cons: str, limit: int = 4) -> list[str]:
    hits = []
    for _, el in ET.iterparse(BDB_XML, events=("end",)):
        if el.tag.endswith("entry"):
            w_el = next((c for c in el if c.tag.endswith("w")), None)
            if w_el is not None and strip_hebrew_marks(w_el.text or "") == cons:
                txt = re.sub(r"\s+", " ", "".join(el.itertext())).strip()
                txt = re.sub(r"\bdone\b|\bref\b", "", txt).strip()
                hits.append(txt[:280])
                if len(hits) >= limit:
                    break
            el.clear()
    return hits


def lookup_hebrew(query: str) -> None:
    by_id, by_cons = load_strong_hebrew()
    q = query.strip()
    if re.match(r"^H?\d+$", q, re.I):
        sid = q.upper() if q.upper().startswith("H") else f"H{q}"
        rec = by_id.get(sid)
        if not rec:
            print(f"No Strong's entry for {sid}")
            return
        print(f"{rec['id']}  {rec['word']} ({rec['xlit']}) [{rec['pos']}]")
        print(f"  Strong: {rec['meaning']} | Usage: {rec['usage']}")
        for b in lookup_bdb(rec["cons"]):
            print(f"  BDB:    {b}")
        return

    cons = strip_hebrew_marks(q)
    matches = by_cons.get(cons, [])
    if not matches:
        # Try stripping common Hebrew prefixes (ו, ה, ב, כ, ל, מ, ש)
        for p in sorted(HEB_PREFIXES, key=len, reverse=True):
            if cons.startswith(p) and len(cons) - len(p) >= 2:
                cand = cons[len(p):]
                if cand in by_cons:
                    print(f"[Prefix stripped: {p}- + {cand}]")
                    matches = by_cons[cand]
                    cons = cand
                    break
    if not matches:
        print(f"No exact Hebrew lexicon match for {q!r} ({cons})")
        return
    for rec in matches[:5]:
        print(f"{rec['id']}  {rec['word']} ({rec['xlit']}) [{rec['pos']}]")
        print(f"  Strong: {rec['meaning']} | Usage: {rec['usage']}")
    for b in lookup_bdb(cons, limit=3):
        print(f"  BDB:    {b}")


def lookup_greek(query: str) -> None:
    q = query.strip()
    is_num = bool(re.match(r"^G?\d+$", q, re.I))
    gnum = (q.upper() if q.upper().startswith("G") else f"G{q}") if is_num else ""
    bare_q = strip_greek_marks(q)
    hits = 0
    for _, el in ET.iterparse(ABBOTT_XML, events=("end",)):
        if el.tag.endswith("entry"):
            n_attr = el.attrib.get("n", "")
            lemma, _, strong = n_attr.partition("|")
            matched = (is_num and strong.upper() == gnum) or (not is_num and strip_greek_marks(lemma) == bare_q)
            if matched:
                txt = re.sub(r"\s+", " ", "".join(el.itertext())).strip()
                print(f"[{strong or '?'}] {lemma}: {txt[:420]}")
                hits += 1
                if hits >= 4:
                    break
            el.clear()
    if not hits:
        print(f"No Abbott-Smith entry for {query!r}")


def lookup_mt(book: str, ref: str) -> None:
    ch_s, v_s = ref.split(":")
    ch, vn = int(ch_s), int(v_s)
    # Find matching WLC xml file
    cand = None
    bclean = re.sub(r"[^a-z0-9]", "", book.lower())
    for p in WLC_DIR.glob("*.xml"):
        if re.sub(r"[^a-z0-9]", "", p.stem.lower()) == bclean:
            cand = p
            break
    if not cand:
        print(f"WLC book not found: {book}")
        return
    by_id, _ = load_strong_hebrew()
    target_id = f"{cand.stem}.{ch}.{vn}"
    tree = ET.parse(cand)
    for el in tree.getroot().iter():
        if el.tag.endswith("verse") and el.attrib.get("osisID") == target_id:
            words = []
            details = []
            for c in el:
                if c.tag.endswith("w") and c.text:
                    words.append(c.text)
                    lem = c.attrib.get("lemma", "")
                    nums = re.findall(r"\d+", lem)
                    glosses = []
                    for num in nums:
                        r = by_id.get(f"H{num}")
                        if r:
                            glosses.append(f"H{num}({r['xlit']}: {r['meaning'][:48]})")
                    details.append(f"  {c.text:16s} [{c.attrib.get('morph','')}] -> {'; '.join(glosses)}")
            print(f"=== WLC MT {target_id} ===")
            print(" ".join(words))
            for d in details:
                print(d)
            return
    print(f"Verse not found: {target_id}")


def lookup_gnt(book: str, ref: str) -> None:
    ch_s, v_s = ref.split(":")
    bclean = re.sub(r"[^a-z0-9]", "", book.lower())
    fname = GNT_BOOK_FILES.get(bclean)
    if not fname:
        print(f"SBLGNT book not found: {book}")
        return
    path = SBLGNT_DIR / fname
    cv = f"{int(ch_s):02d}{int(v_s):02d}"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        cols = line.split()
        if len(cols) >= 7 and cols[0][2:6] == cv:
            rows.append(cols)
    if not rows:
        print(f"SBLGNT verse not found: {book} {ref}")
        return
    print(f"=== SBLGNT {book} {ref} ===")
    print(" ".join(r[3] for r in rows))
    for r in rows:
        print(f"  {r[3]:18s} lemma={r[6]:16s} pos={r[1]} morph={r[2]}")


def gloss_hebrew_passage(text: str) -> None:
    _, by_cons = load_strong_hebrew()
    tokens = [t for t in re.split(r"\s+", text.strip()) if strip_hebrew_marks(t)]
    for tok in tokens:
        cons = strip_hebrew_marks(tok)
        hits = by_cons.get(cons)
        pref = ""
        if not hits:
            for p in sorted(HEB_PREFIXES, key=len, reverse=True):
                if cons.startswith(p) and len(cons) - len(p) >= 2 and cons[len(p):] in by_cons:
                    pref = p + "-"
                    hits = by_cons[cons[len(p):]]
                    break
        if hits:
            top = "; ".join(f"{h['id']} {h['xlit']}: {h['meaning'][:44]}" for h in hits[:2])
            print(f"  {tok:16s} ({pref}{cons[len(pref.rstrip('-')):] if pref else cons}) -> {top}")
        else:
            print(f"  {tok:16s} ({cons}) -> [unmatched in Strong's — check BDB/Aramaic/inflected verb]")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1].lower()
    if cmd == "hebrew":
        lookup_hebrew(sys.argv[2])
    elif cmd == "greek":
        lookup_greek(sys.argv[2])
    elif cmd == "mt":
        lookup_mt(sys.argv[2], sys.argv[3])
    elif cmd == "gnt":
        lookup_gnt(sys.argv[2], sys.argv[3])
    elif cmd == "gloss-hebrew":
        gloss_hebrew_passage(" ".join(sys.argv[2:]))
    else:
        print(__doc__)
        sys.exit(1)
