import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRENTON_VPL = ROOT / "tools" / "brenton_src" / "eng-Brenton_vpl.txt"
KJV_CACHE_DIR = ROOT / "tools" / "kjv_cache"
CHAPTERS_DIR = ROOT / "chapters"
MANIFEST_PATH = CHAPTERS_DIR / "manifest.json"

CANON_ORDER = [
    # Law of Moses
    ("Genesis", "Law of Moses", "OT"),
    ("Exodus", "Law of Moses", "OT"),
    ("Leviticus", "Law of Moses", "OT"),
    ("Numbers", "Law of Moses", "OT"),
    ("Deuteronomy", "Law of Moses", "OT"),
    # Historical / Former Prophets
    ("Joshua", "The Prophets", "OT"),
    ("Judges", "The Prophets", "OT"),
    ("Ruth", "Psalms & Wisdom", "OT"),
    ("1 Samuel", "The Prophets", "OT"),
    ("2 Samuel", "The Prophets", "OT"),
    ("1 Kings", "The Prophets", "OT"),
    ("2 Kings", "The Prophets", "OT"),
    ("1 Chronicles", "Psalms & Wisdom", "OT"),
    ("2 Chronicles", "Psalms & Wisdom", "OT"),
    ("Ezra", "Psalms & Wisdom", "OT"),
    ("Nehemiah", "Psalms & Wisdom", "OT"),
    ("Esther", "Psalms & Wisdom", "OT"),
    # Psalms & Wisdom
    ("Job", "Psalms & Wisdom", "OT"),
    ("Psalm", "Psalms & Wisdom", "OT"),
    ("Proverbs", "Psalms & Wisdom", "OT"),
    ("Ecclesiastes", "Psalms & Wisdom", "OT"),
    ("Song of Solomon", "Psalms & Wisdom", "OT"),
    # Major & Minor Prophets
    ("Isaiah", "The Prophets", "OT"),
    ("Jeremiah", "The Prophets", "OT"),
    ("Lamentations", "Psalms & Wisdom", "OT"),
    ("Ezekiel", "The Prophets", "OT"),
    ("Daniel", "The Prophets", "OT"),
    ("Hosea", "The Prophets", "OT"),
    ("Joel", "The Prophets", "OT"),
    ("Amos", "The Prophets", "OT"),
    ("Obadiah", "The Prophets", "OT"),
    ("Jonah", "The Prophets", "OT"),
    ("Micah", "The Prophets", "OT"),
    ("Nahum", "The Prophets", "OT"),
    ("Habakkuk", "The Prophets", "OT"),
    ("Zephaniah", "The Prophets", "OT"),
    ("Haggai", "The Prophets", "OT"),
    ("Zechariah", "The Prophets", "OT"),
    ("Malachi", "The Prophets", "OT"),
    # New Testament
    ("Matthew", "NT · Gospels & Acts", "NT"),
    ("Mark", "NT · Gospels & Acts", "NT"),
    ("Luke", "NT · Gospels & Acts", "NT"),
    ("John", "NT · Gospels & Acts", "NT"),
    ("Acts", "NT · Gospels & Acts", "NT"),
    ("Romans", "NT · Epistles", "NT"),
    ("1 Corinthians", "NT · Epistles", "NT"),
    ("2 Corinthians", "NT · Epistles", "NT"),
    ("Galatians", "NT · Epistles", "NT"),
    ("Ephesians", "NT · Epistles", "NT"),
    ("Philippians", "NT · Epistles", "NT"),
    ("Colossians", "NT · Epistles", "NT"),
    ("1 Thessalonians", "NT · Epistles", "NT"),
    ("2 Thessalonians", "NT · Epistles", "NT"),
    ("1 Timothy", "NT · Epistles", "NT"),
    ("2 Timothy", "NT · Epistles", "NT"),
    ("Titus", "NT · Epistles", "NT"),
    ("Philemon", "NT · Epistles", "NT"),
    ("Hebrews", "NT · Epistles", "NT"),
    ("James", "NT · Epistles", "NT"),
    ("1 Peter", "NT · Epistles", "NT"),
    ("2 Peter", "NT · Epistles", "NT"),
    ("1 John", "NT · Epistles", "NT"),
    ("2 John", "NT · Epistles", "NT"),
    ("3 John", "NT · Epistles", "NT"),
    ("Jude", "NT · Epistles", "NT"),
    ("Revelation", "NT · Revelation", "NT"),
    # Second Temple / Apocrypha Historical Witnesses (Non-Canonical · 100% Public Domain)
    ("Tobit", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Judith", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Wisdom of Solomon", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Sirach", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Baruch", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Letter of Jeremiah", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Psalm 151", "LXX Apocrypha · Narrative & Wisdom", "ST"),
    ("Prayer of Azariah", "LXX Apocrypha · Additions & Histories", "ST"),
    ("Susanna", "LXX Apocrypha · Additions & Histories", "ST"),
    ("Bel and the Dragon", "LXX Apocrypha · Additions & Histories", "ST"),
    ("1 Esdras", "LXX Apocrypha · Additions & Histories", "ST"),
    ("Prayer of Manasseh", "LXX Apocrypha · Additions & Histories", "ST"),
    ("1 Maccabees", "LXX Apocrypha · Additions & Histories", "ST"),
    ("2 Maccabees", "LXX Apocrypha · Additions & Histories", "ST"),
    ("3 Maccabees", "LXX Apocrypha · Additions & Histories", "ST"),
    ("4 Maccabees", "LXX Apocrypha · Additions & Histories", "ST"),
    ("2 Esdras", "LXX Apocrypha · Additions & Histories", "ST"),
    ("1 Enoch", "Enochic & Calendar Witnesses", "ST"),
    ("Jubilees", "Enochic & Calendar Witnesses", "ST"),
    ("Psalms of Solomon", "Additional Second Temple Witnesses", "ST"),
    ("Testaments of the Twelve Patriarchs", "Additional Second Temple Witnesses", "ST"),
    ("Assumption of Moses", "Additional Second Temple Witnesses", "ST"),
    ("2 Baruch", "Additional Second Temple Witnesses", "ST"),
]

BOOK_INDEX = {b: (i, sec, test) for i, (b, sec, test) in enumerate(CANON_ORDER)}

BRENTON_BOOK_CODE = {
    "Genesis": "GEN", "Exodus": "EXO", "Leviticus": "LEV", "Numbers": "NUM", "Deuteronomy": "DEU",
    "Joshua": "JOS", "Judges": "JDG", "Ruth": "RUT", "1 Samuel": "1SA", "2 Samuel": "2SA",
    "1 Kings": "1KI", "2 Kings": "2KI", "1 Chronicles": "1CH", "2 Chronicles": "2CH",
    "Ezra": "EZR", "Nehemiah": "NEH", "Esther": "ESG", "Job": "JOB", "Psalm": "PSA",
    "Proverbs": "PRO", "Ecclesiastes": "ECC", "Song of Solomon": "SOL", "Isaiah": "ISA",
    "Jeremiah": "JER", "Lamentations": "LAM", "Ezekiel": "EZE", "Daniel": "DNG",
    "Hosea": "HOS", "Joel": "JOE", "Amos": "AMO", "Obadiah": "OBA", "Jonah": "JON",
    "Micah": "MIC", "Nahum": "NAH", "Habakkuk": "HAB", "Zephaniah": "ZEP",
    "Haggai": "HAG", "Zechariah": "ZEC", "Malachi": "MAL",
    # LXX Apocrypha (Brenton 1851 Public Domain)
    "Tobit": "TOB", "Judith": "JDT", "Wisdom of Solomon": "WIS", "Sirach": "SIR",
    "Baruch": "BAR", "Letter of Jeremiah": "EPJ", "Susanna": "SUS",
    "Bel and the Dragon": "BEL", "1 Esdras": "1ES", "Prayer of Manasseh": "PRM",
    "1 Maccabees": "1MA", "2 Maccabees": "2MA", "3 Maccabees": "3MA", "4 Maccabees": "4MA",
}

SINGLE_CHAPTER_NT = {"Philemon": 25, "2 John": 13, "3 John": 14, "Jude": 25}

_BRENTON_CACHE = None


def slug_for(book: str, chapter: int) -> str:
    return f"{book.lower().replace(' ', '_')}_{chapter}"


def load_brenton_index() -> dict[tuple[str, int], dict[int, str]]:
    global _BRENTON_CACHE
    if _BRENTON_CACHE is not None:
        return _BRENTON_CACHE
    if not BRENTON_VPL.exists():
        raise FileNotFoundError(f"Brenton LXX source not found at {BRENTON_VPL}")
    idx: dict[tuple[str, int], dict[int, str]] = {}
    for line in BRENTON_VPL.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([A-Z0-9]+)\s+(\d+):(\d+)([a-z]?)\s+(.*)$", line)
        if m:
            code, ch, vnum, suffix, txt = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5).strip()
            if suffix:
                if code == "ESG":
                    ch_map = idx.setdefault((code, ch), {})
                    ch_map[vnum] = (ch_map[vnum] + " " + txt) if vnum in ch_map else txt
            else:
                idx.setdefault((code, ch), {})[vnum] = txt
    _BRENTON_CACHE = idx
    return idx


def fetch_brenton_chapter(
    book: str,
    chapter: int,
    lxx_chapter: int | None = None,
    lxx_verse_offset: int = 0,
    mt_verse_count: int | None = None,
) -> list[dict]:
    code = BRENTON_BOOK_CODE.get(book)
    if not code:
        raise KeyError(f"Unknown OT book for Brenton LXX: {book}")
    target_lxx_ch = lxx_chapter if lxx_chapter is not None else chapter
    bv = load_brenton_index().get((code, target_lxx_ch))
    if not bv:
        raise RuntimeError(f"No Brenton LXX verses found for {book} ({code} {target_lxx_ch})")

    verses: list[dict] = []
    if lxx_verse_offset:
        max_mt = mt_verse_count or (max(bv.keys()) - lxx_verse_offset)
        for mt_v in range(1, max_mt + 1):
            lxx_v = mt_v + lxx_verse_offset
            txt = bv.get(lxx_v, "[Omitted in the Septuagint]")
            verses.append({"verse": mt_v, "lxx_verse": lxx_v, "text": txt})
    else:
        max_v = mt_verse_count or max(bv.keys())
        for vnum in range(1, max_v + 1):
            txt = bv.get(vnum, "[Omitted in the Septuagint]")
            verses.append({"verse": vnum, "text": txt})
    return verses


def fetch_kjv_chapter(book: str, chapter: int) -> list[dict]:
    KJV_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    slug = slug_for(book, chapter)
    cache_file = KJV_CACHE_DIR / f"{slug}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    if book in SINGLE_CHAPTER_NT and chapter == 1:
        q_str = f"{book} 1:1-{SINGLE_CHAPTER_NT[book]}"
    else:
        q_str = f"{book} {chapter}"
    query = urllib.parse.quote(q_str)
    url = f"https://bible-api.com/{query}?translation=kjv"
    req = urllib.request.Request(url, headers={"User-Agent": "EmmausBibleDecoder/2.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    verses = []
    for v in raw.get("verses", []):
        txt = re.sub(r"\s+", " ", v["text"]).strip()
        verses.append({"verse": int(v["verse"]), "text": txt})

    if not verses:
        raise RuntimeError(f"No KJV verses returned for {book} {chapter}")

    cache_file.write_text(json.dumps(verses, ensure_ascii=False, indent=2), encoding="utf-8")
    return verses


def fetch_chapter_verses(
    book: str,
    chapter: int,
    lxx_chapter: int | None = None,
    lxx_verse_offset: int = 0,
    mt_verse_count: int | None = None,
) -> tuple[str, list[dict]]:
    _, _, testament = BOOK_INDEX.get(book, (999, "Other", "OT"))
    if testament == "NT":
        return "KJV", fetch_kjv_chapter(book, chapter)
    return "LXX (Brenton)", fetch_brenton_chapter(
        book,
        chapter,
        lxx_chapter=lxx_chapter,
        lxx_verse_offset=lxx_verse_offset,
        mt_verse_count=mt_verse_count,
    )


LXX_BOOK_ALT = {
    "1 Samuel": "1 Kingdoms",
    "2 Samuel": "2 Kingdoms",
    "1 Kings": "3 Kingdoms",
    "2 Kings": "4 Kingdoms",
    "1 Chronicles": "1 Paralipomenon",
    "2 Chronicles": "2 Paralipomenon",
    "Ezra": "2 Esdras 1–10",
    "Nehemiah": "2 Esdras 11–23",
    "Song of Solomon": "Canticles",
}


def rebuild_manifest() -> None:
    entries = []
    for path in CHAPTERS_DIR.glob("*.json"):
        if path.name == "manifest.json":
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        book = data["book"]
        ch = int(data["chapter"])
        idx, section, testament = BOOK_INDEX.get(book, (999, "Other", data.get("testament", "OT")))
        lxx_ch = data.get("lxx_chapter")
        if testament == "OT":
            eff_lxx = lxx_ch if lxx_ch is not None else ch
            lxx_label = f"LXX {eff_lxx}"
            lxx_diff = str(eff_lxx) != str(ch)
        elif testament == "ST":
            lxx_label = data.get("manifest_badge") or (
                f"LXX {ch}" if "Brenton" in (data.get("translation") or "") else "2T Witness"
            )
            lxx_diff = False
        else:
            lxx_label = "GNT"
            lxx_diff = False
        entry = {
            "id": path.stem,
            "file": f"chapters/{path.name}",
            "book": book,
            "chapter": ch,
            "testament": testament,
            "section": section,
            "label": f"{book} {ch}",
            "lxxLabel": lxx_label,
            "lxxDiff": lxx_diff,
            "subtitle": (data.get("chapter_summary") or "")[:92],
        }
        if testament == "OT" and book in LXX_BOOK_ALT:
            entry["lxxBook"] = LXX_BOOK_ALT[book]
        entries.append((idx, ch, entry))
    entries.sort(key=lambda x: (x[0], x[1]))
    manifest = {"chapters": [e[2] for e in entries]}
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


SCRIPT_GLOSS_RE = re.compile(r"^(.*?)\s*\(([^()]+)\)\s*$")


def has_english_gloss(raw: str) -> bool:
    s = (raw or "").strip()
    if not s or s.count("(") != 1 or s.count(")") != 1:
        return False
    m = SCRIPT_GLOSS_RE.match(s)
    if not m:
        return False
    g = m.group(2).strip()
    return any(q in g for q in ("\u201c", '"')) or bool(re.search(r"['\u2018][^'\u2019]{3,}['\u2019]", g))


def write_chapter_from_spec(spec: dict) -> Path:
    book = spec["book"]
    chapter = int(spec["chapter"])
    lxx_ch = spec.get("lxx_chapter")
    lxx_offset = int(spec.get("lxx_verse_offset") or 0)
    mt_count = spec.get("mt_verse_count")
    lxx_segments = spec.get("lxx_segments")
    if lxx_segments:
        translation = "LXX (Brenton)"
        code = BRENTON_BOOK_CODE[book]
        bidx = load_brenton_index()
        verses_base = []
        for seg in lxx_segments:
            if "omit" in seg:
                verses_base.append({"verse": int(seg["omit"]), "text": "[Omitted in the Septuagint]"})
            else:
                bv = bidx.get((code, int(seg["lxx_chapter"])), {})
                voff = int(seg.get("verse_offset", 0))
                for vnum in range(int(seg["start"]), int(seg["end"]) + 1):
                    txt = bv.get(vnum, "[Omitted in the Septuagint]")
                    entry = {"verse": vnum + voff, "text": txt}
                    if voff or int(seg["lxx_chapter"]) != chapter:
                        entry["lxx_verse"] = vnum
                    verses_base.append(entry)
    else:
        translation, verses_base = fetch_chapter_verses(
            book, chapter, lxx_chapter=lxx_ch, lxx_verse_offset=lxx_offset, mt_verse_count=mt_count
        )

    hl_by_verse = {int(k): v for k, v in spec.get("highlights_by_verse", {}).items()}
    gloss_by_verse = {int(k): v for k, v in spec.get("glosses_by_verse", {}).items()}

    assembled_verses = []
    errors = []
    for vb in verses_base:
        vnum = vb["verse"]
        txt = vb["text"]
        hls = hl_by_verse.get(vnum, [])
        glosses = gloss_by_verse.get(vnum, [])
        for h in hls:
            if h["phrase"] not in txt:
                errors.append(f"{book} {chapter}:{vnum} HL phrase NOT FOUND: {h['phrase']!r} in {txt!r}")
            for field in ("hebrew", "lxx_greek"):
                if not has_english_gloss(h.get(field, "")):
                    errors.append(
                        f"{book} {chapter}:{vnum} {field} missing trailing English gloss ('...'): {h.get(field, '')!r}"
                    )
        for g in glosses:
            if g["phrase"] not in txt:
                errors.append(f"{book} {chapter}:{vnum} GLOSS phrase NOT FOUND: {g['phrase']!r} in {txt!r}")
        v_obj = {"verse": vnum, "text": txt, "highlights": hls}
        if vb.get("lxx_verse") is not None:
            v_obj["lxx_verse"] = vb["lxx_verse"]
        elif lxx_offset:
            v_obj["lxx_verse"] = vnum + lxx_offset
        if glosses:
            v_obj["glosses"] = glosses
        assembled_verses.append(v_obj)

    if errors:
        raise ValueError("Validation failed:\n" + "\n".join(errors))

    _, _, testament = BOOK_INDEX.get(book, (999, "Other", "OT"))
    out = {
        "book": book,
        "chapter": chapter,
        "testament": spec.get("testament", testament),
        "translation": spec.get("translation", translation),
        "chapter_summary": spec["chapter_summary"],
        "anchors": spec.get("anchors", []),
        "verses": assembled_verses,
    }
    if lxx_ch is not None:
        out["lxx_chapter"] = lxx_ch
    if spec.get("lxx_structural_note"):
        out["lxx_structural_note"] = spec["lxx_structural_note"]
    if spec.get("exhibits"):
        out["exhibits"] = spec["exhibits"]

    serialized = json.dumps(out, ensure_ascii=False)
    if re.search(r"80\s*%|80\s+percent", serialized, re.I):
        raise ValueError(f"{book} {chapter} contains internal '80% Rule' jargon — rewrite in plain public language.")

    slug = slug_for(book, chapter)
    target = CHAPTERS_DIR / f"{slug}.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    rebuild_manifest()
    return target


def validate_all() -> int:
    bad_total = 0
    gloss_total = 0
    hl_total = 0
    ch_count = 0
    for p in sorted(CHAPTERS_DIR.glob("*.json")):
        if p.name == "manifest.json":
            continue
        ch_count += 1
        raw_text = p.read_text(encoding="utf-8")
        d = json.loads(raw_text)
        hl_c = 0
        gl_c = 0
        bad = []
        if re.search(r"80\s*%|80\s+percent", raw_text, re.I):
            bad.append(("internal_jargon", 0, "80% Rule"))
        for v in d["verses"]:
            for h in v.get("highlights", []):
                hl_c += 1
                if h["phrase"] not in v["text"]:
                    bad.append(("hl", v["verse"], h["phrase"]))
                for field in ("hebrew", "lxx_greek"):
                    if not has_english_gloss(h.get(field, "")):
                        bad.append(("eng_gloss", v["verse"], field))
            for g in v.get("glosses", []):
                gl_c += 1
                if g["phrase"] not in v["text"]:
                    bad.append(("gloss", v["verse"], g["phrase"]))
        hl_total += hl_c
        gloss_total += gl_c
        bad_total += len(bad)
        print(
            f"{p.name}: tr={d.get('translation')} verses={len(d['verses'])} hl={hl_c} gl={gl_c} exhibits={len(d.get('exhibits', []))} bad={bad}"
        )
    print(f"SUMMARY: chapters={ch_count} hl={hl_total} glosses={gloss_total} bad_total={bad_total}")
    return 1 if bad_total else 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        book = sys.argv[2]
        chapter = int(sys.argv[3])
        lxx_ch = int(sys.argv[4]) if len(sys.argv) > 4 else None
        tr, vs = fetch_chapter_verses(book, chapter, lxx_chapter=lxx_ch)
        print(f"# {book} {chapter} [{tr}]")
        for v in vs:
            print(f"{v['verse']}. {v['text']}")
    elif cmd == "build":
        spec_path = Path(sys.argv[2])
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        out_path = write_chapter_from_spec(spec)
        print("WROTE:", out_path)
    elif cmd == "manifest":
        rebuild_manifest()
        print("Manifest rebuilt.")
    elif cmd == "validate":
        sys.exit(validate_all())
