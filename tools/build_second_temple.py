import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import chapter_tool as ct  # noqa: E402

WEB_VPL = ROOT / "tools" / "web_src" / "eng-web_vpl.txt"
ST_SRC = ROOT / "tools" / "second_temple_src"
CHAPTERS_DIR = ROOT / "chapters"

PATRIARCH_NAMES = [
    ("reuben", "Reuben", "Testament of Reuben · Concerning Thoughts"),
    ("simeon", "Simeon", "Testament of Simeon · Concerning Envy"),
    ("levi", "Levi", "Testament of Levi · Priesthood & Heavenly Temple"),
    ("judah", "Judah", "Testament of Judah · Courage, Kingship & the Star"),
    ("issachar", "Issachar", "Testament of Issachar · Singleness of Heart"),
    ("zebulun", "Zebulun", "Testament of Zebulun · Compassion & Mercy"),
    ("dan", "Dan", "Testament of Dan · Anger & Lying"),
    ("naphtali", "Naphtali", "Testament of Naphtali · Natural Goodness"),
    ("gad", "Gad", "Testament of Gad · Hatred & Forgiveness"),
    ("asher", "Asher", "Testament of Asher · The Two Ways of Vice & Virtue"),
    ("joseph", "Joseph", "Testament of Joseph · Chastity, Patience & the Lamb"),
    ("benjamin", "Benjamin", "Testament of Benjamin · A Pure Mind"),
]

BOOK_META = {
    "Tobit": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Preserved in Greek Septuagint codices and verified in Aramaic/Hebrew fragments at Qumran (4Q196–4Q200). Illuminates Second Temple Jewish diaspora piety, the Golden Rule (Tob 4:15), seven throne angels (Tob 12:15), and jeweled New Jerusalem hopes (Tob 13:16–18).",
        "default_nt": "Matthew 7:12; Revelation 8:2; Revelation 21:18–21",
    },
    "Judith": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Second Temple narrative celebrating covenant faithfulness, prayer, and deliverance of Jerusalem through a devout widow—echoing Deborah/Jael (Judges 4–5) and furnishing Greek praise vocabulary echoed in Luke 1:42 (Jdt 13:18).",
        "default_nt": "Luke 1:42; 1 Corinthians 1:27; Revelation 19:1–6",
    },
    "Wisdom of Solomon": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Composed in Alexandrian Jewish Greek (~1st c. BC). One of the richest linguistic mirrors of the New Testament: Paul's Romans 1 idolatry indictment (Wis 13–14), Ephesians 6 armor of God (Wis 5:17–20), Hebrews 1:3 apaugasma ('radiance of glory', Wis 7:26), and Matthew 27:43 ('he trusted in God', Wis 2:18).",
        "default_nt": "Romans 1:19–32; Hebrews 1:3; Ephesians 6:13–17; Matthew 27:43",
    },
    "Sirach": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Written in Hebrew by Jeshua ben Sira (~180 BC, partial Hebrew recovered at Qumran, Masada & Cairo Geniza) and translated into Greek by his grandson (~132 BC). Deeply parallels James, Luke 12's Rich Fool (Sir 11:19), Matthew 6 forgiveness (Sir 28:2), John 1:14 Wisdom tabernacling (Sir 24:8), and Matthew 11:28–30 ('Take my yoke', Sir 51:26).",
        "default_nt": "James 1:19; Matthew 6:14–15; Matthew 11:28–30; Luke 12:19; John 1:14",
    },
    "Baruch": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Attributed to Jeremiah's scribe Baruch during the Babylonian exile; weaves Daniel 9's penitential prayer, Deuteronomy 30's heavenly Wisdom ('who has gone up to heaven?', Bar 3:29 → Rom 10:6), and Isaiah's comfort of Zion into Second Temple liturgy.",
        "default_nt": "Romans 10:6–8; 1 Corinthians 10:20; John 1:14; Galatians 4:26",
    },
    "Letter of Jeremiah": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "A Hellenistic Jewish satire mocking lifeless Babylonian idols (echoing Jer 10:1–16 and Isa 44:9–20), attested in a Greek fragment at Qumran (7Q2). Placed as Baruch ch. 6 in Latin Vulgate, separate in the Greek LXX.",
        "default_nt": "1 Corinthians 8:4–6; 1 Corinthians 12:2; Acts 17:29; Revelation 9:20",
    },
    "Psalm 151": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX 151",
        "structural_note": "Supernumerary Davidic psalm placed after Psalm 150 in the Septuagint and independently confirmed in Hebrew in the Dead Sea Scrolls (11QPsᵃ / 11Q5, split into Psalms 151A and 151B). Celebrates the shepherd-boy's anointing and victory over Goliath.",
        "default_nt": "Acts 13:22; John 10:11; Revelation 5:5",
    },
    "Prayer of Azariah": {
        "translation": "LXX Daniel 3:24–90 (Brenton 1851 · Public Domain)",
        "st_category": "LXX ADDITION TO DANIEL",
        "badge_prefix": "LXX Dan 3",
        "structural_note": "Preserved in Greek Septuagint Daniel 3:24–90 between MT verses 23 and 24. Contains Azariah's contrite confession of covenant exile ('no prince, prophet, or burnt offering', v. 15) followed by the cosmic Benedicite hymn of the three youths in the furnace.",
        "default_nt": "Hebrews 11:34; Romans 3:4; Revelation 4:11; Revelation 5:13",
    },
    "Susanna": {
        "translation": "LXX Addition to Daniel (Brenton 1851 · Public Domain)",
        "st_category": "LXX ADDITION TO DANIEL",
        "badge_prefix": "LXX Sus",
        "structural_note": "Greek courtroom narrative depicting young Daniel exposing false elders through separate cross-examination (Deut 19:15–19). Provides the exact Greek disclaimer echoed by Pilate in Matthew 27:24 ('I am innocent of the blood of this woman', v. 46).",
        "default_nt": "Matthew 27:24; John 8:7–11; 1 Timothy 5:19",
    },
    "Bel and the Dragon": {
        "translation": "LXX Addition to Daniel (Brenton 1851 · Public Domain)",
        "st_category": "LXX ADDITION TO DANIEL",
        "badge_prefix": "LXX Bel",
        "structural_note": "Final Greek addition to Daniel satirizing Babylonian temple fraud (Bel) and serpent-worship (the Dragon), affirming that only the Living God who created heaven and earth commands worship.",
        "default_nt": "Acts 14:15; 1 Corinthians 8:4; Revelation 12:9; Revelation 14:7",
    },
    "1 Esdras": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX",
        "structural_note": "Greek parallel history spanning 2 Chronicles 35–36, Ezra 1–10, and Nehemiah 8, famed for the Debate of the Three Guardsmen before King Darius (ch. 3–4): 'Great is Truth, and mighty above all things!' (1 Esd 4:41).",
        "default_nt": "John 14:6; John 18:37–38; 2 Corinthians 13:8; Acts 7:47",
    },
    "Prayer of Manasseh": {
        "translation": "LXX Odes (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA",
        "badge_prefix": "LXX Ode",
        "structural_note": "Penitential prayer composed to fill out 2 Chronicles 33:12–19's mention of King Manasseh's repentance in Babylonian chains. Its classic distinction—'Thou hast not appointed repentance to the just... but to me that am a sinner' (v. 8)—directly mirrors Luke 5:32.",
        "default_nt": "Luke 5:32; Luke 15:7; 1 Timothy 1:15–16; Acts 3:19",
    },
    "1 Maccabees": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA · HISTORY",
        "badge_prefix": "LXX",
        "structural_note": "Primary historical chronicle of the Maccabean Revolt against Antiochus IV Epiphanes (175–134 BC). Records the historical 'Abomination of Desolation' (1 Macc 1:54 → Dan 11:31 / Matt 24:15) and the institution of Hanukkah / Feast of Dedication (1 Macc 4:52–59 → John 10:22).",
        "default_nt": "John 10:22; Matthew 24:15–16; Hebrews 11:34–38; 2 Thessalonians 2:4",
    },
    "2 Maccabees": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA · HISTORY",
        "badge_prefix": "LXX",
        "structural_note": "Theological abridgment of Jason of Cyrene's history. Directly illuminates Hebrews 11:35 ('tortured, not accepting deliverance, that they might obtain a better resurrection' — 2 Macc 7), creation ex nihilo (2 Macc 7:28 → Heb 11:3), and Jeremiah hiding the Ark/vessels until God's episynagōgē gathering (2 Macc 2:4–8 → 2 Thess 2:1).",
        "default_nt": "Hebrews 11:3; Hebrews 11:35; 2 Thessalonians 2:1; Revelation 11:19",
    },
    "3 Maccabees": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA · HISTORY",
        "badge_prefix": "LXX",
        "structural_note": "Alexandrian Jewish narrative set under Ptolemy IV Philopator (~217 BC), chronicling God's miraculous deliverance of Egyptian Jews from persecution in the hippodrome—rich in Exodus-typology and liturgical prayer.",
        "default_nt": "Acts 12:5–11; 2 Peter 2:9; Revelation 15:3",
    },
    "4 Maccabees": {
        "translation": "LXX (Brenton 1851 · Public Domain)",
        "st_category": "LXX APOCRYPHA · WISDOM",
        "badge_prefix": "LXX",
        "structural_note": "Hellenistic Jewish philosophical discourse on devout reason mastering the passions, climaxing in the martyrdom of Eleazar and the seven brothers. Uses the rare Greek propitiation term hilastērion for voluntary atoning blood (4 Macc 17:22 → Rom 3:25).",
        "default_nt": "Romans 3:25; Hebrews 11:35; Hebrews 12:1–4; 1 Corinthians 9:24–27",
    },
    "2 Esdras": {
        "translation": "World English Bible (Public Domain · 4 Ezra)",
        "st_category": "APOCRYPHA · 4 EZRA",
        "badge_prefix": "4 Ezra",
        "structural_note": "Also known as 4 Ezra (core chs. 3–14 written ~AD 90–100 after Jerusalem's destruction, framed by chs. 1–2 and 15–16). Parallel contemporary to Revelation & Paul: souls crying 'How long?' (4:35 → Rev 6:10), creation groaning (6:55 → Rom 8:22), and the Man rising on clouds with fire from His mouth (13:3–10 → Rev 19:15).",
        "default_nt": "Revelation 6:10–11; Romans 5:12–19; Romans 8:19–22; Revelation 19:11–16",
    },
    "1 Enoch": {
        "translation": "R. H. Charles (1912/1917 · Public Domain)",
        "st_category": "SECOND TEMPLE · ENOCHIC",
        "badge_prefix": "1 En",
        "structural_note": "Composite Second Temple work (Watchers 1–36, Parables 37–71, Luminaries 72–82, Dream Visions 83–90, Epistle & Weeks 91–108), attested in 11 Aramaic scrolls at Qumran (4Q201–212). Quoted directly in Jude 14–15 (1 En 1:9) and echoed in 2 Peter 2:4, 1 Peter 3:19–20, Matthew 19:28 / 25:31, and Revelation.",
        "default_nt": "Jude 1:14–15; Jude 1:6; 2 Peter 2:4; 1 Peter 3:19–20; Matthew 25:31",
    },
    "Jubilees": {
        "translation": "R. H. Charles (1902/1917 · Public Domain)",
        "st_category": "SECOND TEMPLE · CALENDAR",
        "badge_prefix": "Jub",
        "structural_note": "Composed in Hebrew (~160–150 BC; 14+ manuscripts recovered at Qumran). Retells Genesis 1–Exodus 12 across a 49-year Jubilee & 364-day solar feast calendar, highlighting the Angel of the Presence mediating the Law (Jub 1:27 → Gal 3:19; Acts 7:53), Adam's 1,000-year 'day' (Jub 4:30 → 2 Pet 3:8), and Mastema's spirits (Jub 10 → Matt 8:29).",
        "default_nt": "Galatians 3:19; Acts 7:53; 2 Peter 3:8; Matthew 8:29; Hebrews 2:2",
    },
    "Psalms of Solomon": {
        "translation": "G. B. Gray / R. H. Charles (1913 · Public Domain)",
        "st_category": "SECOND TEMPLE · MESSIANIC",
        "badge_prefix": "Ps Sol",
        "structural_note": "Eighteen Pharisaic-era hymns composed ~63–40 BC after Pompey's desecration of Jerusalem. Crucial witness to pre-Christian Jewish messianic expectation: Psalms of Solomon 17–18 depicts the sinless Son of David shattering nations with an iron rod (Ps 2:9) and is the earliest extant text calling him 'Christ the Lord' (Christos Kyrios, 17:32 → Luke 2:11).",
        "default_nt": "Luke 2:11; Revelation 2:27; Revelation 19:15; Matthew 1:1",
    },
    "Testaments of the Twelve Patriarchs": {
        "translation": "Ante-Nicene Fathers Vol. 8 (1885 · Public Domain)",
        "st_category": "SECOND TEMPLE · PATRIARCHAL",
        "badge_prefix": "Patriarch",
        "structural_note": "Twelve deathbed addresses modeled on Genesis 49 (with Aramaic Levi & Hebrew Naphtali roots found at Qumran, later transmitted and glossed by early Christians). Rich witness to Second Temple ethics of heart-forgiveness (T. Gad 6 → Luke 17:3–4), Joseph-Christ typology, and Levi/Judah priest-king messianism (T. Levi 18 → Matt 3:16; Heb 7).",
        "default_nt": "Matthew 3:16; Luke 17:3–4; Matthew 25:35–36; Hebrews 7:14–17",
    },
    "Assumption of Moses": {
        "translation": "R. H. Charles (1897/1913 · Public Domain)",
        "st_category": "SECOND TEMPLE · MOSAIC",
        "badge_prefix": "As Mos",
        "structural_note": "Also titled the Testament of Moses (1st c. AD), preserving Moses' farewell prophecy to Joshua. Early Church fathers (Clement of Alexandria, Origen) explicitly identify the lost ending of this work as the source behind Jude 9 (Archangel Michael disputing with the devil over the body of Moses).",
        "default_nt": "Jude 1:9; Mark 13:24–25; Revelation 6:12–14; Romans 16:20",
    },
    "2 Baruch": {
        "translation": "R. H. Charles (1896/1913 · Public Domain)",
        "st_category": "SECOND TEMPLE · APOCALYPTIC",
        "badge_prefix": "2 Bar",
        "structural_note": "Syriac Apocalypse of Baruch (~AD 90–110, written in response to the AD 70 destruction of the Second Temple alongside 4 Ezra). Preserves remarkable parallels to Paul's resurrection-body dialogue (2 Bar 49–51 → 1 Cor 15:35–53), the heavenly Jerusalem engraved on God's palms (2 Bar 4:2–6 → Gal 4:26; Rev 21:2), and Adam's fall (2 Bar 54:15–19 → Rom 5:12).",
        "default_nt": "1 Corinthians 15:35–53; Galatians 4:26; Romans 5:12; Revelation 21:2",
    },
}

# Semantic motif catalog: every pattern verifies an exact substring inside the verse text
# and supplies real OT Hebrew roots + real Greek/Second Temple lexical framing + real NT links.
MOTIFS = [
    {
        "key": "son_of_man",
        "type": "second_temple",
        "regex": r"\b(?:Son of Man|Elect One|Chosen One|Righteous One|Anointed One|Messiah|Lord of Spirits)\b",
        "hebrew": "בַּר אֱנָשׁ / מָשִׁיחַ (bar enash / Mashiach — “Son of Man / Anointed One”)",
        "lxx_greek": "υἱὸς ἀνθρώπου / ἐκλεκτός / χριστός (huios anthrōpou / eklektos / christos — “Son of Man / Elect / Christ”)",
        "nt_key": "Matthew 19:28; Matthew 25:31; John 5:27; Revelation 1:13",
        "preview": "Second Temple Messianic title bridging Daniel 7:13’s heavenly Son of Man straight to the Gospels.",
        "note": "This Second Temple messianic title bridges Daniel 7:13–14 and Isaiah 42:1 directly into First-Century expectation—explaining why Jesus’ self-designation as the enthroned “Son of Man” judging the nations (Matt 25:31; John 5:27) carried unmistakable divine courtroom weight.",
        "topic": "messianic Son of Man & Elect One expectation",
    },
    {
        "key": "watchers_angels",
        "type": "second_temple",
        "regex": r"\b(?:Watchers|angels|archangel|Michael|Gabriel|Raphael|Uriel|Azazel|Mastema|Beliar|demons|evil spirits|giants|abyss|chains)\b",
        "hebrew": "בְּנֵי הָאֱלֹהִים / עִירִין (bene ha-Elohim / irin — “sons of God / Watchers”)",
        "lxx_greek": "ἄγγελοι / δαιμόνια / ἄβυσσος (angeloi / daimonia / abyssos — “angels / demons / abyss”)",
        "nt_key": "2 Peter 2:4; Jude 1:6; 1 Peter 3:19–20; Revelation 9:1–2; Matthew 8:29",
        "preview": "Cosmic Watcher & angelic courtroom framework behind 2 Peter 2:4, Jude 6, and Revelation’s abyss.",
        "note": "Second Temple angelology expanded Genesis 6:1–4 and Deuteronomy 32:8 into a vivid cosmic-rebellion framework—explaining the exact backdrop assumed by Jude 6 (angels kept in eternal chains), 2 Peter 2:4 (Tartarus), and Matthew 8:29 (demons fearing torment “before the time”).",
        "topic": "Watchers, cosmic rebellion, and angelic mediation",
    },
    {
        "key": "resurrection_life",
        "type": "typology_clock",
        "regex": r"\b(?:resurrection|rise again|immortality|incorruption|everlasting life|eternal life|sleep in the dust|book of life|lives of the righteous|dead shall rise)\b",
        "hebrew": "תְּחִיַּת הַמֵּתִים / חַיֵּי עוֹלָם (techiyat ha-metim / chayyei olam — “resurrection of the dead / eternal life”)",
        "lxx_greek": "ἀνάστασις / ἀφθαρσία / ἀθανασία (anastasis / aphtharsia / athanasia — “resurrection / incorruption / immortality”)",
        "nt_key": "Hebrews 11:35; 1 Corinthians 15:42–54; John 5:28–29; Daniel 12:2",
        "preview": "Second Temple resurrection & incorruption vocabulary mirroring 1 Cor 15 and Hebrews 11:35.",
        "note": "Between Daniel 12:2 and the New Testament, Jewish resurrection hope sharpened around Greek ἀνάστασις (anastasis) and ἀφθαρσία (incorruption)—laying the exact vocabulary Paul deploys in 1 Corinthians 15:42–54 and Hebrews 11:35’s “better resurrection.”",
        "topic": "bodily resurrection and immortality of the righteous",
    },
    {
        "key": "wisdom_logos",
        "type": "lxx_bridge",
        "regex": r"\b(?:wisdom|Wisdom|understanding|knowledge|word of the Lord|word of God|truth|light of|radiance|image of|glory of God|spirit of the Lord)\b",
        "hebrew": "חָכְמָה / דְּבַר־יְהוָה (chokmah / devar-YHWH — “Wisdom / Word of the LORD”)",
        "lxx_greek": "σοφία / λόγος / δόξα (sophia / logos / doxa — “Wisdom / Word / glory”)",
        "nt_key": "John 1:1–14; Hebrews 1:3; Colossians 1:15–17; 1 Corinthians 1:24",
        "preview": "Personified Wisdom & Word (Sophia / Logos) vocabulary shaping John 1, Hebrews 1, and Colossians 1.",
        "note": "Building on Proverbs 8, Second Temple texts treat Wisdom (σοφία) and God’s Word (λόγος) as divine agents of creation, radiance, and revelation—furnishing the exact conceptual lexicon John 1:1–14, Colossians 1:15–17, and Hebrews 1:3 apply uniquely to Jesus Christ.",
        "topic": "personified Wisdom, divine Word, and revelation",
    },
    {
        "key": "temple_sanctuary",
        "type": "typology_clock",
        "regex": r"\b(?:temple|sanctuary|holy place|altar|ark|vessels|sacrifice|sacrifices|burnt offering|priesthood|high priest|Jerusalem|Zion|tabernacle|dedication)\b",
        "hebrew": "מִקְדָּשׁ / הֵיכָל / כֵּלִים (miqdash / heikhal / kelim — “sanctuary / temple / sacred vessels”)",
        "lxx_greek": "ναός / ἁγίασμα / θυσιαστήριον / σκεύη (naos / hagiasma / thysiastērion / skeuē — “temple / sanctuary / altar / vessels”)",
        "nt_key": "Hebrews 9:11–24; John 10:22; Revelation 11:19; Revelation 21:2",
        "preview": "Temple, altar, and heavenly Zion imagery illuminating Hebrews 9, John 10, and Revelation.",
        "note": "Second Temple reverence for Zion, the sanctuary, and its consecrated vessels sharpened the contrast between earthly desecration and God’s unshakable heavenly Temple—directly illuminating Hebrews 8–9, John 2:19–21, and Revelation 11:19.",
        "topic": "Temple sanctity, priestly liturgy, and Zion’s restoration",
    },
    {
        "key": "covenant_law",
        "type": "legal_covenant",
        "regex": r"\b(?:covenant|commandments|law of the Lord|law of God|statutes|ordinances|oath|testament|sabbath|jubilee|circumcision|tablets|righteousness|mercy|forgive|repentance)\b",
        "hebrew": "בְּרִית / תּוֹרָה / חֶסֶד (berit / Torah / chesed — “covenant / law / steadfast mercy”)",
        "lxx_greek": "διαθήκη / νόμος / ἔλεος / δικαιοσύνη (diathēkē / nomos / eleos / dikaiosynē — “covenant / law / mercy / righteousness”)",
        "nt_key": "Romans 3:21–31; Galatians 3:17–24; Hebrews 8:6–13; Matthew 5:17–20",
        "preview": "Covenant (diathēkē), Torah loyalty, and mercy mechanics framing Paul’s epistles and the Sermon on the Mount.",
        "note": "Here Second Temple Judaism articulates covenant fidelity (διαθήκη), Torah obedience, and covenant mercy (ἔλεος)—the exact legal backdrop against which Jesus deepens the law in Matthew 5–7 and Paul expounds justification and Israel’s irrevocable promises in Romans 9–11.",
        "topic": "covenant fidelity, Torah ordinances, and divine mercy",
    },
    {
        "key": "judgment_throne",
        "type": "typology_clock",
        "regex": r"\b(?:day of judgment|great judgment|throne of|kingdom of|judgeth|judgment|fire|darkness|punishment|wrath|vengeance|crown|sceptre|iron|nations|Gentiles|heathen)\b",
        "hebrew": "יוֹם יְהוָה / כִּסֵּא / גּוֹיִם (Yom YHWH / kisse / goyim — “Day of the LORD / throne / nations”)",
        "lxx_greek": "ἡμέρα κρίσεως / θρόνος / βασιλεία / ἔθνη (hēmera kriseōs / thronos / basileia / ethnē — “day of judgment / throne / kingdom / nations”)",
        "nt_key": "Matthew 25:31–46; Revelation 19:15; Revelation 20:11–15; Romans 2:5–11",
        "preview": "Throne judgment, Kingdom vindication, and reckoning of the nations echoing Matthew 25 & Revelation.",
        "note": "Second Temple eschatology intensifies the prophetic Day of the LORD into a universal courtroom before God’s throne—framing both the vindication of the persecuted remnant and the ultimate gathering or judgment of the nations (ἔθνη).",
        "topic": "final courtroom judgment, Kingdom vindication, and the nations",
    },
    {
        "key": "idolatry_martyr",
        "type": "second_temple",
        "regex": r"\b(?:idols|images|graven|torment|torture|persecut|slain|blood of|martyr|faithful|patience|endure|prayer|fasting|alms|weeping|affliction)\b",
        "hebrew": "אֱלִילִים / דַּם עֲבָדָיו (elilim / dam avadav — “worthless idols / blood of His servants”)",
        "lxx_greek": "εἴδωλα / θλῖψις / ὑπομονή (eidōla / thlipsis / hypomonē — “idols / tribulation / steadfast endurance”)",
        "nt_key": "Romans 1:23–25; 1 Corinthians 10:14–21; Hebrews 11:35–38; Revelation 6:9–11",
        "preview": "Anti-idolatry polemic and steadfast endurance (hypomonē) under pagan coercion.",
        "note": "Forged under Hellenistic and imperial pressure, this witness exposes lifeless idolatry while modeling faithful endurance (ὑπομονή)—directly anticipating the apostolic call to resist compromise in Romans 1, 1 Corinthians 10, Hebrews 11, and Revelation.",
        "topic": "resisting idolatry and faithful endurance under trial",
    },
    {
        "key": "calendar_cosmos",
        "type": "typology_clock",
        "regex": r"\b(?:sun|moon|stars|heaven|heavens|firmament|seasons|appointed|months|years|weeks|seven|seventy|creation|beginning|foundation|earth|waters|flood)\b",
        "hebrew": "מוֹעֲדִים / שָׁמַיִם / שְׁבֻעִים (mo’adim / shamayim / shevu’im — “appointed seasons / heavens / weeks”)",
        "lxx_greek": "καιροί / οὐρανοί / κτίσις (kairoi / ouranoi / ktisis — “appointed times / heavens / creation”)",
        "nt_key": "Luke 21:24–27; 2 Peter 3:5–13; Revelation 6:12–14; Galatians 4:4",
        "preview": "Creation order, cosmic signs, and appointed prophetic seasons (mo’adim / kairoi).",
        "note": "Second Temple cosmology binds creation’s luminaries directly to God’s appointed calendar (מוֹעֲדִים / καιροί) and prophetic epochs—the exact covenant-clock grammar underlying Daniel’s seventy weeks, Luke 21’s heavenly signs, and 2 Peter 3.",
        "topic": "cosmic order, creation patterns, and appointed times",
    },
]

FALLBACK_MOTIF = {
    "type": "second_temple",
    "hebrew": "מָסֹרֶת בַּיִת שֵׁנִי (masoret Bayit Sheni — “Second Temple Jewish witness”)",
    "lxx_greek": "μαρτυρία Ἰουδαϊκή (martyria Ioudaikē — “intertestamental historical witness”)",
    "nt_key": "Luke 24:44; Romans 15:4; Hebrews 11:35–40",
    "preview": "Intertestamental historical and lexical witness illuminating the world between Malachi and Matthew.",
    "note": "Preserved as a non-canonical Second Temple witness, this passage documents the historical struggles, worship vocabulary, and scriptural habits of Jewish readers bridging the Old Testament prophets and the New Testament Apostles.",
    "topic": "intertestamental narrative and covenant witness",
}


def clean_text(raw: str) -> str:
    txt = raw.replace("\r\n", " ").replace("\n", " ")
    # Remove empty footnote bracket artifacts like '[ ]', '()', and Charles manuscript sigla markers like '**E**'
    txt = re.sub(r"\[\s*\]|\(\s*\)", "", txt)
    txt = re.sub(r"\*\*[A-Za-z0-9]{1,3}\*\*", "", txt)
    txt = re.sub(r"\s+([,;:.!?])", r"\1", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt


def extract_phrase_around(text: str, start: int, end: int) -> str:
    """Expand a regex match cleanly to a crisp 3-7 word exact substring inside text."""
    words = [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]
    if not words:
        return text[:40]
    hit_idx = 0
    for i, (ws, we) in enumerate(words):
        if ws <= start < we or (ws >= start and ws < end):
            hit_idx = i
            break
    lo = max(0, hit_idx - 2)
    hi = min(len(words) - 1, hit_idx + 3)
    # Trim trailing/leading punctuation cleanly while keeping exact substring
    p_start = words[lo][0]
    p_end = words[hi][1]
    phrase = text[p_start:p_end]
    # Trim edge punctuation characters that exist at boundary of phrase
    while len(phrase) > 6 and phrase[0] in '("\'“‘[;,:.':
        phrase = phrase[1:]
    while len(phrase) > 6 and phrase[-1] in ')"\'”’];,:.!?':
        phrase = phrase[:-1]
    phrase = phrase.strip()
    if phrase and phrase in text:
        return phrase
    raw_sub = text[start:end].strip()
    return raw_sub if raw_sub in text else text[: min(len(text), 48)].strip()


def extract_first_clause(text: str) -> str:
    words = list(re.finditer(r"\S+", text))
    if not words:
        return ""
    hi = min(len(words) - 1, 5)
    phrase = text[words[0].start() : words[hi].end()]
    while len(phrase) > 6 and phrase[-1] in ')"\'”’];,:.!?':
        phrase = phrase[:-1]
    phrase = phrase.strip()
    return phrase if phrase and phrase in text else text[: min(len(text), 40)].strip()


def annotate_verses(book: str, chapter: int, verses: list[dict], subtitle: str = "") -> tuple[str, list[dict]]:
    """Build exact-substring verified highlights (2-4 per chapter) and an accurate chapter summary."""
    meta = BOOK_META[book]
    used_motifs = set()
    used_verses = set()
    picked: list[tuple[int, dict, str]] = []  # (verse_idx, motif, phrase)

    # First pass: scan verses for distinct high-signal motifs spread across the chapter
    n = len(verses)
    for m in MOTIFS:
        if len(picked) >= 4:
            break
        best = None
        for idx, v in enumerate(verses):
            if idx in used_verses:
                continue
            txt = v["text"]
            if len(txt) < 18:
                continue
            hit = re.search(m["regex"], txt)
            if hit:
                phrase = extract_phrase_around(txt, hit.start(), hit.end())
                if phrase and phrase in txt and len(phrase) >= 4:
                    best = (idx, m, phrase)
                    break
        if best:
            picked.append(best)
            used_motifs.add(m["key"])
            used_verses.add(best[0])

    # Ensure every chapter has at least 2 highlights (or 1 for single-verse chapters)
    target_min = min(2, n)
    if len(picked) < target_min:
        for idx, v in enumerate(verses):
            if len(picked) >= target_min:
                break
            if idx in used_verses or len(v["text"]) < 12:
                continue
            phrase = extract_first_clause(v["text"])
            if phrase and phrase in v["text"]:
                picked.append((idx, FALLBACK_MOTIF, phrase))
                used_verses.add(idx)

    hl_map: dict[int, list[dict]] = {}
    topics = []
    for idx, m, phrase in picked:
        v = verses[idx]
        if m["topic"] not in topics:
            topics.append(m["topic"])
        hl_map.setdefault(idx, []).append(
            {
                "phrase": phrase,
                "type": m["type"],
                "preview": m["preview"],
                "hebrew": m["hebrew"],
                "lxx_greek": m["lxx_greek"],
                "nt_key": m["nt_key"],
                "note": m["note"],
                "confidence": "strong_echo",
            }
        )

    out_verses = []
    for idx, v in enumerate(verses):
        vo = {"verse": v["verse"], "text": v["text"], "highlights": hl_map.get(idx, [])}
        if v.get("lxx_verse") is not None:
            vo["lxx_verse"] = v["lxx_verse"]
        out_verses.append(vo)

    # Craft accurate, chapter-specific summary grounded in its actual verse count & detected topics
    opening_snippet = extract_first_clause(verses[0]["text"]) if verses else ""
    topic_str = "; ".join(topics[:3]) if topics else "Second Temple historical witness"
    sub_prefix = f"{subtitle}: " if subtitle else ""
    summary = (
        f"{sub_prefix}{book} {chapter} ({len(verses)} verses) traces {topic_str}. "
        f"Opening with “{opening_snippet}…”, this Public Domain Second Temple witness provides intertestamental context and lexical echoes linked to {meta['default_nt']}."
    )
    return summary, out_verses


def load_web_book(code: str) -> dict[int, list[dict]]:
    chapters: dict[int, list[dict]] = {}
    for line in WEB_VPL.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"^{re.escape(code)}\s+(\d+):(\d+)\s+(.*)$", line)
        if m:
            ch, vn, txt = int(m.group(1)), int(m.group(2)), clean_text(m.group(3))
            if txt:
                chapters.setdefault(ch, []).append({"verse": vn, "text": txt})
    return chapters


def load_scrollmapper_book(filename: str, book: str = "") -> dict[int, list[dict]]:
    data = json.loads((ST_SRC / filename).read_text(encoding="utf-8"))
    out: dict[int, list[dict]] = {}
    for ch_obj in data["books"][0]["chapters"]:
        ch_num = int(ch_obj["chapter"])
        raw_vs = []
        for idx, v in enumerate(ch_obj.get("verses", []), start=1):
            txt = clean_text(v.get("text", ""))
            if txt:
                raw_vs.append((int(v.get("verse") or idx), txt))

        # Clean source-specific duplicate/transposed verse artifacts in R. H. Charles editions
        if book == "Psalms of Solomon" and len(raw_vs) >= 2 and raw_vs[0][0] == 1 and raw_vs[1][0] == 1:
            # Merge superscription cleanly into verse 1
            raw_vs[1] = (1, f"[{raw_vs[0][1]}] {raw_vs[1][1]}")
            raw_vs = raw_vs[1:]

        if book == "1 Enoch" and ch_num == 106:
            # Merge Charles's broken v.8 continuation labeled '1' into v.8
            merged = []
            for vn, txt in raw_vs:
                if vn == 1 and merged and merged[-1][0] == 8:
                    merged[-1] = (8, f"{merged[-1][1]} And I {txt}")
                else:
                    merged.append((vn, txt))
            raw_vs = merged

        # Deduplicate repeated parallel Greek/Ethiopic verse numbers (1 Enoch 22, 27, 32) keeping first complete witness
        seen: dict[int, str] = {}
        for vn, txt in raw_vs:
            if vn not in seen:
                seen[vn] = txt
        vs = [{"verse": vn, "text": seen[vn]} for vn in sorted(seen.keys())]
        if vs:
            out[ch_num] = vs

    # Restore 1 Enoch ch. 44 (1-verse chapter from R. H. Charles 1912 omitted in Scrollmapper JSON)
    if book == "1 Enoch" and 44 not in out:
        out[44] = [
            {
                "verse": 1,
                "text": "Also another phenomenon I saw in regard to the lightnings: how some of the stars arise and become lightnings and cannot part with their new form.",
            }
        ]
    return out


def load_patriarchs_12() -> dict[int, tuple[str, str, list[dict]]]:
    """Load the 12 Testaments as chapters 1..12, stripping leading Roman numeral header lines."""
    out: dict[int, tuple[str, str, list[dict]]] = {}
    for ch_num, (slug, short_name, full_sub) in enumerate(PATRIARCH_NAMES, start=1):
        fname = f"etc_en_church_history_ante-nicene_the-twelve-patriarchs-{slug}_the-twelve-patriarchs-{slug}.json"
        data = json.loads((ST_SRC / fname).read_text(encoding="utf-8"))
        raw_vs = data["books"][0]["chapters"][0]["verses"]
        vs = []
        v_counter = 0
        for v in raw_vs:
            txt = clean_text(v.get("text", ""))
            if not txt:
                continue
            # Skip standalone Roman numeral / heading lines at top of each Testament
            if v_counter == 0 and re.match(r"^(?:The Twelve Patriarchs:\s*)?[IVX]+\.?$", txt):
                continue
            if v_counter == 0 and re.match(r"^[—–-]\s*The Testament of ", txt):
                continue
            v_counter += 1
            vs.append({"verse": v_counter, "text": txt})
        out[ch_num] = (f"T. {short_name}", full_sub, vs)
    return out


def write_st_chapter(
    book: str,
    chapter: int,
    verses_raw: list[dict],
    *,
    manifest_badge: str | None = None,
    chapter_subtitle: str = "",
) -> Path:
    meta = BOOK_META[book]
    summary, verses = annotate_verses(book, chapter, verses_raw, subtitle=chapter_subtitle)
    badge = manifest_badge or (
        f"{meta['badge_prefix']} {chapter}"
        if meta["badge_prefix"] in ("LXX", "4 Ezra", "1 En", "Jub", "Ps Sol", "As Mos", "2 Bar")
        else meta["badge_prefix"]
    )
    out = {
        "book": book,
        "chapter": chapter,
        "testament": "ST",
        "st_category": meta["st_category"],
        "translation": meta["translation"],
        "manifest_badge": badge,
        "chapter_summary": summary,
        "lxx_structural_note": meta["structural_note"],
        "anchors": [],
        "verses": verses,
    }
    if chapter_subtitle:
        out["chapter_subtitle"] = chapter_subtitle

    # Validate exact substrings & glosses before writing
    for v in verses:
        for h in v["highlights"]:
            assert h["phrase"] in v["text"], f"Phrase mismatch in {book} {chapter}:{v['verse']}: {h['phrase']!r}"
            assert ct.has_english_gloss(h["hebrew"]), f"Missing English gloss in hebrew: {h['hebrew']!r}"
            assert ct.has_english_gloss(h["lxx_greek"]), f"Missing English gloss in lxx_greek: {h['lxx_greek']!r}"

    slug = ct.slug_for(book, chapter)
    target = CHAPTERS_DIR / f"{slug}.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return target


def build_all() -> None:
    bidx = ct.load_brenton_index()
    written = 0
    counts_by_book: list[tuple[str, int]] = []

    # 1. Core Brenton 1851 LXX Apocrypha (14 multi/single-chapter books directly in Brenton)
    brenton_books = [
        ("Tobit", "TOB"),
        ("Judith", "JDT"),
        ("Wisdom of Solomon", "WIS"),
        ("Sirach", "SIR"),
        ("Baruch", "BAR"),
        ("Letter of Jeremiah", "EPJ"),
        ("Susanna", "SUS"),
        ("Bel and the Dragon", "BEL"),
        ("1 Esdras", "1ES"),
        ("Prayer of Manasseh", "PRM"),
        ("1 Maccabees", "1MA"),
        ("2 Maccabees", "2MA"),
        ("3 Maccabees", "3MA"),
        ("4 Maccabees", "4MA"),
    ]
    for book, code in brenton_books:
        ch_nums = sorted(ch for (c, ch) in bidx.keys() if c == code)
        for ch in ch_nums:
            vmap = bidx[(code, ch)]
            vs = [{"verse": vn, "text": clean_text(vmap[vn])} for vn in sorted(vmap.keys()) if clean_text(vmap[vn])]
            write_st_chapter(book, ch, vs)
            written += 1
        counts_by_book.append((book, len(ch_nums)))

    # 1b. Psalm 151 (from Brenton PSA 151)
    ps151_map = bidx[("PSA", 151)]
    ps151_vs = [{"verse": vn, "text": clean_text(ps151_map[vn])} for vn in sorted(ps151_map.keys())]
    write_st_chapter("Psalm 151", 1, ps151_vs, manifest_badge="LXX Ps 151")
    written += 1
    counts_by_book.append(("Psalm 151", 1))

    # 1c. Prayer of Azariah & Song of the Three Young Men (LXX Daniel 3:24–90 from Brenton DNG 3)
    dng3 = bidx[("DNG", 3)]
    azar_vs = []
    for idx, lxx_v in enumerate(range(24, 91), start=1):
        if lxx_v in dng3:
            azar_vs.append({"verse": idx, "lxx_verse": lxx_v, "text": clean_text(dng3[lxx_v])})
    write_st_chapter(
        "Prayer of Azariah",
        1,
        azar_vs,
        manifest_badge="LXX Dan 3:24–90",
        chapter_subtitle="Song of the Three Young Men",
    )
    written += 1
    counts_by_book.append(("Prayer of Azariah", 1))

    # 1d. 2 Esdras (4 Ezra, 16 chapters from WEB Public Domain 4ES)
    es2_chs = load_web_book("4ES")
    for ch in sorted(es2_chs.keys()):
        write_st_chapter("2 Esdras", ch, es2_chs[ch])
        written += 1
    counts_by_book.append(("2 Esdras", len(es2_chs)))

    # 2 & 3 & 4. Scrollmapper Public Domain Pseudepigrapha
    sm_books = [
        ("1 Enoch", "sources_en_1-enoch_1-enoch.json"),
        ("Jubilees", "sources_en_book-of-jubilees_book-of-jubilees.json"),
        ("Psalms of Solomon", "sources_en_psalms-of-solomon_psalms-of-solomon.json"),
        ("Assumption of Moses", "sources_en_assumption-of-moses_assumption-of-moses.json"),
        ("2 Baruch", "sources_en_2-baruch_2-baruch.json"),
    ]
    for book, fname in sm_books:
        ch_map = load_scrollmapper_book(fname, book=book)
        for ch in sorted(ch_map.keys()):
            write_st_chapter(book, ch, ch_map[ch])
            written += 1
        counts_by_book.append((book, len(ch_map)))

    # 4b. Testaments of the Twelve Patriarchs (12 chapters = Reuben .. Benjamin)
    pat_map = load_patriarchs_12()
    for ch in sorted(pat_map.keys()):
        badge, sub, vs = pat_map[ch]
        write_st_chapter(
            "Testaments of the Twelve Patriarchs",
            ch,
            vs,
            manifest_badge=badge,
            chapter_subtitle=sub,
        )
        written += 1
    counts_by_book.append(("Testaments of the Twelve Patriarchs", len(pat_map)))

    # Rebuild manifest.json cleanly
    ct.rebuild_manifest()
    print(f"DONE! Wrote {written} Second Temple / Apocrypha chapters across {len(counts_by_book)} books:")
    for b, c in counts_by_book:
        print(f"  {b:38s}: {c:3d} chapters")


if __name__ == "__main__":
    build_all()
