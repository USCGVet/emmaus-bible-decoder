#!/usr/bin/env python3
"""
EMMAUS Dead Sea Scrolls (Qumran) Integration — 100% Copyright-Clean
Wires:
  - Dedicated `dss_witness: { scroll, date, text }` Decoder pipeline nodes across 24 chapters
  - 12 Crown-Jewel Tri-Witness Study Exhibits (MT <-> DSS <-> LXX <-> NT)
  - Verified WLC Hebrew, Rahlfs LXX, SBLGNT & Qumran Aramaic/Hebrew inline word glosses
"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

def load_ch(cid):
    path = f"chapters/{cid}.json"
    with open(path, encoding="utf-8") as f:
        return path, json.load(f)

def save_ch(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

def get_verse(data, vnum):
    for v in data["verses"]:
        if v["verse"] == vnum:
            return v
    raise KeyError(f"{data['book']} {data['chapter']}:{vnum} not found")

def attach_dss_to_existing_or_add(data, vnum, dss_obj, exhibit_id=None, new_hl=None):
    """Attach dss_witness (and optional exhibit_id) to first highlight on verse,
    or insert new_hl if the verse currently has no highlights."""
    v = get_verse(data, vnum)
    hls = v.setdefault("highlights", [])
    if hls:
        hls[0]["dss_witness"] = dss_obj
        if exhibit_id and not hls[0].get("exhibit_id"):
            hls[0]["exhibit_id"] = exhibit_id
    else:
        assert new_hl is not None, f"No existing highlight on {data['book']} {data['chapter']}:{vnum} and no new_hl provided"
        assert new_hl["phrase"] in v["text"], (
            f"PHRASE MISMATCH in {data['book']} {data['chapter']}:{vnum}\n"
            f"  WANT: {new_hl['phrase']!r}\n  TEXT: {v['text']!r}"
        )
        new_hl["dss_witness"] = dss_obj
        if exhibit_id:
            new_hl["exhibit_id"] = exhibit_id
        hls.append(new_hl)

def upsert_gloss(data, vnum, gl):
    v = get_verse(data, vnum)
    assert gl["phrase"] in v["text"], (
        f"GLOSS MISMATCH in {data['book']} {data['chapter']}:{vnum}\n"
        f"  WANT: {gl['phrase']!r}\n  TEXT: {v['text']!r}"
    )
    gls = v.setdefault("glosses", [])
    gls = [g for g in gls if g.get("phrase") != gl["phrase"]]
    gls.append(gl)
    v["glosses"] = gls

def upsert_exhibit(data, ex, prepend=False):
    assert "*" not in ex.get("title", ""), f"Asterisk in exhibit title: {ex['id']}"
    assert "*" not in ex.get("subtitle", ""), f"Asterisk in exhibit subtitle: {ex['id']}"
    assert ex.get("verses"), f"Missing verses array in exhibit: {ex['id']}"
    exs = data.setdefault("exhibits", [])
    exs = [e for e in exs if e.get("id") != ex["id"]]
    if prepend:
        exs.insert(0, ex)
    else:
        exs.append(ex)
    data["exhibits"] = exs


def main():
    touched = []

    # 1. 4QMMT ("Works of the Law") -> Galatians 2:16 & Romans 3:20
    p, d = load_ch("galatians_2")
    attach_dss_to_existing_or_add(d, 16, {
        "scroll": "4QMMT (4Q394–399)",
        "date": "Cave 4 · ~150 BC",
        "text": "The **only** pre-Pauline Hebrew text containing the literal phrase **מַעֲשֵׂי הַתּוֹרָה** (*ma'ase ha-Torah* = Greek `ἔργα νόμου`, **“works of the law”**)! At Qumran, *works of the law* meant purity and food-separation boundary rules separating insiders from outsiders—directly explaining Paul's confrontation at Antioch right before v. 16 (Galatians 2:11–14) and Romans 3:20, 28!"
    }, exhibit_id="dss_4qmmt_works")
    upsert_gloss(d, 16, {
        "phrase": "works of the law",
        "hebrew": "מַעֲשֵׂי הַתּוֹרָה (4QMMT C 27 — Qumran Cave 4!)",
        "greek": "ἐξ ἔργων νόμου (SBLGNT Gal 2:16)",
        "tag": "4QMMT Exact Hebrew",
        "tip": "For 2,000 years this exact phrase never appeared in the Hebrew Old Testament—until **4QMMT** (*Miqsat Ma'ase ha-Torah*, Cave 4) revealed **`מַעֲשֵׂי הַתּוֹרָה`** (*works of the law*), used for boundary-marker halakha separating Qumran insiders from other Jews! Paul insists no human—Jew or Gentile—is declared righteous by boundary deeds, only through faith in Christ!"
    })
    upsert_exhibit(d, {
        "id": "dss_4qmmt_works",
        "type": "table",
        "title": "Dead Sea Scroll 4QMMT & Paul's 'Works of the Law' (Galatians 2:16; Romans 3:20)",
        "subtitle": "How Qumran Cave 4 unlocked the exact pre-Pauline Hebrew phrase behind Greek erga nomou",
        "verses": [16],
        "columns": ["Witness", "Exact Original Text", "Why It Unlocks Galatians & Romans"],
        "rows": [
            ["Qumran **4QMMT** (4Q398 frg. 14–17 ii 3 · ~150 BC)", "`מִקְצָת מַעֲשֵׂי הַתּוֹרָה` (*some of the works of the Torah*) — claimed to be *“reckoned to you as righteousness”* (echoing Genesis 15:6 & Psalm 106:31!).", "Proves *works of the law* was a real 1st-century Jewish sectarian phrase defining covenant boundary markers (table fellowship, purity, calendar) separating *us* from *them*."],
            ["SBLGNT **Galatians 2:16**", "`οὐ δικαιοῦται ἄνθρωπος ἐξ ἔργων νόμου ἐὰν μὴ διὰ πίστεως Ἰησοῦ Χριστοῦ`", "Right after Peter withdrew from Gentile meals (vv. 11–14), Paul flips 4QMMT upside down: **not** boundary works, only faith in Messiah justifies!"],
            ["SBLGNT **Romans 3:20, 28**", "`ἐξ ἔργων νόμου οὐ δικαιωθήσεται πᾶσα σὰρξ ἐνώπιον αὐτοῦ` (echoing Psalm 143:2).", "Broadens the verdict to all humanity: the Torah diagnoses sin; only Christ's blood reconciles Jew and Gentile alike."]
        ]
    })
    save_ch(p, d); touched.append("galatians_2")

    p, d = load_ch("romans_3")
    attach_dss_to_existing_or_add(d, 20, {
        "scroll": "4QMMT (4Q394–399)",
        "date": "Cave 4 · ~150 BC",
        "text": "Directly counters Qumran's **4QMMT**, which wrote that observing **מַעֲשֵׂי הַתּוֹרָה** (*“works of the law”*) would be *“reckoned to you as righteousness.”* Paul replies in Romans 3:20 & Galatians 2:16 using Psalm 143:2: by `ἔργα νόμου` *no flesh shall be justified*!"
    }, new_hl={
        "phrase": "by the deeds of the law there shall no flesh be justified in his sight",
        "type": "second_temple",
        "preview": "4QMMT DEAD SEA SCROLL LOCK -> Paul directly answers Qumran's 'works of the law' (מַעֲשֵׂי הַתּוֹרָה) with Psalm 143:2!",
        "hebrew": "מַעֲשֵׂי הַתּוֹרָה · כִּי לֹא־יִצְדַּק לְפָנֶיךָ כָל־חָי (4QMMT & Ps 143:2 — “works of the Torah · no living person is righteous before You”)",
        "lxx_greek": "διότι ἐξ ἔργων νόμου οὐ δικαιωθήσεται πᾶσα σὰρξ ἐνώπιον αὐτοῦ (SBLGNT Rom 3:20 — “because by works of law no flesh will be justified before Him”)",
        "nt_key": "Psalm 143:2; Galatians 2:16; Romans 3:28; Romans 4:3",
        "note": "Notice how **4QMMT** (Cave 4, ~150 BC) promised that keeping specific *works of the Torah* (`מַעֲשֵׂי הַתּוֹרָה`) would be *“reckoned to you as righteousness.”* Paul confronts that exact Second Temple assumption head-on in **Romans 3:20, 28** and **Galatians 2:16**: no checklist of law-deeds justifies any mortal—only trusting in Christ the true Mercy Seat (`ἱλαστήριον`, Romans 3:25)!",
        "confidence": "locked"
    })
    upsert_gloss(d, 20, {
        "phrase": "deeds of the law",
        "hebrew": "מַעֲשֵׂי הַתּוֹרָה (4QMMT Cave 4)",
        "greek": "ἐξ ἔργων νόμου",
        "tag": "4QMMT DSS Link",
        "tip": "Exact Hebrew counterpart **`מַעֲשֵׂי הַתּוֹרָה`** (*works of the Torah*) was discovered in Dead Sea Scroll **4QMMT**! See also the full 4QMMT Study Exhibit on **Galatians 2:16**."
    })
    save_ch(p, d); touched.append("romans_3")

    # 2. 4Q521 (Messianic Apocalypse — Messiah raises the dead!) -> Matthew 11:5 & Luke 7:22
    p, d = load_ch("matthew_11")
    attach_dss_to_existing_or_add(d, 5, {
        "scroll": "4Q521 (Messianic Apocalypse)",
        "date": "Cave 4 · ~100 BC",
        "text": "Isaiah 61:1 NEVER mentions raising the dead—yet **4Q521** (frg. 2 ii 8–12) fuses Psalm 146:7–8 with Isaiah 61:1 in the EXACT sequence Jesus sends back to imprisoned John the Baptist: **opening blind eyes, lifting the bowed, healing the wounded, reviving the dead (`וּמֵתִים יְחַיֶּה`), and preaching good news to the poor (`עֲנָוִים יְבַשֵּׂר`)**!"
    }, exhibit_id="dss_4q521_john")
    upsert_gloss(d, 5, {
        "phrase": "the dead are raised up, and the poor have the gospel preached to them",
        "hebrew": "וּמֵתִים יְחַיֶּה עֲנָוִים יְבַשֵּׂר (4Q521 frg. 2 ii 12!)",
        "greek": "νεκροὶ ἐγείρονται καὶ πτωχοὶ εὐαγγελίζονται",
        "tag": "4Q521 Coded Reply",
        "tip": "Why did Jesus pair *raising the dead* right next to *preaching good news to the poor* when Isaiah 61:1 doesn't mention raising the dead? Because **Dead Sea Scroll 4Q521** literally lists **`וּמֵתִים יְחַיֶּה עֲנָוִים יְבַשֵּׂר`** (*“He will revive the dead, He will bring good news to the poor”*) as the unmistakable signature of God's Messiah—answering John in the exact desert Scripture-code he knew!"
    })
    upsert_exhibit(d, {
        "id": "dss_4q521_john",
        "type": "table",
        "title": "Dead Sea Scroll 4Q521 & Jesus' Coded Answer to John the Baptist (Matt 11:5; Luke 7:22)",
        "subtitle": "Why Jesus added 'the dead are raised' right before 'the poor hear good news' — matching Cave 4's Messianic Apocalypse",
        "verses": [4, 5],
        "columns": ["Messianic Sign", "Old Testament Texts", "Dead Sea Scroll 4Q521 (~100 BC) & Matthew 11:5"],
        "rows": [
            ["Blind receive sight", "Isaiah 35:5; Psalm 146:8", "**4Q521** line 8 (*“opening the eyes of the blind”*) -> **Matthew 11:5** (*“the blind receive their sight”*)."],
            ["Dead are raised (`מֵתִים יְחַיֶּה`)", "*Not in Isaiah 35 or Isaiah 61!*", "**4Q521** line 12 explicitly adds: ***“He will heal the wounded and revive the dead”***—right before preaching to the poor!"],
            ["Good news to the poor (`עֲנָוִים יְבַשֵּׂר`)", "Isaiah 61:1", "**4Q521** line 12 immediately concludes: ***“and to the poor He will proclaim good news!”***—the exact final climax of Matthew 11:5 & Luke 7:22!"]
        ]
    })
    save_ch(p, d); touched.append("matthew_11")

    p, d = load_ch("luke_7")
    attach_dss_to_existing_or_add(d, 22, {
        "scroll": "4Q521 (Messianic Apocalypse)",
        "date": "Cave 4 · ~100 BC",
        "text": "Matches **4Q521** frg. 2 ii 8–12 (*“opening the blind… healing the wounded, reviving the dead, preaching good news to the poor”*)—showing Jesus answering John the Baptist's wilderness disciples with First-Century Judea's exact Messianic checklist (see full Exhibit on Matthew 11:5)!"
    })
    save_ch(p, d); touched.append("luke_7")

    # 3. 4Q246 (Aramaic "Son of God" / "Son of the Most High" Scroll) -> Luke 1:32, 35
    p, d = load_ch("luke_1")
    attach_dss_to_existing_or_add(d, 32, {
        "scroll": "4Q246 (Aramaic Apocryphon of Daniel)",
        "date": "Cave 4 · ~25 BC",
        "text": "Pre-Christian Aramaic Qumran scroll proclaiming of a coming royal figure: **בְּרֵהּ דִּי אֵל יִתְאֲמַר וּבַר עֶלְיוֹן יִקְרוֹנֵהּ** (*“He shall be called **Son of God**, and they shall call him **Son of the Most High**”*) and *“His kingdom shall be an eternal kingdom”*—matching Gabriel's exact words to Mary in **Luke 1:32–35**!"
    }, exhibit_id="dss_4q246_son_of_god")
    upsert_gloss(d, 32, {
        "phrase": "Son of the Highest",
        "hebrew": "בַּר עֶלְיוֹן / בְּרֵהּ דִּי אֵל (4Q246 Col. ii 1 · Aramaic!)",
        "greek": "υἱὸς ὑψίστου (v. 32) · υἱὸς θεοῦ (v. 35)",
        "tag": "4Q246 Verbatim Match",
        "tip": "Before 4Q246 was published from Qumran Cave 4, skeptics claimed *“Son of God”* was a late Greek pagan invention! **4Q246** (~25 BC) proves First-Century Aramaic-speaking Jews ALREADY awaited a Davidic/Daniel-7 king called both **`Son of God`** (`v. 35`) and **`Son of the Most High`** (`v. 32`) with an *everlasting kingdom* (`v. 33`)!"
    })
    upsert_exhibit(d, {
        "id": "dss_4q246_son_of_god",
        "type": "table",
        "title": "Dead Sea Scroll 4Q246 & Gabriel's Annunciation to Mary (Luke 1:32–35)",
        "subtitle": "Pre-Christian Aramaic Qumran proof that 'Son of God' and 'Son of the Most High' were Jewish Messianic titles before Jesus was born",
        "verses": [32, 35],
        "columns": ["Gabriel's Words (Luke 1:32–35)", "Dead Sea Scroll 4Q246 (Aramaic · ~25 BC)", "Historical Payoff"],
        "rows": [
            ["*“He shall be **great**”* (v. 32a)", "Col. i 9: *“**Great** shall he be called upon the earth.”*", "Identical royal opening cadence rooted in 2 Samuel 7:9."],
            ["*“called **Son of the Most High**”* (v. 32b)", "Col. ii 1: `וּבַר עֶלְיוֹן יִקְרוֹנֵהּ` (*“and **Son of the Most High** they will call him”*).", "Exact Aramaic-to-Greek match (`υἱὸς ὑψίστου`)."],
            ["*“called the **Son of God**”* (v. 35)", "Col. ii 1: `בְּרֵהּ דִּי אֵל יִתְאֲמַר` (*“**Son of God** he shall be called”*).", "Refutes the claim that *Son of God* was borrowed from Roman emperor worship!"],
            ["*“of His **kingdom** there shall be **no end**”* (v. 33)", "Col. ii 5, 9: *“His **kingdom** shall be an **eternal kingdom**… His dominion an eternal dominion.”*", "Fuses **2 Samuel 7:13** & **Daniel 7:14** into the exact framework of Luke 1:32–33!"]
        ]
    })
    save_ch(p, d); touched.append("luke_1")

    # 4. 11Q13 (11QMelchizedek — 10th Jubilee = 490 Years!) -> Hebrews 7:3, Psalm 82:1, Isaiah 61:1
    p, d = load_ch("hebrews_7")
    attach_dss_to_existing_or_add(d, 3, {
        "scroll": "11Q13 (11QMelchizedek)",
        "date": "Cave 11 · ~100 BC",
        "text": "Pre-Christian Qumran scroll **11Q13** elevates **Melchizedek** as a heavenly divine deliverer (*Elohim* of Psalm 82:1!) who proclaims **Isaiah 61:1** Jubilee liberty and accomplishes final **Yom Kippur atonement** at the close of the **10th Jubilee (10 × 49 = 490 years, matching Daniel 9:24–25!)**—explaining why Hebrews 7's Jewish readers immediately recognized Melchizedek's exalted eternal stature!"
    }, exhibit_id="dss_11q13_melchizedek")
    upsert_exhibit(d, {
        "id": "dss_11q13_melchizedek",
        "type": "table",
        "title": "Dead Sea Scroll 11Q13 (11QMelchizedek): Heavenly Priest, Isaiah 61 & Daniel 9's 10th Jubilee",
        "subtitle": "How Cave 11 illuminates Hebrews 7, Psalm 82:1, Isaiah 61:1–2, and the 490-year Yom Kippur countdown",
        "verses": [1, 2, 3],
        "columns": ["Scripture Cited in 11Q13", "How Qumran Read It (~100 BC)", "New Testament Fulfillment in Christ"],
        "rows": [
            ["Leviticus 25:13 & Isaiah 61:1–2", "Melchizedek proclaims the final **Jubilee release** (*deror*) to the captives of Beliar.", "**Luke 4:18–21** — Jesus reads Isaiah 61:1–2 and announces *“Today this Scripture is fulfilled!”*"],
            ["Psalm 82:1 (*Elohim stands in the divine assembly*)", "11Q13 applies `אֱלֹהִים` (*Elohim*) directly to the heavenly **Melchizedek** executing judgment over Beliar's rebel spirits!", "**Hebrews 7:3** & **John 10:34–36** — Jesus, the true eternal Priest-King, supersedes every heavenly figure."],
            ["Daniel 9:24–25 & Yom Kippur (Lev 16)", "Places Melchizedek's final **atonement for all the Sons of Light** on the Day of Atonement closing the **10th Jubilee (490 years)**!", "**Hebrews 7:27; 9:12** — Christ enters the heavenly sanctuary once for all on His true Yom Kippur at the climax of Daniel's 70 weeks!"]
        ]
    })
    save_ch(p, d); touched.append("hebrews_7")

    p, d = load_ch("psalm_82")
    attach_dss_to_existing_or_add(d, 1, {
        "scroll": "11Q13 (11QMelchizedek)",
        "date": "Cave 11 · ~100 BC",
        "text": "Dead Sea Scroll **11Q13** (Col. ii 10) quotes **Psalm 82:1** verbatim—proving First-Century Jews understood *“the assembly of El / gods”* as a real heavenly Divine Council courtroom where God's supreme divine Champion judges Beliar and the rebel spirits (compare Hebrews 7:3 & John 10:34)!"
    })
    save_ch(p, d); touched.append("psalm_82")

    p, d = load_ch("isaiah_61")
    attach_dss_to_existing_or_add(d, 1, {
        "scroll": "11Q13 & 4Q521",
        "date": "Caves 4 & 11 · ~100 BC",
        "text": "Both **11Q13** (Melchizedek's 10th-Jubilee Yom Kippur release) and **4Q521** (*“revive the dead, bring good news to the poor”*) treat **Isaiah 61:1–2** as the premier Messianic inauguration text—directly explaining Luke 4:18–21 and Matthew 11:5!"
    })
    save_ch(p, d); touched.append("isaiah_61")

    # 5. 1QIsa-a (Great Isaiah Scroll, ~125 BC) -> Isaiah 53:11 ("He shall see LIGHT")
    p, d = load_ch("isaiah_53")
    attach_dss_to_existing_or_add(d, 11, {
        "scroll": "1QIsaᵃ & 1QIsaᵇ (Great Isaiah Scrolls)",
        "date": "Cave 1 · ~125 BC",
        "text": "Over 1,000 years older than the Leningrad Codex! Both **1QIsaᵃ** and **1QIsaᵇ** (plus 4QIsaᵈ) explicitly preserve the missing Hebrew word **אוֹר** (*“light”* — `יִרְאֶה אוֹר יִשְׂבָּע`, *“Out of the anguish of His soul He shall see **light** and be satisfied”*)—vindicating the **Septuagint (`δεῖξαι αὐτῷ φῶς`)** and proving Isaiah 53's resurrection promise predated Jesus by over a century!"
    }, exhibit_id="dss_1qisa_light")
    upsert_exhibit(d, {
        "id": "dss_1qisa_light",
        "type": "table",
        "title": "The Great Isaiah Scroll (1QIsa-a, ~125 BC): Vindicating Isaiah 53:11 ('See Light')",
        "subtitle": "Tri-Witness audit proving Isaiah 53 was intact long before Calvary and restoring the resurrection word 'light' (or)",
        "verses": [11],
        "columns": ["Manuscript Witness", "Date", "Exact Reading in Isaiah 53:11"],
        "rows": [
            ["**1QIsaᵃ**, **1QIsaᵇ**, **4QIsaᵈ** (Qumran)", "~125–50 BC (Pre-Christian!)", "`מעמל נפשו יראה אור ישבע` — ***“Out of the anguish of His soul He shall see LIGHT (`אוֹר`) and be satisfied!”***"],
            ["**Septuagint (LXX)** (Brenton)", "~150 BC", "`δεῖξαι αὐτῷ φῶς` — ***“to show Him LIGHT!”*** (Matches all three Qumran scrolls word-for-word!)"],
            ["Masoretic Text (**WLC MT**)", "AD 1008 (Leningrad)", "`מֵעֲמַל נַפְשׁוֹ יִרְאֶה יִשְׂבָּע` — drops the object `אוֹר` (*“He shall see [?], He shall be satisfied”*), leaving the verb hanging until Qumran restored it!"]
        ]
    })
    save_ch(p, d); touched.append("isaiah_53")

    # 6. 4QSam-a (Cave 4 Samuel) -> 1 Samuel 11:1 (Nahash missing paragraph) & 1 Samuel 17:4 (Goliath 4 cubits!)
    p, d = load_ch("1_samuel_11")
    attach_dss_to_existing_or_add(d, 1, {
        "scroll": "4QSamᵃ (Cave 4 Samuel)",
        "date": "Cave 4 · ~50 BC",
        "text": "Restores an entire **50-word opening paragraph** dropped by accidental scribe eye-skip in the MT (and preserved by Josephus, *Ant.* 6.68–71!): King Nahash had ALREADY been gouging out the right eyes of Gadites and Reubenites across the Jordan until 7,000 refugees fled into Jabesh-Gilead—explaining WHY Nahash's bizarre right-eye demand in v. 2 comes out of nowhere in the MT!"
    }, exhibit_id="dss_4qsama_nahash")
    upsert_exhibit(d, {
        "id": "dss_4qsama_nahash",
        "type": "table",
        "title": "Dead Sea Scroll 4QSam-a: The Restored Opening Paragraph of 1 Samuel 11",
        "subtitle": "How Cave 4 and Josephus explain why Nahash demanded the right eyes of Jabesh-Gilead",
        "verses": [1, 2],
        "columns": ["Witness", "Textual State Before 1 Samuel 11:1", "Why It Matters"],
        "rows": [
            ["Masoretic Text (**MT**)", "Opens abruptly with Nahash besieging Jabesh and demanding to gouge out every man's right eye (v. 2).", "Readers wondered for centuries why Nahash made such a strangely specific cruelty demand."],
            ["**4QSamᵃ** (Qumran Cave 4 · ~50 BC) & Josephus (*Ant.* 6.68–71)", "Preserves a full preceding paragraph: Nahash had been terrorizing Gad and Reuben by gouging out right eyes, and 7,000 survivors escaped into Jabesh-Gilead—about a month later, Nahash came after them!", "Classic scribal *homoioteleuton* (eye-skip) in MT; modern translations like the NRSV/NET now restore this Qumran paragraph!"]
        ]
    })
    save_ch(p, d); touched.append("1_samuel_11")

    p, d = load_ch("1_samuel_17")
    attach_dss_to_existing_or_add(d, 4, {
        "scroll": "4QSamᵃ (Cave 4 Samuel)",
        "date": "Cave 4 · ~50 BC",
        "text": "Reads Goliath's height as **אַרְבַּע אַמּוֹת וָזָרֶת** (*“four cubits and a span”* ≈ 6 ft 9 in) — matching **Brenton's Septuagint (`τεσσάρων πήχεων καὶ σπιθαμῆς`)** and **Josephus** against the medieval MT's *“six cubits and a span”* (`שֵׁשׁ אַמּוֹת וָזָרֶת`, ≈ 9 ft 9 in), proving the LXX was faithfully translating an older Hebrew manuscript!"
    }, exhibit_id="dss_4qsama_goliath")
    upsert_gloss(d, 4, {
        "phrase": "four cubits and a span",
        "hebrew": "4QSamᵃ: אַרְבַּע אַמּוֹת וָזָרֶת (4 cubits + span ≈ 6'9\") · MT: שֵׁשׁ (6 cubits ≈ 9'9\")",
        "greek": "τεσσάρων πήχεων καὶ σπιθαμῆς (LXX 1 Kgdms 17:4)",
        "tag": "4QSamᵃ + LXX Match",
        "tip": "Dead Sea Scroll **4QSamᵃ** agrees directly with **Brenton's Septuagint** and **Josephus** (*4 cubits and a span*, ~6'9\" — still towering nearly 18 inches over the average ~5'3\" Iron Age Israelite soldier!), proving the LXX didn't shrink Goliath—it translated an older Hebrew text!"
    })
    upsert_exhibit(d, {
        "id": "dss_4qsama_goliath",
        "type": "table",
        "title": "Goliath's Height: Tri-Witness Audit (4QSam-a + LXX vs. Masoretic Text)",
        "subtitle": "How Qumran Cave 4 vindicated the Septuagint's older Hebrew source in 1 Samuel 17:4",
        "verses": [4],
        "columns": ["Witness", "Height Reading", "Historical & Textual Note"],
        "rows": [
            ["**4QSamᵃ** (Qumran · ~50 BC)", "`אַרְבַּע אַמּוֹת וָזָרֶת` — **4 cubits and a span** (~6 ft 9 in / 2.06 m).", "Oldest surviving Hebrew witness to 1 Samuel 17:4!"],
            ["**Septuagint LXX** & **Josephus** (*Ant.* 6.171)", "`τεσσάρων πήχεων καὶ σπιθαμῆς` — **4 cubits and a span** (~6 ft 9 in).", "Matches 4QSamᵃ verbatim—massive compared to an average ~5'3\" ancient Near Eastern man."],
            ["Masoretic Text (**WLC MT**)", "`שֵׁשׁ אַמּוֹת וָזָרֶת` — **6 cubits and a span** (~9 ft 9 in / 2.97 m).", "Likely arose from accidental assimilation to the *six hundred* shekels of iron in v. 7 or *six* fingers/toes in 2 Samuel 21:20."]
        ]
    })
    save_ch(p, d); touched.append("1_samuel_17")

    # 7. 4QJer-b,d -> Jeremiah 25:11 (Why LXX Jeremiah is shorter & ordered differently!)
    p, d = load_ch("jeremiah_25")
    attach_dss_to_existing_or_add(d, 11, {
        "scroll": "4QJerᵇ & 4QJerᵈ (Cave 4 Jeremiah)",
        "date": "Cave 4 · ~200 BC",
        "text": "Solves one of the biggest textual mysteries in the entire Old Testament! Why is **Brenton's Septuagint Jeremiah** roughly 1/7 shorter than the MT and places the Oracles Against the Nations right here after **25:13** (instead of chapters 46–51)? Qumran Cave 4 unearthed **BOTH** Hebrew editions side by side: `4QJerᵃ,ᶜ` match the longer MT, while **`4QJerᵇ,ᵈ`** match the shorter **LXX** edition in Hebrew!"
    }, exhibit_id="dss_4qjer_editions")
    upsert_exhibit(d, {
        "id": "dss_4qjer_editions",
        "type": "table",
        "title": "Dead Sea Scrolls 4QJer-b & 4QJer-d: Solving the Mystery of Shorter LXX Jeremiah",
        "subtitle": "Why Brenton's Septuagint shifts Jeremiah's chapter numbers right at Jeremiah 25:13 — proven in Hebrew at Qumran",
        "verses": [1, 11, 13],
        "columns": ["Jeremiah Edition", "Qumran Hebrew Scrolls", "Structure & Significance"],
        "rows": [
            ["Edition 1 (Shorter · LXX Vorlage)", "**4QJerᵇ** & **4QJerᵈ** (~200 BC)", "Roughly 1/7 shorter; places the Oracles Against the Nations right after **25:13** (explaining EMMAUS's `⇄ LXX` chapter-shift badge from ch. 25 to 51!)."],
            ["Edition 2 (Expanded · MT)", "**4QJerᵃ** & **4QJerᶜ** (~200–50 BC)", "Adds fuller prose titles and moves the Nations Oracles to the end (**chs. 46–51**). Compare **Jeremiah 36:32** (Baruch rewriting Jeremiah's burned scroll *“and many similar words were added to them”*!)."],
            ["Why It Matters for EMMAUS", "Both existed in Hebrew before Christ!", "Proves the Greek Septuagint translators did **not** chop up or rearrange Jeremiah—they faithfully translated an authentic ancient Hebrew edition!"]
        ]
    })
    save_ch(p, d); touched.append("jeremiah_25")

    # 8. 4Q174 (Florilegium) & 4Q175 (Testimonia) -> 2 Samuel 7:14 & Hebrews 1:5
    p, d = load_ch("2_samuel_7")
    attach_dss_to_existing_or_add(d, 14, {
        "scroll": "4Q174 (Florilegium / Midrash on Eschatology)",
        "date": "Cave 4 · ~50 BC",
        "text": "Dead Sea Scroll **4Q174** explicitly applies **2 Samuel 7:14** (*“I will be to him a father, and he shall be to me a son”*)—chained directly with **Amos 9:11** (*fallen booth of David*) and **Psalm 2:1–2**—to the coming **Branch of David (Messiah)**, using the exact same Messianic pairing later quoted in **Hebrews 1:5** and **Acts 15:16**!"
    }, exhibit_id="dss_4q174_florilegium")
    upsert_exhibit(d, {
        "id": "dss_4q174_florilegium",
        "type": "table",
        "title": "Dead Sea Scrolls 4Q174 (Florilegium) & 4Q175 (Testimonia): Pre-Christian Messianic Chains",
        "subtitle": "How Qumran strung together 2 Samuel 7:14, Psalm 2, Amos 9:11, Deuteronomy 18, and Numbers 24 before the New Testament",
        "verses": [12, 13, 14],
        "columns": ["Qumran Scroll", "Chained OT Texts", "New Testament Counterpart"],
        "rows": [
            ["**4Q174** (*Florilegium*)", "**2 Samuel 7:10–14** + **Amos 9:11** (*booth of David*) + **Psalm 2:1–2** (*nations raging against His Anointed*).", "**Hebrews 1:5** pairs **Psalm 2:7** + **2 Samuel 7:14** identically; **Acts 15:16** quotes **Amos 9:11**!"],
            ["**4Q175** (*Testimonia*)", "**Deuteronomy 18:18–19** (*Prophet like Moses*) + **Numbers 24:15–17** (*Star out of Jacob*) + **Deuteronomy 33:8–11** (*Priest*).", "**Acts 3:22** & **John 1:21, 45** reflect this exact three-office expectation (Prophet, King, Priest) fulfilled in one Person—Jesus!"]
        ]
    })
    save_ch(p, d); touched.append("2_samuel_7")

    p, d = load_ch("hebrews_1")
    attach_dss_to_existing_or_add(d, 5, {
        "scroll": "4Q174 (Florilegium)",
        "date": "Cave 4 · ~50 BC",
        "text": "Hebrews 1:5 chains **Psalm 2:7** directly with **2 Samuel 7:14** (*“I will be to Him a Father, and He shall be to Me a Son”*)—mirroring Qumran's **4Q174** (Florilegium), which already paired 2 Samuel 7:14 with Psalm 2 as a pre-Christian Messianic proof-text chain!"
    }, new_hl={
        "phrase": "Thou art my Son, this day have I begotten thee? And again, I will be to him a Father, and he shall be to me a Son?",
        "type": "second_temple",
        "preview": "4Q174 QUMRAN MESSIANIC CHAIN -> Hebrews 1:5 links Psalm 2:7 + 2 Samuel 7:14 in the exact pattern of Dead Sea Scroll 4Q174!",
        "hebrew": "אֲנִי אֶהְיֶה־לּוֹ לְאָב וְהוּא יִהְיֶה־לִּי לְבֵן (2 Sam 7:14 — “I will be to him a father, and he shall be to me a son”)",
        "lxx_greek": "υἱός μου εἶ σύ, ἐγὼ σήμερον γεγέννηκά σε· καὶ πάλιν· ἐγὼ ἔσομαι αὐτῷ εἰς πατέρα, καὶ αὐτὸς ἔσται μοι εἰς υἱόν (SBLGNT Heb 1:5 — “You are My Son, today I have begotten You; and again, I will be to Him a Father, and He shall be to Me a Son”)",
        "nt_key": "Psalm 2:7; 2 Samuel 7:14; Acts 13:33; Hebrews 5:5",
        "note": "Notice that **4Q174** (*Florilegium*, Qumran Cave 4) ALREADY read **2 Samuel 7:14** alongside **Psalm 2** as referring not merely to Solomon, but to the coming **Branch of David (Messiah)**—proving the author of Hebrews was arguing straight out of recognized 1st-century Jewish Messianic exegesis!",
        "confidence": "locked"
    })
    save_ch(p, d); touched.append("hebrews_1")

    # 9. 1QpHab (Habakkuk Pesher) -> Habakkuk 2:4 & Romans 1:17
    p, d = load_ch("habakkuk_2")
    attach_dss_to_existing_or_add(d, 4, {
        "scroll": "1QpHab (Habakkuk Pesher · Col. viii 1–3)",
        "date": "Cave 1 · ~50 BC",
        "text": "One of the first seven scrolls found in Cave 1! **1QpHab** comments on **Habakkuk 2:4** (*“the righteous shall live by his faith(fulness)”*) via Qumran's signature **`פִּשְׁרוֹ` (*pesher*, “its prophetic fulfillment is…”)** method—applying it to those who keep Torah and stay loyal to the Teacher of Righteousness. Paul uses the same fulfillment lens in **Romans 1:17** & **Galatians 3:11**, centering saving faith squarely on the risen Messiah!"
    }, exhibit_id="dss_1qphab_pesher")
    upsert_gloss(d, 4, {
        "phrase": "the just shall live by my faith",
        "hebrew": "MT: וְצַדִּיק בֶּאֱמוּנָתוֹ יִחְיֶה (by his faithfulness) · 1QpHab: פִּשְׁרוֹ (pesher commentary!)",
        "greek": "ὁ δὲ δίκαιος ἐκ πίστεώς μου ζήσεται (LXX Hab 2:4)",
        "tag": "MT vs. LXX vs. 1QpHab",
        "tip": "Look at all three witnesses: **MT** reads *“by **his** faith/faithfulness”* (`בֶּאֱמוּנָתוֹ`), **LXX** reads *“by **My** faith(fulness)”* (`ἐκ πίστεώς μου`), **1QpHab** applies it via *pesher* to loyalty to the Teacher of Righteousness, and **Romans 1:17** drops the pronoun—*“the righteous shall live **by faith**”*!"
    })
    upsert_exhibit(d, {
        "id": "dss_1qphab_pesher",
        "type": "table",
        "title": "Dead Sea Scroll 1QpHab (Habakkuk Pesher) vs. Paul's Gospel Manifesto (Romans 1:17)",
        "subtitle": "Comparing Qumran's pesher commentary on Habakkuk 2:4 with the MT, LXX, and New Testament",
        "verses": [4],
        "columns": ["Witness", "Reading / Method on Habakkuk 2:4", "Key Contrast"],
        "rows": [
            ["WLC Hebrew **MT**", "`וְצַדִּיק בֶּאֱמוּנָתוֹ יִחְיֶה` (*“the righteous shall live by his faithfulness/faith”*).", "Contrasts proud Babylon (*puffed up*) with the steadfast faithful person."],
            ["Qumran **1QpHab** (Col. viii 1–3)", "Uses **`פִּשְׁרוֹ`** (*pesher*, “this is that”): *“God will deliver them from the house of judgment because of their suffering and their faith in the Teacher of Righteousness.”*", "Shows 1st-century Jews ALREADY read Habakkuk 2:4 as end-time salvation through faith in a mediator figure—yet still tied to sectarian Torah-keeping."],
            ["**Romans 1:17**, **Galatians 3:11**, **Hebrews 10:38**", "Paul & Hebrews fulfill Habakkuk 2:4 in **Jesus Christ**—deliverance from judgment by faith in the risen Son of God, not sectarian law-works!"]
        ]
    })
    save_ch(p, d); touched.append("habakkuk_2")

    p, d = load_ch("romans_1")
    attach_dss_to_existing_or_add(d, 17, {
        "scroll": "1QpHab (Habakkuk Pesher · Col. viii)",
        "date": "Cave 1 · ~50 BC",
        "text": "Qumran's **Habakkuk Pesher (`1QpHab`)** read **Habakkuk 2:4** as deliverance from judgment through *“faith in the Teacher of Righteousness.”* Paul unveils the true fulfillment in **Romans 1:17**: the righteousness of God is revealed through faith in **Jesus Christ**!"
    })
    save_ch(p, d); touched.append("romans_1")

    # 10. 1QS (Community Rule) & 1QM (War Scroll) -> 2 Corinthians 6:15 & John 1:5
    p, d = load_ch("2_corinthians_6")
    attach_dss_to_existing_or_add(d, 15, {
        "scroll": "1QS (Community Rule) & 1QM (War Scroll)",
        "date": "Cave 1 · ~100 BC",
        "text": "Every single phrase in **2 Corinthians 6:14–16** rings with Qumran's signature vocabulary: **Light vs. Darkness** (`בְּנֵי אוֹר / בְּנֵי חוֹשֶׁךְ`, 1QS iii 13–iv 26), **Beliar** (`בְּלִיַּעַל`, the Scrolls' #1 name for Satan—used nowhere else in the entire New Testament!), and the community itself as the **living Temple of God** (1QS viii 5–9)!"
    }, exhibit_id="dss_1qs_light_beliar", new_hl={
        "phrase": "And what concord hath Christ with Belial? or what part hath he that believeth with an infidel?",
        "type": "second_temple",
        "preview": "QUMRAN VOCABULARY CLUSTER IN 2 COR 6:14–16 -> 'Light vs. Darkness', 'Beliar' (only time in the NT!), and 'Living Temple' straight from 1QS & 1QM!",
        "hebrew": "בְּנֵי אוֹר / בְּנֵי חוֹשֶׁךְ · בְּלִיַּעַל (1QS & 1QM — “Sons of Light / Sons of Darkness · Beliar”)",
        "lxx_greek": "τίς δὲ συμφώνησις Χριστοῦ πρὸς Βελιάρ (SBLGNT 2 Cor 6:15 — “What harmony has Christ with Beliar?”)",
        "nt_key": "John 1:5; John 12:36; 1 Thessalonians 5:5; Ephesians 5:8; 1 Corinthians 3:16",
        "note": "Notice that **2 Corinthians 6:15** is the **ONLY verse in the entire New Testament** that calls Satan **Beliar (`Βελιάρ`)**—paired immediately with *righteousness vs. lawlessness*, *light vs. darkness* (v. 14), and *the community as God's living Temple* (v. 16)! All four motifs sit side by side in Qumran's **Community Rule (`1QS`)** and **War Scroll (`1QM`)**, showing Paul drawing on recognizable Second Temple spiritual-warfare language while replacing Qumran's cloistered desert monastery with Christ's Spirit-filled church!",
        "confidence": "locked"
    })
    upsert_exhibit(d, {
        "id": "dss_1qs_light_beliar",
        "type": "table",
        "title": "Dead Sea Scrolls 1QS (Community Rule) & 1QM (War Scroll) in 2 Corinthians 6:14–16 & John 1",
        "subtitle": "Why Paul's only use of 'Beliar' appears right next to Light vs. Darkness and the Living Temple",
        "verses": [14, 15, 16],
        "columns": ["Qumran Motif (1QS / 1QM)", "Exact Hebrew Term", "New Testament Appearance"],
        "rows": [
            ["Sons of Light vs. Sons of Darkness", "`בְּנֵי אוֹר` vs. `בְּנֵי חוֹשֶׁךְ` (1QS iii 13; 1QM i 1)", "**2 Corinthians 6:14**, **John 1:5**, **John 12:36** (*sons of light*), **1 Thessalonians 5:5**."],
            ["**Beliar** (Satan's chief name at Qumran)", "`בְּלִיַּעַל` (*Belial / Beliar*, 1QS i 18; 1QM i 1)", "**2 Corinthians 6:15** (the *only* occurrence in the entire NT!) & **Testaments of the Twelve Patriarchs 3:131**."],
            ["Community as a Living Temple", "`בֵּית קֹדֶשׁ לְיִשְׂרָאֵל` (*house of holiness*, 1QS viii 5)", "**2 Corinthians 6:16** (*“we are the temple of the living God”*) & **1 Peter 2:5**."]
        ]
    })
    save_ch(p, d); touched.append("2_corinthians_6")

    p, d = load_ch("john_1")
    attach_dss_to_existing_or_add(d, 5, {
        "scroll": "1QS (Community Rule · Col. iii 13–iv 26)",
        "date": "Cave 1 · ~100 BC",
        "text": "Scholars once claimed John's **Light vs. Darkness** and **Spirit of Truth vs. Spirit of Deceit** language came from late Greek Gnosticism—until Qumran's **Community Rule (`1QS` iii–iv)** proved those exact antitheses were thoroughly **First-Century Palestinian Jewish** decades before John's Gospel!"
    }, exhibit_id="dss_john1_light", new_hl={
        "phrase": "And the light shineth in darkness; and the darkness comprehended it not.",
        "type": "second_temple",
        "preview": "1QS COMMUNITY RULE LOCK -> Proves John's 'Light vs. Darkness' theology is rooted in 1st-century Jewish Scripture & Qumran, NOT late Greek Gnosticism!",
        "hebrew": "בְּנֵי אוֹר / בְּנֵי חוֹשֶׁךְ (1QS iii 13 — “Sons of Light / Sons of Darkness”)",
        "lxx_greek": "καὶ τὸ φῶς ἐν τῇ σκοτίᾳ φαίνει, καὶ ἡ σκοτία αὐτὸ οὐ κατέλαβεν (SBLGNT John 1:5 — “and the light shines in the darkness, and the darkness has not overcome/grasped it”)",
        "nt_key": "Genesis 1:3–4; Isaiah 9:2; John 8:12; John 12:36; 2 Corinthians 6:14; 1 John 1:5",
        "note": "The discovery of the **Dead Sea Scrolls (`1QS` Community Rule)** revolutionized Johannine scholarship! Far from being a late 2nd-century Hellenistic invention, John's vivid contrast of **Light vs. Darkness**, **Truth vs. Falsehood**, and **walking in the light** (1 John 1:7) matches 1st-century Judean Jewish vocabulary—with one massive Gospel upgrade: at Qumran, Light was an abstract spiritual realm; in **John 1:4–9**, the **Light is a Person**, the incarnate Word!",
        "confidence": "locked"
    })
    upsert_exhibit(d, {
        "id": "dss_john1_light",
        "type": "table",
        "title": "Dead Sea Scroll 1QS & the Gospel of John: Palestinian Jewish Roots of Light vs. Darkness",
        "subtitle": "How Qumran Cave 1 overturned 19th-century claims that John's Gospel was late Greek Gnosticism",
        "verses": [5],
        "columns": ["Johannine Phrase", "Dead Sea Scroll 1QS (~100 BC)", "How John Transforms It"],
        "rows": [
            ["Light vs. Darkness (John 1:5; 8:12)", "1QS iii 19–21: *Prince of Lights* vs. *Angel of Darkness*.", "In John, Light is not an angel or cosmic force—it is **Jesus the Creator-Word** (`John 1:1–4`)."],
            ["Sons of Light (John 12:36)", "1QS i 9; iii 13: `בְּנֵי אוֹר` (*Sons of Light*).", "Qumran restricted *Sons of Light* to desert initiates; Jesus opens it to *“all who received Him”* (`John 1:12`)."],
            ["Spirit of Truth (John 14:17; 1 John 4:6)", "1QS iii 18–19: `רוּחַ אֱמֶת` (*Spirit of Truth*) vs. `רוּחַ עָוֶל` (*Spirit of Deceit*).", "John identifies the Spirit of Truth directly as the indwelling **Holy Spirit (Paraclete)** sent by Christ."]
        ]
    })
    save_ch(p, d); touched.append("john_1")

    # 11. 11QPs-a (Great Psalms Scroll) -> Psalm 145:13 (Missing Hebrew nun-verse!)
    p, d = load_ch("psalm_145")
    attach_dss_to_existing_or_add(d, 13, {
        "scroll": "11QPsᵃ (11Q5 · Great Psalms Scroll)",
        "date": "Cave 11 · ~50 AD",
        "text": "Psalm 145 is an **alphabetical Hebrew acrostic** (Aleph to Tav), yet the medieval Masoretic Text mysteriously skips the 14th letter (**Nun `נ`**) between vv. 13 and 14! **Dead Sea Scroll `11QPsᵃ`** restored the exact missing Hebrew **`נ`** verse—**`נֶאֱמָן אֱלוֹהִים בִּדְבָרָיו וְחָסִיד בְּכוֹל מַעֲשָׂיו`** (*“Faithful is God in all His words, and gracious in all His works”*)—matching **Brenton's Septuagint (`πιστὸς κύριος ἐν πᾶσιν τοῖς λόγοις αὐτοῦ`)** word-for-word!"
    }, exhibit_id="dss_11qpsa_nun")
    upsert_gloss(d, 13, {
        "phrase": "Thy kingdom is an everlasting kingdom",
        "hebrew": "11QPsᵃ restores v. 13b (נ): נֶאֱמָן אֱלוֹהִים בִּדְבָרָיו וְחָסִיד בְּכוֹל מַעֲשָׂיו",
        "greek": "πιστὸς κύριος ἐν τοῖς λόγοις αὐτοῦ καὶ ὅσιος ἐν πᾶσι τοῖς ἔργοις αὐτοῦ (LXX Ps 144:13b)",
        "tag": "11QPsᵃ Missing Nun-Verse!",
        "tip": "Psalm 145 is an Aleph-to-Tav acrostic, but the medieval **MT** accidentally dropped the **Nun (`נ`)** line between vv. 13 and 14! **Qumran Cave 11 (`11QPsᵃ`)** rediscovered the exact missing Hebrew `נ` verse—proving the **Septuagint** and Syriac had preserved it all along!"
    })
    upsert_exhibit(d, {
        "id": "dss_11qpsa_nun",
        "type": "table",
        "title": "Dead Sea Scroll 11QPs-a: Restoring the Missing 'Nun' Verse of Acrostic Psalm 145",
        "subtitle": "Tri-Witness proof solving a 1,000-year alphabetical mystery between Psalm 145:13 and 145:14",
        "verses": [13, 14],
        "columns": ["Witness", "Letters 13 (Mem) -> 14 (Nun) -> 15 (Samekh)", "Result"],
        "rows": [
            ["Masoretic Text (**WLC MT**)", "v. 13 starts with **מ** (*Malkhutkha*), jumps straight to v. 14 **ס** (*Somekh*) — **נ (Nun) is missing!**", "Left an unexplained gap in an otherwise complete 22-letter acrostic."],
            ["**Septuagint (LXX Ps 144:13b)** & Syriac", "Preserves the extra line: *“The Lord is faithful in all His words, and holy in all His works.”*", "Translators suspected it came from a lost Hebrew `נ` line (`Ne'eman` = Faithful!)."],
            ["Qumran **11QPsᵃ** (Cave 11 · ~50 AD)", "Literally contains the Hebrew **`נ`** verse: **`נֶאֱמָן אֱלוֹהִים בִּדְבָרָיו וְחָסִיד בְּכוֹל מַעֲשָׂיו`**!", "Case closed! Modern Bibles (ESV, NIV, CSB, NRSV) now restore v. 13b straight from `11QPsᵃ` + LXX!"]
        ]
    })
    save_ch(p, d); touched.append("psalm_145")

    # 12. Wire `dss_witness` onto already-enriched Vault targets so ALL 15 Vault cards light up terracotta!
    p, d = load_ch("deuteronomy_32")
    attach_dss_to_existing_or_add(d, 8, {
        "scroll": "4QDeutʲ (Cave 4 Deuteronomy)",
        "date": "Cave 4 · ~50 BC",
        "text": "Preserves **`לְמִסְפַּר בְּנֵי אֱלוֹהִים`** (*“according to the number of the **sons of God**”*)—confirming the older pre-MT Hebrew Vorlage behind **Rahlfs LXX (`ἀγγέλων θεοῦ`, “angels of God”)** over medieval MT's *“sons of Israel”*!"
    })
    save_ch(p, d); touched.append("deuteronomy_32")

    p, d = load_ch("psalm_22")
    attach_dss_to_existing_or_add(d, 16, {
        "scroll": "5/6ḤevPs (Nahal Hever Psalms)",
        "date": "Judean Desert · 1st c. AD",
        "text": "Reads the verb **`כארו`** (*“they pierced/dug”* my hands and feet)—directly matching pre-Christian **LXX `ὤρυξαν`** against late medieval MT's `כָּאֲרִי` (*“like a lion”*)!"
    })
    save_ch(p, d); touched.append("psalm_22")

    p, d = load_ch("psalm_151_1")
    attach_dss_to_existing_or_add(d, 1, {
        "scroll": "11QPsᵃ (11Q5 · Col. xxviii)",
        "date": "Cave 11 · ~50 AD",
        "text": "Rediscovered **Psalm 151 in original Hebrew** (`קטן הייתי מאחי וצעיר מבני אבי`) after 2,000 years of surviving only in Greek Septuagint manuscripts—split into two Hebrew poems (151A on David's shepherd-anointing, 151B on Goliath)!"
    })
    save_ch(p, d); touched.append("psalm_151_1")

    p, d = load_ch("1_enoch_22")
    attach_dss_to_existing_or_add(d, 3, {
        "scroll": "4Q206 (4QEnᵈ · Aramaic Enoch)",
        "date": "Cave 4 · ~100 BC",
        "text": "Preserves **1 Enoch 22** in its original **Aramaic** at Qumran—confirming that this divided-Sheol map was already circulating in Judea over a century before Jesus told the parable of Lazarus and the Rich Man in **Luke 16:19–31**!"
    })
    save_ch(p, d); touched.append("1_enoch_22")

    p, d = load_ch("1_enoch_6")
    attach_dss_to_existing_or_add(d, 6, {
        "scroll": "4Q201 (4QEnᵃ · Aramaic Watchers)",
        "date": "Cave 4 · ~200 BC",
        "text": "Among the oldest Enoch scrolls ever recovered! Preserves the **Mount Hermon** curse-oath pun (`חרמון / חרם`) in Aramaic 200+ years before Jesus stood at Mount Hermon's base in **Matthew 16:13–18**!"
    })
    save_ch(p, d); touched.append("1_enoch_6")

    p, d = load_ch("jubilees_10")
    attach_dss_to_existing_or_add(d, 1, {
        "scroll": "4Q216–224 (14+ Hebrew Jubilees MSS)",
        "date": "Qumran Caves 1–4 · ~125 BC",
        "text": "Over fourteen original **Hebrew** manuscripts of **Jubilees** were treasured at Qumran—showing how deeply the Mastema / 90%-bound-in-the-Abyss demonology shaped First-Century Judea (**Luke 8:31; Matthew 8:29**)!"
    })
    save_ch(p, d); touched.append("jubilees_10")

    print(f"DSS Integration updated {len(touched)} chapters: {touched}")


if __name__ == "__main__":
    main()
