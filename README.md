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
- **359 Decoded Chapters** (**225 OT** in Brenton LXX · **134 NT** in KJV — **30.2% of the Full Canon · Over Half of the New Testament [`51.5%`] · 32 Complete Books: Isaiah `66/66`, Revelation `22/22`, Zechariah `14/14`, Daniel `12/12`, Micah `7/7`, Galatians `6/6`, Ephesians `6/6`, 1 Timothy `6/6`, Lamentations `5/5`, 1 Thessalonians `5/5`, James `5/5`, 1 Peter `5/5`, 1 John `5/5`, Ruth `4/4`, Joel `4/4` [MT/LXX], Jonah `4/4`, Malachi `4/4`, Philippians `4/4`, Colossians `4/4`, 2 Timothy `4/4`, Nahum `3/3`, Habakkuk `3/3`, Zephaniah `3/3`, 2 Thessalonians `3/3`, Titus `3/3`, 2 Peter `3/3`, Haggai `2/2`, Obadiah `1/1`, Philemon `1/1`, 2 John `1/1`, 3 John `1/1`, Jude `1/1`**)
- **1,616 High-Signal Highlights** (**3,232** translated MT/LXX/GNT language boxes)
- **812 Inline LXX / GNT Hover Glosses** (`LXX ⇄ MT` deltas, Greek nuances, NT links)
- **1,958 Integrated Study Notes** (`1,522` / `77.7%` inside decoded chapters — **All 17 Short Books [≤ 7 chs], All 5 One-Chapter Books, All Prison, Pastoral & General Epistles + 100% of All 4+-Note Chapters Complete!**) & **4-Color Personal Highlights** across the full 66-book canon
- **Two Curated Reading Themes:** **Vigil** (dark candlelight) & **Parchment** (daylight manuscript)

---

## Local Development
Zero build step — static HTML/CSS/JS served from any HTTP server:

```bash
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/` (or validate all chapter JSON files and mandatory English glosses with `python tools/chapter_tool.py validate`).
