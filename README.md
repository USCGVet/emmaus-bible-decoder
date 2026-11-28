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

## Current Codex Footprint
- **1,092 Decoded Chapters** (**832 OT** in Brenton LXX · **260 NT** in KJV — **91.8% OF THE ENTIRE BIBLE! · OVER `90%` OF THE ENTIRE CANON DECODED! · `61 / 66` Complete Books [`92.4%` of All Books!] · `100.0%` OF ENTIRE NEW TESTAMENT (`260 / 260`), ENTIRE GENESIS–2 KINGS (`338 / 338`), ALL 17 OT PROPHETS, & ALL 5 POETRY & WISDOM BOOKS (`Job–Song + Psalms 1–150`) COMPLETE!**)
- **4,176 High-Signal Highlights** (**8,352** translated MT/LXX/GNT language boxes)
- **2,167 Inline LXX / GNT Hover Glosses** (`LXX ⇄ MT` deltas, Greek nuances, NT links)
- **1,958 Integrated Study Notes** (`1,953` / `99.7%` inside decoded chapters — **100% of Entire NT + Genesis–2 Kings + ALL 17 OT Prophets + ALL 5 Poetry & Wisdom Books + ALL 4+-Note Chapters!**) & **4-Color Personal Highlights** across the full 66-book canon
- **Two Curated Reading Themes:** **Vigil** (dark candlelight) & **Parchment** (daylight manuscript)

---

## Local Development
Zero build step — static HTML/CSS/JS served from any HTTP server:

```bash
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/` (or validate all chapter JSON files and mandatory English glosses with `python tools/chapter_tool.py validate`).
