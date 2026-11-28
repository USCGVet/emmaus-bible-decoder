# EMMAUS — Bible Decoder

**Live Study Codex:** https://uscgvet.github.io/emmaus-bible-decoder/  
**The “Joseph Christian” Charter:** https://uscgvet.github.io/emmaus-bible-decoder/#about

A zero-dependency, text-driven Bible study reader and lexical decoder comparing **Masoretic Hebrew (MT)**, **Brenton’s Septuagint (LXX)**, **Second Temple witnesses** (Dead Sea Scrolls, Wisdom, Sirach, 1 Enoch, 2 Maccabees), and **New Testament Apostolic keys (KJV / GNT)**.

---

## Core Ethos
- **OT-First, Apostolic-Unlocked:** Reads the Law, Prophets, and Psalms through the Road to Emmaus lens (`Luke 24:27, 44`), letting the New Testament show *how* Jesus and the Apostles read the Greek Septuagint and Hebrew text.
- **Original Languages With Plain English Underneath:** Every Decoder card presents the exact Hebrew/Aramaic (`01 · Hebrew MT`) and Greek (`02 · Septuagint LXX` / `GNT`) with direct English translations right beneath each quote so divergences jump off the page.
- **Textual Honesty (`1 Cor 13:12`):** Cleanly separates **Locked Text** (hard lexical/grammatical witnesses — solid underline), **Typological Echoes** (dashed underline), and **Open / Speculative Hypotheses** (dotted underline).
- **The “Joseph Christian” Charter:** Rejects Replacement Theology and every form of hostility toward scattered Judah (`Gen 45`, `Num 23–24`, `Neh 13:1–2`, `Ps 94`, `Ezek 11:16`, `Zech 1:15`, `Rom 11:18–29`), while remaining sober and honest about prophetic judgment and Israel’s promised renewal in Christ.

---

## Current Codex Footprint — 100.0% COMPLETE!
- **1,190 / 1,190 Decoded Chapters** (**930 OT** in Brenton LXX, including 4-chapter Joel & Greek Esther Additions A–F · **260 NT** in KJV — **`100.0%` OF THE ENTIRE 66-BOOK BIBLE! · `66 / 66` Complete Books!**)
- **4,596 High-Signal Highlights** (**9,192** translated MT/LXX/GNT language boxes — including full 66-book Gold Nugget Pass 2 across LXX vs. MT, Dead Sea Scrolls & Second Temple quotes!)
- **2,363 Inline LXX / GNT Hover Glosses** (`LXX ⇄ MT` deltas, Greek nuances, NT links)
- **1,183 Curated Deep Exhibits** (archaeology, textual witnesses, Dead Sea Scrolls, Second Temple & Patristic bridges)
- **1,958 / 1,958 Integrated Study Notes (`100.0%`!)** & **4-Color Personal Highlights** across the full 66-book canon
- **Two Curated Reading Themes:** **Vigil** (dark candlelight) & **Parchment** (daylight manuscript)

---

## Local Development
Zero build step — static HTML/CSS/JS served from any HTTP server:

```bash
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/` (or validate all chapter JSON files and mandatory English glosses with `python tools/chapter_tool.py validate`).

**Auto-update (no Ctrl+F5):** `index.html` loads `styles.css`, `versification.js`, `wording-match.js`, `references.js` and `app.js` through a small loader that versions each file by its live server ETag, and reloads a stale cached page once — so visitors get a new deploy on their next normal visit. No `?v=` numbers to bump; if you add a new CSS/JS file, list it in the loader’s `ASSETS`.

### Verse references & LXX numbering
OT chapter files mix numbering systems (Psalms, Malachi and Jeremiah follow English/KJV numbers; Micah 5, Isaiah 9, Hosea, Joel, Genesis 32, Numbers 16–17, Daniel 3 … follow Brenton’s LXX numbers). Every inline reference and chip is resolved through `versification.js`, so the hover/jump opens the verse the point is actually made from (e.g. `Micah 5:2` → codex Micah 5 v. 1, shown as “Micah 5:2 (LXX 5:1)”).

Writing convention for notes:
- `Micah 5:2` — plain refs use **English (KJV) numbering**.
- `LXX Psalm 117:22` — an `LXX` (or `Brenton`) prefix means **LXX numbering**.
- `Psalm 15:10 [KJV 16:10]`, `Micah 5:2 (LXX 5:1)`, `Exod 22:17 MT / KJV 22:18` — a bracketed or labelled alternate is honoured automatically. Use `MT` only for true Hebrew numbering (Hebrew counts Psalm titles as verses) and `KJV` for English numbering.
- `Deut 13:6; 17:7; 19:19` / `Jer 51:7, 13` — every item in a list links; a bare `v. 5` / `vv. 6–8` links to the chapter being read (`KJV v. 3` = English numbering).
- In chapters numbered like Brenton’s LXX, a small **Eng.** number under each verse number gives its English (KJV) verse.
- Brenton’s *lettered* verses (e.g. 3 Kingdoms 12:24a–z, Proverbs 24:22a–t, Tobit 4:7a–l) sit inline in the verse they follow, marked `⟦24a⟧`, and references to them open that verse.
- `_word_` marks the author’s spoken stress inside prose (shown in slightly larger italics); keep true capitals such as I AM, YHWH and LORD as capitals.
- A blank line inside a highlight’s `note` starts a new paragraph in the popup and the Decoder card (use it for longer arguments: one step per paragraph).

**Wording highlights:** hovering a reference inside a note softly highlights, in the verse preview, the words the note is quoting next to that link (English “…” quotations, and Greek wording matched against the verse’s Greek, shown on its own line) — and tints the matching quotation in the note while the preview is open. It only appears when the match is confident (`wording-match.js`).

Tools:
- `python tools/check_verbatim.py` — checks every “verbatim” / “word-for-word” claim against the Greek (LXX vs NT) and lists the ones the Greek doesn’t bear out (best run of identical words: ≥4 verbatim, 2–3 close, ≤1 weak).
- `python tools/build_greek.py` — rebuilds `greek/<chapter>.json` (Brenton’s Greek LXX aligned to the codex verse numbers; Textus Receptus for the NT, both public domain), loaded on demand for Greek wording highlights.
- `python tools/build_versification.py` — rebuilds the verse map in `versification.js` (run after adding or re-numbering OT chapters; downloads public-domain Brenton/KJV texts into `tools/versification_src/` once).
- `node tools/audit_verse_refs.js` — audits every reference exactly as the app links it and lists `LXX`-prefixed refs worth a second look.
