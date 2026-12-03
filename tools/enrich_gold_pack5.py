#!/usr/bin/env python3
"""
EMMAUS Gold Pack 5:
  1. Add bespoke Study Exhibits to the last 10 exhibit-less canonical chapters (100% canonical exhibit coverage).
  2. Add lexicon-verified inline glosses to the last 15 gloss-less canonical chapters (100% canonical gloss coverage).
  3. Add 3rd high-value Decoder highlight to the 9 thin NT chapters (<3 highlights).
  4. Expand Dead Sea Scrolls (dss_witness) cards across 9 flagship prophetic / NT chapters.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH_DIR = os.path.join(ROOT, 'chapters')


def load_ch(cid):
    with open(os.path.join(CH_DIR, f'{cid}.json'), encoding='utf-8') as f:
        return json.load(f)


def save_ch(cid, data):
    with open(os.path.join(CH_DIR, f'{cid}.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def find_verse(data, vnum):
    for v in data['verses']:
        if int(v['verse']) == vnum:
            return v
    raise KeyError(f'Verse {vnum} not found in {data["book"]} {data["chapter"]}')


# ---------------------------------------------------------------------------
# 1. TEN FLAGSHIP STUDY EXHIBITS (100% canonical chapter exhibit coverage)
# ---------------------------------------------------------------------------
EXHIBITS = {
    'luke_24': {
        'id': 'luke24_emmaus_method',
        'type': 'table',
        'title': 'Luke 24 — The Road to Emmaus: Messiah’s Own Bible-Decoder Blueprint',
        'subtitle': 'Every movement of Luke 24 demonstrates how Moses, the Prophets, and the Psalms lock into Christ’s death, third-day resurrection, and mission to the nations.',
        'verses': [16, 21, 27, 36, 44, 46],
        'columns': ['Luke 24 Moment', 'OT / LXX Foundation', 'Apostolic Key Unlocked'],
        'rows': [
          ['Holden eyes on the road (v. 16)', 'Isaiah 6:9–10; 29:10; Deut 29:4', 'Spiritual sight opens only when the risen Lord unveils the text (v. 31, 45)'],
          ['“Today is the third day” (v. 21)', 'Hosea 6:2; Jonah 1:17 [LXX 2:1]', 'Resurrection timing embedded in Torah & Prophets (1 Cor 15:4)'],
          ['Moses & all the Prophets (v. 27)', 'Gen 3:15; Deut 18:15; Isa 53; Ps 22', 'Whole-Bible Christocentric method — zero Marcionite split'],
          ['“Peace be unto you” (v. 36)', 'Jeremiah 28:9 [LXX 35:9]; Ezek 37:26', 'Risen Peace-Prophet inaugurating the everlasting covenant of peace (Eph 2:14)'],
          ['Law, Prophets & Psalms (v. 44)', 'Tripartite Tanakh (Torah · Nevi’im · Ketuvim)', 'Canon verified by Jesus Himself; every prophecy “must be fulfilled”'],
          ['Suffer & rise the third day (v. 46)', 'Isa 53:5–12; Ps 16:10; Isa 49:6', 'Repentance & forgiveness preached from Jerusalem to all nations (v. 47)']
        ]
    },
    'job_3': {
        'id': 'job3_lament_leviathan',
        'type': 'table',
        'title': 'Job 3 — Darkness, Leviathan, and the Hedge of God’s Providence',
        'subtitle': 'Job’s raw lament introduces cosmic chaos imagery (Leviathan / darkness) that later Scripture turns into Christ’s triumph over death.',
        'verses': [4, 8, 10, 21, 23, 24],
        'columns': ['Job 3 Motif', 'LXX / Hebrew Witness', 'Canonical Echo & Resolution'],
        'rows': [
          ['“Let that night be darkness” (v. 4)', 'Un-creation reversal of Genesis 1:3–5', 'Answered by John 1:5 — Light shining in darkness that cannot overcome it'],
          ['“Attack the great whale” (v. 8)', 'LXX τὸ μέγα κῆτος (MT Leviathan, לִוְיָתָן)', 'Same chaos-dragon vocabulary as Isa 27:1, Jonah 2:1 & Rev 12:9'],
          ['“Hedged him in” (v. 23)', 'Satan’s protective hedge (Job 1:10) felt as a prison', 'Reveals how divine boundaries guard even when unseen (2 Cor 12:9)'],
          ['“Desire death, obtain it not” (v. 21)', 'Exact anguish wording lifted into Revelation 9:6', 'Eschatological judgment contrasts with the hope of Job 19:25–27']
        ]
    },
    'psalm_2': {
        'id': 'psalm2_coronation_charter',
        'type': 'table',
        'title': 'Psalm 2 — The Coronation Charter of the Anointed Son',
        'subtitle': 'One of the most frequently quoted Psalms in the New Testament, uniting Messiah’s Sonship, resurrection vindication, and iron-scepter reign.',
        'verses': [2, 3, 7, 9, 12],
        'columns': ['Psalm 2 Verse', 'LXX / MT Feature', 'New Testament Fulfillment'],
        'rows': [
          ['“Against the Lord & His Christ” (v. 2)', 'LXX κατὰ τοῦ χριστοῦ αὐτοῦ (MT מְשִׁיחוֹ)', 'Quoted verbatim in Acts 4:25–27 of Herod, Pilate & Gentiles; Rev 11:15'],
          ['“Cast away their yoke” (v. 3)', 'LXX ζυγόν (yoke) vs. MT “cords” (עֲבֹתֵימוֹ)', 'Inverted by Jesus’s gentle yoke (Matt 11:29–30) & Jer 28 yoke typology'],
          ['“Thou art My Son, today…” (v. 7)', 'Verbatim LXX υἱός μου εἶ σύ', 'Acts 13:33 (resurrection); Hebrews 1:5 & 5:5 (eternal Son & Priest)'],
          ['“Rule them with a rod of iron” (v. 9)', 'LXX ποιμανεῖς (shepherd/rule) vs. MT “break”', 'Verbatim LXX in Revelation 2:27, 12:5 & 19:15 (ῥάβδῳ σιδηρᾷ)'],
          ['“Blessed are all who trust in Him” (v. 12)', 'MT “Kiss the Son” (נַשְּׁקוּ־בַר) / LXX “lay hold of instruction”', 'Refuge in the Son before His wrath is kindled (John 3:36; Rev 6:16–17)']
        ]
    },
    'psalm_90': {
        'id': 'psalm90_thousand_year_clock',
        'type': 'table',
        'title': 'Psalm 90 (LXX 89) — Moses’s Prayer & the Thousand-Year Day Key',
        'subtitle': 'The oldest Psalm in the Psalter pairs human frailty with God’s eternal macro-clock and morning mercy.',
        'verses': [3, 4, 6, 13, 14],
        'columns': ['Psalm 90 Verse', 'Hebrew / LXX Signal', 'Apostolic Application'],
        'rows': [
          ['“A thousand years… as yesterday” (v. 4)', 'LXX χίλια ἔτη ὡς ἡ ἡμέρα ἡ ἐχθές', '2 Peter 3:8 macro-clock key framing God’s patience toward the Day of the Lord'],
          ['“In the morning let it flower, pass away” (v. 6)', 'Grass/flower fragility motif (cf. Isa 40:6–8)', 'James 1:10–11 & 1 Peter 1:24 — mortal glory fades, God’s Word abides'],
          ['“Return, O Lord, how long?” (v. 13)', 'Watchman cry (ἕως πότε, cf. Rev 6:10)', 'Answered by the “morning” satisfaction of resurrection mercy (v. 14)']
        ]
    },
    'psalm_102': {
        'id': 'psalm102_zion_creator',
        'type': 'table',
        'title': 'Psalm 102 (LXX 101) — The Set Time for Zion & the Unchanging Creator',
        'subtitle': 'Links Israel’s appointed restoration (vv. 13–18) directly to the eternal Creator whom Hebrews 1:10–12 identifies as Jesus Christ.',
        'verses': [13, 16, 18, 20, 25, 26],
        'columns': ['Psalm 102 Verse', 'LXX / MT Reading', 'New Testament Lock'],
        'rows': [
          ['“Set time to favor Sion” (v. 13)', 'LXX καιρός (appointed season, MT מוֹעֵד)', 'Luke 19:44; 21:24 & Romans 11:25–26 — God’s calendar for Jerusalem'],
          ['“Build up Sion… appear in glory” (v. 16)', 'LXX ὀφθήσεται ἐν τῇ δόξῃ αὐτοῦ', 'Titus 2:13 & Hebrews 9:28 — the glorious appearing (ἐπιφάνεια) of Messiah'],
          ['“People that shall be created” (v. 18)', 'LXX λαὸς ὁ κτιζόμενος', 'Ephesians 2:15 — one new humanity created (κτίσῃ) in Christ'],
          ['“Laid the foundations… fold like a vesture” (vv. 25–26)', 'Verbatim LXX Ps 101:26–28', 'Hebrews 1:10–12 quotes this YHWH-Creator hymn verbatim of the Son']
        ]
    },
    'isaiah_34': {
        'id': 'isaiah34_sky_scroll',
        'type': 'table',
        'title': 'Isaiah 34 — The Rolled-Up Sky Scroll & Day of Recompense',
        'subtitle': 'Supplies the exact apocalyptic vocabulary John lifts directly into the 6th Seal and the fall of Babylon in Revelation.',
        'verses': [4, 6, 8, 10, 11, 14],
        'columns': ['Isaiah 34 Image', 'LXX Greek Anchor', 'Revelation Parallel'],
        'rows': [
          ['Sky rolled up like a scroll; stars fall (v. 4)', 'ἑλιγήσεται ὁ οὐρανὸς ὡς βιβλίον', 'Revelation 6:13–14 (6th Seal verbatim LXX parallel); Matt 24:29'],
          ['Great slaughter / sacrifice in Bozrah (v. 6)', 'θυσία τῷ κυρίῳ ἐν Βοσορ', 'Isaiah 63:1–3 & Revelation 19:13–18 (Great Supper of God)'],
          ['Smoke ascending forever (v. 10)', 'ἀναβήσεται ὁ καπνὸς αὐτῆς εἰς τὸν αἰῶνα', 'Revelation 14:11 & 19:3 — perpetual memorial of Babylon’s fall'],
          ['Haunt of wild beasts & demons (vv. 11–14)', 'LXX δαιμόνια / ὀνοκένταυροι (desert spirits)', 'Revelation 18:2 — fallen Babylon becomes a haunt of every unclean spirit']
        ]
    },
    'ezekiel_34': {
        'id': 'ezekiel34_one_shepherd',
        'type': 'table',
        'title': 'Ezekiel 34 — YHWH Himself as Shepherd & “My Servant David”',
        'subtitle': 'Exposes predatory shepherds and promises that God Himself will search out His scattered flock and set One Shepherd over them.',
        'verses': [4, 11, 17, 23, 27, 31],
        'columns': ['Ezekiel 34 Promise', 'Covenant Significance', 'Gospel Fulfillment'],
        'rows': [
          ['Scattered sheep with no shepherd (vv. 4–6)', 'Indictment of Israel’s self-serving leaders', 'Matthew 9:36 — Jesus moved with compassion on shepherdless crowds'],
          ['“I Myself will seek out My sheep” (vv. 11–16)', 'YHWH personally comes to rescue the lost', 'Luke 15:4–7 & Luke 19:10 (“seek and to save that which was lost”)'],
          ['“Distinguish between sheep and goats” (v. 17)', 'Courtroom separation within the flock', 'Matthew 25:32–33 — Son of Man separating sheep from goats'],
          ['“One Shepherd… My servant David” (vv. 23–24)', 'Messianic Son of David unified with YHWH’s own care', 'John 10:11, 16 (“I am the good shepherd… one flock, one shepherd”)']
        ]
    },
    'ezekiel_37': {
        'id': 'ezekiel37_bones_two_sticks',
        'type': 'table',
        'title': 'Ezekiel 37 — Resurrection Breath & Two Sticks Made One',
        'subtitle': 'Pairs Israel’s national and bodily resurrection (vv. 1–14) with the reunification of Judah and Ephraim under an everlasting Covenant of Peace (vv. 15–28).',
        'verses': [10, 11, 12, 22, 24, 26],
        'columns': ['Ezekiel 37 Movement', 'LXX / Hebrew Key', 'New Testament Echo'],
        'rows': [
          ['Breath enters slain; stand on feet (v. 10)', 'LXX εἰσῆλθεν εἰς αὐτοὺς τὸ πνεῦμα καὶ ἔζησαν', 'Revelation 11:11 — Breath of life enters the Two Witnesses verbatim'],
          ['“I will open your tombs” (v. 12)', 'LXX ἀνοίγω ὑμῶν τὰ μνήματα', 'Matthew 27:52 & John 5:28–29 (all in the tombs hear His voice)'],
          ['Two sticks made one nation (vv. 19–22)', 'Judah + Joseph united under King David', 'John 10:16 & Ephesians 2:14 (“made both one”)'],
          ['Everlasting Covenant of Peace & Sanctuary (vv. 26–28)', 'LXX διαθήκην εἰρήνης · ἡ κατασκήνωσίς μου', '2 Corinthians 6:16 & Revelation 21:3 (“tabernacle of God with men”)']
        ]
    },
    'ezekiel_38': {
        'id': 'ezekiel38_gog_magog',
        'type': 'table',
        'title': 'Ezekiel 38 — Gog of Magog, the Unwalled Land & Cosmic Shaking',
        'subtitle': 'Sets the prophetic template of a northern coalition invading restored Israel “at the end of years,” shattered directly by God’s earthquake and fire.',
        'verses': [2, 8, 11, 17, 19, 22],
        'columns': ['Ezekiel 38 Feature', 'Textual Note (LXX / MT)', 'Canonical Parallel'],
        'rows': [
          ['Gog, land of Magog, Rhos/chief prince (v. 2)', 'LXX ἄρχοντα Ῥώς vs. MT “chief prince” (נְשִׂיא רֹאשׁ)', 'Revelation 20:8 lifts “Gog and Magog” for the final post-millennial revolt'],
          ['Restored to unwalled land at end of years (vv. 8, 11)', 'People regathered from the nations onto Israel’s mountains', 'Zechariah 2:4–5 (unwalled Jerusalem guarded by a wall of fire)'],
          ['Great shaking & hailstones/fire/brimstone (vv. 19–22)', 'LXX σεισμὸς μέγας + λίθοις χαλάζης', 'Revelation 16:18–21 (7th Bowl great earthquake & talent-weight hail)']
        ]
    },
    'daniel_4': {
        'id': 'daniel4_watchers_kingdom',
        'type': 'table',
        'title': 'Daniel 4 — The Watchers’ Decree, Seven Times & Babylon’s Humbled Pride',
        'subtitle': 'Nebuchadnezzar’s own royal testimony declares that the Most High rules every earthly empire — introducing the “Watchers” motif and the boast Paul flips onto Christ.',
        'verses': [12, 13, 15, 16, 30, 35],
        'columns': ['Daniel 4 Detail', 'Aramaic / LXX Witness', 'NT & Second Temple Echo'],
        'rows': [
          ['Birds lodging in the cosmic tree (v. 12)', 'World-empire canopy shading the nations', 'Matthew 13:32 — Jesus contrasts Nebuchadnezzar’s pride-tree with the humble Mustard Seed'],
          ['“A Watcher and a Holy One” (v. 13)', 'Aram. עִיר וְקַדִּישׁ (ir ve-qaddish) / LXX ἄγγελος / εἴρ', 'Heavenly council decree (expanded extensively in 1 Enoch 1–36; CD 2:18)'],
          ['“Is not this great Babylon… by the might of my power?” (v. 30)', 'LXX ἐν τῷ κράτει τῆς ἰσχύος μου', 'Paul hijacks this exact 5-word Greek boast and assigns it to Christ in Ephesians 6:10!'],
          ['“His dominion is an everlasting dominion” (vv. 34–35)', 'Gentile emperor confesses Israel’s God', 'Revelation 11:15 — earthly kingdoms become the Kingdom of our Lord and His Christ']
        ]
    }
}

# ---------------------------------------------------------------------------
# 2. INLINE GLOSSES FOR ALL 15 GLOSS-LESS CANONICAL CHAPTERS
# ---------------------------------------------------------------------------
GLOSSES = {
    'genesis_9': [
        (4, 'flesh with blood of life ye shall not eat', 'κρέας ἐν αἵματι ψυχῆς οὐ φάγεσθε', 'Noahic Blood Law',
         'Basis of the Jerusalem Council’s Gentile decree in **Acts 15:20, 29** (“abstain from blood”), grounding the sanctity of life before Sinai.'),
        (6, 'in the image of God I made man', 'ἐν εἰκόνι Θεοῦ ἐποίησα τὸν ἄνθρωπον', 'Imago Dei',
         'Restates Genesis 1:27 after the Flood — every human life bears God’s image (`εἰκών`), echoed in **James 3:9**.'),
        (13, 'I set my bow in the cloud', 'Τὸ τόξον μου τίθημι ἐν τῇ νεφέλῃ', 'Throne Rainbow',
         'Hebrew `קֶשֶׁת` (*war-bow* hung upward in peace); reappears as the emerald rainbow encircling God’s throne in **Ezekiel 1:28** & **Revelation 4:3**.')
    ],
    'genesis_12': [
        (1, 'Go forth out of thy land', 'ἔξελθε ἐκ τῆς γῆς σου', 'Hebrew Lekh-Lekha',
         'Hebrew `לֶךְ־לְךָ` (*“go for yourself”*), quoted verbatim in Stephen’s speech (**Acts 7:3**) and unpacked as pilgrim faith in **Hebrews 11:8**.'),
        (3, 'in thee shall all the tribes of the earth be blessed', 'ἐνευλογηθήσονται ἐν σοὶ πᾶσαι αἱ φυλαὶ τῆς γῆς', 'Gospel Preached Beforehand',
         'Paul calls this exact LXX sentence “the Gospel preached beforehand to Abraham” (**Galatians 3:8**; cf. **Acts 3:25**).')
    ],
    'genesis_28': [
        (3, 'thou shalt become gatherings of nations', 'ἔσῃ εἰς συναγωγὰς ἐθνῶν', 'LXX Synagogas',
         'LXX renders Hebrew `קְהַל עַמִּים` (*company of peoples*) as **`συναγωγὰς ἐθνῶν`** (“assemblies/synagogues of nations”) — a stunning multi-ethnic covenant seed.'),
        (12, 'the angels of God ascended and descended on it', 'οἱ ἄγγελοι τοῦ θεοῦ ἀνέβαινον καὶ κατέβαινον ἐπʼ αὐτῇ', 'John 1:51 Stairway',
         'Jesus applies this exact LXX clause directly to Himself in **John 1:51**: *“angels of God ascending and descending upon the Son of Man.”*')
    ],
    'matthew_24': [
        (8, 'the beginning of sorrows', 'ἀρχὴ ὠδίνων', 'Birth Pangs',
         'Greek `ὠδίνων` (*labor pains*, not mere sadness) — exact LXX birth-pang idiom of **Isaiah 13:8**, **26:17**, **Micah 4:9–10**, and **1 Thessalonians 5:3**.'),
        (15, 'the abomination of desolation', 'τὸ βδέλυγμα τῆς ἐρημώσεως', 'Daniel 9 / 11 / 12 Key',
         'Verbatim LXX/Theodotion phrase from **Daniel 9:27**, **11:31**, and **12:11** — Jesus explicitly directs readers back to Daniel (“whoso readeth, let him understand”).')
    ],
    'luke_24': [
        (16, 'their eyes were holden', 'οἱ ὀφθαλμοὶ αὐτῶν ἐκρατοῦντο', 'Divine Veiling',
         'Imperfect passive `ἐκρατοῦντο` (*were being kept/restrained*) — God deliberately held back recognition until Jesus opened the Scriptures (v. 27) and broke bread (v. 31).'),
        (27, 'expounded unto them in all the scriptures', 'διηρμήνευεν αὐτοῖς ἐν πάσαις ταῖς γραφαῖς', 'Hermeneutics',
         'Greek `διερμηνεύω` (root of *hermeneutics* — “to translate / decode thoroughly”): the Emmaus method reads every part of Moses and the Prophets toward Christ.'),
        (44, 'in the law of Moses, and in the prophets, and in the psalms', 'ἐν τῷ νόμῳ Μωσέως καὶ προφήταις καὶ ψαλμοῖς', 'Threefold Canon',
         'First-century confirmation of the complete three-part Hebrew Bible (*Torah, Prophets, Writings/Psalms*), all testifying to Messiah.')
    ],
    'john_1': [
        (1, 'In the beginning was the Word', 'Ἐν ἀρχῇ ἦν ὁ λόγος', 'Genesis 1:1 Echo',
         'Opens with the exact first two Greek words of **LXX Genesis 1:1** (`Ἐν ἀρχῇ`), pairing imperfect **`ἦν`** (*was already eternally existing*) with **`Λόγος`** (Psalm 33:6; Targum *Memra*).'),
        (5, 'the darkness comprehended it not', 'ἡ σκοτία αὐτὸ οὐ κατέλαβεν', 'Double Edge Verb',
         'Greek `καταλαμβάνω` carries a purposeful double meaning: darkness neither **understood** the Light nor **overtook/extinguished** it.')
    ],
    'john_2': [
        (1, 'And the third day there was a marriage', 'τῇ ἡμέρᾳ τῇ τρίτῃ γάμος ἐγένετο', 'Sinai / Resurrection Clock',
         'Third-day covenant sign echoing Sinai’s third-day theophany (**Exodus 19:11, 16**), **Hosea 6:2**, and the coming Wedding Supper of the Lamb (**Revelation 19:7–9**).'),
        (10, 'thou hast kept the good wine until now', 'σὺ τετήρηκας τὸν καλὸν οἶνον ἕως ἄρτι', 'Messianic Banquet',
         'Echoes the overflowing Messianic wine promised in **Isaiah 25:6**, **Genesis 49:11**, and **Amos 9:13–14** — Christ’s new covenant surpasses ceremonial stone jars (v. 6).')
    ],
    'romans_11': [
        (1, 'Hath God cast away his people? God forbid', 'μὴ ἀπώσατο ὁ Θεὸς τὸν λαὸν αὐτοῦ; Μὴ γένοιτο', 'Verbatim LXX Ps 93:14',
         'Lifts the exact verb `ἀπώσατο` from **LXX Psalm 93:14 [MT 94:14]** (*“the Lord will not cast off His people”*) & **1 Samuel 12:22**, shutting down Replacement Theology permanently.'),
        (5, 'a remnant according to the election of grace', 'λεῖμμα κατ᾿ ἐκλογὴν χάριτος', 'Isaiah Remnant',
         'Greek `λεῖμμα` (*surviving remnant*, cf. **LXX Isaiah 10:22**; **1 Kings 19:18**): Israel’s faithful core is preserved purely by divine grace, never merit.')
    ],
    '1_corinthians_3': [
        (11, 'other foundation can no man lay', 'Θεμέλιον ἄλλον οὐδεὶς δύναται θεῖναι', 'Isaiah 28:16 Cornerstone',
         'Echoes **LXX Isaiah 28:16** (*“I lay for the foundations [θεμέλια] of Zion a precious cornerstone”*): Christ alone is the Temple’s bedrock.'),
        (13, 'the fire shall try every man’s work', 'τὸ πῦρ δοκιμάσει', 'Refiner’s Assay',
         'Greek `δοκιμάζω` (*assay/test metal in fire*, **LXX Zechariah 13:9**; **Malachi 3:2–3**; **Jeremiah 6:27**): tests the durability of a believer’s ministry, not their justification (v. 15).')
    ],
    'ephesians_2': [
        (12, 'aliens from the commonwealth of Israel', 'ἀπηλλοτριωμένοι τῆς πολιτείας τοῦ Ἰσραήλ', 'Politeia Anchor',
         'Greek `πολιτεία` (*citizenship / commonwealth*, cf. **2 Maccabees 4:11**; **3 Maccabees 3:21**): Gentiles are grafted *into* Israel’s covenant commonwealth (v. 19 `συμπολῖται`), never replacing Israel.'),
        (14, 'For he is our peace, who hath made both one', 'Αὐτὸς γάρ ἐστιν ἡ εἰρήνη ἡμῶν, ὁ ποιήσας τὰ ἀμφότερα ἕν', 'Ezekiel 37 & Jer 28:9',
         'Unites the Peace-Prophet of **Jeremiah 28:9** and the Two-Sticks “covenant of peace” of **Ezekiel 37:22–26** in Christ’s flesh.')
    ],
    'hebrews_9': [
        (7, 'not without blood, which he offered', 'οὐ χωρὶς αἵματος, ὃ προσφέρει', 'Yom Kippur Type',
         'Points directly to **Leviticus 16:14–16**: the annual Day of Atonement entry with animal blood foreshadowed Christ’s once-for-all heavenly entry with His own blood (v. 12).'),
        (16, 'where a testament is, there must also of necessity be the death of the testator', 'Ὅπου γὰρ διαθήκη, θάνατον ἀνάγκη φέρεσθαι τοῦ διαθεμένου', 'Diatheke Double Lock',
         'Greek `διαθήκη` (the LXX word for Hebrew *berit* “covenant”) also meant *last will and testament* in Koine law — Christ’s death activates both the covenant sacrifice and the inheritance.')
    ],
    'revelation_6': [
        (2, 'behold a white horse: and he that sat on him had a bow', 'ἵππος λευκός, καὶ ὁ καθήμενος ἐπ᾿ αὐτῷ ἔχων τόξον', 'Zechariah 1 & 6 Patrol',
         'Echoes **Zechariah 1:8** and **6:1–8** (colored horses patrolling the earth), wearing a victor’s `στέφανος` (wreath-crown) rather than Christ’s many royal `διαδήματα` (**Revelation 19:12**).'),
        (6, 'A measure of wheat for a penny', 'Χοῖνιξ σίτου δηναρίου', 'Siege Rationing',
         'A `χοῖνιξ` (~1 quart, one day’s survival ration) costing a full day’s wage (`δηνάριον`) — echoing the weighed famine-bread of **Ezekiel 4:10, 16** and **Leviticus 26:26**.')
    ],
    'revelation_7': [
        (3, 'till we have sealed the servants of our God', 'ἄχρις οὗ σφραγίσωμεν τοὺς δούλους τοῦ Θεοῦ ἡμῶν', 'Ezekiel 9:4 Mark',
         'Direct typological echo of **Ezekiel 9:4–6**, where the linen-clad angel marks the foreheads of the faithful in Jerusalem before judgment falls.'),
        (4, 'an hundred and forty and four thousand', 'ρμδ΄ χιλιάδες', 'Twelve-Tribe Symmetry',
         'Explicitly enumerated tribe-by-tribe from the sons of Israel (`12 × 12,000`), paired immediately with the uncountable multinational multitude of **v. 9** — preserving both Israel and the nations.')
    ],
    'revelation_11': [
        (2, 'tread under foot forty and two months', 'πατήσουσι μῆνας τεσσαράκοντα δύο', 'Daniel Half-Week',
         '42 months = 1,260 days (v. 3) = “a time, times, and half a time” (**Daniel 7:25**; **12:7**), echoing Jesus’s *“Jerusalem trodden down of the Gentiles”* (**Luke 21:24**).'),
        (6, 'power to shut heaven, that it rain not', 'ἐξουσίαν κλεῖσαι τὸν οὐρανόν', 'Elijah & Moses Mandate',
         'Pairs **Elijah’s** 3½-year drought (**1 Kings 17:1**; **James 5:17**) with **Moses’s** water-to-blood plagues (**Exodus 7:17–20**) — the two prophets who stood with Jesus at the Transfiguration (**Luke 9:30**).')
    ],
    'revelation_17': [
        (1, 'sitteth upon many waters', 'τῆς καθημένης ἐπὶ τῶν ὑδάτων τῶν πολλῶν', 'Verbatim LXX Jer 28:13',
         'Lifts **LXX Jeremiah 28:13 [MT 51:13]** (`ἐφʼ ὕδασι πολλοῖς`, ancient Babylon on the Euphrates) and decodes the waters in **v. 15** as *“peoples, multitudes, nations, and tongues.”*'),
        (4, 'arrayed in purple and scarlet colour, and decked with gold', 'περιβεβλημένη πορφύρᾳ καὶ κοκκίνῳ, καὶ κεχρυσωμένη χρυσῷ', 'Counterfeit Priesthood',
         'Mimics the gold, purple, and scarlet of the High Priest’s vestments (**Exodus 28:5–8**) and **Jeremiah 51:7**’s golden cup — idolatrous splendor masking blasphemy.')
    ]
}

# ---------------------------------------------------------------------------
# 3. NINE THIN NT CHAPTERS (<3 HIGHLIGHTS -> ADD 3RD BESPOKE HIGHLIGHT)
# ---------------------------------------------------------------------------
THIN_NT_HIGHLIGHTS = {
    '2_corinthians_2': (17, {
        'phrase': 'For we are not as many, which corrupt the word of God:',
        'type': 'lxx_bridge',
        'preview': 'Marketplace wine-peddler verb `καπηλεύοντες` (exact LXX Isaiah 1:22!) — refusing to water down Scripture for profit → Paul contrasts sincere apostolic proclamation with mercenary hucksters who dilute the message to please crowds.',
        'hebrew': 'סָבְאֵךְ מָהוּל בַּמָּיִם [Isa 1:22] (“Your wine is mixed/diluted with water”)',
        'lxx_greek': 'οὐ γάρ ἐσμεν ὡς οἱ πολλοί, καπηλεύοντες τὸν λόγον τοῦ θεοῦ [cf. LXX Isa 1:22 οἱ κάπηλοί σου] (“For we are not, like the many, peddling/adulterating the word of God”)',
        'nt_key': 'Isaiah 1:22; 2 Corinthians 4:2; 1 Thessalonians 2:3–5; 2 Peter 2:3',
        'note': 'Greek **`καπηλεύω`** describes a tavern-keeper (`κάπηλος`, **LXX Isaiah 1:22**) watering down wine to stretch profits. Paul insists that genuine gospel stewards speak *“as of God, in the sight of God”* without tampering with a single drop of divine revelation (**2 Cor 4:2**).',
        'confidence': 'locked',
        'anchor': 'lxx_bridge'
    }),
    '2_corinthians_7': (6, {
        'phrase': 'Nevertheless God, that comforteth those that are cast down, comforted us by the coming of Titus;',
        'type': 'lxx_bridge',
        'preview': 'Direct Septuagint divine title `ὁ παρακαλῶν τοὺς ταπεινούς` (LXX Isaiah 49:13!) — God’s Servant-Song comfort arriving through a brother’s presence → Even in crushing Macedonia anxiety (v. 5), Paul recognizes Isaiah’s comforting YHWH acting through Titus’s arrival.',
        'hebrew': 'כִּי־נִחַם יְהוָה עַמּוֹ וַעֲנִיָּו יְרַחֵם [Isa 49:13] (“For YHWH has comforted His people and will have compassion on His afflicted”)',
        'lxx_greek': 'ὁ παρακαλῶν τοὺς ταπεινοὺς παρεκάλεσεν ἡμᾶς ὁ θεός [cf. LXX Isa 49:13 τοὺς ταπεινοὺς τοῦ λαοῦ αὐτοῦ παρεκάλεσεν] (“God, who comforts the downcast/humble, comforted us”)',
        'nt_key': 'Isaiah 49:13; Isaiah 61:2; 2 Corinthians 1:3–4; Matthew 5:4',
        'note': 'Notice how Paul applies **LXX Isaiah 49:13**’s exact wording (`τοὺς ταπεινοὺς παρεκάλεσεν` — *“comforted the humble/cast down”*) to ordinary Christian fellowship: God’s cosmic covenant comfort often walks through the door wearing a faithful friend’s sandals.',
        'confidence': 'locked',
        'anchor': 'lxx_bridge'
    }),
    '2_corinthians_8': (21, {
        'phrase': 'Providing for honest things, not only in the sight of the Lord, but also in the sight of men.',
        'type': 'lxx_bridge',
        'preview': 'Verbatim LXX Proverbs 3:4 quotation (`προνοοῦ καλὰ ἐνώπιον κυρίου καὶ ἀνθρώπων`) — transparent financial accountability in the church → Paul insists multiple vetted brothers carry the Jerusalem relief fund so no critic can smear the ministry (v. 20).',
        'hebrew': 'וּמְצָא־חֵן וְשֵׂכֶל־טוֹב בְּעֵינֵי אֱלֹהִים וְאָדָם [Prov 3:4] (“Find favor and good understanding in the sight of God and man”)',
        'lxx_greek': 'προνοούμενοι καλὰ οὐ μόνον ἐνώπιον κυρίου ἀλλὰ καὶ ἐνώπιον ἀνθρώπων [Verbatim LXX Prov 3:4!] (“Taking thought for honorable things not only before the Lord, but also before men”)',
        'nt_key': 'Proverbs 3:4; Romans 12:17; 1 Peter 2:12; 2 Corinthians 8:18–22',
        'note': 'Here is a classic **LXX-over-MT fingerprint**: Hebrew MT Proverbs 3:4 reads *“find favor and good insight,”* while **LXX Proverbs 3:4** renders **`προνοοῦ καλὰ ἐνώπιον κυρίου καὶ ἀνθρώπων`** (*“provide honorable things before the Lord and men”*) — and Paul quotes the LXX verbatim both here and in **Romans 12:17**.',
        'confidence': 'locked',
        'anchor': 'lxx_bridge'
    }),
    '2_corinthians_9': (15, {
        'phrase': 'Thanks be unto God for his unspeakable gift.',
        'type': 'lxx_bridge',
        'preview': 'Unique NT coinage `ἀνεκδιηγήτῳ δωρεᾷ` (“indescribable / untellable gift”) — anchoring human generosity in Christ Himself → After citing LXX Psalm 111:9 & Isaiah 55:10, Paul breaks off into sheer doxology over the Gospel gift words cannot exhaust.',
        'hebrew': 'מַתַּת אֱלֹהִים / חֶסֶד יְהוָה (mattat Elohim / chesed YHWH — “the gift of God / steadfast love of YHWH”)',
        'lxx_greek': 'Χάρις δὲ τῷ θεῷ ἐπὶ τῇ ἀνεκδιηγήτῳ αὐτοῦ δωρεᾷ (“Thanks be to God for His indescribable gift!”)',
        'nt_key': 'Isaiah 9:6; John 3:16; John 4:10; Romans 6:23; Ephesians 2:8',
        'note': 'The compound adjective **`ἀνεκδιήγητος`** (*cannot be narrated/expounded completely*) occurs **only here** in the entire New Testament. All Christian giving in chapters 8–9 is merely a tiny echo of the Father giving His Son (**2 Cor 8:9**; **John 3:16**).',
        'confidence': 'locked',
        'anchor': 'lxx_bridge'
    }),
    '2_corinthians_10': (5, {
        'phrase': 'bringing into captivity every thought to the obedience of Christ;',
        'type': 'typology_clock',
        'preview': 'Siege-warfare verbs (`καθαιροῦντες`, `αἰχμαλωτίζοντες`) tearing down rebellious fortresses of the mind → Echoing Isaiah 2:11–17 & Proverbs 21:22, Paul reframes spiritual warfare not as carnal violence (v. 3) but as truth demolishing arrogant strongholds.',
        'hebrew': 'עִיר גִּבֹּרִים עָלָה חָכָם וַיֹּרֶד עֹז מִבְטֶחָה [Prov 21:22] (“A wise man scales the city of the mighty and brings down the stronghold in which they trust”)',
        'lxx_greek': 'λογισμοὺς καθαιροῦντες καὶ πᾶν ὕψωμα ἐπαιρόμενον κατὰ τῆς γνώσεως τοῦ θεοῦ, καὶ αἰχμαλωτίζοντες πᾶν νόημα (“Demolishing arguments and every lofty rampart raised against the knowledge of God, and taking every thought captive”)',
        'nt_key': 'Proverbs 21:22; Isaiah 2:11–17; Joshua 6:20; Ephesians 6:10–18',
        'note': 'Notice **`ὕψωμα`** (*high fortress-wall / rampart*, echoing **Isaiah 2:12–15**’s lofty towers humbled before the Lord). Paul’s weapons are not swords or political coercion, but the truth of Christ liberating captive minds into willing obedience.',
        'confidence': 'locked',
        'anchor': 'typology_clock'
    }),
    'galatians_1': (15, {
        'phrase': 'who separated me from my mother’s womb, and called me by his grace,',
        'type': 'lxx_bridge',
        'preview': 'Direct Servant-Song & Jeremiah prophetic call (`ἐκ κοιλίας μητρός μου`, verbatim LXX Isaiah 49:1 & Jeremiah 1:5!) → Paul places his Gentile-apostle commission squarely inside the OT prophetic lineage — refuting every claim that his Gospel was second-hand.',
        'hebrew': 'מִבֶּטֶן אִמִּי קְרָאָנִי [Isa 49:1; cf. Jer 1:5] (“From my mother’s womb He called me”)',
        'lxx_greek': 'ὁ ἀφορίσας με ἐκ κοιλίας μητρός μου καὶ καλέσας διὰ τῆς χάριτος αὐτοῦ [LXX Isa 49:1 ἐκ κοιλίας μητρός μου ἐκάλεσεν] (“Who set me apart from my mother’s womb and called me by His grace”)',
        'nt_key': 'Isaiah 49:1–6; Jeremiah 1:5; Acts 9:15; Acts 13:47; Romans 1:1',
        'note': 'Look at the double OT lock in **vv. 15–16**: **`ἐκ κοιλίας μητρός μου`** lifts **LXX Isaiah 49:1** verbatim (the Servant called from the womb to be *“a light to the Gentiles,”* Isa 49:6) alongside **Jeremiah 1:5** (*“prophet to the nations”*). Even before Damascus, God’s sovereign call shaped Paul’s mission.',
        'confidence': 'locked',
        'anchor': 'lxx_bridge'
    }),
    '1_timothy_2': (6, {
        'phrase': 'Who gave himself a ransom for all, to be testified in due time.',
        'type': 'lxx_bridge',
        'preview': 'Unique NT substitution word `ἀντίλυτρον` (“counter-ransom / substitutionary price”) echoing Jesus’s `λύτρον ἀντὶ πολλῶν` (Mark 10:45 ← Isaiah 53:10–12) → Seals v. 5’s One Mediator between God and humanity with the exact blood-price paid on Calvary.',
        'hebrew': 'אִם־תָּשִׂים אָשָׁם נַפְשׁוֹ [Isa 53:10; cf. Ps 49:7–8] (“When His soul makes a guilt-offering”)',
        'lxx_greek': 'ὁ δοὺς ἑαυτὸν ἀντίλυτρον ὑπὲρ πάντων [cf. Mark 10:45 λύτρον ἀντὶ πολλῶν] (“Who gave Himself as a substitutionary ransom on behalf of all”)',
        'nt_key': 'Isaiah 53:10–12; Psalm 49:7–8; Mark 10:45; Matthew 20:28; Titus 2:14',
        'note': 'Paul fuses Jesus’s own words from **Mark 10:45** (`λύτρον ἀντί` — *ransom in place of*) into one emphatic compound **`ἀντίλυτρον`** (used nowhere else in the NT), pairing it with `ὑπὲρ πάντων` (*on behalf of all*) to prove the Cross is sufficient for every nation and ruler (vv. 1–4).',
        'confidence': 'locked',
        'anchor': 'hebrews_9_trigger'
    }),
    '1_timothy_4': (4, {
        'phrase': 'For every creature of God is good, and nothing to be refused, if it be received with thanksgiving:',
        'type': 'legal_covenant',
        'preview': 'Direct Genesis 1:31 creation verdict (`πᾶν κτίσμα θεοῦ καλόν`) overturning ascetic false teachers (v. 3) → False teachers who forbid marriage and foods attack the Creator’s own “very good” verdict (Gen 1:31; 2:18; 9:3).',
        'hebrew': 'וַיַּרְא אֱלֹהִים אֶת־כָּל־אֲשֶׁר עָשָׂה וְהִנֵּה־טוֹב מְאֹד [Gen 1:31] (“And God saw everything that He had made, and behold, it was very good”)',
        'lxx_greek': 'πᾶν κτίσμα θεοῦ καλόν, καὶ οὐδὲν ἀπόβλητον [echoing LXX Gen 1:31 καλὰ λίαν & Ps 23:1] (“Every creature of God is good, and nothing is to be rejected”)',
        'nt_key': 'Genesis 1:31; Genesis 2:18; Genesis 9:3; Mark 7:19; Acts 10:15; Romans 14:14',
        'note': 'Notice how Paul refutes proto-Gnostic asceticism (**v. 3** — forbidding marriage and foods) using **Genesis 1–2** itself: matter is not evil, marriage is God’s own creation ordinance, and every meal received in thanksgiving and God’s Word (v. 5) honors the Creator.',
        'confidence': 'locked',
        'anchor': 'legal_covenant'
    }),
    '2_timothy_3': (8, {
        'phrase': 'Now as Jannes and Jambres withstood Moses, so do these also resist the truth:',
        'type': 'second_temple',
        'preview': 'Ancient Jewish & Dead Sea Scrolls preservation of Pharaoh’s chief magicians (Exodus 7:11 → `CD 5:18` Damascus Document!) → Paul cites the traditional names of Egypt’s court sorcerers to warn that end-times counterfeiters mimic signs while resisting truth.',
        'hebrew': 'יֹחֲנָה וְאֶת־אָחִיהוּ [CD 5:18–19 Qumran Damascus Document] (“Jannes [Yohanah] and his brother”)',
        'lxx_greek': 'ὃν τρόπον δὲ Ἰαννῆς καὶ Ἰαμβρῆς ἀντέστησαν Μωϋσεῖ [cf. Exod 7:11, 22] (“Just as Jannes and Jambres opposed Moses”)',
        'nt_key': 'Exodus 7:11–12; Exodus 7:22; Exodus 8:18–19; 2 Thessalonians 2:9; Revelation 13:13–14',
        'second_temple_bridge': 'Named in the Qumran Damascus Document (CD 5:17–19: Belial raised up “Yohanah and his brother” against Moses and Aaron), Targum Pseudo-Jonathan on Exod 7:11, and Pliny/Numenius — proving Paul drew from well-known Second Temple Jewish tradition.',
        'dss_witness': {
            'scroll': 'CD 5:17–19 (Damascus Document)',
            'date': '~100 BC (Qumran 4Q266–273)',
            'text': 'Explicitly preserves the pre-Christian tradition behind 2 Timothy 3:8: “For in former times Moses and Aaron arose by the hand of the Prince of Lights, and Belial in his cunning raised up **Yohanah [Jannes] and his brother**” — proving Paul’s reference reflects authentic Second Temple Jewish memory, not later legend.'
        },
        'note': 'Just as Egypt’s magicians counterfeited Moses’s early signs (`Exod 7:11, 22`) until their fraud hit a wall (`Exod 8:18–19`: *“this is the finger of God”*), Paul assures Timothy that end-times counterfeit religion will ultimately have its folly exposed before all (**v. 9**).',
        'confidence': 'locked',
        'anchor': 'second_temple'
    })
}

# ---------------------------------------------------------------------------
# 4. EXPAND DEAD SEA SCROLLS (dss_witness) ON 8 FLAGSHIP PROPHETIC/NT CHAPTERS
# ---------------------------------------------------------------------------
DSS_ADDITIONS = {
    'isaiah_53': (5, {
        'scroll': '1QIsaᵃ col. 44 (Great Isaiah Scroll)',
        'date': '~125 BC (Qumran Cave 1)',
        'text': 'Preserves **Isaiah 53 complete** more than a century before Jesus’s birth — proving word-for-word that the pierced, sin-bearing Suffering Servant (`מְחֹלָל מִפְּשָׁעֵנוּ`) was never a Christian interpolation, and even agrees with the LXX’s famous **“light” (`אור`)** in v. 11.'
    }),
    'daniel_9': (25, {
        'scroll': '4QDanᶜ + 11Q13 (Melchizedek Scroll)',
        'date': '~100–50 BC (Qumran Caves 4 & 11)',
        'text': 'Cave 4 Daniel fragments confirm **Daniel 9’s 70-Weeks prophecy** in pre-Christian circulation, while **11Q13 col. 2** reads Daniel 9:25’s “Anointed Prince” (`מָשִׁיחַ נָגִיד`) alongside a **10-Jubilee (490-year) countdown** ending in the final Day of Atonement.'
    }),
    'daniel_11': (31, {
        'scroll': '4QDanᵃ,ᶜ + 4Q246 (Aramaic Apocalypse)',
        'date': '~100–25 BC (Qumran Cave 4)',
        'text': 'Qumran’s Cave 4 Daniel scrolls transmit the Abomination of Desolation sequence (`vv. 31–36`) cleanly prior to the Roman era, while **4Q246** echoes Daniel’s arrogant end-time king overthrown by an eternal “People of God” and “Son of the Most High.”'
    }),
    'psalm_2': (2, {
        'scroll': '4Q174 (Florilegium / Midrash on Eschatology)',
        'date': '~50–25 BC (Qumran Cave 4)',
        'text': 'Quotes **Psalm 2:1–2** directly right after **2 Samuel 7:11–14** and interprets the raging nations as the **end-time war against “the Elect of Israel”** and the coming Branch of David — proving pre-Christian Jews read Psalm 2 messianically and eschatologically (just like **Acts 4:25–27**).'
    }),
    'psalm_110': (4, {
        'scroll': '11Q13 (11QMelchizedek)',
        'date': '~75–50 BC (Qumran Cave 11)',
        'text': 'Elevates the heavenly **Melchizedek** figure to execute final Jubilee atonement, defeat Belial, and proclaim **Isaiah 52:7** (“Your God reigns!”) — providing the exact Second Temple backdrop for **Hebrews 7**’s argument that Messiah holds a superior heavenly priesthood.'
    }),
    'habakkuk_1': (5, {
        'scroll': '1QpHab col. 2 (Pesher Habakkuk)',
        'date': '~50–1 BC (Qumran Cave 1)',
        'text': 'Comments verse-by-verse on **Habakkuk 1:5–6**, applying the “unbelieving traitors” to covenant-breakers who reject the prophetic warning and decoding the swift **Chaldeans (`כַּשְׂדִּים`)** as the **Kittim** (Romans) — the exact same prophecy Paul warns synagogue skeptics with in **Acts 13:40–41**.'
    }),
    'luke_4': (18, {
        'scroll': '4Q521 (Messianic Apocalypse) + 11Q13',
        'date': '~100–50 BC (Qumran Caves 4 & 11)',
        'text': 'Both **11Q13** (citing **Isaiah 61:1–2** Jubilee liberty) and **4Q521 frag. 2** (“He will heal the wounded, raise the dead, and **preach good news to the poor**”) prove first-century Jews recognized **Isaiah 61:1–2** as the unmistakable sign-card of Messiah’s arrival — explaining why Nazareth’s eyes immediately locked onto Jesus (**Luke 4:20**).'
    }),
    'luke_21': (27, {
        'scroll': '4Q246 (Son of God) + 1QM (War Scroll)',
        'date': '~50–1 BC (Qumran Caves 1 & 4)',
        'text': 'Qumran’s **War Scroll (`1QM`)** and **4Q246** show first-century Judaean expectation of a final war against the Kittim ending when the “Son of the Most High” arises in power and glory — while Jesus’s Olivet Discourse uniquely separates Jerusalem’s AD 70 encirclement (**vv. 20–24**) from His global **Daniel 7:13** cloud-return (**v. 27**).'
    })
}


def main():
    touched = set()

    # 1. Add Exhibits
    ex_added = 0
    for cid, ex in EXHIBITS.items():
        d = load_ch(cid)
        exhibits = d.setdefault('exhibits', [])
        if not any(e.get('id') == ex['id'] for e in exhibits):
            exhibits.append(ex)
            # Link matching highlights to this exhibit if they don't already have one
            ex_vs = set(ex['verses'])
            for v in d['verses']:
                if v['verse'] in ex_vs:
                    for h in v.get('highlights', []):
                        if not h.get('exhibit_id'):
                            h['exhibit_id'] = ex['id']
            save_ch(cid, d)
            touched.add(cid)
            ex_added += 1

    # 2. Add Glosses
    gl_added = 0
    for cid, gl_list in GLOSSES.items():
        d = load_ch(cid)
        changed = False
        for vnum, phrase, greek, tag, tip in gl_list:
            v = find_verse(d, vnum)
            if phrase not in v['text']:
                raise ValueError(f'Gloss phrase not found in {cid} v.{vnum}: {phrase!r} not in {v["text"]!r}')
            glist = v.setdefault('glosses', [])
            if not any(g.get('phrase') == phrase for g in glist):
                glist.append({'phrase': phrase, 'greek': greek, 'tag': tag, 'tip': tip})
                changed = True
                gl_added += 1
        if changed:
            save_ch(cid, d)
            touched.add(cid)

    # 3. Add 3rd Highlight to 9 Thin NT Chapters
    hl_added = 0
    for cid, (vnum, hl) in THIN_NT_HIGHLIGHTS.items():
        d = load_ch(cid)
        v = find_verse(d, vnum)
        if hl['phrase'] not in v['text']:
            raise ValueError(f'Highlight phrase not found in {cid} v.{vnum}: {hl["phrase"]!r}')
        hlist = v.setdefault('highlights', [])
        if not any(h.get('phrase') == hl['phrase'] for h in hlist):
            # Attach chapter's exhibit_id if present
            if d.get('exhibits') and not hl.get('exhibit_id'):
                hl = dict(hl, exhibit_id=d['exhibits'][0]['id'])
            hlist.append(hl)
            save_ch(cid, d)
            touched.add(cid)
            hl_added += 1

    # 4. Expand DSS Witnesses
    dss_added = 0
    for cid, (vnum, dss) in DSS_ADDITIONS.items():
        d = load_ch(cid)
        v = find_verse(d, vnum)
        hlist = v.get('highlights', [])
        if not hlist:
            raise ValueError(f'No highlight on {cid} v.{vnum} for DSS witness')
        if not hlist[0].get('dss_witness'):
            hlist[0]['dss_witness'] = dss
            save_ch(cid, d)
            touched.add(cid)
            dss_added += 1

    print(f'Gold Pack 5 applied across {len(touched)} chapters:')
    print(f'  Exhibits added:   {ex_added}')
    print(f'  Glosses added:    {gl_added}')
    print(f'  NT highlights:    {hl_added}')
    print(f'  DSS witnesses:    {dss_added}')


if __name__ == '__main__':
    main()
