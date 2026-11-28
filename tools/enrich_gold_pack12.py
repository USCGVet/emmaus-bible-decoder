#!/usr/bin/env python3
"""
EMMAUS Gold Nuggets — Packs 1 & 2
  Pack 1: Afterlife (Sheol -> Abraham's Bosom -> Cross -> Heavenly Zion -> Lake of Fire)
          & Cosmic War (Watchers, Mount Hermon, Azazel, Origin of Demons)
  Pack 2: Bespoke Study Exhibits, Decoder Cards & Rahlfs LXX Greek Glosses for ALL 14
          Second Temple / Apocrypha books that previously had 0 exhibits.
"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

GEN_PREFIXES = (
    "Cosmic Watcher & angelic courtroom framework",
    "Throne judgment, Kingdom vindication",
    "Anti-idolatry polemic and steadfast endurance",
    "Covenant (diath",
    "Pre-existent Wisdom",
    "Resurrection hope and bodily vindication",
)

def is_template(hl):
    p = hl.get("preview", "")
    return any(p.startswith(g) for g in GEN_PREFIXES)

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
    raise KeyError(f"{data['book']} {data['chapter']}: verse {vnum} not found")

def upsert_hl(data, vnum, hl, replace_all_templates=True):
    v = get_verse(data, vnum)
    assert hl["phrase"] in v["text"], (
        f"PHRASE MISMATCH in {data['book']} {data['chapter']}:{vnum}\n"
        f"  WANT: {hl['phrase']!r}\n  TEXT: {v['text']!r}"
    )
    hls = v.setdefault("highlights", [])
    cleaned = []
    for existing in hls:
        if replace_all_templates and is_template(existing):
            continue
        if existing.get("phrase") == hl["phrase"]:
            continue
        # Avoid partial overlap on same verse when upgrading bespoke ST highlights
        if data.get("testament") == "ST" and (
            existing.get("phrase", "") in hl["phrase"]
            or hl["phrase"] in existing.get("phrase", "")
        ):
            continue
        cleaned.append(existing)
    cleaned.append(hl)
    v["highlights"] = cleaned

def clear_templates_in_chapter(data):
    for v in data["verses"]:
        if v.get("highlights"):
            v["highlights"] = [h for h in v["highlights"] if not is_template(h)]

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

def apply_pack1():
    touched = []

    # --- 1 ENOCH 22: Afterlife / Sheol -> Abraham's Bosom -> Heavenly Zion -> Lake of Fire ---
    p, d = load_ch("1_enoch_22")
    clear_templates_in_chapter(d)
    d["chapter_summary"] = (
        "Enoch visits the **divided chambers of Sheol/Hades** in the west: a luminous **bright spring of water** "
        "for the righteous separated from the dark holding places of sinners (**vv. 3, 9, 11–13**) and **Abel's "
        "spirit crying from below** (**vv. 5–7**) — the exact Second Temple map behind **Luke 16:19–31**, "
        "**1 Peter 3:19**, **Hebrews 12:22–24** (Christ's blood speaking better than Abel's!), and **Revelation 20:13–14**!"
    )
    upsert_hl(d, 3, {
        "phrase": "These hollow places have been created for this very purpose, that the spirits of the souls of the dead should assemble therein",
        "type": "second_temple",
        "preview": "Pre-Cross holding chambers of Sheol/Hades awaiting the Day of Judgment -> Direct backdrop to Luke 16:22–26 & Revelation 20:13!",
        "hebrew": "שְׁאוֹל (Sheol — “the underworld holding realm of the dead”, H7585)",
        "lxx_greek": "ᾅδης · τὰ πνεύματα τῶν ψυχῶν τῶν νεκρῶν (Hades — “Hades · the spirits of the souls of the dead”)",
        "second_temple_bridge": "Attested in Aramaic at Qumran (4QEnᵈ / 4Q206)! Second Temple Judaism understood Sheol/Hades NOT as annihilation and NOT as Gehenna, but as a temporary holding realm until final resurrection.",
        "nt_key": "Luke 16:22–26; Acts 2:27; Revelation 1:18; Revelation 20:13–14",
        "note": "In **1 Enoch 22:1–4**, the archangel Raphael shows Enoch deep hollows inside a western rock mountain where departed spirits wait until **the great judgment**. Notice the vital biblical distinction: **Hades (`ᾅδης` = Hebrew `שְׁאוֹל`)** is the temporary holding jail before final sentencing, whereas **Gehenna / the Lake of Fire** is the final sentence after the Great White Throne (Revelation 20:13–14, where Death and Hades themselves are cast into the Lake of Fire!).",
        "confidence": "locked",
        "exhibit_id": "enoch22_afterlife_arc"
    })
    upsert_hl(d, 7, {
        "phrase": "This is the spirit which went forth from Abel, whom his brother Cain slew, and he makes his suit against him",
        "type": "hebrews_9_trigger",
        "preview": "STUNNING CONTRAST: Abel's spirit crying from underground Sheol (1 Enoch 22:5–7) vs. Christ's better blood & perfected saints UP in Heavenly Mount Zion (Hebrews 12:22–24)!",
        "hebrew": "קוֹל דְּמֵי אָחִיךָ צֹעֲקִים אֵלַי מִן־הָאֲדָמָה (Gen 4:10 — “the voice of your brother's blood cries to Me from the ground”)",
        "lxx_greek": "πνεύμασι δικαίων τετελειωμένων… κρεῖττον λαλοῦντι παρὰ τὸν Ἅβελ (Heb 12:23–24 — “spirits of the righteous made perfect… speaking better than Abel”)",
        "second_temple_bridge": "Pre-Cross Enochic cosmology pictures Abel's spirit waiting below in Sheol filing a courtroom lawsuit (v. 5, 7) against Cain's line — echoing Genesis 4:10.",
        "nt_key": "Genesis 4:10; Hebrews 9:8; Hebrews 11:4; Hebrews 12:22–24; Revelation 6:9–10",
        "note": "Compare **1 Enoch 22:5–7** directly with **Hebrews 12:22–24**! Before the Cross, the righteous dead (even Abel!) are pictured below in Sheol crying out for vindication because *the way into the heavenly Holy of Holies was not yet open* (Hebrews 9:8, 12). After Calvary, **Hebrews 12:22–24** unveils the dramatic upgrade: **“the spirits of just men made perfect”** are now UP in **Heavenly Mount Zion** alongside **“the blood of sprinkling, that speaks better things than that of Abel”**—pardon instead of vengeance!",
        "confidence": "locked",
        "exhibit_id": "enoch22_afterlife_arc"
    })
    upsert_hl(d, 9, {
        "phrase": "spirits of the dead might be separated. And such a division has been made for the spirits of the righteous, in which there is the bright spring of water",
        "type": "second_temple",
        "preview": "Divided Hades compartments + bright spring of water for the righteous -> Direct background to Luke 16:22–26 (Abraham's Bosom vs. the rich man begging for one drop of water)!",
        "hebrew": "שְׁאוֹל / מַעְיַן אוֹר (Sheol — “divided chambers of Sheol / bright spring of water”)",
        "lxx_greek": "χωρισθῶσιν τὰ πνεύματα τῶν νεκρῶν… πηγὴ τοῦ ὕδατος φῶς (Greek Panopolis MS — “that the spirits of the dead be separated… a bright spring of water”)",
        "second_temple_bridge": "Whereas 1 Enoch 22 divides Sheol into 3–4 hollows, Jesus in Luke 16:22–26 deliberately collapses the afterlife into STRICTLY TWO sides separated by one uncrossable chasm — no middle purgatorial compartment!",
        "nt_key": "Luke 16:19–31; Luke 23:43; 2 Corinthians 12:2–4; Philippians 1:23",
        "note": "In **Luke 16:19–31**, Jesus steps straight into this exact First-Century map of Hades: the righteous comforted beside water/refreshment (**Abraham's bosom**) and the rich man across an uncrossable **great chasm (`χάσμα μέγα`)** begging for a single drop of water! After the Cross, **Paradise (`παράδεισος`)** is explicitly up in the **Third Heaven** (2 Corinthians 12:2–4; Revelation 2:7), and believers go immediately to be *with Christ* (2 Corinthians 5:8; Philippians 1:23).",
        "confidence": "locked",
        "exhibit_id": "enoch22_afterlife_arc"
    })
    upsert_hl(d, 11, {
        "phrase": "set apart in this great pain till the great day of judgement and punishment and torment",
        "type": "prophetic_link",
        "preview": "Conscious intermediate torment in Hades awaiting the Great White Throne -> Directly echoed by Luke 16:23–24, 2 Peter 2:9, and Revelation 20:11–15!",
        "hebrew": "יוֹם הַדִּין (Yom ha-Din — “the Day of Judgment”)",
        "lxx_greek": "ὑπάρχων ἐν βασάνοις · εἰς ἡμέραν κρίσεως κολαζομένους τηρεῖν (Luke 16:23 & 2 Pet 2:9 — “being in torments · kept under punishment until the day of judgment”)",
        "nt_key": "Luke 16:23–24; 2 Peter 2:9; Revelation 20:11–15",
        "note": "Notice the exact Greek-to-Second-Temple wording echoed by Peter in **2 Peter 2:9**: the Lord knows how *“to keep the unrighteous under punishment until the day of judgment.”* In Revelation 20:13–14, once Paradise has shifted upward to heaven, **Hades** remains solely as this holding cell until it surrenders its dead at the **Great White Throne** and is itself cast into the **Lake of Fire**.",
        "confidence": "locked",
        "exhibit_id": "enoch22_afterlife_arc"
    })
    upsert_gloss(d, 5, {
        "phrase": "made suit",
        "greek": "ἐντυγχάνω / κράζω",
        "tag": "Courtroom Cry",
        "tip": "Legal courtroom language: Abel's spirit petitions God's court from below (cf. Genesis 4:10). Contrast Hebrews 12:24, where Jesus' sprinkled blood speaks a **better** word from Heavenly Mount Zion — mercy instead of vengeance!"
    })
    upsert_gloss(d, 9, {
        "phrase": "bright spring of water",
        "greek": "πηγὴ τοῦ ὕδατος φῶς",
        "tag": "Luke 16:24 Link",
        "tip": "Preserved in the Akhmim/Panopolis Greek manuscript of 1 Enoch 22! Explains why the tormented rich man in Luke 16:24 specifically looks across the chasm toward Abraham's bosom begging for **a single drop of water**."
    })
    upsert_exhibit(d, {
        "id": "enoch22_afterlife_arc",
        "type": "table",
        "title": "From Sheol's Hollows to Heavenly Zion: The Complete Biblical Afterlife Map",
        "subtitle": "Tracing Sheol/Hades, Abraham's Bosom, 1 Peter 3:19, Heavenly Paradise, and the Lake of Fire across Second Temple & Canonical Scripture",
        "verses": [3, 7, 9, 11, 13],
        "columns": ["Stage / Passage", "Location & Population", "Key Greek / Hebrew & Theological Meaning"],
        "rows": [
            ["1. Pre-Cross Sheol / Hades\n(1 Enoch 22:1–13; Luke 16:19–31)", "Divided holding chambers below: comforted righteous (Abraham's Bosom / bright spring) vs. tormented wicked across a fixed chasm.", "Hebrew **שְׁאוֹל** (*Sheol*) = LXX **ᾅδης** (*Hades*). Notice Jesus simplifies Enoch's 3–4 hollows into **strictly two** irreversible sides in Luke 16:26."],
            ["2. Christ Enters Hades\n(Acts 2:27, 31; Matthew 12:40; Luke 23:43)", "Jesus genuinely dies, enters the realm of the dead (*heart of the earth* / Hades), and promises the thief *“Today with me in Paradise.”*", "Acts 2:27 quotes Psalm 16:10: `οὐκ ἐγκαταλείψεις τὴν ψυχήν μου εἰς ᾅδην` (*“You will not abandon my soul to Hades”*)."],
            ["3. Victory Heralded to Bound Spirits\n(1 Peter 3:18–22; Colossians 2:15)", "Christ proclaims royal triumph to the **imprisoned spirits** (`πνεύμασιν ἐν φυλακῇ`) who sinned in Noah's day (Gen 6 Watchers).", "Verb is **`ἐκήρυξεν`** (*heralded victory*), NOT `εὐηγγελίσθη` (*offered second-chance salvation*). Connects directly to 1 Enoch 10:12, 2 Peter 2:4, and Jude 1:6."],
            ["4. Sanctuary Opened & Captivity Led\n(Hebrews 9:8, 12; Ephesians 4:8–10; Matthew 27:52–53)", "Christ's blood opens the heavenly Holy of Holies once for all; classic synthesis links *“led captivity captive”* with relocating OT saints upward.", "Note the honest exegetical nuance on Ephesians 4:8–9: *“led captivity captive”* (Psalm 68:18) can picture parading defeated foes OR liberating OT captives; Hebrews 9–12 clearly marks the pre- vs. post-Cross shift."],
            ["5. Post-Cross Intermediate State\n(2 Corinthians 12:2–4; Philippians 1:23; Hebrews 12:22–24)", "Redeemed souls go directly **up** to **Paradise = Third Heaven / Heavenly Mount Zion** (*spirits of just men made perfect*, contrasting Abel in 1 Enoch 22:7!).", "Only the torment/holding side of Hades remains active for the unredeemed dead (2 Peter 2:9). Believers in heaven still await bodily resurrection (1 Corinthians 15:51–54)."],
            ["6. Final Sentencing & New Creation\n(Revelation 20:4–15; Revelation 21:1–4)", "First Resurrection = saints (v. 6). Second Resurrection (Great White Throne) = **Hades surrenders its dead**, then Death & Hades are cast into the **Lake of Fire**.", "Hades = temporary county holding jail; **Gehenna / Lake of Fire** = permanent eternal sentence. Death and Hades are abolished forever in the New Heaven and New Earth."]
        ]
    }, prepend=True)
    save_ch(p, d)
    touched.append("1_enoch_22")

    # --- 1 ENOCH 6: Mount Hermon Oath -> Caesarea Philippi "Gates of Hades" & Transfiguration ---
    p, d = load_ch("1_enoch_6")
    clear_templates_in_chapter(d)
    upsert_hl(d, 2, {
        "phrase": "angels, the children of the heaven, saw and lusted after them",
        "type": "second_temple",
        "preview": "Genesis 6:1–4 'Sons of God' understood across Second Temple Judaism as rebellious heavenly Watchers -> Quoted by 2 Peter 2:4 & Jude 1:6!",
        "hebrew": "בְּנֵי־הָאֱלֹהִים (Gen 6:2 — “sons of God”, LXX Codex A: ἄγγελοι τοῦ θεοῦ “angels of God”)",
        "lxx_greek": "οἱ ἄγγελοι υἱοὶ οὐρανοῦ (1 Enoch 6:2 Greek — “the angels, sons of heaven”)",
        "second_temple_bridge": "Confirmed in Aramaic Dead Sea Scrolls (4QEnᵃ / 4Q201)! Both Jude 1:6 (“angels who did not keep their proper domain”) and 2 Peter 2:4 treat Genesis 6:1–4 through this exact Watcher lens.",
        "nt_key": "Genesis 6:1–4; 2 Peter 2:4; Jude 1:6; 1 Corinthians 11:10",
        "note": "In **Genesis 6:1–4**, the concise Hebrew phrase *bene ha-Elohim* (“sons of God,” always meaning heavenly council members in Job 1:6; 2:1; 38:7) left later readers asking *who* they were. **1 Enoch 6** (3rd c. BC, found in 11 Aramaic manuscripts at Qumran) preserves the standard Second Temple Jewish understanding directly assumed by **2 Peter 2:4** and **Jude 1:6**.",
        "confidence": "locked",
        "exhibit_id": "enoch6_hermon_gates"
    })
    upsert_hl(d, 6, {
        "phrase": "descended in the days of Jared on the summit of Mount Hermon, and they called it Mount Hermon, because they had sworn and bound themselves by mutual imprecations upon it",
        "type": "second_temple",
        "preview": "MOUNT HERMON = GROUND ZERO OF THE WATCHER OATH -> Explains WHY Jesus stood at the foot of Hermon (Caesarea Philippi) to defy 'the Gates of Hades' (Matt 16:18) & be Transfigured (Matt 17:1)!",
        "hebrew": "חֶרְמוֹן ← חֵרֶם (Chermon <- cherem — wordplay on “oath-curse / ban”, H2764; יֶרֶד Jared = “descent”, H3382)",
        "lxx_greek": "ἐπὶ τὴν κορυφὴν τοῦ ὄρους Ερμωνιειμ… ἀνεθεμάτισαν ἀλλήλους (“on the summit of Mount Hermon… they bound one another under a curse-oath”)",
        "second_temple_bridge": "Caesarea Philippi (Paneas/Banias) sits directly at the base of Mount Hermon, beside a yawning cavern worshipped as a pagan entrance to the underworld — the literal 'Gates of Hades'!",
        "nt_key": "Genesis 6:1–4; Psalm 89:12; Matthew 16:13–18; Matthew 17:1–5; 2 Peter 1:17–18",
        "note": "Notice the double Hebrew pun in **1 Enoch 6:6**: **Jared** (`יֶרֶד`) sounds like *yarad* (**“descend”**), and **Mount Hermon** (`חֶרְמוֹן`) puns on *cherem* (**“curse/ban-oath”**)! Now jump to **Matthew 16:13–18**: Jesus walks His disciples 25 miles north out of Galilee straight to **Caesarea Philippi at the foot of Mount Hermon**—ancient Bashan, ground zero of cosmic rebellion—and declares war on enemy headquarters: ***“the gates of Hades shall not prevail against My church!”*** Six days later (**Matthew 17:1–2**), He climbs that *high mountain* (Hermon!) and unveils His blazing divine glory right on the Watchers' landing zone!",
        "confidence": "locked",
        "exhibit_id": "enoch6_hermon_gates"
    })
    upsert_gloss(d, 6, {
        "phrase": "summit of Mount Hermon",
        "hebrew": "הַר חֶרְמוֹן (חֵרֶם = oath/ban)",
        "greek": "ὄρος Ερμωνιειμ",
        "tag": "Matt 16:18 & 17:1",
        "tip": "Caesarea Philippi sits right at Mount Hermon's base! Jesus marched to the Watchers' mythical landing ground to declare **“the gates of Hades shall not prevail”** (Matthew 16:18), then climbed Hermon six days later to be **Transfigured** (Matthew 17:1–2)!"
    })
    upsert_exhibit(d, {
        "id": "enoch6_hermon_gates",
        "type": "table",
        "title": "Mount Hermon: From the Watcher Oath (1 Enoch 6) to the Gates of Hades & Transfiguration",
        "subtitle": "How Second Temple geography illuminates Matthew 16:13–18, Matthew 17:1–5, and Bashan in the Psalms",
        "verses": [2, 6],
        "columns": ["Location / Text", "Cosmic Geography & Wordplay", "New Testament Reversal"],
        "rows": [
            ["1 Enoch 6:6\nMount Hermon & Jared", "200 Watchers *descend* (`Jared` = descent) on **Mount Hermon** (`cherem` = curse-oath) in ancient Bashan.", "Establishes Mount Hermon / Bashan as the symbolic headquarters of supernatural rebellion."],
            ["Psalm 68:15–18 & Psalm 22:12\nMountain of Bashan", "Bashan (Hermon's region, kingdom of giant King Og, Deuteronomy 3:11) envies Mount Zion; *“strong bulls of Bashan”* surround the Messiah on the cross.", "In Psalm 68:18 (quoted in Ephesians 4:8), YHWH triumphs over Bashan's powers and ascends Mount Zion."],
            ["Matthew 16:13–18\nCaesarea Philippi", "Jesus marches north to the foot of **Mount Hermon**, beside the pagan grotto of Pan called the *Gates of Hades*.", "Peter confesses *“You are the Christ, the Son of the living God”* — and Jesus declares **the gates of Hades will not withstand His church's advance!**"],
            ["Matthew 17:1–5\nThe High Mountain", "Six days after Caesarea Philippi, Jesus climbs the *“high mountain”* (Mount Hermon rises 9,232 ft directly overhead!).", "Christ unveils His blazing divine glory with Moses and Elijah — reclaiming the Watchers' landing ground as His Father's throne-mountain (2 Peter 1:17–18)."]
        ]
    }, prepend=True)
    save_ch(p, d)
    touched.append("1_enoch_6")

    # --- 1 ENOCH 10: Azazel Bound in Dudael -> Leviticus 16 Scapegoat & Tartarus ---
    p, d = load_ch("1_enoch_10")
    clear_templates_in_chapter(d)
    upsert_hl(d, 4, {
        "phrase": "Bind Azâzêl hand and foot, and cast him into the darkness: and make an opening in the desert, which is in Dûdâêl, and cast him therein",
        "type": "second_temple",
        "preview": "Leviticus 16's Yom Kippur Scapegoat ('for Azazel') + Revelation 20:1–3's Binding in the Abyss!",
        "hebrew": "לַעֲזָאזֵל הַמִּדְבָּרָה (Lev 16:10 — “for Azazel into the wilderness”, H5799)",
        "lxx_greek": "δῆσον τὸν Αζαηλ ποσὶν καὶ χερσὶν καὶ βάλε αὐτὸν εἰς τὸ σκότος (“Bind Asael hand and foot and cast him into the darkness”)",
        "second_temple_bridge": "Links Leviticus 16:8–10 (sending the sin-bearing scapegoat out to 'Azazel' in the wilderness) with Revelation 20:1–3 (angel descending with a chain to bind the Dragon in the Abyss!).",
        "nt_key": "Leviticus 16:8–10; Matthew 22:13; 2 Peter 2:4; Jude 1:6; Revelation 20:1–3",
        "note": "Why did Leviticus 16:8–10 cast lots between one goat *“for YHWH”* and a second goat *“for Azazel”* (`לַעֲזָאזֵל`) sent out into the rocky wilderness? **1 Enoch 10:4–8** shows how Second Temple Jews read that ritual: **Azazel** was a rebel Watcher chief bound hand and foot and hurled into jagged desert darkness (**“to him ascribe all sin,” v. 8**)—a direct literary forerunner to **Matthew 22:13** (*“bind him hand and foot and cast him into outer darkness”*) and **Revelation 20:1–3**!",
        "confidence": "locked",
        "exhibit_id": "enoch10_azazel_abyss"
    })
    upsert_hl(d, 12, {
        "phrase": "bind them fast for seventy generations in the valleys of the earth, till the day of their judgement",
        "type": "second_temple",
        "preview": "EXACT SOURCE BEHIND 2 PETER 2:4 ('Tartarus / chains of gloom'), JUDE 1:6 ('eternal chains'), AND 1 PETER 3:19 ('spirits in prison')!",
        "hebrew": "שִׁבְעִים דֹּרוֹת (shiv'im dorot — “seventy generations until final judgment”)",
        "lxx_greek": "δῆσον αὐτοὺς ἑβδομήκοντα γενεὰς εἰς τὰς νάπας τῆς γῆς μέχρι ἡμέρας κρίσεως αὐτῶν (“bind them seventy generations in the valleys of the earth until the day of their judgment”)",
        "second_temple_bridge": "Compare Jude 1:6 ('kept in eternal chains under gloomy darkness until the judgment of the great day') and 2 Peter 2:4 ('cast them into Tartarus and committed them to chains of gloomy darkness to be kept until the judgment')!",
        "nt_key": "1 Peter 3:19–20; 2 Peter 2:4; Jude 1:6; Revelation 20:1–3",
        "note": "Read **1 Enoch 10:12** right beside **2 Peter 2:4** and **Jude 1:6**—the parallel is practically word-for-word! This imprisoned generation of Genesis 6 Watchers is also the exact group of **“spirits in prison (`πνεύμασιν ἐν φυλακῇ`) who disobeyed in the days of Noah”** to whom the risen Christ proclaimed triumph in **1 Peter 3:19–20**.",
        "confidence": "locked",
        "exhibit_id": "enoch10_azazel_abyss"
    })
    upsert_gloss(d, 4, {
        "phrase": "Bind Azâzêl hand and foot",
        "hebrew": "עֲזָאזֵל (Lev 16:8–10)",
        "greek": "δῆσον τὸν Αζαηλ ποσὶν καὶ χερσίν",
        "tag": "Yom Kippur & Rev 20",
        "tip": "Direct bridge between **Leviticus 16:10** (the Yom Kippur goat sent *“for Azazel”* into the wilderness), **Matthew 22:13** (*“bind him hand and foot and cast him into darkness”*), and **Revelation 20:1–3** (Satan bound in the Abyss)!"
    })
    upsert_exhibit(d, {
        "id": "enoch10_azazel_abyss",
        "type": "table",
        "title": "Azazel, Tartarus & the Spirits in Prison: 1 Enoch 10 Across the New Testament",
        "subtitle": "Side-by-side verbal parallels linking 1 Enoch 10 with Leviticus 16, 1–2 Peter, Jude, and Revelation",
        "verses": [4, 8, 12],
        "columns": ["1 Enoch 10 Detail", "Canonical Parallel", "How It Unlocks the NT"],
        "rows": [
            ["Bind Azazel hand and foot; cast into darkness (v. 4)", "Leviticus 16:8–10; Matthew 22:13; Revelation 20:1–3", "Explains the Yom Kippur scapegoat wilderness-banishment imagery and the angelic binding of Satan in the Abyss."],
            ["To him ascribe all sin (v. 8)", "Leviticus 16:21–22", "Mirrors the High Priest confessing Israel's sins over the Azazel-goat before driving it into the desert."],
            ["Bind them fast in the valleys of the earth till the day of judgment (v. 12)", "2 Peter 2:4; Jude 1:6; 1 Peter 3:19–20", "Direct lexical blueprint for *Tartarus*, *eternal chains under gloom*, and the *spirits in prison* from Noah's day."]
        ]
    }, prepend=True)
    save_ch(p, d)
    touched.append("1_enoch_10")

    # --- 1 ENOCH 15: Origin of Demons (Disembodied Nephilim Spirits) ---
    p, d = load_ch("1_enoch_15")
    clear_templates_in_chapter(d)
    upsert_hl(d, 8, {
        "phrase": "giants, who are produced from the spirits and flesh, shall be called evil spirits upon the earth",
        "type": "second_temple",
        "preview": "WHERE DO DEMONS COME FROM? -> Second Temple cosmology explains why NT demons (daimonia) suddenly roam earth begging NOT to be sent to the Abyss (Matt 8:29; Luke 8:31)!",
        "hebrew": "נְפִלִים / שֵׁדִים (Nefilim / shedim — “giants / evil spirits”)",
        "lxx_greek": "οἱ γίγαντες οἱ γεννηθέντες ἀπὸ πνευμάτων καὶ σαρκός, πνεύματα πονηρὰ ἐπὶ τῆς γῆς (“the giants begotten of spirits and flesh shall be called evil spirits upon the earth”)",
        "second_temple_bridge": "The Old Testament never explains how demons originated — yet in the Gospels Jesus confronts 'unclean spirits' everywhere seeking bodies (Matthew 12:43–45). 1 Enoch 15:8–11 + Jubilees 10:1–11 preserve the exact First-Century Jewish answer!",
        "nt_key": "Genesis 6:4; Matthew 8:29; Matthew 12:43–45; Luke 8:31; Jubilees 10:1–11",
        "note": "Notice a fascinating mystery between Malachi and Matthew: the Old Testament almost never mentions demon possession, yet the Gospels open with **unclean spirits (`πνεύματα ἀκάθαρτα`)** roaming dry places desperate to inhabit human or even pig bodies (Matthew 12:43; Mark 5:12)! **1 Enoch 15:8–11** explains why First-Century Jews understood them as **earthbound disembodied spirits of the Flood-drowned Nephilim**—hybrid beings neither welcome in heaven nor resting in Sheol, forever hungering and afflicting humanity until final judgment.",
        "confidence": "locked",
        "exhibit_id": "enoch15_origin_demons"
    })
    upsert_hl(d, 11, {
        "phrase": "they take no food, but nevertheless hunger and thirst, and cause offences",
        "type": "second_temple",
        "preview": "Restless, disembodied hunger -> Illuminates Jesus' description of an unclean spirit wandering 'through waterless places seeking rest' (Matthew 12:43)!",
        "hebrew": "רוּחוֹת רָעוֹת (ruchot ra'ot — “evil/restless spirits”)",
        "lxx_greek": "μὴ ἐσθίοντα ἀλλὰ ἀσιτοῦντα καὶ διψῶντα (“taking no food, yet fasting/hungering and thirsting”)",
        "nt_key": "Matthew 12:43–45; Mark 5:12; Luke 11:24",
        "note": "Because these hybrid spirits lost their physical bodies in the Flood yet retain earthly cravings (vv. 9–11), they wander earth seeking embodiment—shedding vivid cultural light on **Matthew 12:43** (*“When the unclean spirit has gone out of a person, it passes through waterless places seeking rest”*) and Legion begging to enter even swine (**Mark 5:12**).",
        "confidence": "strong_echo",
        "exhibit_id": "enoch15_origin_demons"
    })
    upsert_gloss(d, 8, {
        "phrase": "evil spirits upon the earth",
        "greek": "πνεύματα πονηρὰ ἐπὶ τῆς γῆς",
        "tag": "Origin of Demons",
        "tip": "Distinct from the **Watchers** (fallen angels locked in Tartarus, 2 Peter 2:4 / Jude 1:6): in Enochic & Qumran cosmology, earth-roaming **demons / unclean spirits** are the disembodied spirits of their drowned Nephilim offspring (see also Jubilees 10:5–11)!"
    })
    upsert_exhibit(d, {
        "id": "enoch15_origin_demons",
        "type": "table",
        "title": "Why the Gospels Suddenly Overflow With Demons: 1 Enoch 15 & Jubilees 10",
        "subtitle": "How Second Temple Jewish cosmology distinguished Fallen Watchers from Earthbound Unclean Spirits",
        "verses": [8, 9, 10, 11],
        "columns": ["Entity / Category", "Second Temple Witness", "New Testament Echo"],
        "rows": [
            ["Rebellious Watchers (Fallen Angels)", "1 Enoch 6–10; Jubilees 5:6 — Bound in dark subterranean chains until final judgment.", "2 Peter 2:4 (Tartarus); Jude 1:6 (eternal chains); 1 Peter 3:19 (spirits in prison)."],
            ["Disembodied Nephilim Spirits (Demons)", "1 Enoch 15:8–11 — Spirits emerging from slain giants; roam earth hungering without bodies.", "Matthew 12:43–45 (unclean spirit wandering waterless places seeking rest); Mark 5:12 (begging for bodies)."],
            ["9/10 Bound vs. 1/10 Left Under Mastema", "Jubilees 10:5–11 — At Noah's prayer, 90% are locked in the Abyss; 10% left under Mastema/Satan till judgment.", "Matthew 8:29 (*“Have you come to torment us before the time?”*); Luke 8:31 (begging Jesus not to command them into the **Abyss**!)."]
        ]
    }, prepend=True)
    save_ch(p, d)
    touched.append("1_enoch_15")

    # --- JUBILEES 10: Mastema, Noah's Prayer & 9/10 Demons Bound in the Abyss ---
    p, d = load_ch("jubilees_10")
    clear_templates_in_chapter(d)
    upsert_hl(d, 1, {
        "phrase": "the unclean demons began to lead astray the children of the sons of Noah",
        "type": "second_temple",
        "preview": "Noah's post-Flood demon crisis -> Directly explains Luke 8:31 (demons begging NOT to be sent to the Abyss) & Matthew 8:29 ('before the time')!",
        "hebrew": "רוּחוֹת טְמֵאוֹת / מַשְׂטֵמָה (unclean spirits / Mastema = “hostility/adversary”)",
        "lxx_greek": "πνεύματα ἀκάθαρτα / ἄβυσσος (Luke 8:29–31 — “unclean spirits / the Abyss”)",
        "second_temple_bridge": "Jubilees (preserved in 14+ Hebrew manuscripts at Qumran!) narrates why some evil spirits are already locked in the Abyss while others still torment earth until judgment.",
        "nt_key": "Matthew 8:29; Luke 8:31; Revelation 9:1–2; Revelation 20:1–3; 1 Enoch 15:8–11",
        "note": "Right after the Flood, Noah prays desperately (vv. 3–6) for God to lock up all the disembodied spirits of the Watchers' offspring (**“the Watchers, the fathers of these spirits,” v. 5**) in the place of condemnation so they cannot destroy humanity again.",
        "confidence": "locked",
        "exhibit_id": "jub10_mastema_abyss"
    })
    upsert_hl(d, 8, {
        "phrase": "chief of the spirits, Mastêmâ, came and said: 'Lord, Creator, let some of them remain before me",
        "type": "second_temple",
        "preview": "Mastema ('Prince of Hostility' = Satan, v. 11) negotiates on God's sovereign leash -> Echoes Job 1–2 & Luke 22:31!",
        "hebrew": "מַשְׂטֵמָה (Mastemah — “animosity/enmity”, Hosea 9:7–8; Qumran title for Satan/Beliar)",
        "lxx_greek": "ὁ ἄρχων τῶν δαιμονίων (Matt 12:24 — “the prince/chief of the demons”)",
        "nt_key": "Job 1:12; Hosea 9:7; Matthew 12:24; Luke 22:31; 2 Corinthians 12:7",
        "note": "Notice the exact title **`chief of the spirits, Mastema`** (explicitly equated with **Satan** in v. 11!)—the same hierarchy behind the Pharisees' phrase *“the prince of the demons”* (Matthew 12:24). Just like **Job 1–2** and **Luke 22:31** (*“Satan demanded to sift you”*), Mastema cannot move an inch without the Creator's permission!",
        "confidence": "locked",
        "exhibit_id": "jub10_mastema_abyss"
    })
    upsert_hl(d, 11, {
        "phrase": "all the malignant evil ones we bound in the place of condemnation and a tenth part of them we left that they might be subject before Satan on the earth",
        "type": "second_temple",
        "preview": "90% BOUND IN THE ABYSS, 10% LEFT ON EARTH -> The exact reason Legion begged Jesus NOT to send them into the Abyss (Luke 8:31)!",
        "hebrew": "מְקוֹם הַמִּשְׁפָּט (meqom ha-mishpat — “place of condemnation / the Abyss”)",
        "lxx_greek": "μὴ ἐπιτάξῃ αὐτοῖς εἰς τὴν ἄβυσσον ἀπελθεῖν (Luke 8:31 — “that He would not command them to depart into the Abyss”)",
        "nt_key": "Matthew 8:29; Luke 8:31; Revelation 9:1–11; Revelation 20:1–3",
        "note": "What a lightbulb moment for **Luke 8:31** and **Matthew 8:29**! In Jubilees 10:9–11, God binds **nine-tenths** of the evil spirits in the Abyss and leaves **one-tenth** free under Satan until the appointed judgment. When Jesus steps onto the Gadarene shore, the remaining demons panic—*“Have you come to torment us **before the time**?”* and beg Him not to throw them early into **the Abyss** (`ἄβυσσον`) with the bound 90%!",
        "confidence": "locked",
        "exhibit_id": "jub10_mastema_abyss"
    })
    upsert_gloss(d, 8, {
        "phrase": "Mastêmâ",
        "hebrew": "מַשְׂטֵמָה (enmity / adversary)",
        "tag": "Qumran Satan Title",
        "tip": "From Hebrew root **שׂטם** (*s-t-m*, “bear animosity,” cf. Hosea 9:7–8). In Jubilees and the Dead Sea Scrolls, **Mastema** is the chief prosecuting/accusing spirit—explicitly called **Satan** three verses later in Jubilees 10:11!"
    })
    upsert_exhibit(d, {
        "id": "jub10_mastema_abyss",
        "type": "table",
        "title": "Mastema, Noah's Prayer & the 9/10 Abyss Binding (Jubilees 10)",
        "subtitle": "Why Gospel demons fear the Abyss and ask Jesus about being tormented before the appointed time",
        "verses": [1, 5, 8, 9, 11],
        "columns": ["Jubilees 10 Motif", "Textual Detail", "Gospel / Revelation Echo"],
        "rows": [
            ["Origin of the Spirits (v. 5)", "Noah calls the Watchers *“the fathers of these spirits”* — matching 1 Enoch 15:8–11.", "Explains the explosion of disembodied *unclean spirits* (`πνεύματα ἀκάθαρτα`) in Matthew–Luke."],
            ["Mastema = Satan (vv. 8, 11)", "*“Chief of the spirits”* asks God to leave a portion under his authority on earth.", "Matches **Job 1:12**, **Matthew 12:24** (*prince of demons*), and **Luke 22:31** (Satan on God's sovereign leash)."],
            ["9/10 Bound in the Abyss (v. 11)", "Nine-tenths locked in the place of condemnation; one-tenth left until judgment.", "Unlocks **Matthew 8:29** (*“before the time”*), **Luke 8:31** (*“do not command us into the Abyss”*), and **Revelation 9:1–2** (Abyss unlocked!)."]
        ]
    }, prepend=True)
    save_ch(p, d)
    touched.append("jubilees_10")

    # --- Cross-link green glosses on Matthew 16, Matthew 17, Hebrews 12, Revelation 20 ---
    p, d = load_ch("matthew_16")
    upsert_gloss(d, 13, {
        "phrase": "Caesarea Philippi",
        "greek": "Καισαρείας τῆς Φιλίππου (Paneas / Foot of Mt. Hermon)",
        "hebrew": "הַר חֶרְמוֹן (1 Enoch 6:6)",
        "tag": "Watcher Ground Zero",
        "tip": "Sits directly at the foot of **Mount Hermon** (where 1 Enoch 6:6 places the rebellious Watchers' descent!), beside the pagan rock grotto of Pan known locally as **“the Gates of Hades”**—making Jesus' declaration in Matthew 16:18 a deliberate march onto enemy territory!"
    })
    save_ch(p, d); touched.append("matthew_16")

    p, d = load_ch("matthew_17")
    upsert_gloss(d, 1, {
        "phrase": "an high mountain",
        "greek": "ὄρος ὑψηλόν",
        "hebrew": "הַר חֶרְמוֹן (Mount Hermon, 9,232 ft)",
        "tag": "6 Days After Hermon",
        "tip": "Right after **Caesarea Philippi** (Matthew 16:13), the towering peak directly overhead is **Mount Hermon** (9,232 ft)! Jesus unveiled His divine glory right on the mountain tradition linked with the Watchers' oath (1 Enoch 6:6), reclaiming it as the Father's royal peak!"
    })
    save_ch(p, d); touched.append("matthew_17")

    p, d = load_ch("hebrews_12")
    upsert_gloss(d, 23, {
        "phrase": "spirits of just men made perfect",
        "greek": "πνεύμασι δικαίων τετελειωμένων",
        "tag": "Contrast 1 Enoch 22",
        "tip": "Compare with **1 Enoch 22:5–9**! Before the Cross, Enoch pictured Abel and the righteous waiting below in Sheol's chambers. After Calvary opened the heavenly sanctuary (Hebrews 9:8, 12), the perfected spirits of the righteous are **up in Heavenly Mount Zion** right beside Christ's better blood (v. 24)!"
    })
    save_ch(p, d); touched.append("hebrews_12")

    p, d = load_ch("revelation_20")
    upsert_gloss(d, 13, {
        "phrase": "death and hell delivered up the dead which were in them",
        "greek": "ὁ θάνατος καὶ ὁ ᾅδης ἔδωκαν τοὺς νεκροὺς τοὺς ἐν αὐτοῖς",
        "tag": "Hades = Holding Jail",
        "tip": "Greek **`ᾅδης` (Hades = Hebrew Sheol)** is the temporary holding cell (like county jail), NOT the final Lake of Fire (`Gehenna`). Notice Hades is emptied ONLY at the **second** resurrection (after the righteous already rose in v. 6)—and in v. 14 Hades itself is thrown into the Lake of Fire! Compare **1 Enoch 51:1**!"
    })
    save_ch(p, d); touched.append("revelation_20")

    return touched


def apply_pack2():
    """Upgrade ALL 14 previously exhibit-less Second Temple / Apocrypha books with bespoke exhibits & Rahlfs LXX Greek glosses."""
    touched = []

    # 1. TOBIT (4, 12, 13)
    p, d = load_ch("tobit_4")
    clear_templates_in_chapter(d)
    upsert_hl(d, 7, {
        "phrase": "Give alms of thy substance; and when thou givest alms, let not thine eye be envious, neither turn thy face from any poor",
        "type": "second_temple",
        "preview": "Second Temple almsgiving ethics & Sinaiticus vs. Alexandrinus Tobit 4:15 Golden Rule bridge to Matthew 7:12!",
        "hebrew": "צְדָקָה (tsedaqah — “righteousness / almsgiving”)",
        "lxx_greek": "ἐκ τῶν ὑπαρχόντων σοι ποίει ἐλεημοσύνην (“From your possessions practice almsgiving [eleēmosynē]”)",
        "second_temple_bridge": "Note a cool textual fact: Codex Alexandrinus / KJV Apocrypha preserves Tobit 4:15 ('Do to no one what you yourself hate' — the negative form of Jesus' positive Golden Rule in Matthew 7:12!), whereas Codex Sinaiticus omits vv. 7b–19a due to a copyist's eye-skip.",
        "nt_key": "Deuteronomy 15:7–11; Matthew 6:1–4; Matthew 7:12; Luke 14:13–14",
        "note": "In Second Temple Judaism, **almsgiving (`ἐλεημοσύνη` = Hebrew `צְדָקָה`)** stood alongside prayer and fasting as a core pillar of covenant loyalty—the exact three practices Jesus addresses in **Matthew 6:1–18**! (And in the longer Greek Alexandrinus text of Tobit 4:15 sits the famous negative Golden Rule echoed and flipped into active love by Jesus in **Matthew 7:12**.)",
        "confidence": "strong_echo"
    })
    save_ch(p, d); touched.append("tobit_4")

    p, d = load_ch("tobit_12")
    clear_templates_in_chapter(d)
    upsert_hl(d, 15, {
        "phrase": "one of the seven holy angels, which present the prayers of the saints, and which go in and out before the glory of the Holy One",
        "type": "second_temple",
        "preview": "SEVEN HOLY ANGELS PRESENTING THE PRAYERS OF THE SAINTS -> Direct Second Temple parallel to Revelation 8:2–4!",
        "hebrew": "שִׁבְעַת מַלְאֲכֵי הַפָּנִים (shivat mal'akhei ha-panim — “seven angels of the Presence”)",
        "lxx_greek": "ἐγώ εἰμι Ραφαηλ εἷς ἐκ τῶν ἑπτὰ ἁγίων ἀγγέλων οἳ προσαναφέρουσιν τὰς προσευχὰς τῶν ἁγίων (“I am Raphael, one of the seven holy angels who present the prayers of the saints”)",
        "second_temple_bridge": "Verified verbatim in Rahlfs LXX Tobit 12:15 (and attested in Aramaic/Hebrew fragments at Qumran, 4Q196–200)! Mirrors Revelation 8:2 ('the seven angels who stand before God') and 8:3–4 (offering the prayers of all the saints before the throne).",
        "nt_key": "Zechariah 4:10; Luke 1:19; Revelation 1:4; Revelation 5:8; Revelation 8:2–4",
        "note": "Read **Tobit 12:15** right next to **Revelation 8:2–4**! Long before John wrote on Patmos, Second Temple Jewish worship already spoke of **seven holy angels** standing in God's glory who carry the **prayers of the saints** before the throne—and compare **Luke 1:19** (*“I am Gabriel, who stands in the presence of God”*).",
        "confidence": "locked",
        "exhibit_id": "tobit_angels_new_jerusalem"
    })
    upsert_gloss(d, 15, {
        "phrase": "seven holy angels, which present the prayers of the saints",
        "greek": "τῶν ἑπτὰ ἁγίων ἀγγέλων οἳ προσαναφέρουσιν τὰς προσευχὰς τῶν ἁγίων",
        "tag": "Rev 8:2–4 Mirror",
        "tip": "Exact Rahlfs LXX Greek! Matches **Revelation 8:2–4** (*the seven angels who stand before God* + incense rising with *the prayers of the saints*) and **Luke 1:19** (*Gabriel standing before God*)."
    })
    upsert_exhibit(d, {
        "id": "tobit_angels_new_jerusalem",
        "type": "table",
        "title": "Tobit & the New Testament: Seven Angels, Prayers of the Saints & Jeweled New Jerusalem",
        "subtitle": "Verified Rahlfs LXX & Qumran (4Q196–200) connections illuminating Matthew 7, Luke 1, and Revelation 8 & 21",
        "verses": [15],
        "columns": ["Tobit Passage", "Rahlfs LXX / Qumran Witness", "New Testament Parallel"],
        "rows": [
            ["Tobit 4:7 (and Alexandrinus v. 15)", "Almsgiving (`ἐλεημοσύνη`) + Alexandrinus negative Golden Rule (*“What you hate, do to no one”*).", "Matthew 6:1–4; **Matthew 7:12** (Jesus flips it positive: *“do to others what you would have them do to you”*)."],
            ["Tobit 12:15", "`εἷς ἐκ τῶν ἑπτὰ ἁγίων ἀγγέλων οἳ προσαναφέρουσιν τὰς προσευχὰς τῶν ἁγίων`", "**Luke 1:19** (Gabriel standing before God) & **Revelation 8:2–4** (seven angels + prayers of the saints!)."],
            ["Tobit 13:16–17", "`οἰκοδομηθήσεται Ιερουσαλημ σαπφείρῳ καὶ σμαράγδῳ… ἐν χρυσίῳ καθαρῷ… βηρύλλῳ`", "**Revelation 21:18–21** (New Jerusalem walls & foundations of jasper, sapphire, emerald, beryl, and pure gold!)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("tobit_12")

    p, d = load_ch("tobit_13")
    clear_templates_in_chapter(d)
    upsert_hl(d, 16, {
        "phrase": "Jerusalem shall be built up with sapphire, and emerald, and precious stone: thy walls and towers and battlements with pure gold",
        "type": "prophetic_link",
        "preview": "SAPPHIRE, EMERALD, BERYL & PURE GOLD JERUSALEM -> Direct bridge between Isaiah 54:11–12 and Revelation 21:18–21!",
        "hebrew": "בַּסַּפִּירִים (Isa 54:11 — “your foundations with sapphires”)",
        "lxx_greek": "οἰκοδομηθήσεται Ιερουσαλημ σαπφείρῳ καὶ σμαράγδῳ καὶ λίθῳ ἐντίμῳ… ἐν χρυσίῳ καθαρῷ (“Jerusalem shall be built with sapphire, emerald, and precious stone… in pure gold”)",
        "nt_key": "Isaiah 54:11–12; Revelation 21:18–21",
        "note": "Expanding **Isaiah 54:11–12**, Tobit's hymn (vv. 16–17) supplies the exact jeweled vocabulary—**sapphire (`σάπφειρος`), emerald (`σμάραγδος`), pure gold (`χρυσίον καθαρόν`), and beryl (`βήρυλλος`)**—that resurfaces in John's vision of the **New Jerusalem** in **Revelation 21:18–21**!",
        "confidence": "locked"
    })
    upsert_gloss(d, 16, {
        "phrase": "sapphire, and emerald, and precious stone",
        "greek": "σαπφείρῳ καὶ σμαράγδῳ καὶ λίθῳ ἐντίμῳ… ἐν χρυσίῳ καθαρῷ",
        "tag": "Rev 21:18–21 Link",
        "tip": "Exact Rahlfs LXX jewel list echoed in **Revelation 21:18–21** (walls of pure gold, foundations of sapphire, emerald, and beryl — bridging Isaiah 54:11–12 to the New Jerusalem!)."
    })
    save_ch(p, d); touched.append("tobit_13")

    # 2. JUDITH (13 & 16)
    p, d = load_ch("judith_13")
    clear_templates_in_chapter(d)
    upsert_hl(d, 18, {
        "phrase": "blessed art thou of the most high God above all the women upon the earth",
        "type": "lxx_bridge",
        "preview": "EXACT GREEK BLESSING ECHOED TO MARY IN LUKE 1:42 + CRUSHING THE ENEMY'S HEAD (GENESIS 3:15 & JUDGES 5:24)!",
        "hebrew": "תְּבֹרַךְ מִנָּשִׁים (Judges 5:24 — Jael “most blessed of women”)",
        "lxx_greek": "εὐλογητὴ σύ θύγατερ τῷ θεῷ τῷ ὑψίστῳ παρὰ πάσας τὰς γυναῖκας τὰς ἐπὶ τῆς γῆς… εἰς τραῦμα κεφαλῆς ἄρχοντος ἐχθρῶν ἡμῶν (“Blessed are you, daughter, by the Most High God above all women on earth… for the wounding of the head of the ruler of our enemies”)",
        "second_temple_bridge": "Connects Judges 5:24 (Jael crushing Sisera's head) and Genesis 3:15 (crushing the serpent's head) directly to Elizabeth's Spirit-filled greeting to Mary in Luke 1:42 ('Blessed are you among women!')!",
        "nt_key": "Genesis 3:15; Judges 5:24; Luke 1:42; Luke 1:46–55; Romans 16:20",
        "note": "Read Ozias's Greek exclamation in **Judith 13:18** (`εὐλογητὴ σὺ… παρὰ πάσας τὰς γυναῖκας`) right next to **Luke 1:42** (`εὐλογημένη σὺ ἐν γυναιξίν`)! Like **Jael** in Judges 5:24, Judith delivers Israel by striking *“the head of the ruler of our enemies”* (`τραῦμα κεφαλῆς ἄρχοντος ἐχθρῶν`), foreshadowing **Mary** carrying the Seed who crushes the serpent's head (**Genesis 3:15; Romans 16:20**)!",
        "confidence": "locked",
        "exhibit_id": "judith_mary_crushed_head"
    })
    upsert_gloss(d, 18, {
        "phrase": "cutting off of the head of the chief of our enemies",
        "greek": "εἰς τραῦμα κεφαλῆς ἄρχοντος ἐχθρῶν ἡμῶν",
        "tag": "Gen 3:15 & Luke 1:42",
        "tip": "Literally *“unto the wounding of the head of the ruler of our enemies”*! Pairs the **blessed among women** refrain (Judges 5:24 -> Luke 1:42) with the Genesis 3:15 head-crushing victory theme."
    })
    upsert_exhibit(d, {
        "id": "judith_mary_crushed_head",
        "type": "table",
        "title": "Judith in the Septuagint: From Jael (Judges 5) to Mary's Blessing (Luke 1) & Mark 9:48",
        "subtitle": "Key Rahlfs LXX parallels linking Judith 13 & 16 with the Gospels",
        "verses": [18],
        "columns": ["Judith Passage", "Verified Rahlfs LXX Greek", "Canonical Bridge"],
        "rows": [
            ["Judith 13:18\nBlessed Above All Women", "`εὐλογητὴ σύ… παρὰ πάσας τὰς γυναῖκας τὰς ἐπὶ τῆς γῆς`", "Bridges **Judges 5:24** (Jael) straight into Elizabeth's greeting to Mary in **Luke 1:42**."],
            ["Judith 13:18\nWounding the Ruler's Head", "`εἰς τραῦμα κεφαλῆς ἄρχοντος ἐχθρῶν ἡμῶν`", "Echoes **Genesis 3:15** and **Romans 16:20** (*the God of peace will soon crush Satan under your feet*)."],
            ["Judith 16:17\nFire and Worms Forever", "`δοῦναι πῦρ καὶ σκώληκας εἰς σάρκας αὐτῶν`", "Bridges **Isaiah 66:24** to Jesus' warning about Gehenna in **Mark 9:48** (*where their worm does not die and the fire is not quenched*)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("judith_13")

    p, d = load_ch("judith_16")
    clear_templates_in_chapter(d)
    upsert_hl(d, 17, {
        "phrase": "putting fire and worms in their flesh; and they shall feel them, and weep for ever",
        "type": "prophetic_link",
        "preview": "Bridges Isaiah 66:24 ('worm and fire') to Jesus' Gehenna warning in Mark 9:48!",
        "hebrew": "תוֹלַעְתָּם לֹא תָמוּת וְאִשָּׁם לֹא תִכְבֶּה (Isa 66:24 — “their worm shall not die, nor their fire be quenched”)",
        "lxx_greek": "δοῦναι πῦρ καὶ σκώληκας εἰς σάρκας αὐτῶν καὶ κλαύσονται ἐν αἰσθήσει ἕως αἰῶνος (“putting fire and worms in their flesh, and they shall weep in conscious sensation forever”)",
        "nt_key": "Isaiah 66:24; Mark 9:48; Matthew 25:46; Sirach 7:17",
        "note": "Shows how Second Temple Judaism already interpreted **Isaiah 66:24** as conscious judgment on the Day of Judgment—providing the exact linguistic bridge (`πῦρ καὶ σκώληκας`) into **Mark 9:48**.",
        "confidence": "locked"
    })
    upsert_gloss(d, 17, {
        "phrase": "fire and worms",
        "greek": "πῦρ καὶ σκώληκας… ἐν αἰσθήσει ἕως αἰῶνος",
        "tag": "Isa 66:24 -> Mark 9:48",
        "tip": "Verified Rahlfs LXX Greek! Notice `ἐν αἰσθήσει` (*“in conscious sensation”*)—proving First-Century Jewish readers read Isaiah 66:24's *worm and fire* as conscious eschatological judgment (Mark 9:48)."
    })
    save_ch(p, d); touched.append("judith_16")

    # 3. BARUCH 3
    p, d = load_ch("baruch_3")
    clear_templates_in_chapter(d)
    upsert_hl(d, 29, {
        "phrase": "Who hath gone up into heaven, and taken her, and brought her down from the clouds?",
        "type": "lxx_bridge",
        "preview": "Echoes Deuteronomy 30:12 & directly parallels Paul's Christ-exegesis in Romans 10:6–7!",
        "hebrew": "מִי יַעֲלֶה־לָּנוּ הַשָּׁמַיְמָה (Deut 30:12 — “Who will ascend into heaven for us?”)",
        "lxx_greek": "τίς ἀνέβη εἰς τὸν οὐρανὸν καὶ ἔλαβεν αὐτὴν καὶ κατεβίβασεν αὐτὴν ἐκ τῶν νεφελῶν (“Who ascended into heaven and took her and brought her down from the clouds?”)",
        "nt_key": "Deuteronomy 30:12–14; Proverbs 30:4; John 3:13; Romans 10:6–8",
        "note": "Baruch re-reads **Deuteronomy 30:12** (*“Who will go up to heaven to fetch the commandment?”*) in terms of divine **Wisdom** descending to earth—the exact interpretive move Paul makes for **Christ** in **Romans 10:6–7** (*“Who will ascend into heaven?—that is, to bring Christ down”*)!",
        "confidence": "locked",
        "exhibit_id": "baruch3_wisdom_incarnation"
    })
    upsert_hl(d, 37, {
        "phrase": "Afterward did he shew himself upon earth, and conversed with men",
        "type": "second_temple",
        "preview": "FAMOUS EARLY-CHURCH INCARNATION BRIDGE -> 'Appeared on earth and lived among humans' (John 1:14!)",
        "hebrew": "וַיִּשְׁכֹּן בְּתוֹכֵנוּ (va-yishkon be-tokhenu — “tabernacling and dwelling among humanity”)",
        "lxx_greek": "μετὰ τοῦτο ἐπὶ τῆς γῆς ὤφθη καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη (Rahlfs Bar 3:38 — “After this she/He appeared on earth and lived among humans”)",
        "second_temple_bridge": "Quoted constantly by Irenaeus, Clement of Alexandria, and Athanasius alongside John 1:14 ('the Word became flesh and dwelt among us')!",
        "nt_key": "Deuteronomy 30:12; Proverbs 8:31; John 1:14; Philippians 2:7; 1 Timothy 3:16",
        "note": "In Baruch's original Jewish setting, v. 37 describes **God's Wisdom / Torah** appearing on earth and dwelling among humanity (`ἐν τοῖς ἀνθρώποις συνανεστράφη`, *lived/conversed among mortals*). Early Christians saw in this verse an astonishing linguistic anticipation of **John 1:14** (*“the Word became flesh and tabernacled among us”*) and **1 Timothy 3:16** (*“manifested in the flesh”*)!",
        "confidence": "locked",
        "exhibit_id": "baruch3_wisdom_incarnation"
    })
    upsert_gloss(d, 37, {
        "phrase": "shew himself upon earth, and conversed with men",
        "greek": "ἐπὶ τῆς γῆς ὤφθη καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη",
        "tag": "John 1:14 Echo",
        "tip": "Rahlfs LXX Baruch 3:38! Note `ὤφθη` (*appeared/was seen*, same aorist passive as 1 Timothy 3:16!) + `συνανεστράφη` (*walked/dwelt alongside mortals*). Early Fathers prized this as a Second Temple bridge to **John 1:14**."
    })
    upsert_exhibit(d, {
        "id": "baruch3_wisdom_incarnation",
        "type": "table",
        "title": "Baruch 3:29–37 — Wisdom Descending From Heaven to Dwell Among Humanity",
        "subtitle": "How Baruch bridges Deuteronomy 30:12 to Romans 10:6–7 and John 1:14",
        "verses": [29, 36, 37],
        "columns": ["Baruch 3 Verse", "Verified Rahlfs LXX Greek", "New Testament Parallel"],
        "rows": [
            ["v. 29 (Who ascended to heaven?)", "`τίς ἀνέβη εἰς τὸν οὐρανὸν… καὶ κατεβίβασεν αὐτήν`", "**Romans 10:6** (Paul applies Deut 30:12 directly to Christ's descent) & **John 3:13**."],
            ["v. 36 (Given to Jacob/Israel)", "God found the whole way of knowledge and gave it to Israel His beloved.", "**Romans 3:2; 9:4** (Israel entrusted with the oracles of God)."],
            ["v. 37 (LXX 3:38 · Appeared on earth)", "`ἐπὶ τῆς γῆς ὤφθη καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη`", "**John 1:14** (*dwelt among us*) & **1 Timothy 3:16** (*manifested in the flesh*, same verb `ὤφθη`!)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("baruch_3")

    # 4. LETTER OF JEREMIAH 1
    p, d = load_ch("letter_of_jeremiah_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 4, {
        "phrase": "gods of silver, and of gold, and of wood, borne upon shoulders, which cause the nations to fear",
        "type": "second_temple",
        "preview": "Exposing Babylonian idols carried on human shoulders -> Echoes Jeremiah 10:5, Isaiah 46:7, and Paul's Areopagus speech (Acts 17:29)!",
        "hebrew": "עַל־כָּתֵף יִשָּׂאֻהוּ (Isa 46:7 — “they lift it onto the shoulder and carry it”)",
        "lxx_greek": "θεοὺς ἀργυροῦς καὶ χρυσοῦς καὶ ξυλίνους ἐπ᾿ ὤμοις αἰρομένους (“gods of silver, gold, and wood carried on shoulders”)",
        "nt_key": "Isaiah 46:6–7; Jeremiah 10:3–5; Acts 17:29; 1 Corinthians 12:2; Revelation 9:20",
        "note": "Written as a biting Diaspora survival guide against Babylonian temple pageantry, the **Letter of Jeremiah** expands **Jeremiah 10:1–16** and **Isaiah 44–46** into a tenfold refrain (*“how then can anyone think they are gods?”*)—supplying the exact anti-idolatry vocabulary Paul deploys in **Acts 17:29** (*“we ought not to think the divine being is like gold or silver or stone”*) and **1 Corinthians 12:2** (*“mute idols”*).",
        "confidence": "strong_echo",
        "exhibit_id": "epjer_idol_satire"
    })
    upsert_hl(d, 26, {
        "phrase": "They are borne upon shoulders, having no feet, whereby they declare unto men that they be nothing worth",
        "type": "second_temple",
        "preview": "Helpless statues that cannot walk or save themselves -> Directly echoed in Psalm 115:4–8 & 1 Corinthians 8:4 ('an idol is nothing')!",
        "hebrew": "אֱלִילִים (elilim — “nothings / worthless idols”)",
        "lxx_greek": "ἄποδες ὄντες ἐπ᾿ ὤμοις φέρονται (“being footless, they are carried on shoulders”)",
        "nt_key": "Psalm 115:4–8; Isaiah 46:7; 1 Corinthians 8:4",
        "note": "Notice the razor-sharp irony: pagan worshipers must **carry** their own gods on their shoulders—whereas YHWH declares in **Isaiah 46:4**, ***“Even to your old age I am He… I have made, and I will bear; I will carry and will save!”***",
        "confidence": "strong_echo",
        "exhibit_id": "epjer_idol_satire"
    })
    upsert_gloss(d, 4, {
        "phrase": "gods of silver, and of gold, and of wood",
        "greek": "θεοὺς ἀργυροῦς καὶ χρυσοῦς καὶ ξυλίνους",
        "tag": "Acts 17:29 & Rev 9:20",
        "tip": "Direct echo of the triad in **Acts 17:29** (Paul at Athens) and **Revelation 9:20** (*idols of gold, silver, bronze, stone, and wood, which cannot see or hear or walk*)."
    })
    upsert_exhibit(d, {
        "id": "epjer_idol_satire",
        "type": "table",
        "title": "Letter of Jeremiah: Diaspora Anti-Idolatry Satire From Jeremiah 10 to Acts 17",
        "subtitle": "How Second Temple polemic prepared Jewish believers and Paul's Gentile mission to confront pagan temples",
        "verses": [4, 26, 27, 45],
        "columns": ["Letter of Jeremiah Motif", "Old Testament Root", "New Testament Deployment"],
        "rows": [
            ["Carried on shoulders, no feet (vv. 4, 26)", "Isaiah 46:6–7; Jeremiah 10:5", "**Revelation 9:20** (*cannot see, hear, or walk*)."],
            ["Made by carpenters & goldsmiths (v. 45)", "Isaiah 44:12–17; Psalm 115:4", "**Acts 17:29** (*not gold, silver, or stone formed by art and human imagination*) & **Acts 19:26**."],
            ["Cannot rise if fallen (v. 27)", "1 Samuel 5:3–4 (Dagon falling flat before the Ark)", "**1 Corinthians 8:4** (*an idol has no real existence*) & **1 Corinthians 12:2** (*mute idols*)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("letter_of_jeremiah_1")

    # 5. PSALM 151 (11QPs-a Qumran Hebrew!)
    p, d = load_ch("psalm_151_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 1, {
        "phrase": "I was small among my brethren, and youngest in my father's house: I tended my father's sheep",
        "type": "lxx_bridge",
        "preview": "REDISCOVERED IN ORIGINAL HEBREW AT QUMRAN (11QPsᵃ) AFTER 2,000 YEARS ONLY IN GREEK!",
        "hebrew": "קטן הייתי מאחי וצעיר מבני אבי וישימני רועה לצאנו (11QPsᵃ Col. 28 — “Smaller was I than my brothers, youngest of my father's sons; so he made me shepherd of his flock”)",
        "lxx_greek": "μικρὸς ἤμην ἐν τοῖς ἀδελφοῖς μου καὶ νεώτερος ἐν τῷ οἴκῳ τοῦ πατρός μου ἐποίμαινον τὰ πρόβατα τοῦ πατρός μου (“I was small among my brothers and youngest in my father's house; I tended my father's sheep”)",
        "second_temple_bridge": "For 2,000 years scholars debated whether Psalm 151 was composed in Greek — until 1956 when the Great Psalms Scroll (11Q5 / 11QPsᵃ) from Qumran Cave 11 revealed the ORIGINAL HEBREW poem (split into 151A & 151B)!",
        "nt_key": "1 Samuel 16:11–13; 1 Samuel 17:40–51; John 10:11; 1 Corinthians 1:27",
        "note": "Included at the close of the Greek Septuagint Psalter with the honest heading *“outside the number [of 150],”* **Psalm 151** celebrates God choosing the overlooked youngest shepherd-boy (**1 Samuel 16:7–13**) over his tall brothers—echoing **1 Corinthians 1:27** (*“God chose what is weak in the world to shame the strong”*) and the **Good Shepherd** motif (**John 10:11**).",
        "confidence": "locked",
        "exhibit_id": "ps151_qumran_david"
    })
    upsert_hl(d, 7, {
        "phrase": "drew his own sword, and beheaded him, and removed reproach from the children of Israel",
        "type": "typology_clock",
        "preview": "DEFEATING THE GIANT WITH HIS OWN WEAPON -> Classic typology of Christ defeating Death by dying (Hebrews 2:14)!",
        "hebrew": "וַיִּשְׁלֹף אֶת־חַרְבּוֹ (1 Sam 17:51 — “and drew Goliath's own sword”)",
        "lxx_greek": "ἐγὼ δὲ σπασάμενος τὴν παρ᾿ αὐτοῦ μάχαιραν ἀπεκεφάλισα αὐτὸν καὶ ἦρα ὄνειδος ἐξ υἱῶν Ισραηλ (“I drew his own sword and beheaded him and removed reproach from the sons of Israel”)",
        "nt_key": "1 Samuel 17:51; Genesis 3:15; Colossians 2:15; Hebrews 2:14",
        "note": "David did not even bring a sword to the Valley of Elah (**1 Samuel 17:50**)—he slew Goliath and cut off his head with **Goliath's own sword**! That exact reversal prefigures **Hebrews 2:14**: Christ entered death itself *“that **through death** He might destroy the one who has the power of death, that is, the devil!”*",
        "confidence": "locked",
        "exhibit_id": "ps151_qumran_david"
    })
    upsert_gloss(d, 1, {
        "phrase": "supernumerary",
        "greek": "ἔξωθεν τοῦ ἀριθμοῦ (outside the number 150)",
        "hebrew": "11QPsᵃ (Qumran Cave 11 Hebrew Scroll)",
        "tag": "Dead Sea Scroll Find",
        "tip": "Even the LXX superscription openly marks Psalm 151 as *“outside the number”* of the 150 canonical Psalms—yet Cave 11 at Qumran (`11Q5`) astonishingly preserved its original Hebrew text (split into two poems, 151A and 151B)!"
    })
    upsert_exhibit(d, {
        "id": "ps151_qumran_david",
        "type": "table",
        "title": "Psalm 151: The Qumran Hebrew Discovery (11QPs-a) & David-Goliath Typology",
        "subtitle": "Comparing the Greek Septuagint Psalm 151 with the Cave 11 Hebrew Dead Sea Scroll and Hebrews 2:14",
        "verses": [1, 4, 7],
        "columns": ["Verse / Feature", "LXX Greek vs. Qumran 11QPs-a Hebrew", "Canonical & Christological Link"],
        "rows": [
            ["Heading & v. 1 (Smallest shepherd)", "LXX openly calls it `ἔξωθεν τοῦ ἀριθμοῦ` (*outside the 150*). 11QPs-a preserves a longer Hebrew poem where hills & trees cannot praise God without David's harp!", "**1 Samuel 16:11** & **1 Corinthians 1:27** (God chooses the smallest and overlooked)."],
            ["v. 4 (Anointed from the flock)", "LXX says God sent His *angel/messenger* (`ἄγγελον` = Prophet Samuel!) to anoint David.", "**1 Samuel 16:13** & **Psalm 78:70–71** (taken from following sheep to shepherd Israel)."],
            ["v. 7 (Goliath's own sword)", "`σπασάμενος τὴν παρ᾿ αὐτοῦ μάχαιραν ἀπεκεφάλισα αὐτόν` — removing Israel's reproach.", "**1 Samuel 17:51** -> **Hebrews 2:14** (Christ disarms Death using Death's own weapon!)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("psalm_151_1")

    # 6. PRAYER OF AZARIAH 1 (LXX Dan 3)
    p, d = load_ch("prayer_of_azariah_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 26, {
        "phrase": "angel of the Lord came down into the oven together with Azarias and his fellows, and smote the flame of the fire out of the oven",
        "type": "lxx_bridge",
        "preview": "LXX expansion of Daniel 3:24–25 — Christ-like Angel turning Nebuchadnezzar's furnace into a cool whistling dew-wind!",
        "hebrew": "דָּמֵה לְבַר־אֱלָהִין (Aramaic Dan 3:25 — “like a son of the gods”)",
        "lxx_greek": "ἄγγελος δὲ κυρίου συγκατέβη ἅμα τοῖς περὶ τὸν Αζαριαν εἰς τὴν κάμινον… ὡσεὶ πνεῦμα δρόσου διασυρίζον (“the angel of the Lord descended into the furnace… like a whistling wind of dew”)",
        "nt_key": "Daniel 3:24–27; Isaiah 43:2; Hebrews 11:34",
        "note": "In the Greek Septuagint, this 67-verse liturgical insertion sits directly between **Daniel 3:23** and **3:24**—filling the silence inside the fiery furnace with Azariah's confession of covenant faithfulness and the miraculous **“moist whistling wind of dew”** (`πνεῦμα δρόσου διασυρίζον`, v. 27), fulfilling **Isaiah 43:2** (*“when you walk through fire you shall not be burned”*) and echoed in **Hebrews 11:34** (*“quenched the power of fire”*)!",
        "confidence": "locked",
        "exhibit_id": "azariah_furnace_benedicite"
    })
    upsert_hl(d, 35, {
        "phrase": "O ye heavens, bless ye the Lord: praise and exalt him above all for ever",
        "type": "lxx_bridge",
        "preview": "THE BENEDICITE ('Song of the Three') -> Creation-wide praise chorus bridging Psalm 148 to Revelation 5:13!",
        "hebrew": "הַלְלוּ אֶת־יְהוָה מִן־הַשָּׁמַיִם (Ps 148:1 — “Praise YHWH from the heavens”)",
        "lxx_greek": "εὐλογεῖτε, οὐρανοί, τὸν κύριον, ὑμνεῖτε καὶ ὑπερυψοῦτε αὐτὸν εἰς τοὺς αἰῶνας (“Bless the Lord, O heavens; sing praise and highly exalt Him forever”)",
        "nt_key": "Psalm 148:1–13; Psalm 136:1; Revelation 5:13",
        "note": "Modeled antiphonally on **Psalm 136** and **Psalm 148**, the Song of the Three summons heaven, angels, sun, moon, lightning, whales, birds, and the spirits of the righteous to praise God—a cosmic doxology echoed in **Revelation 5:13** (*“every creature in heaven and on earth and under the earth and in the sea”*).",
        "confidence": "strong_echo",
        "exhibit_id": "azariah_furnace_benedicite"
    })
    upsert_gloss(d, 27, {
        "phrase": "moist whistling wind",
        "greek": "πνεῦμα δρόσου διασυρίζον",
        "tag": "LXX Daniel 3:50",
        "tip": "Literally *“a whistling wind of dew”*! Inside a furnace heated seven times hotter (Daniel 3:19), the presence of the Angel of the LORD turns lethal flame into cool morning breeze (cf. Isaiah 43:2; Hebrews 11:34)."
    })
    upsert_exhibit(d, {
        "id": "azariah_furnace_benedicite",
        "type": "table",
        "title": "Prayer of Azariah & Song of the Three (LXX Daniel 3:24–90)",
        "subtitle": "How the Greek Septuagint links Daniel 3's furnace deliverance to Isaiah 43:2, Psalm 148, and Revelation 5:13",
        "verses": [1, 26, 27, 35],
        "columns": ["Section", "Verified Rahlfs LXX Feature", "Canonical Parallel"],
        "rows": [
            ["Azariah's Confession (vv. 1–22)", "Confesses exile is just yet pleads for mercy *for Abraham's, Isaac's, and Israel's sake* + *a contrite heart* (v. 16).", "**Psalm 51:17** (broken and contrite heart) & **Daniel 9:4–19**."],
            ["Angel & Dew-Wind (vv. 26–27)", "`ἄγγελος κυρίου συγκατέβη… ὡσεὶ πνεῦμα δρόσου διασυρίζον` inside the furnace.", "**Daniel 3:25**, **Isaiah 43:2**, and **Hebrews 11:34** (*quenched the power of fire*)."],
            ["Benedicite Hymn (vv. 35–68)", "Cosmic liturgy summoning heavens, angels, weather, beasts, and righteous souls to bless the Lord.", "**Psalm 148**, **Psalm 136**, and **Revelation 5:13** (every creature in creation praising the Lamb)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("prayer_of_azariah_1")

    # 7. SUSANNA 1 (Courtroom Greek tree-puns + Matt 27:24!)
    p, d = load_ch("susanna_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 46, {
        "phrase": "I am clear from the blood of this woman",
        "type": "lxx_bridge",
        "preview": "EXACT LEGAL FORMULA ECHOED BY PILATE AT JESUS' TRIAL (MATTHEW 27:24) & PAUL AT CORINTH (ACTS 18:6)!",
        "hebrew": "נָקִי אָנֹכִי מִדַּם (2 Sam 3:28 — “I am innocent of the blood”)",
        "lxx_greek": "καθαρὸς ἐγὼ ἀπὸ τοῦ αἵματος ταύτης (Theodotion Sus v. 46 — “I am clean/innocent from the blood of this woman”)",
        "nt_key": "Deuteronomy 21:7; 2 Samuel 3:28; Matthew 27:24; Acts 18:6; Acts 20:26",
        "note": "Young Daniel interrupts an unjust execution by crying **`καθαρὸς ἐγὼ ἀπὸ τοῦ αἵματος ταύτης`** (*“I am innocent of this woman's blood!”*)—the exact Greek legal protest Pilate uses while washing his hands over Jesus in **Matthew 27:24** (*“I am innocent of this man's blood!”*), with tragic irony: Daniel stepped in to *save* the innocent, while Pilate handed Jesus over anyway!",
        "confidence": "locked",
        "exhibit_id": "susanna_courtroom_puns"
    })
    upsert_hl(d, 54, {
        "phrase": "Under what tree sawest thou them companying together? And he said, Under a mastick tree",
        "type": "lxx_bridge",
        "preview": "FAMOUS GREEK COURTROOM WORDPLAY THAT ONLY WORKS IN GREEK: schinos ('mastic') -> schisei ('split you') & prinos ('oak') -> prisei ('saw you')!",
        "hebrew": "עֵדִים (edim, Deut 19:15–19 — “witnesses under Torah cross-examination”)",
        "lxx_greek": "ὑπὸ σχῖνον → σχίσει σου τὴν ψυχήν · ὑπὸ πρῖνον → ἵνα καταπρίσῃ σε (“under a mastic [schinos] -> will split [schisei] you; under a holm-oak [prinos] -> will saw [kataprisē] you”)",
        "second_temple_bridge": "In the 3rd century AD, Julius Africanus wrote to Origen pointing out that these two puns (schinos/schisei & prinos/prisei) work ONLY in Greek, not Hebrew — making Susanna one of the oldest forensic-linguistics cases in biblical scholarship!",
        "nt_key": "Deuteronomy 19:15–19; Mark 14:56–59; Matthew 27:24",
        "note": "By separating the two corrupt elders and asking one concrete factual question (*“Under what tree?”*), Daniel invents **cross-examination** under **Deuteronomy 19:15–19**! Watch the razor-sharp **Greek puns** in vv. 54–59: Elder #1 says **`σχῖνον`** (*mastic tree*) and Daniel replies the angel will **`σχίσει`** (*split* him in two); Elder #2 says **`πρῖνον`** (*holm-oak*) and Daniel replies the angel will **`καταπρίσῃ`** (*saw* him in two)—just as the false witnesses against Jesus contradicted each other in **Mark 14:56–59**!",
        "confidence": "locked",
        "exhibit_id": "susanna_courtroom_puns"
    })
    upsert_gloss(d, 54, {
        "phrase": "mastick tree",
        "greek": "σχῖνος (mastic) → σχίσει (will split)",
        "tag": "Greek Pun #1",
        "tip": "Exact Rahlfs Greek wordplay! Elder #1 names **`σχῖνον`** (*mastic tree*, v. 54), and Daniel replies the angel will **`σχίσει`** (*split* him, v. 55)—a pun that only works in Greek!"
    })
    upsert_gloss(d, 58, {
        "phrase": "holm tree",
        "greek": "πρῖνος (holm-oak) → καταπρίσῃ (will saw in two)",
        "tag": "Greek Pun #2",
        "tip": "Exact Rahlfs Greek wordplay! Elder #2 contradicts Elder #1 by naming **`πρῖνον`** (*evergreen oak*, v. 58), and Daniel replies the angel waits with a sword to **`καταπρίσῃ`** (*saw* him in two, v. 59)!"
    })
    upsert_exhibit(d, {
        "id": "susanna_courtroom_puns",
        "type": "table",
        "title": "Susanna (LXX Daniel): Forensic Cross-Examination, Greek Tree-Puns & Matthew 27:24",
        "subtitle": "Why Julius Africanus noticed Greek-only wordplays and how Susanna illuminates Torah witness law in the Gospels",
        "verses": [45, 46, 54, 55, 58, 59],
        "columns": ["Verse", "Verified Greek Text", "Forensic / NT Significance"],
        "rows": [
            ["v. 46 (Clear from blood)", "`καθαρὸς ἐγὼ ἀπὸ τοῦ αἵματος ταύτης`", "Exact innocence formula echoed by Pilate in **Matthew 27:24** and Paul in **Acts 18:6**."],
            ["vv. 54–55 (Mastic pun)", "`ὑπὸ σχῖνον` (*mastic*) -> `σχίσει` (*will split*)", "First Greek courtroom pun; proves separate interrogation exposes perjury (**Deuteronomy 19:15–19**)."],
            ["vv. 58–59 (Holm-oak pun)", "`ὑπὸ πρῖνον` (*holm-oak*) -> `καταπρίσῃ` (*will saw*)", "Second Greek pun; anticipates the conflicting false witnesses at Jesus' trial (**Mark 14:56–59**)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("susanna_1")

    # 8. BEL AND THE DRAGON 1
    p, d = load_ch("bel_and_the_dragon_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 14, {
        "phrase": "commanded his servants to bring ashes, and those they strewed throughout all the temple in the presence of the king alone",
        "type": "second_temple",
        "preview": "WORLD'S FIRST LOCKED-ROOM FORENSIC MYSTERY -> Daniel scatters fine ash to catch corrupt priests sneaking through hidden trapdoors!",
        "hebrew": "אֵפֶר (epher — “fine ash”)",
        "lxx_greek": "κατασῆσαι ὅλον τὸν ναὸν σποδῷ (“to sift/scatter fine ash over the entire temple floor”)",
        "nt_key": "1 Kings 18:27; Isaiah 44:9–20; Acts 19:24–27",
        "note": "Before Sherlock Holmes ever existed, **Bel and the Dragon** (LXX Daniel ch. 14) presented the oldest locked-room detective story in literature! King Cyrus seals the temple door with his signet ring, convinced Bel eats 40 sheep and 6 jars of wine nightly—until Daniel sifts fine ash (`σποδῷ`) across the floor, revealing footprints of 70 priests, wives, and children entering through secret trapdoors beneath the altar (v. 21)!",
        "confidence": "strong_echo",
        "exhibit_id": "bel_dragon_forensics"
    })
    upsert_hl(d, 36, {
        "phrase": "angel of the Lord took him by the crown, and bare him by the hair of his head, and through the vehemency of his spirit set him in Babylon over the den",
        "type": "lxx_bridge",
        "preview": "HABAKKUK SNATCHED BY THE SPIRIT -> Bridges Ezekiel 8:3 ('by a lock of my head') to Philip transported in Acts 8:39!",
        "hebrew": "וַיִּקָּחֵנִי בְּצִיצִת רֹאשִׁי (Ezek 8:3 — “took me by a lock of my head”)",
        "lxx_greek": "ἐπιλαβόμενος αὐτοῦ ὁ ἄγγελος κυρίου τοῦ Αμβακουμ τῆς κόμης αὐτοῦ τῆς κεφαλῆς (“the angel of the Lord took Habakkuk by the hair of his head”)",
        "nt_key": "1 Kings 18:12; Ezekiel 8:3; Daniel 6:16–22; Acts 8:39",
        "note": "Directly echoing **Ezekiel 8:3** (the Spirit lifting Ezekiel by a lock of hair from Babylon to Jerusalem), the angel whisks the prophet **Habakkuk** from Judea to Babylon to feed Daniel in the lions' den—part of the exact prophetic *Spirit-transport* tradition behind **Acts 8:39** (*“the Spirit of the Lord caught Philip away”*)!",
        "confidence": "strong_echo",
        "exhibit_id": "bel_dragon_forensics"
    })
    upsert_gloss(d, 14, {
        "phrase": "strewed throughout all the temple",
        "greek": "κατασῆσαι ὅλον τὸν ναὸν σποδῷ",
        "tag": "Ancient Forensics",
        "tip": "Greek **`κατασήθω`** means *“to sift fine powder evenly”*—creating an invisible footprint trap that exposed the hidden trapdoors beneath Bel's table (v. 21)!"
    })
    upsert_exhibit(d, {
        "id": "bel_dragon_forensics",
        "type": "table",
        "title": "Bel and the Dragon (LXX Daniel 14): Temple Fraud Exposed & Spirit-Transport",
        "subtitle": "Anti-idolatry forensics and prophetic deliverance linking Ezekiel 8:3, Daniel 6, and Acts 8:39",
        "verses": [14, 21, 36],
        "columns": ["Episode", "Verified Rahlfs LXX Detail", "Canonical Echo"],
        "rows": [
            ["Bel's Secret Trapdoors (vv. 14, 21)", "Daniel sifts ash (`σποδῷ`) across the sealed temple floor, exposing the priests' midnight theft.", "Echoes **Isaiah 44:9–20** & **Acts 19:24–27** (exposing profitable idol fraud)."],
            ["The Living Dragon Burst (vv. 23–27)", "Daniel feeds the worshipped serpent cakes of pitch, fat, and hair—proving even a *living* creature is not God.", "Expands Israel's critique beyond stone idols to creature-worship (**Romans 1:23–25**)."],
            ["Habakkuk Airlifted (v. 36)", "Angel lifts Habakkuk by the hair (`τῆς κόμης`) to feed Daniel in the den.", "Mirrors **Ezekiel 8:3** and anticipates **Acts 8:39** (Spirit snatching Philip away)."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("bel_and_the_dragon_1")

    # 9. 1 ESDRAS 4 (Zerubbabel's Contest: "Great is Truth!")
    p, d = load_ch("1_esdras_4")
    clear_templates_in_chapter(d)
    upsert_hl(d, 38, {
        "phrase": "As for the truth, it endureth, and is always strong; it liveth and conquereth for evermore",
        "type": "second_temple",
        "preview": "ZERUBBABEL'S FAMOUS 'CONTEST OF THE THREE BODYGUARDS' -> Truth outlasts Wine, Kings, and Women (John 14:6; 18:38)!",
        "hebrew": "אֱמֶת (emet — “truth / faithfulness”, H571)",
        "lxx_greek": "ἡ δὲ ἀλήθεια μένει καὶ ἰσχύει εἰς τὸν αἰῶνα καὶ ζῇ καὶ κρατεῖ εἰς τὸν αἰῶνα τοῦ αἰῶνος (“Truth abides and is strong forever; it lives and conquers forevermore”)",
        "nt_key": "Psalm 117:2; John 8:32; John 14:6; John 18:38; 2 Corinthians 13:8",
        "note": "In **1 Esdras 3–4**, three royal bodyguards of Persian King Darius debate what is the strongest force on earth: Guard #1 says **Wine**, Guard #2 says **the King**, and Guard #3—**Zerubbabel** (Christ's royal Davidic ancestor in Matthew 1:12!)—wins the prize by crowning **Truth** above all earthly power! Early Christian writers loved quoting v. 38 & v. 41 alongside **John 14:6** (*“I am the Truth”*) and **2 Corinthians 13:8** (*“we cannot do anything against the truth, but only for the truth”*).",
        "confidence": "locked",
        "exhibit_id": "1esdras_truth_contest"
    })
    upsert_hl(d, 41, {
        "phrase": "Great is Truth, and mighty above all things",
        "type": "second_temple",
        "preview": "FAMOUS LATIN PROVERB 'MAGNA EST VERITAS ET PRAEVALET' ORIGINATES RIGHT HERE -> Quoted across 2,000 years of Christian & legal history!",
        "hebrew": "גְּדוֹלָה הָאֱמֶת (gedolah ha-emet — “Great is the Truth”)",
        "lxx_greek": "μεγάλη ἡ ἀλήθεια καὶ ὑπερισχύει (“Great is the Truth, and it prevails above all!”)",
        "nt_key": "Psalm 117:2; John 14:6; John 18:37–38; 2 Corinthians 13:8",
        "note": "That immortal courtroom motto—*“Magna est veritas et praevalebit”* (**“Great is Truth, and it will prevail!”**)—comes word-for-word from the crowd's roar in **1 Esdras 4:41** (`μεγάλη ἡ ἀλήθεια καὶ ὑπερισχύει`), prompting King Darius to authorize the rebuilding of Jerusalem's Temple!",
        "confidence": "locked",
        "exhibit_id": "1esdras_truth_contest"
    })
    upsert_gloss(d, 41, {
        "phrase": "Great is Truth, and mighty above all things",
        "greek": "μεγάλη ἡ ἀλήθεια καὶ ὑπερισχύει",
        "tag": "Magna Est Veritas",
        "tip": "Exact Rahlfs LXX Greek! Origin of the famous motto **“Magna est veritas et praevalet”** (*Great is Truth and mighty above all*). Zerubbabel's victory won Darius's decree to rebuild Jerusalem's Temple!"
    })
    upsert_exhibit(d, {
        "id": "1esdras_truth_contest",
        "type": "table",
        "title": "1 Esdras 3–4: Zerubbabel's Contest of the Three Bodyguards ('Great Is Truth!')",
        "subtitle": "The Second Temple wisdom debate that coined Magna Est Veritas and echoes John 14:6 & 2 Corinthians 13:8",
        "verses": [35, 38, 41],
        "columns": ["Debate Contestant", "Claimed Strongest Force", "Biblical & Historical Payoff"],
        "rows": [
            ["Guard #1 (1 Esdras 3:18–24)", "**Wine** — intoxicates kings and orphans alike.", "Exposes how earthly rulers lose self-control (**Proverbs 31:4–5**)."],
            ["Guard #2 (1 Esdras 4:1–12)", "**The King** — commands armies and nations.", "Earthly empires rise and perish (**Daniel 2:21**)."],
            ["Guard #3: Zerubbabel (1 Esdras 4:13–41)", "**Women**, yet above all **TRUTH** (`μεγάλη ἡ ἀλήθεια καὶ ὑπερισχύει`)!", "Wins Darius's favor to rebuild Zion; echoes **Psalm 117:2**, **John 14:6**, and **2 Corinthians 13:8**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("1_esdras_4")

    # 10. PRAYER OF MANASSEH 1
    p, d = load_ch("prayer_of_manasseh_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 8, {
        "phrase": "hast not appointed repentance for the just, for Abraham and Isaac and Jacob who have not sinned against thee; but thou hast appointed repentance for me a sinner",
        "type": "second_temple",
        "preview": "DIRECT ECHO BEHIND JESUS' WORDS IN LUKE 5:32 ('I have not come to call the righteous, but sinners to repentance')!",
        "hebrew": "תְּשׁוּבָה (teshuvah — “repentance / returning”)",
        "lxx_greek": "οὐκ ἔθου μετάνοιαν δικαίοις… ἀλλ᾿ ἔθου μετάνοιαν ἐμοὶ τῷ ἁμαρτωλῷ (Rahlfs Ode 12:8 — “You have not appointed repentance for the righteous… but You appointed repentance for me, the sinner”)",
        "second_temple_bridge": "2 Chronicles 33:12–19 explicitly mentions that wicked King Manasseh prayed in bronze chains in Babylon and his prayer was recorded in the Chronicles — this beloved Second Temple prayer (preserved in LXX Odes 12) supplies the devotional meditation on that miracle of grace!",
        "nt_key": "2 Chronicles 33:12–19; Luke 5:32; Luke 15:7; 1 Timothy 1:15",
        "note": "King Manasseh was the most blood-stained idolater in Judah's history (**2 Kings 21**)—yet in **2 Chronicles 33:12–19** he humbled himself in Babylonian chains and God actually forgave him! Look at **v. 8** right beside **Luke 5:32** (*“I have not come to call the righteous, but sinners to repentance”*) and **1 Timothy 1:15** (*“Christ Jesus came into the world to save sinners, of whom I am the foremost”*): no sinner is beyond God's mercy when they truly turn!",
        "confidence": "locked",
        "exhibit_id": "prman_2chr33_repentance"
    })
    upsert_hl(d, 11, {
        "phrase": "I bend the knee of my heart",
        "type": "lxx_bridge",
        "preview": "UNFORGETTABLE METAPHOR ('κλίνω γόνυ καρδίας') -> Echoed in Ephesians 3:14 ('I bow my knees before the Father') & Psalm 51:17!",
        "hebrew": "לֵב־נִשְׁבָּר וְנִדְכֶּה (Ps 51:17 — “a broken and contrite heart”)",
        "lxx_greek": "καὶ νῦν κλίνω γόνυ καρδίας δεόμενος τῆς παρὰ σοῦ χρηστότητος (Rahlfs Ode 12:11 — “and now I bend the knee of my heart, imploring Your kindness”)",
        "nt_key": "2 Chronicles 33:12–13; Psalm 51:17; Ephesians 3:14; Philippians 2:10",
        "note": "Chained down in heavy iron shackles (v. 10) so he could barely bow his physical body, Manasseh prays **`κλίνω γόνυ καρδίας`**—**“I bend the knee of my heart!”** One of the tenderest expressions of genuine inward repentance in all ancient Jewish literature.",
        "confidence": "locked",
        "exhibit_id": "prman_2chr33_repentance"
    })
    upsert_gloss(d, 11, {
        "phrase": "bend the knee of my heart",
        "greek": "κλίνω γόνυ καρδίας",
        "tag": "Rahlfs Ode 12:11",
        "tip": "Literally *“I bow the knee of the heart”*! Weighed down by Babylonian iron chains (v. 10, 2 Chronicles 33:11), Manasseh models inward surrender that no prison chain can block (cf. Psalm 51:17; Ephesians 3:14)."
    })
    upsert_exhibit(d, {
        "id": "prman_2chr33_repentance",
        "type": "table",
        "title": "Prayer of Manasseh: Unlocking the 2 Chronicles 33 Cliffhanger & Luke 5:32",
        "subtitle": "How LXX Ode 12 meditates on Judah's worst king receiving mercy and prepares the Gospel vocabulary of repentance",
        "verses": [7, 8, 11],
        "columns": ["Verse", "Verified Rahlfs LXX Greek (Ode 12)", "Canonical Bridge"],
        "rows": [
            ["v. 7 (Compassionate Lord)", "Echoes Exodus 34:6–7: God is compassionate, longsuffering, abounding in mercy.", "**Exodus 34:6**, **Joel 2:13**, and **2 Chronicles 33:12–13**."],
            ["v. 8 (Repentance for sinners)", "`οὐκ ἔθου μετάνοιαν δικαίοις… ἀλλ᾿ ἔθου μετάνοιαν ἐμοὶ τῷ ἁμαρτωλῷ`", "**Luke 5:32** (*not the righteous, but sinners to repentance*) & **1 Timothy 1:15**."],
            ["v. 11 (Knee of my heart)", "`καὶ νῦν κλίνω γόνυ καρδίας` — inward bowing inside iron chains.", "**2 Chronicles 33:11–19**, **Psalm 51:17**, and **Ephesians 3:14**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("prayer_of_manasseh_1")

    # 11. 3 MACCABEES 6
    p, d = load_ch("3_maccabees_6")
    clear_templates_in_chapter(d)
    upsert_hl(d, 18, {
        "phrase": "opened the gates of heaven, from which two angels, dreadful of form, came down",
        "type": "second_temple",
        "preview": "HEAVEN'S GATES OPENED & TWO RADIANT ANGELS DELIVERING THE CONDEMNED -> Echoes Daniel 6, 2 Maccabees 3:26, and Acts 12:7!",
        "hebrew": "שַׁעֲרֵי שָׁמַיִם (sha'arei shamayim — “gates of heaven”)",
        "lxx_greek": "ἠνέῳξεν τὰς οὐρανίους πύλας ἐξ ὧν δεδοξασμένοι δύο φοβεροειδεῖς ἄγγελοι κατέβησαν (“He opened the heavenly gates, from which two glorified, awe-inspiring angels descended”)",
        "nt_key": "Daniel 6:22; Matthew 3:16; Acts 12:7–11; Revelation 19:11",
        "note": "In Alexandria's hippodrome, elderly priest Eleazar prays invoking God's past deliverances—Pharaoh at the Red Sea, Sennacherib, the Three Youths in the furnace, Daniel in the lions' den, and Jonah in the sea-monster (vv. 4–8). Immediately **heaven opens** (`ἠνέῳξεν τὰς οὐρανίους πύλας`) and **two glorious angels** scatter Ptolemy IV's 500 drugged war elephants back onto the persecutors (v. 21)!",
        "confidence": "strong_echo",
        "exhibit_id": "3macc6_hippodrome_deliverance"
    })
    upsert_gloss(d, 18, {
        "phrase": "two angels, dreadful of form",
        "greek": "δεδοξασμένοι δύο φοβεροειδεῖς ἄγγελοι",
        "tag": "Rahlfs 3 Macc 6:18",
        "tip": "Notice the pairing of **two glorified angels** (`δεδοξασμένοι δύο… ἄγγελοι`)—matching **2 Maccabees 3:26** (Heliodorus stopped at the Temple) and the **two angels in dazzling apparel** at Christ's empty tomb (**Luke 24:4; Acts 1:10**)!"
    })
    upsert_exhibit(d, {
        "id": "3macc6_hippodrome_deliverance",
        "type": "table",
        "title": "3 Maccabees 6: Eleazar's Historical Creed & Angelic Deliverance in Alexandria",
        "subtitle": "How Alexandrian Jewish literature echoes Exodus, Daniel 3 & 6, Jonah, and New Testament angelophanies",
        "verses": [18, 20, 21],
        "columns": ["3 Maccabees 6 Feature", "Verified Rahlfs LXX Detail", "Canonical Parallel"],
        "rows": [
            ["Eleazar's Creed (vv. 4–8)", "Recites Red Sea, Sennacherib, Fiery Furnace, Lions' Den, and Jonah in the belly of the sea-monster.", "**Hebrews 11:29–34** (hall-of-faith rescue recital) & **Matthew 12:40** (Jonah sign)."],
            ["Heaven's Gates Opened (v. 18)", "`ἠνέῳξεν τὰς οὐρανίους πύλας` — two glorified angels descend, visible to all except the Jews.", "**Matthew 3:16**, **Luke 24:4**, **Acts 12:7**, and **Revelation 19:11**."],
            ["Elephants Turned Back (v. 21)", "The tyrant's own weapon destroys his troops, just like Haman's gallows.", "**Esther 7:10** & **2 Chronicles 20:22–23**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("3_maccabees_6")

    # 12. 4 MACCABEES 17 (hilasterion -> Romans 3:25!)
    p, d = load_ch("4_maccabees_17")
    clear_templates_in_chapter(d)
    upsert_hl(d, 22, {
        "phrase": "by the blood of those pious ones, and their propitiatory death",
        "type": "hebrews_9_trigger",
        "preview": "ELECTRIFYING PAULINE VOCABULARY LOCK: 'ἱλαστήριον' (PROPITIATION / MERCY-SEAT) THROUGH BLOOD -> THE EXACT GREEK TERM IN ROMANS 3:25!",
        "hebrew": "כַּפֹּרֶת (kapporet — “Yom Kippur Mercy Seat / Atoning Lid”, Lev 16:14–15)",
        "lxx_greek": "διὰ τοῦ αἵματος τῶν εὐσεβῶν ἐκείνων καὶ τοῦ ἱλαστηρίου τοῦ θανάτου αὐτῶν (“through the blood of those devout ones and the propitiatory/mercy-seat [hilastērion] offering of their death”)",
        "second_temple_bridge": "Outside Exodus/Leviticus (the golden Mercy Seat lid of the Ark), 4 Maccabees 17:22 is the ONLY surviving First-Century Greek Jewish text calling a human death 'hilastērion' (propitiation through blood) — proving Paul's exact vocabulary in Romans 3:25 was immediately intelligible to Greek-speaking synagogues!",
        "nt_key": "Leviticus 16:14–15; Isaiah 53:10; Romans 3:25; Hebrews 9:5; 1 John 2:2",
        "note": "This single verse (**4 Maccabees 17:22**) is famous among New Testament scholars! In the Septuagint Torah, **`ἱλαστήριον` (*hilastērion*)** denotes the **golden Mercy Seat** sprinkled with Yom Kippur blood (Leviticus 16; Hebrews 9:5). Here in 1st-century Diaspora Judaism, the author applies **`ἱλαστήριον`** + **`αἷμα` (blood)** + **`ἀντίψυχον` (life-for-life ransom, v. 21)** to sacrificial martyrdom—giving us the exact Greek conceptual bridge into **Romans 3:25**, where Paul reveals that **only the sinless Messiah's blood** is the true cosmic **`ἱλαστήριον`** that actually takes away the sin of the world!",
        "confidence": "locked",
        "exhibit_id": "4macc17_hilasterion_bridge"
    })
    upsert_gloss(d, 22, {
        "phrase": "propitiatory death",
        "greek": "διὰ τοῦ αἵματος… καὶ τοῦ ἱλαστηρίου τοῦ θανάτου",
        "hebrew": "כַּפֹּרֶת (Mercy Seat, Lev 16)",
        "tag": "Romans 3:25 Exact Word",
        "tip": "Verified Rahlfs LXX Greek **`ἱλαστήριον`** (*hilastērion*, Mercy Seat / propitiation)! Alongside `ἀντίψυχον` (*ransom*, v. 21), this proves 1st-century Greek-speaking Jews already understood *blood-propitiation* language—which Paul fulfills uniquely in Christ in **Romans 3:25**!"
    })
    upsert_exhibit(d, {
        "id": "4macc17_hilasterion_bridge",
        "type": "table",
        "title": "4 Maccabees 17:21–22 & Romans 3:25 — The Greek 'Hilasterion' (Propitiation) Bridge",
        "subtitle": "Tracing the Yom Kippur Mercy Seat word from Leviticus 16 through 1st-century Jewish Greek straight into Paul's Gospel",
        "verses": [20, 21, 22],
        "columns": ["Text", "Exact Greek / Hebrew Term", "Theological Shift"],
        "rows": [
            ["Leviticus 16:14–15 (LXX)", "`ἱλαστήριον` = Hebrew `כַּפֹּרֶת` (*kapporet*, Mercy Seat lid of the Ark).", "Annual blood sprinkled on the Mercy Seat covers Israel's covenant sin."],
            ["4 Maccabees 17:21–22 (1st c. AD)", "`ἀντίψυχον` (ransom) + `διὰ τοῦ αἵματος… καὶ τοῦ ἱλαστηρίου τοῦ θανάτου`", "Applies Yom Kippur *hilasterion* + blood directly to vicarious human death for Israel."],
            ["Romans 3:25 & Hebrews 9:5, 12", "God set forth Christ as **`ἱλαστήριον`** *through faith in His blood* (`ἐν τῷ αὐτοῦ αἵματι`).", "Paul fulfills what mortal martyrs could only shadow: the sinless Son's once-for-all blood satisfies divine justice for Jew and Gentile alike!"]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("4_maccabees_17")

    # 13. TESTAMENTS OF THE TWELVE PATRIARCHS (Ch. 3 Levi & Ch. 4 Judah)
    p, d = load_ch("testaments_of_the_twelve_patriarchs_3")
    clear_templates_in_chapter(d)
    upsert_hl(d, 122, {
        "phrase": "then will the Lord raise up to the priesthood a new Priest, to whom all the words of the Lord shall be revealed",
        "type": "second_temple",
        "preview": "TESTAMENT OF LEVI 18 ('A NEW PRIEST') -> Pre-NT Qumran/Second Temple expectation of a coming Messiah-Priest fulfilling Hebrews 7!",
        "hebrew": "כֹּהֵן חָדָשׁ (kohen chadash — “New Priest”, cf. Qumran Aramaic Levi 4Q213)",
        "lxx_greek": "ἐγερεῖ κύριος ἱερέα καινόν (“the Lord will raise up a new Priest”)",
        "second_temple_bridge": "Note textual honesty: fragments of Aramaic Levi were discovered at Qumran (pre-Christian!), while the surviving Greek Testaments also carry Christian editorial touches in some lines — making it a fascinating window into Jewish-Christian Messianic dialogue.",
        "nt_key": "Psalm 110:4; Hebrews 7:11–17; Hebrews 8:1–6; Matthew 3:16–17",
        "note": "In **Testament of Levi 18** (`vv. 122–131` here), the Levitical priesthood itself announces that it will give way to an eternal **New Priest** (`ἱερέα καινόν`) whose star rises like a king (`v. 123`), over whom **the heavens open with the Father's voice** (`v. 126`), who brings sin to an end (`v. 129`), and who **binds Beliar** (`v. 131`)—remarkably paralleling **Hebrews 7:11–17** (the Melchizedek priesthood replacing Levi's)!",
        "confidence": "locked",
        "exhibit_id": "t12p_levi_new_priest"
    })
    upsert_hl(d, 126, {
        "phrase": "The heavens shall be opened, and from the temple of glory shall the sanctification come upon Him with the Father's voice",
        "type": "second_temple",
        "preview": "HEAVENS OPENED + SPIRIT/SANCTIFICATION + THE FATHER'S VOICE -> Astonishing parallel to Jesus' Baptism at the Jordan (Matthew 3:16–17)!",
        "hebrew": "נִפְתְּחוּ הַשָּׁמַיִם (Ezek 1:1 — “the heavens were opened”)",
        "lxx_greek": "οἱ οὐρανοὶ ἀνοιγήσονται, καὶ ἐκ τοῦ ναοῦ τῆς δόξης ἥξει ἐπ᾿ αὐτὸν ἁγίασμα μετὰ φωνῆς πατρικῆς (“the heavens shall be opened, and from the temple of glory sanctification shall come upon Him with a Father's voice”)",
        "nt_key": "Isaiah 64:1; Ezekiel 1:1; Matthew 3:16–17; Mark 1:10–11; Luke 3:21–22",
        "note": "Read **v. 126** beside **Matthew 3:16–17**! Whether reflecting pre-Christian Jewish Messianic hope (grounded in Isaiah 11:2 & 64:1) or early Jewish-Christian transmission, all three signs of Jesus' Jordan baptism appear together: **(1) heavens torn open, (2) consecrating Spirit descending from God's glory, and (3) the Father's approving voice** (even compared to Abraham and Isaac on Mount Moriah — Genesis 22:2, *“your beloved son”*!).",
        "confidence": "locked",
        "exhibit_id": "t12p_levi_new_priest"
    })
    upsert_hl(d, 131, {
        "phrase": "Beliar shall be bound by Him, and He shall give power to His children to tread upon the evil spirits",
        "type": "second_temple",
        "preview": "BINDING BELIAR & TREADING ON EVIL SPIRITS -> Exact parallel to Luke 10:19 & Revelation 20:2!",
        "hebrew": "בְּלִיַּעַל (Belial/Beliar — “worthlessness / Lawless One”, 2 Cor 6:15)",
        "lxx_greek": "ὁ Βελιαρ δεθήσεται ὑπ᾿ αὐτοῦ, καὶ δώσει ἐξουσίαν τοῖς τέκνοις αὐτοῦ τοῦ πατεῖν ἐπὶ τὰ πονηρὰ πνεύματα (“Beliar shall be bound by Him, and He shall give authority to His children to tread upon the evil spirits”)",
        "nt_key": "Psalm 91:13; Luke 10:19; 2 Corinthians 6:15; Revelation 20:2",
        "note": "Compare word-for-word with **Luke 10:19** (*“Behold, I have given you authority to tread on serpents and scorpions, and over all the power of the enemy”*) and **Revelation 20:2** (binding Satan)—using **Beliar**, the exact Qumran name for Satan that Paul uses in **2 Corinthians 6:15** (*“What accord has Christ with Beliar?”*)!",
        "confidence": "locked",
        "exhibit_id": "t12p_levi_new_priest"
    })
    upsert_gloss(d, 131, {
        "phrase": "Beliar shall be bound by Him",
        "hebrew": "בְּלִיַּעַל (Qumran name for Satan)",
        "greek": "ὁ Βελιαρ δεθήσεται ὑπ᾿ αὐτοῦ",
        "tag": "2 Cor 6:15 & Luke 10:19",
        "tip": "**Beliar** (Hebrew *Belial*) is the Dead Sea Scrolls' signature title for Satan—and the exact spelling Paul uses in **2 Corinthians 6:15**! The next clause mirrors **Luke 10:19** (*giving authority to tread on evil spirits*)."
    })
    upsert_exhibit(d, {
        "id": "t12p_levi_new_priest",
        "type": "table",
        "title": "Testament of Levi 18 (Ch. 3:122–131): The Coming Priest-King, Baptism & Binding of Beliar",
        "subtitle": "Remarkable Messianic parallels between Testament of Levi, Qumran Aramaic Levi, the Gospels, Hebrews, and Revelation",
        "verses": [57, 122, 123, 126, 131],
        "columns": ["Testament of Levi Verse", "Messianic Feature", "New Testament Parallel"],
        "rows": [
            ["v. 57 & v. 122 (New Priest-King)", "A new Priest-King arises from Judah establishing a priesthood for all the Gentiles.", "**Psalm 110:4** & **Hebrews 7:11–17** (Christ from Judah holds an eternal priesthood)."],
            ["v. 123 (His Star shall arise)", "Messiah's star rises in heaven like a king (echoing Numbers 24:17).", "**Matthew 2:2** (*we saw His star*) & **Revelation 22:16** (*Bright Morning Star*)."],
            ["v. 126 (Heavens open + Father's voice)", "Heavens open, sanctification descends, and the Father's voice speaks (like Abraham over Isaac).", "**Matthew 3:16–17** & **Mark 1:10–11** (*You are My beloved Son*)."],
            ["v. 131 (Beliar bound + treading spirits)", "Beliar is bound and Messiah's children receive authority to tread on evil spirits.", "**Luke 10:19**, **2 Corinthians 6:15**, and **Revelation 20:2**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("testaments_of_the_twelve_patriarchs_3")

    p, d = load_ch("testaments_of_the_twelve_patriarchs_4")
    clear_templates_in_chapter(d)
    upsert_hl(d, 126, {
        "phrase": "a Star arise to you from Jacob in peace, and a Man shall rise from my seed, like the Sun of righteousness, walking with the sons of men in meekness and righteousness, and no sin shall be found in Him",
        "type": "second_temple",
        "preview": "TESTAMENT OF JUDAH 24: Star of Jacob (Num 24:17) + Sun of Righteousness (Mal 4:2) + Sinless Man (1 Pet 2:22)!",
        "hebrew": "דָּרַךְ כּוֹכָב מִיַּעֲקֹב (Num 24:17 — “a Star shall come out of Jacob”)",
        "lxx_greek": "ἀνατελεῖ ὑμῖν ἄστρον ἐξ Ιακωβ ἐν εἰρήνῃ… ὡς ἥλιος δικαιοσύνης… καὶ πᾶσα ἁμαρτία οὐχ εὑρεθήσεται ἐν αὐτῷ (“a star shall rise from Jacob… like the Sun of righteousness… and no sin shall be found in Him”)",
        "nt_key": "Numbers 24:17; Isaiah 11:1–2; Malachi 4:2; Matthew 2:2; 1 Peter 2:22; Revelation 22:16",
        "note": "In **Testament of Judah 24** (`vv. 126–129`), four Old Testament prophecies fuse into a single royal portrait: **Numbers 24:17** (*Star from Jacob*), **Malachi 4:2** (*Sun of Righteousness*), **Isaiah 11:1–10** (*Branch/Root bringing salvation to the Gentiles*, vv. 128–129), and **Isaiah 53:9** (*no sin found in Him* → **1 Peter 2:22**). Notice how v. 127 also echoes **heavens opening to pour out the Spirit from the Holy Father** (Acts 2:33)!",
        "confidence": "locked",
        "exhibit_id": "t12p_judah_star_branch"
    })
    upsert_hl(d, 128, {
        "phrase": "This is the Branch of God Most High, and this the Well-spring unto life for all flesh",
        "type": "prophetic_link",
        "preview": "THE BRANCH (Zech 3:8; Jer 23:5) + FOUNTAIN OF LIVING WATER FOR ALL FLESH (John 4:14; 7:37–38)!",
        "hebrew": "צֶמַח (Tsemach — “The Branch”, Zech 3:8; 6:12)",
        "lxx_greek": "οὗτος ὁ βλαστὸς θεοῦ ὑψίστου, καὶ αὕτη ἡ πηγὴ εἰς ζωὴν πάσης σαρκός (“This is the Branch of God Most High, and this the fountain unto life for all flesh”)",
        "nt_key": "Isaiah 11:1; Jeremiah 23:5; Zechariah 3:8; John 4:14; John 7:38; Revelation 21:6",
        "note": "Combines the royal Messianic title **Branch** (`צֶמַח`, Jeremiah 23:5; Zechariah 3:8) with **“Well-spring unto life for all flesh”** (`πηγὴ εἰς ζωὴν`)—directly echoing Jesus' promise in **John 4:14** (*“a spring of water welling up to eternal life”*) and **Revelation 21:6**!",
        "confidence": "locked",
        "exhibit_id": "t12p_judah_star_branch"
    })
    upsert_gloss(d, 128, {
        "phrase": "Well-spring unto life for all flesh",
        "greek": "πηγὴ εἰς ζωὴν πάσης σαρκός",
        "tag": "John 4:14 Echo",
        "tip": "Greek **`πηγὴ εἰς ζωήν`** (*fountain unto life*) mirrors Jesus' words to the Samaritan woman in **John 4:14** (`πηγὴ ὕδατος ἁλλομένου εἰς ζωὴν αἰώνιον`)—extending Messiah's living water to **all flesh** (Gentiles included, v. 129)!"
    })
    upsert_exhibit(d, {
        "id": "t12p_judah_star_branch",
        "type": "table",
        "title": "Testament of Judah 24 (Ch. 4:126–129): Star of Jacob, Branch & Fountain of Life",
        "subtitle": "How Testament of Judah fuses Numbers 24, Isaiah 11, Malachi 4, and Zechariah 3 into one Messianic vision",
        "verses": [126, 127, 128, 129],
        "columns": ["Verse", "OT Messianic Title Fused", "New Testament Fulfillment"],
        "rows": [
            ["v. 126 (Star & Sun)", "Numbers 24:17 (*Star from Jacob*) + Malachi 4:2 (*Sun of Righteousness*) + sinless Man.", "**Matthew 2:2**, **1 Peter 2:22**, and **Revelation 22:16**."],
            ["v. 127 (Heavens opened)", "Heavens open to pour out the Spirit of grace from the Holy Father.", "**Matthew 3:16–17** & **Acts 2:33** (Spirit poured out on sons in truth)."],
            ["vv. 128–129 (Branch & Sceptre)", "Isaiah 11:1–10 + Genesis 49:10 + Zechariah 3:8 — *fountain of life* saving Gentiles who call on the Lord.", "**John 4:14**, **Romans 10:13**, and **Romans 15:12**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("testaments_of_the_twelve_patriarchs_4")

    # 14. ASSUMPTION OF MOSES (Chs. 1, 9, 10 -> Jude 1:9!)
    p, d = load_ch("assumption_of_moses_1")
    clear_templates_in_chapter(d)
    upsert_hl(d, 5, {
        "phrase": "He prepared me before the foundation of the world, that I should be the mediator of His covenant",
        "type": "second_temple",
        "preview": "MOSES AS 'MEDIATOR OF HIS COVENANT' -> Direct background to Galatians 3:19 & Hebrews 8:6 (Jesus as Mediator of a BETTER Covenant)!",
        "hebrew": "בְּרִית (berit — “covenant”)",
        "lxx_greek": "μεσίτης διαθήκης (Latin: arbiter testamenti illius — “mediator of His covenant”)",
        "second_temple_bridge": "Notice how Galatians 3:19 ('ordained through angels by the hand of a mediator') and Hebrews 8:6 ('Mediator of a better covenant') draw directly on this exact Second Temple title for Moses!",
        "nt_key": "Galatians 3:19; 1 Timothy 2:5; Hebrews 8:6; Hebrews 9:15; Hebrews 12:24",
        "note": "In **Assumption (Testament) of Moses 1:5**, Moses tells Joshua he was appointed **“mediator of His covenant”** (*arbiter testamenti*). The book of Hebrews picks up that exact high Second Temple view of Moses—honoring him as faithful servant in God's house (Hebrews 3:5), then revealing **Jesus** as the infinitely greater **Mediator of a better covenant** (Hebrews 8:6; 12:24)!",
        "confidence": "locked",
        "exhibit_id": "asmos_jude9_michael"
    })
    upsert_hl(d, 8, {
        "phrase": "anoint them with oil of cedar and put them away in earthen vessels",
        "type": "second_temple",
        "preview": "PRESERVING SCROLLS IN EARTHENWARE JARS -> LITERALLY HOW THE DEAD SEA SCROLLS SURVIVED 2,000 YEARS AT QUMRAN!",
        "hebrew": "כְּלִי־חָרֶשׂ (Jer 32:14 — “earthenware jar”)",
        "lxx_greek": "ἐν ἀγγείῳ ὀστρακίνῳ (“in an earthen vessel”)",
        "nt_key": "Jeremiah 32:14; 2 Corinthians 4:7",
        "note": "Just like **Jeremiah 32:14** (*“put these deeds in an earthenware vessel that they may last a long time”*), Moses instructs Joshua to coat scrolls in cedar oil and seal them in **clay jars**—the exact archaeological preservation technique used by the Qumran community that kept the **Dead Sea Scrolls** intact until 1947!",
        "confidence": "locked",
        "exhibit_id": "asmos_jude9_michael"
    })
    upsert_gloss(d, 8, {
        "phrase": "put them away in earthen vessels",
        "hebrew": "כְּלִי־חָרֶשׂ (Jer 32:14)",
        "tag": "Dead Sea Scrolls Method",
        "tip": "Cedar-oil treatment + sealed clay jars (`Jeremiah 32:14`) was the exact ancient archival method that preserved the **Qumran Dead Sea Scrolls** for 2,000 years—and inspires Paul's metaphor in **2 Corinthians 4:7** (*“treasure in earthen vessels”*)!"
    })
    upsert_exhibit(d, {
        "id": "asmos_jude9_michael",
        "type": "table",
        "title": "Assumption of Moses & Jude 9: The Lost Ending Behind Archangel Michael's Dispute",
        "subtitle": "How this 1st-century AD Jewish testament illuminates Jude 1:9, Galatians 3:19, Hebrews 8:6, and the Qumran jar method",
        "verses": [5, 8],
        "columns": ["Feature / Passage", "Textual & Historical Fact", "New Testament Link"],
        "rows": [
            ["Lost Ending -> **Jude 1:9**", "The sole surviving 6th-c. Latin manuscript breaks off mid-sentence at ch. 12. Early Fathers (Clement of Alexandria, Origen, Gelasius) report that the missing ending narrated **Archangel Michael disputing with the Devil over Moses' body**!", "Directly explains **Jude 1:9** (*“When the archangel Michael, contending with the devil, disputed about the body of Moses… he said, ‘The Lord rebuke you!’”* — echoing **Zechariah 3:2**)."],
            ["Mediator of the Covenant (1:5)", "Calls Moses *mediator of His covenant* (`arbiter testamenti`).", "**Galatians 3:19** & **Hebrews 8:6** (Jesus is Mediator of a *better* covenant)."],
            ["Cedar Oil & Clay Jars (1:8)", "Scrolls preserved in sealed earthenware vessels.", "**Jeremiah 32:14**, Qumran Dead Sea Scrolls jars, and **2 Corinthians 4:7**."],
            ["Kingdom Appearing & Angel Avenging (10:1–2)", "God's Kingdom appears across all creation, the devil has an end, and the heavenly Angel's hands are filled to avenge His people.", "**Daniel 12:1**, **Revelation 12:7–12**, and **Revelation 20:10**."]
        ]
    }, prepend=True)
    save_ch(p, d); touched.append("assumption_of_moses_1")

    p, d = load_ch("assumption_of_moses_10")
    clear_templates_in_chapter(d)
    upsert_hl(d, 1, {
        "phrase": "His kingdom shall appear throughout all His creation",
        "type": "prophetic_link",
        "preview": "GOD'S KINGDOM APPEARING + THE END OF SATAN -> Bridges Daniel 7 & 12 straight to Revelation 11:15 & 12:7–12!",
        "hebrew": "מַלְכוּת אֱלֹהִים (malkhut Elohim — “Kingdom of God”)",
        "lxx_greek": "βασιλεία τοῦ θεοῦ (Luke 19:11; Rev 11:15 — “Kingdom of God”)",
        "nt_key": "Daniel 7:14; Daniel 12:1; Luke 19:11; Revelation 11:15; Revelation 12:7–10",
        "note": "In **Assumption of Moses 10:1–10**, the climax of history arrives when **God's Kingdom appears over all creation**, Satan is terminated (*“then Satan shall be no more”*), and the heavenly chief messenger (Michael, cf. Daniel 12:1) is consecrated to avenge Israel's martyrs—providing the exact 1st-century apocalyptic backdrop behind **Luke 19:11** (*“they supposed the kingdom of God was to appear immediately”*) and **Revelation 11:15 / 12:7–10**!",
        "confidence": "locked"
    })
    save_ch(p, d); touched.append("assumption_of_moses_10")

    return touched


if __name__ == "__main__":
    t1 = apply_pack1()
    t2 = apply_pack2()
    print(f"Pack 1 updated {len(t1)} chapters: {t1}")
    print(f"Pack 2 updated {len(t2)} chapters: {t2}")
