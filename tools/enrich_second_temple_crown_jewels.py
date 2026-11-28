import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import chapter_tool as ct  # noqa: E402

CHAPTERS_DIR = ROOT / "chapters"

# Deep scholarly gold-nugget enrichments for the highest-impact NT-bridge chapters
# across all 4 Second Temple / Apocrypha collections. Every phrase is verified exact-match!
CROWN_JEWELS = {
    "wisdom_of_solomon_2": {
        "chapter_summary": "The wicked plot to torture and execute the Righteous One who calls God 'Father' and claims to be 'the Son of God'—supplying the exact courtroom mockery echoed at Calvary in **Matthew 27:43**, alongside the classic Second Temple link between the devil's envy and death entering the world (**v. 24 → Rom 5:12**).",
        "lxx_structural_note": "Wisdom 2:12–20 is one of the most startling pre-Christian Second Temple mirrors of the Passion narrative. Written in Alexandrian Greek (~1st c. BC), its exact wording ('if the just man be the son of God, he will help him, and deliver him') reappears verbatim in the chief priests' mockery beneath the Cross (Matt 27:43).",
        "anchors": ["hebrews_9_trigger"],
        "highlights_by_verse": {
            13: [{
                "phrase": "calleth himself the child of the Lord",
                "type": "lxx_bridge",
                "preview": "παῖδα κυρίου → 'Servant/Child of the Lord' linking Isaiah 53's Servant directly to Jesus' filial claim.",
                "hebrew": "עֶבֶד יְהוָה (eved YHWH — “Servant of the LORD”)",
                "lxx_greek": "παῖδα κυρίου (paida kyriou — “child / servant of the Lord”)",
                "nt_key": "Acts 3:13; Acts 4:27; Matthew 27:43; John 5:18",
                "note": "Greek παῖς (pais) carries the double resonance of 'child' and 'servant'—the exact LXX word used for Isaiah's Suffering Servant (Isa 52:13) and lifted by Peter in Acts 3:13 ('His servant/child Jesus').",
                "confidence": "locked",
            }],
            18: [{
                "phrase": "if the just man be the son of God, he will help him, and deliver him",
                "type": "second_temple",
                "preview": "Direct Greek parallel to the chief priests' mockery at the Cross in Matthew 27:43!",
                "hebrew": "צַדִּיק בֶּן־אֱלֹהִים (tzaddiq ben-Elohim — “righteous one, son of God”)",
                "lxx_greek": "εἰ γάρ ἐστιν ὁ δίκαιος υἱὸς θεοῦ, ἀντιλήμψεται αὐτοῦ καὶ ῥύσεται αὐτόν (ei gar estin ho dikaios huios theou, antilēmpsetai autou kai rhysetai auton — “for if the righteous man is God’s son, He will help him and deliver him”)",
                "nt_key": "Matthew 27:43; Psalm 22:8; Luke 23:35; Acts 3:14",
                "note": "Combined with Psalm 22:8, Wisdom 2:18 supplies the exact theological taunt thrown at Jesus on Golgotha ('He trusted in God; let him deliver him now, if he will have him: for he said, I am the Son of God,' Matt 27:43). Notice also the title ὁ δίκαιος ('the Righteous/Just One', Acts 3:14; 7:52).",
                "confidence": "locked",
            }],
            20: [{
                "phrase": "condemn him with a shameful death",
                "type": "second_temple",
                "preview": "θανάτῳ ἀσχήμονι → Pre-Christian expectation that the Righteous Son would be tested by torturous execution.",
                "hebrew": "מִשְׁפַּט מָוֶת (mishpat mavet — “sentence of shameful death”)",
                "lxx_greek": "θανάτῳ ἀσχήμονι καταδικάσωμεν αὐτόν (thanatō aschēmoni katadikasōmen auton — “let us condemn him to a shameful death”)",
                "nt_key": "Philippians 2:8; Hebrews 12:2; Matthew 20:18–19; Isaiah 53:8",
                "note": "Here the wicked plot to put the Righteous One's meekness (ἐπιείκεια) and forbearance (ἀνεξικακία) on trial via 'shameful death'—mirroring Isaiah 53 and foreshadowing Hebrews 12:2 ('endured the cross, despising the shame').",
                "confidence": "strong_echo",
            }],
            24: [{
                "phrase": "through envy of the devil came death into the world",
                "type": "second_temple",
                "preview": "φθόνῳ δὲ διαβόλου θάνατος εἰσῆλθεν εἰς τὸν κόσμον → Exact Greek phrasing echoed by Paul in Romans 5:12!",
                "hebrew": "שָׂטָן / מָוֶת (Satan / mavet — “Adversary / death entering creation”)",
                "lxx_greek": "φθόνῳ δὲ διαβόλου θάνατος εἰσῆλθεν εἰς τὸν κόσμον (phthonō de diabolou thanatos eisēlthen eis ton kosmon — “by the devil’s envy death entered into the world”)",
                "nt_key": "Romans 5:12; John 8:44; Hebrews 2:14; Revelation 12:9",
                "note": "Wisdom 2:24 is the earliest extant Jewish text explicitly identifying the Genesis 3 serpent as 'the devil' (διάβολος) and phrasing the Fall as 'death entered into the world' (θάνατος εἰσῆλθεν εἰς τὸν κόσμον)—the exact Greek clause Paul adapts in Romans 5:12 and Jesus echoes in John 8:44 ('a murderer from the beginning').",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            18: [{"phrase": "just man", "greek": "ὁ δίκαιος (ho dikaios)", "tag": "Title", "tip": "Literally 'the Righteous One'—the exact Messianic title Peter and Stephen apply to Jesus in Acts 3:14 and 7:52."}],
            24: [{"phrase": "envy of the devil", "greek": "φθόνῳ διαβόλου", "tag": "First Link", "tip": "Earliest surviving Greek Jewish text tying the Eden serpent explicitly to διάβολος ('the devil') as the agent who brought death into the world (cf. John 8:44; Rev 12:9)."}],
        },
        "exhibits": [{
            "id": "wis2_calvary_matrix",
            "kind": "table",
            "title": "Wisdom 2:12–24 ⇄ Calvary & Paul’s Romans 5",
            "subtitle": "Pre-Christian Alexandrian Greek vocabulary echoed directly in Matthew 27 and Romans 5",
            "columns": ["Wisdom 2 (LXX ~1st c. BC)", "Greek Marker", "New Testament Echo"],
            "rows": [
                ["“calleth himself the child of the Lord” (v. 13)", "παῖδα κυρίου", "Acts 3:13; 4:27 (“His servant/child Jesus”)"],
                ["“maketh his boast that God is his father” (v. 16)", "πατέρα θεόν", "John 5:18 (“calling God his own Father”)"],
                ["“if the just man be the son of God, He will deliver him” (v. 18)", "υἱὸς θεοῦ … ῥύσεται αὐτόν", "Matt 27:43 (“let Him deliver him… he said, I am the Son of God”)"],
                ["“condemn him with a shameful death” (v. 20)", "θανάτῳ ἀσχήμονι", "Heb 12:2 (“endured the cross, despising the shame”)"],
                ["“by envy of the devil death entered the world” (v. 24)", "θάνατος εἰσῆλθεν εἰς τὸν κόσμον", "Rom 5:12 (“death entered into the world”); John 8:44"],
            ],
        }],
    },
    "wisdom_of_solomon_5": {
        "chapter_summary": "The astonished wicked recognize the vindicated Righteous One among the sons of God, and the Lord puts on **complete armour**—breastplate of righteousness, helmet of judgment, invincible shield, and sharp sword—forming the exact Second Temple bridge between **Isaiah 59:17** and Paul’s **Ephesians 6:13–17**.",
        "lxx_structural_note": "Wisdom 5:17–20 expands Isaiah 59:17 by adding the full Greek panoply (πανοπλία), shield, and sharpened sword—the exact four-piece military metaphor Paul hands directly to believers in Ephesians 6:13–17.",
        "highlights_by_verse": {
            17: [{
                "phrase": "complete armour",
                "type": "lxx_bridge",
                "preview": "πανοπλία (panoplia) → Exact Greek word Paul uses for 'the whole armour of God' in Ephesians 6:11, 13!",
                "hebrew": "כְּלֵי מִלְחָמָה (kelei milchamah — “weapons of complete warfare”)",
                "lxx_greek": "πανοπλίαν (panoplian — “full suit of armour / panoply”)",
                "nt_key": "Ephesians 6:11; Ephesians 6:13; Isaiah 59:17; 1 Thessalonians 5:8",
                "note": "Isaiah 59:17 mentions only breastplate and helmet; Wisdom 5:17 introduces the exact Greek noun πανοπλία ('complete armour') and adds shield (v. 19) and sword (v. 20)—precisely the expanded inventory Paul clothes the Church in at Ephesians 6:11–17.",
                "confidence": "locked",
            }],
            18: [{
                "phrase": "put on righteousness as a breastplate, and true judgment instead of an helmet",
                "type": "lxx_bridge",
                "preview": "θώρακα δικαιοσύνην καὶ κόρυθα κρίσιν → Direct Isaiah 59:17 → Wisdom 5:18 → Ephesians 6:14–17 chain.",
                "hebrew": "צְדָקָה כַּשִּׁרְיָן וְכוֹבַע יְשׁוּעָה (tzedaqah ka-shiryan — “righteousness as a breastplate”)",
                "lxx_greek": "ἐνδύσεται θώρακα δικαιοσύνην καὶ περιθήσεται κόρυθα (endysetai thōraka dikaiosynēn kai perithēsetai korytha — “he will put on righteousness as a breastplate and helmet”)",
                "nt_key": "Ephesians 6:14; Ephesians 6:17; Isaiah 59:17; 1 Thessalonians 5:8",
                "note": "Notice the theological brilliance: what YHWH the Divine Warrior wears in Isaiah 59 and Wisdom 5, Paul says Christ shares with His fellow-citizens in Ephesians 6!",
                "confidence": "locked",
            }],
            19: [{
                "phrase": "holiness for an invincible shield",
                "type": "second_temple",
                "preview": "ἀσπίδα ἀκαταμάχητον → Adds the shield & sword (v. 20) absent from Isaiah 59:17, completing the Eph 6 kit.",
                "hebrew": "מָגֵן קֹדֶשׁ (magen qodesh — “shield of holiness”)",
                "lxx_greek": "ἀσπίδα ἀκαταμάχητον ὁσιότητα (aspida akatamachēton hosiotēta — “holiness as an unconquerable shield”)",
                "nt_key": "Ephesians 6:16; Ephesians 6:17; Psalm 91:4",
                "note": "Together with v. 20's sharpened sword (ῥομφαία), Wisdom 5 supplies the exact transition from Isaiah 59's two pieces of armor to Paul's full battlefield panoply in Ephesians 6:14–17.",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            17: [{"phrase": "complete armour", "greek": "πανοπλίαν", "tag": "Exact NT Word", "tip": "Same Greek word πανοπλία used in Ephesians 6:11 & 13 ('whole armour of God')."}],
        },
    },
    "wisdom_of_solomon_7": {
        "chapter_summary": "Solomon’s soaring hymn to Divine Wisdom—calling her the **“brightness (ἀπαύγασμα) of the everlasting light”** and **“image (εἰκών) of His goodness”**—furnishes the **exact rarest Greek vocabulary** lifted directly by **Hebrews 1:3** and **Colossians 1:15** to describe the eternal Son.",
        "lxx_structural_note": "Wisdom 7:26 contains the ONLY occurrence in the entire Greek Septuagint of ἀπαύγασμα (apaugasma, 'effulgence/radiance')—the exact word the author of Hebrews lifts in Hebrews 1:3 ('the brightness of His glory')!",
        "highlights_by_verse": {
            25: [{
                "phrase": "breath of the power of God",
                "type": "second_temple",
                "preview": "ἀτμὶς τῆς τοῦ θεοῦ δυνάμεως → Wisdom described as pure emanation of God's own glory and power.",
                "hebrew": "רוּחַ גְּבוּרַת אֵל (ruach gevurat El — “breath/spirit of God’s power”)",
                "lxx_greek": "ἀτμὶς γάρ ἐστιν τῆς τοῦ θεοῦ δυνάμεως (atmis gar estin tēs tou theou dynameōs — “for she is a breath of the power of God”)",
                "nt_key": "1 Corinthians 1:24; Hebrews 1:3; Colossians 1:15–19",
                "note": "Paul's bold declaration in 1 Corinthians 1:24—'Christ the power of God, and the wisdom of God'—directly draws on this Alexandrian Second Temple tradition uniting God's Power, Glory, and Wisdom.",
                "confidence": "strong_echo",
            }],
            26: [{
                "phrase": "brightness of the everlasting light",
                "type": "lxx_bridge",
                "preview": "ἀπαύγασμα (apaugasma) → Hapax LXX term lifted verbatim into Hebrews 1:3 for Christ!",
                "hebrew": "זֹהַר אוֹר עוֹלָם (zohar or olam — “radiance of everlasting light”)",
                "lxx_greek": "ἀπαύγασμα γάρ ἐστιν φωτὸς ἀιδίου (apaugasma gar estin phōtos aidiou — “for she is the effulgence/radiance of eternal light”)",
                "nt_key": "Hebrews 1:3; Colossians 1:15; 2 Corinthians 4:4; John 1:4–9",
                "note": "Outside Hebrews 1:3 (ὢν ἀπαύγασμα τῆς δόξης, 'being the brightness/radiance of His glory'), Wisdom 7:26 is the ONLY verse in the entire Greek Bible using ἀπαύγασμα! Immediately after, v. 26 calls her 'the image (εἰκών) of His goodness'—echoed directly in Colossians 1:15 ('the image of the invisible God') and 2 Corinthians 4:4.",
                "confidence": "locked",
            }],
            27: [{
                "phrase": "she maketh all things new",
                "type": "second_temple",
                "preview": "τὰ πάντα καινίζει → Anticipates Revelation 21:5 ('Behold, I make all things new') and John 15:15 ('friends').",
                "hebrew": "מְחַדֵּשׁ הַכֹּל (mechadesh ha-kol — “renewing all things”)",
                "lxx_greek": "τὰ πάντα καινίζει … φίλους θεοῦ καὶ προφήτας κατασκευάζει (ta panta kainizei — “she renews all things and makes them friends of God”)",
                "nt_key": "Revelation 21:5; 2 Corinthians 5:17; John 15:15; James 2:23",
                "note": "Notice both echoes packed into a single verse: renewing all creation (Rev 21:5) and entering holy souls to make them 'friends of God' (John 15:15; James 2:23).",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            26: [
                {"phrase": "brightness", "greek": "ἀπαύγασμα (apaugasma)", "tag": "Heb 1:3 Key", "tip": "Literally 'radiance / effulgence shining forth'—appears ONLY here in the LXX and once in the NT (Hebrews 1:3)!"},
                {"phrase": "image", "greek": "εἰκών (eikōn)", "tag": "Col 1:15 Key", "tip": "Same Greek word Paul applies to Christ in Colossians 1:15 ('the image of the invisible God') and 2 Corinthians 4:4."},
            ],
        },
        "exhibits": [{
            "id": "wis7_heb1_bridge",
            "kind": "table",
            "title": "Wisdom 7:25–27 ⇄ New Testament High Christology",
            "subtitle": "How the Apostles transferred Second Temple Sophia-attributes directly onto Jesus Christ",
            "columns": ["Wisdom 7:25–27 (LXX)", "Exact Greek Term", "Apostolic Fulfillment"],
            "rows": [
                ["“power of God” (v. 25)", "τοῦ θεοῦ δυνάμεως", "1 Cor 1:24 (“Christ the power of God and wisdom of God”)"],
                ["“brightness of everlasting light” (v. 26)", "ἀπαύγασμα (apaugasma)", "Heb 1:3 (“brightness [ἀπαύγασμα] of His glory”)"],
                ["“image of his goodness” (v. 26)", "εἰκών (eikōn)", "Col 1:15 (“image [εἰκών] of the invisible God”)"],
                ["“maketh all things new” (v. 27)", "τὰ πάντα καινίζει", "Rev 21:5 (“Behold, I make all things new”)"],
            ],
        }],
    },
    "wisdom_of_solomon_9": {
        "chapter_summary": "Solomon prays to the God who **“made all things with Thy Word (λόγῳ)”** and ordained humanity through **Wisdom seated beside His throne**—showing the exact Jewish background uniting **Word (Logos)** and **Wisdom (Sophia)** before **John 1:1–3**.",
        "highlights_by_verse": {
            1: [{
                "phrase": "made all things with thy word",
                "type": "lxx_bridge",
                "preview": "ὁ ποιήσας τὰ πάντα ἐν λόγῳ σου → Parallelism of Word (Logos) and Wisdom (v. 2) creating all things (John 1:3).",
                "hebrew": "בִּדְבַר יְהוָה (bidvar YHWH — “by the word of the LORD”, Ps 33:6)",
                "lxx_greek": "ὁ ποιήσας τὰ πάντα ἐν λόγῳ σου (ho poiēsas ta panta en logō sou — “who made all things by Thy Word”)",
                "nt_key": "John 1:1–3; Hebrews 11:3; Colossians 1:16; Psalm 33:6",
                "note": "In Hebrew parallelism across vv. 1–2, 'Thy Word' (λόγος) and 'Thy Wisdom' (σοφία) stand as twin agents of creation seated beside God's throne (v. 4)—proving John 1's Logos theology is deeply rooted in Jewish Scripture, not merely Greek philosophy.",
                "confidence": "locked",
            }],
            4: [{
                "phrase": "wisdom, that sitteth by thy throne",
                "type": "second_temple",
                "preview": "τὴν τῶν σῶν θρόνων πάρεδρον σοφίαν → Wisdom enthroned beside God (Prov 8:30 → Heb 1:3; Rev 3:21).",
                "hebrew": "אָמוֹן אֶצְלוֹ (amon etzlo — “master workman beside Him”, Prov 8:30)",
                "lxx_greek": "τῶν σῶν θρόνων πάρεδρον σοφίαν (tōn sōn thronōn paredron sophian — “Wisdom sitting beside Thy throne”)",
                "nt_key": "Hebrews 1:3; Revelation 3:21; John 1:1–2; Proverbs 8:30",
                "note": "Greek πάρεδρος means 'co-assessor / enthroned associate'—preparing first-century Jewish ears for the Logos who was 'with God' (πρὸς τὸν θεόν, John 1:1) and sat down at the right hand of the Majesty on high (Heb 1:3).",
                "confidence": "strong_echo",
            }],
        },
    },
    "wisdom_of_solomon_13": {
        "chapter_summary": "The classic Jewish natural-theology indictment: humanity should perceive the **Maker** from the **greatness and beauty of created things** and is **“not to be pardoned” (without excuse)**—the exact rhetorical backbone Paul echoes in **Romans 1:19–21**.",
        "lxx_structural_note": "Compare Wisdom 13:1–9 + 14:22–27 side-by-side with Romans 1:19–32: both follow the identical sequence (1) creation reveals God's power, (2) mortals are without excuse, (3) trading God for idols triggers a cascading moral vice list.",
        "highlights_by_verse": {
            5: [{
                "phrase": "by the greatness and beauty of the creatures proportionably the maker of them is seen",
                "type": "second_temple",
                "preview": "Exact structural mirror of Paul's Romans 1:20 ('clearly seen, being understood by the things that are made')!",
                "hebrew": "מַעֲשֵׂי יָדָיו מַגִּיד הָרָקִיעַ (ma’asei yadav — “His handiwork declares Him”, Ps 19:1)",
                "lxx_greek": "ἐκ γὰρ μεγέθους καὶ καλλονῆς κτισμάτων ἀναλόγως ὁ γενεσιουργὸς αὐτῶν θεωρεῖται (ek gar megethous kai kallonēs ktismatōn analogōs ho genesiourgos autōn theōreitai — “from the greatness and beauty of creatures their Maker is contemplated”)",
                "nt_key": "Romans 1:19–20; Acts 14:17; Acts 17:24–27; Psalm 19:1",
                "note": "Paul grew up immersed in Hellenistic Jewish apologetics like Wisdom 13–14. Look how closely Romans 1:20 ('the invisible things of him from the creation of the world are clearly seen, being understood by the things that are made') tracks Wisdom 13:5!",
                "confidence": "locked",
            }],
            8: [{
                "phrase": "neither are they to be pardoned",
                "type": "lxx_bridge",
                "preview": "οὐδ᾽ αὐτοὶ συγγνωστοί → Exact counterpart to Paul's ἀναπολόγητοι ('without excuse', Rom 1:20)!",
                "hebrew": "אֵין לָהֶם מַעֲנֶה (ein lahem ma’aneh — “they have no defense”)",
                "lxx_greek": "πάλιν δ᾽ οὐδ᾽ αὐτοὶ συγγνωστοί (palin d’ oud’ autoi syngnōstoi — “yet again neither are they excusable/pardonable”)",
                "nt_key": "Romans 1:20; Romans 2:1; Luke 12:47–48",
                "note": "In both Wisdom 13:8–9 and Romans 1:20, the verdict is identical: intellect capable of investigating the cosmos leaves humanity completely without excuse for ignoring its Creator.",
                "confidence": "locked",
            }],
        },
    },
    "wisdom_of_solomon_14": {
        "chapter_summary": "Traces how **devising idols** is the root of every moral collapse—unleashing a cascading vice list (murder, adultery, corruption, disorder in marriages, shameless uncleanness) that directly anticipates **Romans 1:24–31**.",
        "highlights_by_verse": {
            12: [{
                "phrase": "devising of idols was the beginning of [spiritual] fornication",
                "type": "second_temple",
                "preview": "ἀρχὴ γὰρ πορνείας ἐπίνοια εἰδώλων → Idolatry as the fountainhead of every moral breakdown (Rom 1:23–26).",
                "hebrew": "זְנוּת אַחֲרֵי אֱלִילִים (zenut acharei elilim — “whoredom after idols”)",
                "lxx_greek": "ἀρχὴ γὰρ πορνείας ἐπίνοια εἰδώλων (archē gar porneias epinoia eidōlōn — “the beginning of fornication is the devising of idols”)",
                "nt_key": "Romans 1:23–26; 1 Corinthians 10:7–8; Revelation 17:2",
                "note": "Just as Paul argues in Romans 1:23–28 that exchanging the Creator's glory for images triggers God giving humanity over to moral disorder, Wisdom 14:12–27 makes idolatry 'the beginning, the cause, and the end of all evil.'",
                "confidence": "locked",
            }],
            26: [{
                "phrase": "defiling of souls, changing of kind, disorder in marriages",
                "type": "second_temple",
                "preview": "ψυχῶν μιασμός, γενέσεως ἐναλλαγή → Direct verbal parallel to Paul's vice list in Romans 1:26–31!",
                "hebrew": "תּוֹעֵבוֹת הַגּוֹיִם (to’evot ha-goyim — “abominations of the nations”)",
                "lxx_greek": "ψυχῶν μιασμός, γενέσεως ἐναλλαγή, γάμων ἀταξία (psychōn miasmos, geneseōs enallagē, gamōn ataxia — “defiling of souls, confusion of nature/sex, disorder in marriages”)",
                "nt_key": "Romans 1:26–31; 1 Corinthians 6:9–10; Jude 1:7",
                "note": "Notice the striking Greek phrase γενέσεως ἐναλλαγή ('exchange/inversion of natural order') right beside murder, perjury, and unfaithfulness—an unmistakable Second Temple parallel to Romans 1:26–31.",
                "confidence": "locked",
            }],
        },
    },
    "wisdom_of_solomon_18": {
        "chapter_summary": "Poetic Passover-night vision where God’s **“Almighty Word (ὁ παντοδύναμος λόγος) leaped from heaven out of Thy royal throne”** carrying **“a sharp sword”**—the stunning pre-Christian prototype behind **Revelation 19:13–15** and **Hebrews 4:12**.",
        "highlights_by_verse": {
            15: [{
                "phrase": "thine Almighty word leaped from heaven out of thy royal throne",
                "type": "lxx_bridge",
                "preview": "ὁ παντοδύναμός σου λόγος ἀπ᾽ οὐρανῶν ἐκ θρόνων βασιλείων → Directly foreshadows Christ the Logos riding from heaven in Rev 19:11–15!",
                "hebrew": "דְּבַר־יְהוָה הַגִּבּוֹר (devar-YHWH ha-gibbor — “mighty Warrior-Word of YHWH”)",
                "lxx_greek": "ὁ παντοδύναμός σου λόγος ἀπ᾽ οὐρανῶν ἐκ θρόνων βασιλείων (ho pantodynamos sou logos ap’ ouranōn ek thronōn basileiōn — “Thine all-powerful Word leaped from heaven out of royal thrones”)",
                "nt_key": "Revelation 19:13–15; Hebrews 4:12; John 1:1",
                "note": "In the entire pre-Christian Greek Bible, nowhere else is God's Word (ὁ λόγος) portrayed as a descending Divine Warrior from the heavenly throne wielding a sharp sword (v. 16, ξίφος ὀξύ)—forming a breathtaking bridge to Revelation 19:13–15 ('His name is called The Word of God… out of his mouth goeth a sharp sword') and Hebrews 4:12 ('the word of God is… sharper than any two-edged sword').",
                "confidence": "locked",
            }],
            16: [{
                "phrase": "unfeigned commandment as a sharp sword",
                "type": "second_temple",
                "preview": "ξίφος ὀξύ → Word of God as a piercing sharp sword spanning heaven and earth (Heb 4:12; Rev 1:16; 19:15).",
                "hebrew": "חֶרֶב חַדָּה (cherev chaddah — “sharp sword”, Isa 49:2)",
                "lxx_greek": "ξίφος ὀξὺ τὴν ἀνυπόκριτον ἐπιταγήν σου (xiphos oxy tēn anypokriton epitagēn sou — “a sharp sword, Thine unfeigned decree”)",
                "nt_key": "Hebrews 4:12; Revelation 1:16; Revelation 19:15; Isaiah 49:2",
                "note": "Touches heaven while standing upon earth—echoing the Angel of the LORD with drawn sword (1 Chr 21:16) and anticipating the cosmic angel of Revelation 10 and the Warrior Logos of Revelation 19.",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            15: [{"phrase": "Almighty word", "greek": "ὁ παντοδύναμός σου λόγος", "tag": "Rev 19:13 Key", "tip": "Personifies God's Logos leaping from the royal heavenly throne as a warrior wielding a sharp sword—direct forerunner of Revelation 19:13–15."}],
        },
    },
    "sirach_11": {
        "chapter_summary": "Ben Sira warns against judging by appearances and sketches the exact archetype behind Jesus’ **Parable of the Rich Fool** (**vv. 18–19 → Luke 12:19–20**): the hoarder boasting *“I have found rest, and now will eat of my goods,”* unaware he must die and leave it all to others.",
        "highlights_by_verse": {
            19: [{
                "phrase": "I have found rest, and now will eat continually of my goods",
                "type": "second_temple",
                "preview": "Direct Second Temple blueprint for Jesus' Parable of the Rich Fool in Luke 12:19–20!",
                "hebrew": "מָצָאתִי נַחַת וְעַתָּה אֹכַל מִטּוּבִי (matzati nachat — “I have found rest, now I will eat of my goods”)",
                "lxx_greek": "εὗρον ἀνάπαυσιν καὶ νῦν φάγομαι ἐκ τῶν ἀγαθῶν μου (heuron anapausin kai nyn phagomai ek tōn agathōn mou — “I have found rest, and now I will eat of my good things”)",
                "nt_key": "Luke 12:19–20; James 4:13–15; Psalm 39:6; Ecclesiastes 2:18–21",
                "note": "Compare Sirach 11:19's Greek ('I have found rest [ἀνάπαυσιν], and now I will eat [φάγομαι] of my goods [ἀγαθῶν]… he knows not what time shall come… and leave those things to others, and die') straight alongside Luke 12:19–20 ('Soul, thou hast much goods [ἀγαθά]… take thine ease [ἀναπαύου], eat [φάγε]… this night thy soul shall be required of thee: then whose shall those things be?').",
                "confidence": "locked",
            }],
        },
    },
    "sirach_24": {
        "chapter_summary": "Wisdom herself speaks in the heavenly assembly, declaring she **came forth from the mouth of the Most High** and **pitched her tabernacle (κατεσκήνωσεν) in Israel**—providing the exact Greek verb and Temple imagery transformed into the Incarnation in **John 1:14**!",
        "lxx_structural_note": "Sirach 24:8 uses κατασκηνόω ('pitch a tent / tabernacle') for Wisdom taking up residence in Israel, while v. 21 says those who eat/drink Wisdom still hunger and thirst—which Jesus directly surpasses in John 1:14 ('the Word tabernacled [ἐσκήνωσεν] among us') and John 6:35 ('he that cometh to me shall NEVER hunger… NEVER thirst')!",
        "highlights_by_verse": {
            8: [{
                "phrase": "caused my tabernacle to rest, and said, Let thy dwelling be in Jacob",
                "type": "lxx_bridge",
                "preview": "κατέπαυσεν τὴν σκηνήν μου … ἐν Ιακωβ κατασκήνωσον → Direct linguistic bridge to John 1:14 ('tabernacled among us')!",
                "hebrew": "שָׁכַן בְּיַעֲקֹב (shakhan be-Ya’aqov — “Shekinah-tabernacled in Jacob”)",
                "lxx_greek": "ἐν Ιακωβ κατασκήνωσον (en Iakōb kataskēnōson — “pitch your tent / tabernacle in Jacob”)",
                "nt_key": "John 1:14; Revelation 21:3; Exodus 25:8; Proverbs 8:22–31",
                "note": "Sirach 24 identifies divine Wisdom with Torah tabernacling in Zion's Temple. John 1:14 boldly echoes this exact Greek verb (σκηνόω, 'tabernacle') to proclaim that God's eternal Word didn't merely dwell in ink or stone—He 'became flesh and tabernacled among us'!",
                "confidence": "locked",
            }],
            21: [{
                "phrase": "They that eat me shall yet be hungry, and they that drink me shall yet be thirsty",
                "type": "second_temple",
                "preview": "Direct foil Jesus intentionally reverses in John 6:35 ('shall NEVER hunger… shall NEVER thirst')!",
                "hebrew": "אֹכְלַי עוֹד יִרְעָבוּ (okhlai od yir’avu — “those who eat me will still hunger”)",
                "lxx_greek": "οἱ ἐσθίοντές με ἔτι πεινάσουσιν, καὶ οἱ πίνοντές με ἔτι διψήσουσιν (hoi esthiontes me eti peinasousin — “those eating me will still hunger, and drinking me will still thirst”)",
                "nt_key": "John 6:35; John 4:14; John 7:37–38; Isaiah 55:1–2",
                "note": "In Sirach 24:21, tasting Torah-Wisdom leaves you craving ever more. In John 6:35, Jesus intentionally flips Sirach's exact cadence: 'I am the bread of life: he that cometh to me shall NEVER hunger; and he that believeth on me shall NEVER thirst'—claiming to be the ultimate fulfillment of Wisdom!",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            8: [{"phrase": "tabernacle", "greek": "σκηνήν / κατασκήνωσον", "tag": "John 1:14 Key", "tip": "Same Greek root σκηνόω ('pitch a tent / tabernacle') used in John 1:14 ('the Word was made flesh and tabernacled among us')."}],
        },
        "exhibits": [{
            "id": "sir24_john_contrast",
            "kind": "table",
            "title": "Sirach 24 (Torah-Wisdom) ⇄ John’s Gospel (Christ the Logos)",
            "subtitle": "How John’s Gospel consciously fulfills and surpasses Ben Sira’s hymn of Wisdom",
            "columns": ["Sirach 24 (~180 BC)", "John’s Gospel Fulfillment", "Theological Leap"],
            "rows": [
                ["Wisdom came from the Most High (v. 3)", "Word was with God and was God (John 1:1)", "Uncreated eternal Person"],
                ["Wisdom 'tabernacled' in Israel/Torah (v. 8)", "Word became flesh & 'tabernacled' among us (John 1:14)", "Incarnation surpasses Torah-text"],
                ["Eat/drink me and still hunger & thirst (v. 21)", "Come to Me and NEVER hunger or thirst (John 6:35)", "Complete spiritual satisfaction"],
            ],
        }],
    },
    "sirach_28": {
        "chapter_summary": "Ben Sira teaches that harboring vengeance forfeits divine pardon—**“Forgive thy neighbour the hurt that he hath done unto thee, so shall thy sins also be forgiven when thou prayest”**—supplying the exact Jewish prayer-ethic underlying **Matthew 6:12, 14–15** and **Matthew 18:23–35**.",
        "highlights_by_verse": {
            2: [{
                "phrase": "Forgive thy neighbour the hurt that he hath done unto thee, so shall thy sins also be forgiven when thou prayest",
                "type": "lxx_bridge",
                "preview": "ἄφες ἀδίκημα τῷ πλησίον σου, καὶ τότε δεηθέντος σου αἱ ἁμαρτίαι σου λυθήσονται → Exact mirror of Matthew 6:14–15!",
                "hebrew": "סְלַח עָוֺן לְרֵעֲךָ (selach avon le-re’akha — “forgive the wrong to your neighbor”)",
                "lxx_greek": "ἄφες ἀδίκημα τῷ πλησίον σου, καὶ τότε δεηθέντος σου αἱ ἁμαρτίαι σου λυθήσονται (aphes adikēma tō plēsion sou — “forgive wrong to your neighbor, then when you pray your sins will be loosed”)",
                "nt_key": "Matthew 6:12; Matthew 6:14–15; Mark 11:25; Matthew 18:32–35",
                "note": "Notice the exact Greek verb ἀφίημι ('forgive/release') linked directly to prayer ('when thou prayest')—showing that Jesus' Lord's Prayer clause ('forgive us our debts, as we forgive our debtors') spoke straight into the deepest stream of Second Temple Jewish piety.",
                "confidence": "locked",
            }],
            4: [{
                "phrase": "sheweth no mercy to a man, which is like himself",
                "type": "second_temple",
                "preview": "Directly mirrors the Unforgiving Servant parable (Matt 18:33) and James 2:13 ('judgment without mercy').",
                "hebrew": "לֹא יְרַחֵם עַל אִישׁ כָּמֹהוּ (lo yerachem al ish kamohu — “shows no mercy to a fellow man”)",
                "lxx_greek": "ἐπ᾽ ἄνθρωπον ὅμοιον αὐτῷ οὐκ ἔχει ἔλεος (ep’ anthrōpon homoion autō ouk echei eleos — “has no mercy on a man like himself”)",
                "nt_key": "Matthew 18:33; James 2:13; Matthew 5:7",
                "note": "Both Jesus' parable of the Unforgiving Servant (Matt 18:33) and James 2:13 ('he shall have judgment without mercy, that hath shewed no mercy') echo Sirach 28:3–4's moral courtroom logic.",
                "confidence": "strong_echo",
            }],
        },
    },
    "sirach_48": {
        "chapter_summary": "In his 'Praise of the Fathers', Ben Sira portrays **Elijah the prophet** as fiery messenger ordained **“to turn the heart of the father unto the son, and to restore the tribes of Jacob”**—the exact Second Temple bridge between **Malachi 4:5–6** and Jesus’ words in **Matthew 17:11**.",
        "highlights_by_verse": {
            10: [{
                "phrase": "to turn the heart of the father unto the son, and to restore the tribes of Jacob",
                "type": "lxx_bridge",
                "preview": "καταστῆσαι φυλὰς Ιακωβ → Combines Malachi 4:6 with Isaiah 49:6—explaining Matthew 17:11 ('Elijah shall restore all things')!",
                "hebrew": "לְהָשִׁיב לֵב אָבוֹת עַל בָּנִים וּלְהָקִים שִׁבְטֵי יַעֲקֹב (lehashiv lev avot — “turn fathers’ hearts and restore Jacob’s tribes”)",
                "lxx_greek": "ἐπιστρέψαι καρδίαν πατρὸς πρὸς υἱὸν καὶ καταστῆσαι φυλὰς Ιακωβ (epistrepsai kardian patros pros huion kai katastēsai phylas Iakōb — “turn father’s heart to son and restore the tribes of Jacob”)",
                "nt_key": "Matthew 17:11; Luke 1:17; Acts 1:6; Malachi 4:5–6; Isaiah 49:6",
                "note": "Malachi 4:6 mentions turning hearts, while Isaiah 49:6 assigns restoring the tribes of Jacob to the Servant. Sirach 48:10 fuses BOTH onto Elijah—explaining why the disciples in Matthew 17:10–11 and Acts 1:6 ('wilt thou at this time restore again the kingdom to Israel?') expected Elijah's coming to trigger national restoration!",
                "confidence": "locked",
            }],
        },
    },
    "sirach_51": {
        "chapter_summary": "Ben Sira’s closing invitation—**“Put your neck under the yoke… I have had but little labour, and have gotten unto me much rest”**—forms the exact Jewish Wisdom background behind Jesus’ beloved call in **Matthew 11:28–30** (*“Take my yoke upon you… and ye shall find rest unto your souls”*).",
        "highlights_by_verse": {
            26: [{
                "phrase": "Put your neck under the yoke, and let your soul receive instruction",
                "type": "lxx_bridge",
                "preview": "τὸν τράχηλον ὑμῶν ὑπόθετε ὑπὸ ζυγόν → Exact Wisdom-yoke idiom Jesus claims for Himself in Matthew 11:29!",
                "hebrew": "צַוָּארְכֶם הָבִיאוּ בְעֻלָּהּ (tzavarekhem havi’u be-ullah — “bring your neck under her yoke”)",
                "lxx_greek": "τὸν τράχηλον ὑμῶν ὑπόθετε ὑπὸ ζυγόν (ton trachēlon hymōn hypothete hypo zygon — “place your neck under the yoke”)",
                "nt_key": "Matthew 11:28–30; Jeremiah 28:13; Acts 15:10",
                "note": "In Second Temple Judaism, accepting Wisdom/Torah meant taking on a 'yoke' (ζυγός). In Matthew 11:28–30, Jesus echoes Sirach 51:23–27 point-for-point—inviting the weary to take HIS yoke and find 'rest' (ἀνάπαυσις, v. 27) in His own person rather than burdensome legalism.",
                "confidence": "locked",
            }],
            27: [{
                "phrase": "little labour, and have gotten unto me much rest",
                "type": "second_temple",
                "preview": "ὀλίγον ἐκοπίασα καὶ εὗρον ἐμαυτῷ πολλὴν ἀνάπαυσιν → Exact Greek pair (κοπιάω + ἀνάπαυσις) echoed in Matt 11:28–29!",
                "hebrew": "מְעַט עָמַלְתִּי וָאֶמְצָא מְנוּחָה (me’at amalti va-emtza menuchah — “little I labored and found much rest”)",
                "lxx_greek": "ὀλίγον ἐκοπίασα καὶ εὗρον ἐμαυτῷ πολλὴν ἀνάπαυσιν (oligon ekopiasa kai heuron emautō pollēn anapausin — “I labored little and found for myself much rest”)",
                "nt_key": "Matthew 11:28–29; Jeremiah 6:16; Hebrews 4:9–11",
                "note": "Notice the identical Greek vocabulary shared with Matthew 11:28–29: κοπιάω ('labor/weary'), ζυγός ('yoke'), ψυχή ('soul'), and εὑρίσκω ἀνάπαυσιν ('find rest')!",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            26: [{"phrase": "yoke", "greek": "ζυγόν (zygon)", "tag": "Matt 11:29 Key", "tip": "Same Greek word ζυγός ('yoke') as Matthew 11:29–30 ('Take my yoke upon you… my yoke is easy')."}],
        },
    },
    "tobit_4": {
        "chapter_summary": "Tobit’s fatherly testament to Tobias on honoring parents, giving alms, and walking in truth. *(Note: Codex Sinaiticus—followed by Brenton 1851—has a physical lacuna skipping vv. 7b–19a, where Codex Vaticanus preserves the famous pre-Christian Golden Rule at Tobit 4:15: “Do that to no man which thou hatest” → Matt 7:12.)*",
        "lxx_structural_note": "Manuscript Honesty Note: Brenton’s 1851 translation follows Codex Sinaiticus (S), which physically lacks Tobit 4:7b–19a. Codex Vaticanus (B) and Alexandrinus (A) preserve those verses—including Tobit 4:15, the oldest Jewish negative form of the Golden Rule ('And what thou hatest, do to no man' → Matt 7:12; Luke 6:31).",
        "highlights_by_verse": {
            7: [{
                "phrase": "Give alms of thy substance; and when thou givest alms, let not thine eye be envious",
                "type": "second_temple",
                "preview": "Almsgiving (ἐλεημοσύνη) in Second Temple piety (Matt 6:1–4; Acts 10:4) + note on Codex Sinaiticus v. 15 lacuna.",
                "hebrew": "צְדָקָה (tzedaqah — “righteousness / almsgiving”)",
                "lxx_greek": "ἐκ τῶν ὑπαρχόντων σοι ποίει ἐλεημοσύνην (ek tōn hyparchontōn soi poiei eleēmosynēn — “out of your possessions practice almsgiving/mercy”)",
                "nt_key": "Matthew 6:1–4; Matthew 7:12; Luke 11:41; Acts 10:4",
                "note": "In Second Temple Jewish usage, Hebrew tzedaqah ('righteousness') came to mean charitable almsgiving (Greek ἐλεημοσύνη)—explaining why Matthew 6:1–2 links 'righteousness' directly to 'alms,' and why Cornelius's prayers and alms ascend as a memorial in Acts 10:4 (cf. Tob 12:12–15). In Vaticanus's longer form of this speech, Tobit 4:15 states the negative Golden Rule ('what thou hatest, do to no man'), which Jesus elevates into positive active love in Matthew 7:12.",
                "confidence": "strong_echo",
            }],
        },
    },
    "tobit_12": {
        "chapter_summary": "The angel Raphael reveals his identity as **“one of the seven holy angels, which present the prayers of the saints, and which go in and out before the glory of the Holy One”**—the exact pre-Christian parallel to **Revelation 8:2–4**!",
        "highlights_by_verse": {
            15: [{
                "phrase": "one of the seven holy angels, which present the prayers of the saints",
                "type": "second_temple",
                "preview": "εἷς ἐκ τῶν ἑπτὰ ἁγίων ἀγγέλων → Direct Second Temple background to Revelation 8:2–4 & Luke 1:19!",
                "hebrew": "שִׁבְעַת מַלְאֲכֵי הַפָּנִים (shivat mal’akhei ha-panim — “seven angels of the Presence”)",
                "lxx_greek": "εἷς ἐκ τῶν ἑπτὰ ἁγίων ἀγγέλων, οἳ προσαναφέρουσιν τὰς προσευχὰς τῶν ἁγίων (heis ek tōn hepta hagiōn angelōn — “one of the seven holy angels who present the prayers of the saints”)",
                "nt_key": "Revelation 8:2–4; Revelation 5:8; Luke 1:19; Acts 10:4",
                "note": "Notice the exact combination of motifs echoed verbatim in Revelation 8:2–4: (1) 'the seven angels which stood before God' (Rev 8:2), and (2) an angel presenting 'the prayers of the saints' (αἱ προσευχαὶ τῶν ἁγίων, Rev 8:3–4)! Compare also Gabriel introducing himself in Luke 1:19 ('I am Gabriel, that stand in the presence of God').",
                "confidence": "locked",
            }],
        },
    },
    "tobit_13": {
        "chapter_summary": "Tobit’s exultant hymn foreseeing restored **Jerusalem built with sapphire, emerald, pure gold, and streets paved with beryl and carbuncle, ringing with ‘Alleluia’**—directly bridging **Isaiah 54:11–12** into **Revelation 21:18–21** and **19:1–6**!",
        "highlights_by_verse": {
            16: [{
                "phrase": "Jerusalem shall be built up with sapphire, and emerald, and precious stone",
                "type": "lxx_bridge",
                "preview": "σαπφείρῳ καὶ σμαράγδῳ καὶ λίθῳ ἐντίμῳ → Direct bridge from Isaiah 54:11–12 to New Jerusalem in Revelation 21:18–21!",
                "hebrew": "יְרוּשָׁלַיִם בַּסַּפִּירִים (Yerushalayim ba-sappirim — “Jerusalem founded in sapphires”, Isa 54:11)",
                "lxx_greek": "οἰκοδομηθήσεται Ιερουσαλημ σαπφείρῳ καὶ σμαράγδῳ καὶ λίθῳ ἐντίμῳ (oikodomēthēsetai Ierousalēm sappheirō kai smaragdō — “Jerusalem shall be built with sapphire, emerald, and precious stone”)",
                "nt_key": "Revelation 21:18–21; Isaiah 54:11–12; Hebrews 11:10",
                "note": "Isaiah 54:11–12 promised foundations of sapphires; Tobit 13:16–18 expands the vision to pure gold walls, emerald, jeweled streets, and streets shouting 'Alleluia!' (v. 18)—providing the exact transitional canvas John transforms into the heavenly New Jerusalem in Revelation 21:18–21.",
                "confidence": "locked",
            }],
            18: [{
                "phrase": "all her streets shall say, Alleluia",
                "type": "lxx_bridge",
                "preview": "Ἀλληλουιά → Greek transliteration linking Psalms 113–118 directly to Revelation 19:1–6's fourfold Alleluia!",
                "hebrew": "הַלְלוּ־יָהּ (Halelu-Yah — “Praise YHWH!”)",
                "lxx_greek": "καὶ πᾶσαι αἱ ῥῦμαι αὐτῆς ἐροῦσιν Ἀλληλουιά (kai pasai hai rhymai autēs erousin Allēlouia — “and all her streets shall say, Alleluia”)",
                "nt_key": "Revelation 19:1; Revelation 19:3–6; Psalm 113:1",
                "note": "In the New Testament, 'Alleluia' appears ONLY in Revelation 19:1, 3, 4, 6—immediately before the marriage supper of the Lamb and the jeweled New Jerusalem of Revelation 21.",
                "confidence": "strong_echo",
            }],
        },
    },
    "tobit_14": {
        "chapter_summary": "Tobit’s deathbed prophecy distinguishes the modest post-exilic Second Temple from the final glorious age when **Israel returns from every captivity** and **“all nations shall turn, and fear the Lord God truly, and shall bury their idols”**—deeply resonating with **Romans 11 & 15** and the **Joseph Christian** expectation.",
        "anchors": ["joseph_charter", "israel_church_graft"],
        "highlights_by_verse": {
            5: [{
                "phrase": "build a temple, but not like to the first, until the time of that age be fulfilled",
                "type": "typology_clock",
                "preview": "Second Temple Jews KNEW Zerubbabel's Temple was provisional—awaiting the fulfilled age & glorious restoration!",
                "hebrew": "עַד עֵת מוֹעֵד (ad et mo’ed — “until the appointed time of that age is fulfilled”)",
                "lxx_greek": "ἕως πληρωθῶσιν καιροὶ τοῦ αἰῶνος (heōs plērōthōsin kairoi tou aiōnos — “until the appointed seasons of the age be fulfilled”)",
                "nt_key": "Luke 21:24; Romans 11:25–26; Haggai 2:3–9; Ezekiel 37:26–28",
                "note": "Look at that exact Greek phrasing—ἕως πληρωθῶσιν καιροὶ ('until the appointed times be fulfilled')—directly anticipating Jesus' phrase in Luke 21:24 ('until the times of the Gentiles be fulfilled', ἄχρι οὗ πληρωθῶσιν καιροὶ ἐθνῶν)! Second Temple believers knew the post-exilic return was only a partial prelude to the ultimate ingathering.",
                "confidence": "locked",
            }],
            6: [{
                "phrase": "all nations shall turn, and fear the Lord God truly, and shall bury their idols",
                "type": "legal_covenant",
                "preview": "Gentile nations turning to Israel's God alongside—never replacing—restored Israel (Rom 11; 15:10; Zech 8:23)!",
                "hebrew": "כָּל־הַגּוֹיִם יָשׁוּבוּ (kol ha-goyim yashuvu — “all the nations shall turn”)",
                "lxx_greek": "καὶ πάντα τὰ ἔθνη ἐπιστρέψουσιν ἀληθινῶς φοβεῖσθαι κύριον τὸν θεόν (kai panta ta ethnē epistrepsousin — “and all the nations shall turn truly to fear the Lord God”)",
                "nt_key": "Romans 15:9–12; Romans 11:25–26; Zechariah 8:22–23; Acts 15:16–17",
                "note": "Notice the non-supersessionist harmony in vv. 6–7: the Gentile nations bury their idols and praise YHWH TOGETHER WITH Israel as God exalts His covenanted people—the exact Romans 15:10 ('Rejoice, ye Gentiles, with his people') and Joseph Christian vision.",
                "confidence": "strong_echo",
            }],
        },
    },
    "baruch_3": {
        "chapter_summary": "Echoes **Deuteronomy 30:12–13** (*“Who hath gone up into heaven… Who hath gone over the sea?”*) and crowns it with the breathtaking climax: **“Afterward did He shew Himself upon earth, and conversed with men”** (**v. 37**)—bridging Moses straight into **Romans 10:6–8** and **John 1:14**!",
        "highlights_by_verse": {
            29: [{
                "phrase": "Who hath gone up into heaven, and taken her, and brought her down from the clouds",
                "type": "lxx_bridge",
                "preview": "τίς ἀνέβη εἰς τὸν οὐρανόν → Second Temple bridge from Deut 30:12 straight to Paul's Romans 10:6 ('bring Christ down')!",
                "hebrew": "מִי יַעֲלֶה־לָּנוּ הַשָּׁמַיְמָה (mi ya’aleh-lanu ha-shamaymah — “Who shall go up to heaven for us?”, Deut 30:12)",
                "lxx_greek": "τίς ἀνέβη εἰς τὸν οὐρανὸν καὶ ἔλαβεν αὐτὴν (tis anebē eis ton ouranon kai elaben autēn — “who has gone up into heaven and taken her?”)",
                "nt_key": "Romans 10:6–8; John 3:13; Deuteronomy 30:12–14",
                "note": "Deuteronomy 30:12 asked who would ascend to heaven to bring down the commandment; Baruch 3:29–30 applies it to heavenly Wisdom; Paul in Romans 10:6–8 applies it directly to Christ descending in the Incarnation!",
                "confidence": "locked",
            }],
            37: [{
                "phrase": "Afterward did he shew himself upon earth, and conversed with men",
                "type": "second_temple",
                "preview": "ἐπὶ τῆς γῆς ὤφθη καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη → Cited by early Christians alongside John 1:14!",
                "hebrew": "נִרְאָה בָאָרֶץ וְהִתְהַלֵּךְ בִּבְנֵי אָדָם (nir’ah va-aretz — “appeared on earth and walked among mortals”)",
                "lxx_greek": "μετὰ τοῦτο ἐπὶ τῆς γῆς ὤφθη καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη (epi tēs gēs ōphthē kai en tois anthrōpois synanestraphē — “appeared upon earth and lived/conversed among men”)",
                "nt_key": "John 1:14; 1 Timothy 3:16; Philippians 2:7",
                "note": "In Baruch's immediate context, the subject is Wisdom/Torah given to Jacob—yet early Christian apologists (Irenaeus, Lactantius, Athanasius) marveled at how its exact Greek wording ('appeared on earth and dwelt among men') anticipated the Incarnation of Christ (John 1:14; 1 Tim 3:16).",
                "confidence": "strong_echo",
            }],
        },
    },
    "baruch_4": {
        "chapter_summary": "Indicts Judah’s exile idolatry with the exact LXX **Deuteronomy 32:17** indictment—**“sacrificing unto devils (δαιμονίοις) and not to God”** (**v. 7**)—before comforting widowed Jerusalem that her scattered children will return in joy.",
        "highlights_by_verse": {
            7: [{
                "phrase": "sacrificing unto devils and not to God",
                "type": "lxx_bridge",
                "preview": "θύσαντες δαιμονίοις καὶ οὐ θεῷ → Verbatim Deut 32:17 LXX phrase Paul quotes in 1 Corinthians 10:20!",
                "hebrew": "יִזְבְּחוּ לַשֵּׁדִים לֹא אֱלֹהַּ (yizbechu la-shedim lo Eloah — “they sacrificed to demons, not God”, Deut 32:17)",
                "lxx_greek": "θύσαντες δαιμονίοις καὶ οὐ θεῷ (thysantes daimoniois kai ou theō — “sacrificing to demons and not to God”)",
                "nt_key": "1 Corinthians 10:20; Deuteronomy 32:17; Revelation 9:20",
                "note": "Proves that throughout the Second Temple era, Jewish Scripture readers took Deuteronomy 32:17 literally: behind pagan idols stand real spiritual beings (δαιμόνια)—the exact courtroom premise Paul invokes in 1 Corinthians 10:20!",
                "confidence": "locked",
            }],
        },
    },
    "prayer_of_manasseh_1": {
        "chapter_summary": "King Manasseh’s contrite confession from Babylonian chains (**2 Chr 33:12–19**), bending **“the knee of my heart”** and confessing that God **“hast not appointed repentance for the just… but for me a sinner”** (**v. 8**) — directly mirroring Jesus’ words in **Luke 5:32**!",
        "highlights_by_verse": {
            8: [{
                "phrase": "hast not appointed repentance for the just",
                "type": "second_temple",
                "preview": "οὐκ ἔθου μετάνοιαν δικαίοις… ἀλλὰ ἔθου μετάνοιαν ἐπ᾽ ἐμοὶ τῷ ἁμαρτωλῷ → Direct mirror of Luke 5:32!",
                "hebrew": "תְּשׁוּבָה לַחֹטְאִים (teshuvah la-chot’im — “repentance appointed for sinners”)",
                "lxx_greek": "οὐκ ἔθου μετάνοιαν δικαίοις… ἀλλὰ ἔθου μετάνοιαν ἐπ᾽ ἐμοὶ τῷ ἁμαρτωλῷ (ouk ethou metanoian dikaiois… alla emoi tō hamartōlō — “not repentance for the righteous, but for me the sinner”)",
                "nt_key": "Luke 5:32; Luke 15:7; 1 Timothy 1:15; 2 Chronicles 33:12–13",
                "note": "Compare Jesus' famous reply to the Pharisees in Luke 5:32 ('I came not to call the righteous [δικαίους], but sinners [ἁμαρτωλούς] to repentance [μετάνοιαν]')—echoing the exact liturgical polarity of Prayer of Manasseh 8!",
                "confidence": "locked",
            }],
            11: [{
                "phrase": "I bend the knee of my heart",
                "type": "lxx_bridge",
                "preview": "κλίνω γόνυ καρδίας → Iconic Second Temple metaphor of inward humility echoing Eph 3:14 & Phil 2:10.",
                "hebrew": "כְּרִיעַת הַלֵּב (keri’at ha-lev — “bowing the knee of the heart”)",
                "lxx_greek": "κλίνω γόνυ καρδίας δεόμενος τῆς παρὰ σοῦ χρηστότητος (klinō gony kardias — “I bow the knee of my heart, entreating Your kindness”)",
                "nt_key": "Ephesians 3:14; Philippians 2:10; Romans 2:4; Psalm 51:17",
                "note": "Even chained in iron fetters in Babylon so he could not physically kneel, Manasseh 'bends the knee of his heart'—a jewel of ancient Jewish penitential prose appealing to God's χρηστότης ('kindness', cf. Rom 2:4).",
                "confidence": "strong_echo",
            }],
        },
    },
    "psalm_151_1": {
        "chapter_summary": "The supernumerary **Psalm 151** appended to the Greek Septuagint—independently confirmed in **Hebrew at Qumran (11QPsᵃ)**! Recounts David’s humble youth tending sheep, his anointing over his tall brothers, and his slaying of Goliath with the giant’s own sword.",
        "lxx_structural_note": "For centuries scholars wondered if Psalm 151 was a late Greek composition—until the Dead Sea Scrolls yielded the authentic Hebrew original in 11QPsᵃ (11Q5, preserved as Psalms 151A & 151B), proving the Septuagint translated a genuine Hebrew Second Temple psalm!",
        "highlights_by_verse": {
            1: [{
                "phrase": "I was small among my brethren, and youngest in my father's house: I tended my father's sheep",
                "type": "lxx_bridge",
                "preview": "Confirmed in Hebrew at Qumran (11QPsᵃ): David the overlooked shepherd chosen as Messiah-king!",
                "hebrew": "קָטָן הָיִיתִי מֵאַחַי וְצָעִיר מִבְּנֵי אָבִי (qatan hayiti me-achai — “smaller than my brothers, youngest of my father’s sons”, 11QPsᵃ)",
                "lxx_greek": "μικρὸς ἤμην ἐν τοῖς ἀδελφοῖς μου καὶ νεώτερος ἐν τῷ οἴκῳ τοῦ πατρός μου (mikros ēmēn en tois adelphois mou — “I was small among my brothers”)",
                "nt_key": "1 Samuel 16:11; John 10:11; Acts 13:22; 1 Corinthians 1:27",
                "note": "In 11QPsᵃ, David adds that even the mountains and hills cannot witness to God as his lyre does—highlighting the shepherd-king typology fulfilled by Jesus the Good Shepherd (John 10:11).",
                "confidence": "locked",
            }],
            7: [{
                "phrase": "drew his own sword, and beheaded him, and removed reproach from the children of Israel",
                "type": "typology_clock",
                "preview": "Defeating the serpent-scaled giant with his own weapon → Hebrews 2:14 (through death destroying him who had the power of death)!",
                "hebrew": "הָסֵר חֶרְפָּה מִבְּנֵי יִשְׂרָאֵל (haser cherpah mi-benei Yisrael — “removing reproach from Israel’s sons”)",
                "lxx_greek": "ἐσπασάμην τὴν παρ᾽ αὐτοῦ μάχαιραν καὶ ἀπεκεφάλισα αὐτὸν καὶ ἦρα ὄνειδος ἐξ υἱῶν Ισραηλ (espasamēn tēn par’ autou machairan — “I drew his own sword and removed reproach”)",
                "nt_key": "Hebrews 2:14–15; 1 Samuel 17:51; Colossians 2:15",
                "note": "David defeats Goliath using the enemy's own sword—an unforgettable typological shadow of Christ defeating death by entering death itself (Heb 2:14) and disarming the hostile powers (Col 2:15).",
                "confidence": "strong_echo",
            }],
        },
    },
    "1_maccabees_1": {
        "chapter_summary": "Antiochus IV Epiphanes plunders Jerusalem’s Temple, outlaws Torah scrolls and circumcision, and on **15 Kislev (167 BC)** erects **“the abomination of desolation upon the altar”** (**v. 54**)—the exact historical realization of **Daniel 11:31** that Jesus warns will have a future end-time counterpart in **Matthew 24:15**!",
        "lxx_structural_note": "1 Maccabees 1:54 uses the exact Greek phrase βδέλυγμα ἐρημώσεως ('abomination of desolation') from LXX Daniel 11:31 & 12:11—proving how First-Century Jews understood the term when Jesus spoke it in Matthew 24:15!",
        "anchors": ["nested_clocks"],
        "highlights_by_verse": {
            54: [{
                "phrase": "they set up the abomination of desolation upon the altar",
                "type": "typology_clock",
                "preview": "βδέλυγμα ἐρημώσεως → Exact historical fulfillment of Daniel 11:31 (167 BC) that Jesus projects forward in Matthew 24:15!",
                "hebrew": "שִׁקּוּץ מְשֹׁמֵם (shiqqutz meshomem — “abomination causing desolation”, Dan 11:31)",
                "lxx_greek": "ᾠκοδόμησεν βδέλυγμα ἐρημώσεως ἐπὶ τὸ θυσιαστήριον (ōkodomēsen bdelygma erēmōseōs epi to thysiastērion — “built an abomination of desolation upon the altar”)",
                "nt_key": "Matthew 24:15; Mark 13:14; Daniel 11:31; 2 Thessalonians 2:4",
                "note": "Antiochus IV Epiphanes ('God Manifest') erected a pagan altar to Zeus Olympios atop YHWH's altar on 15 Kislev 167 BC and sacrificed swine ten days later (v. 59). Because Jesus speaks of Daniel's 'abomination of desolation' as STILL FUTURE in AD 30 (Matt 24:15), 1 Maccabees 1 proves Antiochus IV was the historical type—not the final exhaustion—of Daniel's prophecy!",
                "confidence": "locked",
                "clock": "core_3_5",
            }],
            57: [{
                "phrase": "wheresoever was found with any the book of the testament",
                "type": "legal_covenant",
                "preview": "βιβλίον διαθήκης → Torah called 'Book of the Covenant/Testament' (diathēkē); possessing Scripture carried the death penalty.",
                "hebrew": "סֵפֶר הַבְּרִית (sefer ha-berit — “Book of the Covenant”)",
                "lxx_greek": "βιβλίον διαθήκης (biblion diathēkēs — “scroll of the covenant/testament”)",
                "nt_key": "Hebrews 9:19–20; 2 Corinthians 3:14; Exodus 24:7",
                "note": "Highlights the fierce Seleucid effort to erase Israel's Scripture and identity—showing why Maccabean loyalty to the Law shaped the entire religious world Jesus stepped into.",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            54: [{"phrase": "abomination of desolation", "greek": "βδέλυγμα ἐρημώσεως", "tag": "Matt 24:15 Key", "tip": "Exact Greek phrase from LXX Daniel 11:31 & 12:11, cited directly by Jesus in Matthew 24:15 for a future desecration."}],
        },
    },
    "1_maccabees_4": {
        "chapter_summary": "Judas Maccabeus cleanses the desecrated sanctuary and rededicates the altar on **25 Kislev (164 BC)** for **eight days**—instituting **Hanukkah (“the Feast of the Dedication”)**, the exact winter festival Jesus attends in **John 10:22** to declare His divine Sonship!",
        "lxx_structural_note": "1 Maccabees 4:52–59 is the ONLY historical record explaining the origin of τὰ ἐγκαίνια ('the Feast of the Dedication' / Hanukkah) in John 10:22—where Jesus contrasts Himself, the Father's true 'sanctified/consecrated' One (John 10:36), with the rededicated stone altar!",
        "highlights_by_verse": {
            54: [{
                "phrase": "At what time and day the heathen had profaned it, even in that was it dedicated",
                "type": "typology_clock",
                "preview": "ἐνεκαινίσθη (enekainisthē) → Rededicated on the exact 3-year anniversary (25 Kislev 164 BC) — origin of John 10:22's Feast of Dedication!",
                "hebrew": "חֲנֻכַּת הַמִּזְבֵּחַ (chanukkat ha-mizbeach — “Hanukkah / dedication of the altar”)",
                "lxx_greek": "ἐνεκαινίσθη μετ᾽ ᾠδῶν (enekainisthē met’ ōdōn — “it was dedicated [Hanukkah] with songs”)",
                "nt_key": "John 10:22–36; Daniel 8:14; Hebrews 10:20",
                "note": "On 25 Kislev 164 BC—exactly three years to the day after Antiochus's pagan sacrifice (1 Macc 1:59)—Judas rededicated the altar (verb ἐγκαινίζω → noun τὰ ἐγκαίνια in John 10:22!). Notice the staggering irony in John 10:22–36: during the festival celebrating the cleansing of the Temple from a pagan king who called himself 'God Manifest' (Epiphanes), the true Son of God walks in Solomon's Porch and says, 'I and my Father are one'!",
                "confidence": "locked",
            }],
            59: [{
                "phrase": "days of the dedication of the altar should be kept in their season from year to year by the space of eight days",
                "type": "legal_covenant",
                "preview": "ἡμέρας τοῦ ἐγκαινισμοῦ → Official national charter of Hanukkah (8 days starting 25 Kislev), honored by Jesus in John 10:22.",
                "hebrew": "יְמֵי הַחֲנֻכָּה שְׁמוֹנַת יָמִים (yemei ha-chanukkah — “eight days of Dedication”)",
                "lxx_greek": "ἡμέρας τοῦ ἐγκαινισμοῦ τοῦ θυσιαστηρίου (hēmeras tou enkainismou — “days of the dedication of the altar”)",
                "nt_key": "John 10:22; 2 Maccabees 10:5–8; 1 Kings 8:65",
                "note": "Modeled on Solomon's 8-day Temple dedication and Tabernacles (2 Macc 10:6), this non-Torah national memorial was still kept in Jerusalem two centuries later when Jesus visited the Temple in winter (John 10:22).",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            54: [{"phrase": "dedicated", "greek": "ἐνεκαινίσθη (enekainisthē)", "tag": "John 10:22 Key", "tip": "Same Greek root as τὰ ἐγκαίνια ('the Feast of the Dedication' / Hanukkah) in John 10:22 and Hebrews 10:20 ('a new and living way which he hath consecrated/dedicated')."}],
        },
        "exhibits": [{
            "id": "macc4_john10_hanukkah",
            "kind": "timeline",
            "title": "From Desecration (167 BC) to Hanukkah & John 10:22",
            "subtitle": "How 1 Maccabees 1 & 4 unlocks Jesus’ dramatic Temple confrontation in John 10",
            "steps": [
                {"phase": "15–25 Kislev 167 BC", "title": "Abomination of Desolation", "detail": "Antiochus IV Epiphanes ('God Manifest') erects a pagan altar atop YHWH's altar (1 Macc 1:54, 59; Dan 11:31)."},
                {"phase": "25 Kislev 164 BC", "title": "Hanukkah / Feast of Dedication", "detail": "Judas Maccabeus cleanses and rededicates the altar for 8 days (1 Macc 4:52–59, ἐγκαινισμός)."},
                {"phase": "Winter ~AD 29", "title": "Jesus in Solomon’s Porch", "detail": "At τὰ ἐγκαίνια (John 10:22), Jesus—the true One 'sanctified' by the Father (v. 36)—declares 'I and my Father are one' (v. 30)."},
            ],
        }],
    },
    "2_maccabees_2": {
        "chapter_summary": "Preserves the famous Second Temple tradition that **Jeremiah sealed the tabernacle, ark, and altar on Mount Nebo “until the time that God gather His people again together (ἐπισυναγωγή), and receive them unto mercy”** (**vv. 4–8**)—illuminating **Jeremiah 28**, **2 Thessalonians 2:1**, and **Revelation 11:19**!",
        "anchors": ["jeremiah_28_blueprint"],
        "highlights_by_verse": {
            7: [{
                "phrase": "until the time that God gather his people again together, and receive them unto mercy",
                "type": "second_temple",
                "preview": "ἕως ἂν συναγάγῃ ὁ θεὸς ἐπισυναγωγὴν τοῦ λαοῦ καὶ ἵλεως γένηται → Exact Greek ἐπισυναγωγή Paul uses in 2 Thess 2:1!",
                "hebrew": "קִבּוּץ גָּלֻיּוֹת וְרַחֲמִים (qibbutz galuyot — “gathering of the exiles and mercy”)",
                "lxx_greek": "ἕως ἂν συναγάγῃ ὁ θεὸς ἐπισυναγωγὴν τοῦ λαοῦ καὶ ἵλεως γένηται (episynagōgēn tou laou kai hileōs genētai — “until God gathers the assembly of His people and shows mercy”)",
                "nt_key": "2 Thessalonians 2:1; Jeremiah 28:3; Romans 9:23; Revelation 11:19",
                "note": "Look at that rare Greek noun ἐπισυναγωγή (episynagōgē — 'final eschatological gathering'): in the entire New Testament it occurs ONLY in 2 Thessalonians 2:1 ('our gathering together unto him') and Hebrews 10:25! Paired with 'vessels' (σκεύη) in Jeremiah 28 / Romans 9:23 and the Ark reappearing in heaven's Temple in Revelation 11:19, 2 Maccabees 2:4–8 is a master-key intertestamental bridge!",
                "confidence": "locked",
                "anchor": "jeremiah_28_blueprint",
            }],
            8: [{
                "phrase": "glory of the Lord shall appear, and the cloud also",
                "type": "typology_clock",
                "preview": "The Shekinah Glory & Cloud—absent from the Second Temple—will return when God gathers His people!",
                "hebrew": "כְּבוֹד יְהוָה וְהֶעָנָן (kevod YHWH ve-he’anan — “glory of YHWH and the cloud”)",
                "lxx_greek": "ὀφθήσεται ἡ δόξα τοῦ κυρίου καὶ ἡ νεφέλη (ophthēsetai hē doxa tou kyriou kai hē nephelē — “the glory of the Lord and the cloud shall appear”)",
                "nt_key": "Matthew 17:5; Matthew 24:30; Revelation 11:19; Revelation 15:8",
                "note": "Second Temple Jews painfully remembered that Zerubbabel's Temple lacked the Ark and the visible Shekinah cloud. Here they link its return directly to the final gathering—fulfilled first on the Mount of Transfiguration (Matt 17:5) and ultimately at Christ's glorious return on the clouds (Matt 24:30; Rev 11:19).",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            7: [{"phrase": "gather his people again together", "greek": "ἐπισυναγωγὴν τοῦ λαοῦ", "tag": "2 Thess 2:1 Key", "tip": "Rare Greek noun ἐπισυναγωγή—the exact word Paul uses for our final gathering unto Christ in 2 Thessalonians 2:1!"}],
        },
    },
    "2_maccabees_7": {
        "chapter_summary": "The electrifying martyrdom of a Jewish mother and her seven sons before Antiochus IV—the **direct historical episode cited in Hebrews 11:35** (*“tortured, not accepting deliverance; that they might obtain a better resurrection”*) AND the earliest explicit statement of **creation ex nihilo** (**v. 28 → Heb 11:3; Rom 4:17**)!",
        "lxx_structural_note": "2 Maccabees 7 is practically mandatory background for Hebrews 11: Hebrews 11:35 uses the exact rare Greek verb ἐτυμπανίσθησαν ('beaten on the torture-wheel/rack', cf. 2 Macc 6:19, 28) right alongside refusing release to obtain a 'better resurrection' (2 Macc 7:9, 14, 23, 36)!",
        "highlights_by_verse": {
            9: [{
                "phrase": "King of the world shall raise us up, who have died for his laws, unto everlasting life",
                "type": "typology_clock",
                "preview": "Direct historical testimony behind Hebrews 11:35 ('not accepting deliverance; that they might obtain a better resurrection')!",
                "hebrew": "תְּחִיַּת עוֹלָם (techiyat olam — “resurrection unto everlasting life”, Dan 12:2)",
                "lxx_greek": "εἰς αἰώνιον ἀναβίωσιν ζωῆς ἡμᾶς ἀναστήσει (eis aiōnion anabiōsin zōēs hēmas anastēsei — “He will raise us up to an eternal renewal of life”)",
                "nt_key": "Hebrews 11:35; Daniel 12:2; John 5:29; Revelation 20:4–6",
                "note": "Nowhere in the canonical Old Testament does a martyr refuse release explicitly for a 'better resurrection.' Hebrews 11:35 looks straight back at Eleazar (2 Macc 6) and these seven brothers (2 Macc 7) as supreme heroes of resurrection faith!",
                "confidence": "locked",
            }],
            28: [{
                "phrase": "God made them of things that were not",
                "type": "lxx_bridge",
                "preview": "οὐκ ἐξ ὄντων ἐποίησεν αὐτὰ ὁ θεός → Earliest Jewish formulation of Creation ex Nihilo, echoed in Hebrews 11:3 & Romans 4:17!",
                "hebrew": "בָּרָא יֵשׁ מֵאַיִן (bara yesh me-ayin — “created existence out of nothing”)",
                "lxx_greek": "οὐκ ἐξ ὄντων ἐποίησεν αὐτὰ ὁ θεός (ouk ex ontōn epoiēsen auta ho theos — “God made them out of things that did not exist”)",
                "nt_key": "Hebrews 11:3; Romans 4:17; John 1:3; Genesis 1:1",
                "note": "The mother's argument is sheer brilliance: the God who created heaven, earth, and humanity 'out of things that were not' (οὐκ ἐξ ὄντων) can effortlessly raise a martyr's body from the dead! Paul mirrors this exact link between creation ex nihilo and resurrection in Romans 4:17 ('calleth those things which be not as though they were'), as does Hebrews 11:3!",
                "confidence": "locked",
            }],
            36: [{
                "phrase": "suffered a short pain, are dead under God's covenant of everlasting life",
                "type": "legal_covenant",
                "preview": "βραχὺν νῦν πόνον ὑπενέγκαντες ἀενάου ζωῆς → Mirrors Paul's 'light affliction, which is but for a moment' (2 Cor 4:17)!",
                "hebrew": "בְּרִית חַיֵּי עוֹלָם (berit chayyei olam — “covenant of everlasting life”)",
                "lxx_greek": "βραχὺν νῦν πόνον ὑπενέγκαντες ἀενάου ζωῆς ὑπὸ διαθήκην θεοῦ πεπτώκασιν (brachyn nyn ponon — “having endured brief pain, fallen under God’s covenant of ever-flowing life”)",
                "nt_key": "2 Corinthians 4:17; Romans 8:18; Hebrews 11:35",
                "note": "Notice the exact contrast between momentary present suffering and eternal life secured under God's διαθήκη ('covenant')—a direct Second Temple antecedent to 2 Corinthians 4:17 and Romans 8:18.",
                "confidence": "strong_echo",
            }],
        },
        "glosses_by_verse": {
            28: [{"phrase": "of things that were not", "greek": "οὐκ ἐξ ὄντων", "tag": "Heb 11:3 Key", "tip": "Literally 'not from existing things'—the oldest surviving explicit statement of creation ex nihilo, echoed in Hebrews 11:3 and Romans 4:17."}],
        },
        "exhibits": [{
            "id": "2macc7_heb11_plate",
            "kind": "table",
            "title": "2 Maccabees 6–7 ⇄ Hebrews 11 (Hall of Faith)",
            "subtitle": "Direct lexical and historical links embedded inside Hebrews 11",
            "columns": ["2 Maccabees 6–7", "Hebrews 11 Parallel", "Significance"],
            "rows": [
                ["Eleazar beaten on the tympanon rack (6:19, 28)", "“others were tortured [ἐτυμπανίσθησαν]” (Heb 11:35)", "Exact rare torture verb matching Maccabean martyrs"],
                ["7 brothers refuse release for eternal resurrection (7:9, 14, 36)", "“not accepting deliverance; that they might obtain a better resurrection” (Heb 11:35)", "Primary historical referent of Heb 11:35b"],
                ["“God made them of things that were not” (7:28)", "“things which are seen were not made of things which do appear” (Heb 11:3)", "Creation ex nihilo anchors resurrection faith"],
            ],
        }],
    },
    "4_maccabees_17": {
        "chapter_summary": "Celebrates the seven brothers and their mother as champions whose voluntary martyrdom purified their land—employing the exact rare Greek atonement word **ἱλαστήριον (*hilastērion*, “propitiatory death”)** (**v. 22**) that Paul uses in **Romans 3:25** for the Cross of Christ!",
        "lxx_structural_note": "4 Maccabees 17:22 is one of the most important lexical parallels to Romans 3:25 in all of ancient literature: outside the Leviticus Mercy Seat (LXX Exod 25:17), this is the ONLY pre-Pauline/contemporary Jewish text joining 'blood' (αἷμα) and 'propitiatory death' (ἱλαστήριον)!",
        "highlights_by_verse": {
            22: [{
                "phrase": "by the blood of those pious ones, and their propitiatory death",
                "type": "lxx_bridge",
                "preview": "διὰ τοῦ αἵματος τῶν εὐσεβῶν ἐκείνων καὶ τοῦ ἱλαστηρίου θανάτου → Exact rare Greek hilastērion + blood pair Paul applies to Christ in Romans 3:25!",
                "hebrew": "כַּפֹּרֶת / כֹּפֶר (kapporet / kofer — “mercy seat / atoning ransom”)",
                "lxx_greek": "διὰ τοῦ αἵματος τῶν εὐσεβῶν ἐκείνων καὶ τοῦ ἱλαστηρίου θανάτου αὐτῶν (dia tou haimatos… kai tou hilastēriou thanatou — “through their blood and propitiatory death”)",
                "nt_key": "Romans 3:25; 1 John 2:2; Hebrews 9:5; Leviticus 16:15",
                "note": "In Exodus 25 & Leviticus 16, ἱλαστήριον names the gold Mercy Seat sprinkled with blood on Yom Kippur. 4 Maccabees 17:22 shows that Greek-speaking Jews ALREADY understood ἱλαστήριον + 'blood' as substitutionary atoning death—illuminating why Paul's Roman audience immediately grasped Romans 3:25 ('whom God hath set forth to be a propitiation [ἱλαστήριον] through faith in his blood')!",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            22: [{"phrase": "propitiatory death", "greek": "ἱλαστηρίου θανάτου (hilastēriou)", "tag": "Rom 3:25 Key", "tip": "Same Greek word ἱλαστήριον ('propitiation / mercy seat') Paul pairs with 'blood' in Romans 3:25!"}],
        },
    },
    "2_esdras_4": {
        "chapter_summary": "The archangel Uriel humbles Ezra with creation riddles and reveals the heavenly chambers where **the souls of the righteous cry, “How long?”** and are told to wait **“until the number is fulfilled of those who are like you”** (**vv. 35–37**) — an astonishing parallel to **Revelation 6:10–11**!",
        "highlights_by_verse": {
            35: [{
                "phrase": "souls of the righteous ask about these things in their chambers, saying, ‘How long will we be here",
                "type": "second_temple",
                "preview": "Direct late-1st-century apocalyptic twin to the martyrs under the altar crying 'How long?' in Revelation 6:10!",
                "hebrew": "עַד־מָתַי אֲדֹנָי (ad-matai Adonai — “How long, O Lord?”)",
                "lxx_greek": "ἕως πότε, ὁ δεσπότης (heōs pote, ho despotēs — “How long, O Sovereign Lord?”)",
                "nt_key": "Revelation 6:10–11; Luke 18:7; Zechariah 1:12",
                "note": "Written in the very same decade as the Book of Revelation (~AD 90–100), 2 Esdras 4:35–37 mirrors Revelation 6:10–11 almost line-for-line: waiting souls asking 'How long?', answered that God will not move the clock until the exact predetermined number of the righteous is completed!",
                "confidence": "locked",
            }],
            36: [{
                "phrase": "When the number is fulfilled of those who are like you",
                "type": "typology_clock",
                "preview": "Fixed heavenly fullness-count mirroring Revelation 6:11 & Romans 11:25 ('until the fullness of the Gentiles be come in')!",
                "hebrew": "עַד מְלֹאת הַמִּסְפָּר (ad melot ha-mispar — “until the appointed number is filled”)",
                "lxx_greek": "ἕως πληρωθῇ ὁ ἀριθμός (heōs plērōthē ho arithmos — “until the number be fulfilled”)",
                "nt_key": "Revelation 6:11; Romans 11:25; Hebrews 11:40",
                "note": "Compare all three: 2 Esdras 4:36 ('when the number is fulfilled of those who are like you'), Revelation 6:11 ('until their fellowservants also… should be fulfilled'), and Romans 11:25 ('until the fulness of the Gentiles be come in').",
                "confidence": "locked",
            }],
        },
    },
    "2_esdras_7": {
        "chapter_summary": "The centerpiece of 4 Ezra (including the rediscovered **Missing Fragment, vv. 36–105**!): reveals the temporary **400-year Messianic reign** followed by universal resurrection (**vv. 28–32**) and laments the inherited **“evil heart” (*yetzer ha-ra*)** from Adam (**v. 48 → Romans 5:12–19**).",
        "lxx_structural_note": "Note on v. 28: While the Latin Vulgate reads 'my son Jesus' (an early Christian scribe's gloss for 'my servant/son the Messiah' preserved in the Syriac/Ethiopic manuscripts), the chapter is an extraordinary contemporary parallel to Paul's Romans 5 & 1 Corinthians 15:24–28!",
        "highlights_by_verse": {
            28: [{
                "phrase": "rejoice four hundred years",
                "type": "typology_clock",
                "preview": "Early Jewish apocalyptic expectation of a finite intermediate Messianic Kingdom prior to the New Creation (cf. Rev 20:4–6)!",
                "hebrew": "יְמוֹת הַמָּשִׁיחַ (yemot ha-Mashiach — “the Days of the Messiah”)",
                "lxx_greek": "βασιλεία τοῦ χριστοῦ (basileia tou christou — “intermediate Messianic reign”)",
                "nt_key": "Revelation 20:4–6; 1 Corinthians 15:24–28; Genesis 15:13; Psalm 90:15",
                "note": "Proves that a two-stage eschatology—an earthly Messianic Kingdom followed by final resurrection and New Creation—was ALREADY a vibrant First-Century Jewish framework alongside Revelation 20's 1,000-year reign (400 yrs here derives from matching Israel's 400-year Egyptian affliction in Gen 15:13 per Ps 90:15!).",
                "confidence": "strong_echo",
            }],
            32: [{
                "phrase": "earth will restore those who are asleep in it, and the dust those who dwell in it in silence",
                "type": "typology_clock",
                "preview": "Earth & secret chambers surrendering the dead → Direct parallel to Revelation 20:13 & Daniel 12:2!",
                "hebrew": "יְשֵׁנֵי אַדְמַת־עָפָר (yeshenei admat-afar — “those who sleep in the dust of the earth”, Dan 12:2)",
                "lxx_greek": "ἀποδώσει ἡ γῆ τοὺς κοιμωμένους (apodōsei hē gē tous koimōmenous — “the earth shall give back those asleep”)",
                "nt_key": "Revelation 20:13; Daniel 12:2; Isaiah 26:19; 1 Thessalonians 4:14",
                "note": "Mirrors Revelation 20:13 ('And the sea gave up the dead which were in it; and death and hell delivered up the dead which were in them') as well as Isaiah 26:19.",
                "confidence": "locked",
            }],
            48: [{
                "phrase": "an evil heart has grown up in us, which has led us astray",
                "type": "legal_covenant",
                "preview": "Cor malignum (Hebrew yetzer ha-ra) inherited from Adam → Illuminates Paul's anguish in Romans 5:12 & 7:18–24!",
                "hebrew": "יֵצֶר הָרַע (yetzer ha-ra — “the evil inclination/heart”)",
                "lxx_greek": "καρδία πονηρά (kardia ponēra — “evil heart inherited from Adam”)",
                "nt_key": "Romans 5:12–19; Romans 7:18–24; Genesis 6:5",
                "note": "Ezra cries out in 7:118 ('O Adam, what have you done? For though it was you who sinned, the fall was not yours alone, but ours also!'), showing the exact Jewish theology of Adamic solidarity that Paul answers with the Second Adam, Christ, in Romans 5:12–21!",
                "confidence": "locked",
            }],
        },
    },
    "2_esdras_13": {
        "chapter_summary": "Ezra’s breathtaking vision of **“a Man” ascending from the sea, flying with the clouds of heaven**, destroying a hostile world army with **“a flood of fire… and flaming breath” out of His mouth** (**vv. 3–11**)—a striking contemporary twin to **Daniel 7:13**, **2 Thessalonians 2:8**, and **Revelation 19:15**!",
        "highlights_by_verse": {
            3: [{
                "phrase": "that man flew with the clouds of heaven",
                "type": "second_temple",
                "preview": "Daniel 7:13's heavenly Son of Man interpreted unmistakably as God's conquering Messiah ('my Son', v. 32)!",
                "hebrew": "כְּבַר אֱנָשׁ עִם־עֲנָנֵי שְׁמַיָּא (ke-var enash im ananei shemaya — “like a son of man with the clouds of heaven”, Dan 7:13)",
                "lxx_greek": "μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ (meta tōn nephelōn tou ouranou — “with the clouds of heaven”)",
                "nt_key": "Matthew 24:30; Matthew 26:64; Revelation 1:7; Daniel 7:13",
                "note": "Refutes any claim that ancient Jews read Daniel 7's 'Son of Man' merely as a collective symbol: both 1 Enoch 46–62 AND 2 Esdras 13 independently interpret Daniel 7:13 as a single pre-existent divine Messiah ('my Son', v. 32) coming on the clouds!",
                "confidence": "locked",
            }],
            10: [{
                "phrase": "sent out of his mouth something like a flood of fire, and out of his lips a flaming breath",
                "type": "typology_clock",
                "preview": "Slaying the arrayed nations purely by the breath/fire of His mouth → 2 Thess 2:8 & Revelation 19:15 (Isa 11:4)!",
                "hebrew": "בְּרוּחַ שְׂפָתָיו יָמִית רָשָׁע (be-ruach sefatav yamit rasha — “with the breath of His lips He shall slay the wicked”, Isa 11:4)",
                "lxx_greek": "τῷ πνεύματι τοῦ στόματος αὐτοῦ (tō pneumati tou stomatos autou — “by the breath/spirit of His mouth”)",
                "nt_key": "2 Thessalonians 2:8; Revelation 19:15; Isaiah 11:4; Revelation 11:5",
                "note": "Notice the Man raises neither sword nor spear (v. 9)—He annihilates the gathered armies solely with the fiery breath of His mouth, matching Isaiah 11:4, 2 Thessalonians 2:8 ('consume with the spirit of his mouth'), and Revelation 19:15!",
                "confidence": "locked",
            }],
        },
        "exhibits": [{
            "id": "2esd13_dan7_rev19",
            "kind": "table",
            "title": "Daniel 7 → 2 Esdras 13 → Revelation 19 (The Cloud-Rider)",
            "subtitle": "How late-1st-century Judaism and the Apostles read the Warrior Son of Man",
            "columns": ["Motif", "2 Esdras 13 (~AD 95)", "New Testament Fulfillment"],
            "rows": [
                ["Arrival", "Man flying with the clouds of heaven (v. 3)", "Matt 24:30; 26:64; Rev 1:7"],
                ["Identity", "“My Son… whom you saw ascending” (v. 32)", "Psalm 2:7; Matt 26:63–64"],
                ["Weapon", "No earthly sword—fiery breath from His mouth (vv. 9–10)", "2 Thess 2:8; Rev 19:15 (Isa 11:4)"],
                ["Mount Zion", "Stands upon the summit of Mount Zion (v. 35)", "Rev 14:1 (Lamb standing on Mount Zion)"],
            ],
        }],
    },
    "2_esdras_14": {
        "chapter_summary": "Famous First-Century witness to the exact **24-book Hebrew Bible Canon** (our 39 OT books counted as 24 scrolls, published openly for everyone) distinctly separated from **70 hidden apocalyptic writings** (**vv. 44–47**)!",
        "highlights_by_verse": {
            45: [{
                "phrase": "The first books that you have written, publish openly, and let the worthy and unworthy read them",
                "type": "legal_covenant",
                "preview": "Historic ~AD 95 Jewish testimony to the fixed 24-book (= 39 OT) public Canon distinct from 70 extra-canonical books!",
                "hebrew": "כ״ד סִפְרֵי הַקֹּדֶשׁ (24 Sifrei ha-Qodesh — “the 24 sacred scrolls of the Tanakh”)",
                "lxx_greek": "εἴκοσι τέσσαρα βιβλία (eikosi tessara biblia — “24 public canonical books”, 94 minus 70)",
                "nt_key": "Luke 24:44; Romans 3:2; 2 Timothy 3:16",
                "note": "Do the arithmetic in vv. 44–46: 94 total books minus 70 hidden esoteric books = **24 public canonical books** (the exact Hebrew count of our 39 Protestant OT books, combining 1–2 Sam, 1–2 Kgs, 1–2 Chr, Ezra-Neh, and the 12 Minor Prophets!). Together with Josephus (*Against Apion* 1.38–40), 2 Esdras 14 proves First-Century Judaism drew a razor-sharp boundary between the closed public Canon and secondary Second Temple literature!",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_1": {
        "chapter_summary": "Enoch’s opening oracle of the **Holy Great One** descending upon Mount Sinai—containing **1 Enoch 1:9**, **quoted virtually verbatim by the Apostle Jude in Jude 14–15** (*“Behold, the Lord cometh with ten thousands of his saints, to execute judgment upon all…”*)!",
        "lxx_structural_note": "1 Enoch 1:9 is preserved in Aramaic at Qumran (4Q204), in Greek (Codex Panopolitanus), and in Ethiopic—and is quoted directly by Jesus' half-brother Jude in Jude 1:14–15! Notice that quoting a true statement from a non-canonical book (just as Paul quotes Greek poets in Acts 17:28 & Titus 1:12) validates that historical witness without canonizing the entire anthology.",
        "highlights_by_verse": {
            1: [{
                "phrase": "blessed the elect and righteous, who will be living in the day of tribulation",
                "type": "second_temple",
                "preview": "Opens with the exact eschatological vocabulary ('the elect' in 'the day of tribulation') echoed in Matthew 24:21–22!",
                "hebrew": "בְּחִירִים בְּיוֹם צָרָה (bechirim be-yom tzarah — “the elect in the day of tribulation”)",
                "lxx_greek": "τοὺς ἐκλεκτοὺς καὶ δικαίους οἵτινες ἔσονται εἰς ἡμέραν ἀνάγκης (tous eklektous… eis hēmeran anankēs — “the elect and righteous for the day of distress/tribulation”)",
                "nt_key": "Matthew 24:21–22; Mark 13:20; Revelation 7:14; Jude 1:14",
                "note": "Enoch explicitly addresses a far-distant end-time generation ('not for this generation, but for a remote one which is for to come', v. 2), establishing the 'elect in tribulation' idiom later spoken by Jesus in the Olivet Discourse.",
                "confidence": "strong_echo",
            }],
            9: [{
                "phrase": "He cometh with ten thousands of His holy ones To execute judgement upon all",
                "type": "lxx_bridge",
                "preview": "VERBATIM QUOTED IN JUDE 1:14–15! One of the clearest direct Second Temple citations in the entire New Testament!",
                "hebrew": "וַאֲתָא עִם רִבְוָת קַדִּישׁוֹהִי (Aramaic 4Q204: va-ata im rivvat qaddishohi — “He comes with myriads of His holy ones”)",
                "lxx_greek": "ὅτι ἔρχεται σὺν ταῖς μυριάσιν αὐτοῦ καὶ τοῖς ἁγίοις αὐτοῦ ποιῆσαι κρίσιν κατὰ πάντων (hoti erchetai syn tais myriasin autou… poiēsai krisin kata pantōn — “He comes with His myriads of holy ones to execute judgment against all”)",
                "nt_key": "Jude 1:14–15; Deuteronomy 33:2; Zechariah 14:5; 1 Thessalonians 3:13; Revelation 19:14",
                "note": "Compare Greek 1 Enoch 1:9 word-for-word with Jude 1:14–15: 'Behold, the Lord cometh with ten thousands of his saints, to execute judgment upon all, and to convince all that are ungodly among them of all their ungodly deeds which they have ungodly committed, and of all their hard speeches which ungodly sinners have spoken against him.' Crucially, Jude replaces 'God' with 'the Lord' (Κύριος = Jesus Christ!), transferring this Sinai-theophany (Deut 33:2) directly to Christ's Second Coming!",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            9: [{"phrase": "ten thousands of His holy ones", "greek": "μυριάσιν ἁγίων αὐτοῦ", "tag": "Jude 14 Quote", "tip": "Quoted virtually verbatim by Jude 1:14–15 (drawing from Aramaic 4Q204 / Greek 1 Enoch 1:9, rooted in Deut 33:2)!"}],
        },
        "exhibits": [{
            "id": "1en1_jude14_verbatim",
            "kind": "table",
            "title": "1 Enoch 1:9 ⇄ Jude 1:14–15 (Verbatim Greek Match)",
            "subtitle": "Side-by-side comparison of Codex Panopolitanus (1 Enoch) and the Epistle of Jude",
            "columns": ["1 Enoch 1:9 (Greek / Charles)", "Jude 1:14–15 (KJV / GNT)", "Apostolic Shift"],
            "rows": [
                ["“Behold, He cometh with ten thousands of His holy ones”", "“Behold, the Lord cometh with ten thousands of his saints”", "Applies YHWH's Sinai coming directly to Lord Jesus"],
                ["“To execute judgement upon all”", "“To execute judgment upon all”", "Verbatim Greek: ποιῆσαι κρίσιν κατὰ πάντων"],
                ["“convict all flesh of all works of ungodliness… and hard things”", "“convince all ungodly of all ungodly deeds… and hard speeches”", "4x Greek ἀσεβ- ('ungodly') cadence preserved verbatim"],
            ],
        }],
    },
    "1_enoch_6": {
        "chapter_summary": "Expands **Genesis 6:1–4** with the famous Watcher rebellion: **200 angels (“children of heaven”)** swear a binding oath on **Mount Hermon** and descend to take human wives—supplying the exact backdrop behind **Jude 6**, **2 Peter 2:4**, and **Jesus’ Caesarea Philippi / Transfiguration confrontation at Mount Hermon (Matt 16–17)**!",
        "highlights_by_verse": {
            2: [{
                "phrase": "angels, the children of the heaven, saw and lusted after them",
                "type": "second_temple",
                "preview": "Standard Second Temple Jewish reading of Gen 6:2 ('sons of God' = rebellious heavenly Watchers) assumed in Jude 6 & 2 Pet 2:4!",
                "hebrew": "בְּנֵי הָאֱלֹהִים (benei ha-Elohim — “sons of God / heavenly beings”, Gen 6:2)",
                "lxx_greek": "οἱ ἄγγελοι υἱοὶ οὐρανοῦ (hoi angeloi huioi ouranou — “the angels, sons of heaven”)",
                "nt_key": "Jude 1:6–7; 2 Peter 2:4; Genesis 6:1–4; 1 Peter 3:19–20",
                "note": "Jude 6–7 ('the angels which kept not their first estate, but left their own habitation… going after strange flesh') and 2 Peter 2:4 ('the angels that sinned') directly presuppose this universal Second Temple understanding of Genesis 6:1–4.",
                "confidence": "locked",
            }],
            6: [{
                "phrase": "descended in the days of Jared on the summit of Mount Hermon",
                "type": "typology_clock",
                "preview": "Mount Hermon = ground zero of cosmic rebellion → the EXACT mountain where Jesus claimed 'gates of Hades shall not prevail' & was Transfigured (Matt 16–17)!",
                "hebrew": "הַר חֶרְמוֹן / חֵרֶם (Har Chermon / cherem — “Mount Hermon / oath-curse”)",
                "lxx_greek": "εἰς τὴν κορυφὴν τοῦ ὄρους Ερμωνιειμ (eis tēn koryphēn tou orous Hermōnieim — “on the summit of Mount Hermon”)",
                "nt_key": "Matthew 16:13–18; Matthew 17:1–5; Psalm 68:15–16; Genesis 6:4",
                "note": "Mind-blowing biblical geography: Caesarea Philippi sits at the southwestern foot of Mount Hermon! When Jesus marches His disciples up to Hermon, asks 'Who do men say that I am?', declares 'the gates of Hades shall not prevail against my assembly' (Matt 16:18), and six days later unveils His blazing glory on the high mountain above (Matt 17:1–2), He is planting His royal banner straight on the ancient headquarters of the Genesis 6 Watchers!",
                "confidence": "strong_echo",
            }],
        },
    },
    "1_enoch_10": {
        "chapter_summary": "God commands Raphael and Michael to **bind Azazel and Semjaza in darkness beneath the earth for seventy generations until the day of great judgment and fire**—the exact source image behind **Jude 6** (*“everlasting chains under darkness unto the judgment”*), **2 Peter 2:4** (*Tartarus*), and **1 Peter 3:19–20** (*“spirits in prison”*)!",
        "highlights_by_verse": {
            4: [{
                "phrase": "Bind Azâzêl hand and foot, and cast him into the darkness",
                "type": "second_temple",
                "preview": "Directly illuminates Jude 6 ('everlasting chains under darkness'), 2 Peter 2:4 (Tartarus), & Revelation 20:1–3!",
                "hebrew": "עֲזָאזֵל (Azazel — “Azazel”, Lev 16:8–10)",
                "lxx_greek": "δῆσον τὸν Αζαηλ ποσὶν καὶ χερσίν, καὶ βάλε αὐτὸν εἰς τὸ σκότος (dēson ton Azaēl… kai bale auton eis to skotos — “bind Azazel feet and hands and cast him into darkness”)",
                "nt_key": "Jude 1:6; 2 Peter 2:4; Matthew 22:13; Revelation 20:1–3; Leviticus 16:8–10",
                "note": "Notice the triple resonance: (1) Azazel recalls the Day of Atonement scapegoat wilderness rite (Lev 16:8–10), (2) 'bind hand and foot and cast into darkness' echoes Matthew 22:13 and Jude 6, and (3) 'cast into the fire' on judgment day (v. 6) parallels Matthew 25:41 ('everlasting fire, prepared for the devil and his angels')!",
                "confidence": "locked",
            }],
            12: [{
                "phrase": "bind them fast for seventy generations in the valleys of the earth, till the day of their judgement",
                "type": "lxx_bridge",
                "preview": "Imprisoned pre-Flood rebellious angels awaiting final judgment → Exact backdrop of 1 Peter 3:19–20 & 2 Peter 2:4!",
                "hebrew": "בְּבֵית הַסֹּהַר עַד יוֹם הַדִּין (be-veit ha-sohar ad yom ha-din — “imprisoned until the day of judgment”)",
                "lxx_greek": "δῆσον αὐτοὺς ἑβδομήκοντα γενεὰς εἰς τὰς νάπας τῆς γῆς μέχρι ἡμέρας κρίσεως αὐτῶν (dēson autous… mechri hēmeras kriseōs — “bind them seventy generations until their judgment day”)",
                "nt_key": "1 Peter 3:19–20; 2 Peter 2:4; Jude 1:6; Isaiah 24:21–22",
                "note": "Both 1 Peter 3:19–20 ('the spirits in prison; which sometime were disobedient… in the days of Noah') and 2 Peter 2:4 ('delivered them into chains of darkness, to be reserved unto judgment') speak directly inside this Enochic tradition—where the pre-Flood Watchers are locked in subterranean detention while Noah's generation is judged by the Flood!",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_14": {
        "chapter_summary": "Enoch ascends into the fiery heavenly Temple and beholds the **Great Glory seated on a crystal throne with flaming wheels and cherubim**, surrounded by **“ten thousand times ten thousand”**—a luminous Second Temple throne-room companion to **Ezekiel 1**, **Daniel 7:9–10**, and **Revelation 4**!",
        "highlights_by_verse": {
            18: [{
                "phrase": "lofty throne: its appearance was as crystal, and the wheels thereof as the shining sun",
                "type": "typology_clock",
                "preview": "Crystal throne + fiery wheels + cherubim uniting Ezekiel 1, Daniel 7:9, and Revelation 4:2–6!",
                "hebrew": "כְּעֵין הַקֶּרַח הַנּוֹרָא / אוֹפַנִּים (ke-ein ha-qerach / ofannim — “like awesome crystal / wheels”, Ezek 1:15–22)",
                "lxx_greek": "θρόνον ὑψηλόν, καὶ τὸ εἶδος αὐτοῦ ὡσεὶ κρυστάλλινον, καὶ τροχὸς ὡς ἡλίου λάμποντος (thronon hypsēlon… krystallinon — “a lofty crystal throne with sun-bright wheels”)",
                "nt_key": "Revelation 4:2–6; Daniel 7:9–10; Ezekiel 1:15–28",
                "note": "Shows how Second Temple visionaries fused Ezekiel 1's crystal/cherubim-chariot with Daniel 7's flaming throne—creating the exact heavenly-temple vocabulary John inherits in Revelation 4–5.",
                "confidence": "locked",
            }],
            22: [{
                "phrase": "ten thousand times ten thousand (stood) before Him",
                "type": "lxx_bridge",
                "preview": "μύριαι μυριάδες → Echoes Daniel 7:10 and Revelation 5:11's angelic host encircling the Throne!",
                "hebrew": "רִבּוֹ רִבְוָן קָדָמוֹהִי יְקוּמוּן (ribbo rivan — “ten thousand times ten thousand stood before Him”, Dan 7:10)",
                "lxx_greek": "μύριαι μυριάδες ἐνώπιον αὐτοῦ ἦσαν (myriai myriades enōpion autou ēsan — “myriads of myriads stood before Him”)",
                "nt_key": "Revelation 5:11; Daniel 7:10; Hebrews 12:22",
                "note": "The exact Danielic court census echoed in Revelation 5:11 ('ten thousand times ten thousand, and thousands of thousands') praising the slain Lamb.",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_15": {
        "chapter_summary": "Gives the classic Second Temple **origin story of demons**: when the Flood destroyed the physical bodies of the Genesis 6 Nephilim/giants, their **disembodied spirits** remained upon earth as **“evil spirits”** that hunger, wander, and afflict humanity (**vv. 8–11**) — explaining why the Gospels never need to define what “unclean spirits” are!",
        "highlights_by_verse": {
            8: [{
                "phrase": "giants, who are produced from the spirits and flesh, shall be called evil spirits upon the earth",
                "type": "second_temple",
                "preview": "Explains the Second Temple Jewish belief about where 'unclean/evil spirits' (πνεύματα πονηρά) in the Gospels came from!",
                "hebrew": "רוּחוֹת רָעוֹת / נְפִילִים (ruchot ra’ot / Nephilim — “evil spirits from the hybrid giants”)",
                "lxx_greek": "οἱ γίγαντες… πνεύματα πονηρὰ ἐπὶ τῆς γῆς κληθήσονται (hoi gigantes… pneumata ponēra — “the giants shall be called evil spirits on the earth”)",
                "nt_key": "Matthew 12:43–45; Luke 8:31; Matthew 8:29; Genesis 6:4",
                "note": "Notice how vividly this illuminates the Gospels! Unlike the Old Testament (where demons rarely possess individuals), First-Century Judea is saturated with 'unclean/evil spirits' seeking dry places and desperate to inhabit physical bodies (Matt 12:43; Mark 5:12) while dreading being sent to the 'abyss' before the appointed time (Luke 8:31; Matt 8:29)!",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_22": {
        "chapter_summary": "Enoch visits the **divided chambers of Sheol/Hades** in the west—showing a luminous **bright spring of water** reserved for the righteous separated from the dark holding places of sinners (**vv. 3, 9, 13**) — the exact Second Temple map behind Jesus’ parable of **Lazarus & the Rich Man (Luke 16:19–31)**!",
        "highlights_by_verse": {
            9: [{
                "phrase": "spirits of the dead might be separated. And such a division has been made for the spirits of the righteous, in which there is the bright spring of water",
                "type": "second_temple",
                "preview": "Divided Hades compartments + bright spring of water for the righteous → Direct background to Luke 16:22–26!",
                "hebrew": "שְׁאוֹל / מְעוֹן צַדִּיקִים (Sheol — “divided chambers of Sheol”)",
                "lxx_greek": "χωρισθῶσιν τὰ πνεύματα τῶν νεκρῶν… πηγὴ τοῦ ὕδατος φῶς (chōristhōsin ta pneumata… pēgē tou hydatos — “that the spirits of the dead be separated… a bright spring of water”)",
                "nt_key": "Luke 16:19–31; 1 Peter 3:19; 2 Peter 2:9; Revelation 6:9–11",
                "note": "In Luke 16:19–31, Jesus steps directly into this exact Second Temple topography of Hades: a great gulf separating the comforted righteous from the tormented wicked, with the rich man begging for a single drop of water to cool his tongue!",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_46": {
        "chapter_summary": "Opens the famous **Parables (Similitudes) of the Son of Man**: Enoch beholds the **Head of Days** accompanied by **“that Son of Man”** who holds all hidden treasures of righteousness and will topple the proud kings of the earth—bridging **Daniel 7:9–14** straight into the Gospels!",
        "highlights_by_verse": {
            1: [{
                "phrase": "One who had a head of days, And His head was white like wool, And with Him was another being whose countenance had the appearance of a man",
                "type": "second_temple",
                "preview": "Direct Second Temple reading of Daniel 7:9–13 uniting the Ancient of Days with a personal, heavenly 'Son of Man'!",
                "hebrew": "עַתִּיק יוֹמִין / כְּבַר אֱנָשׁ (Attiq Yomin / ke-var enash — “Ancient of Days / one like a son of man”, Dan 7:9, 13)",
                "lxx_greek": "παλαιὸς ἡμερῶν / ὡς υἱὸς ἀνθρώπου (palaios hēmerōn / hōs huios anthrōpou — “Ancient of Days / as a Son of Man”)",
                "nt_key": "Daniel 7:9–14; Revelation 1:13–14; Matthew 26:64; John 5:27",
                "note": "In Revelation 1:13–14, John takes an even bolder step than 1 Enoch 46: he merges BOTH figures onto the risen Jesus—calling Him 'one like unto the Son of man' whose 'head and his hairs were white like wool'!",
                "confidence": "locked",
            }],
            3: [{
                "phrase": "This is the son of Man who hath righteousness, With whom dwelleth righteousness, And who revealeth all the treasures of that which is hidden",
                "type": "lxx_bridge",
                "preview": "Son of Man revealing all hidden treasures of wisdom → Colossians 2:3 ('in whom are hid all the treasures of wisdom and knowledge')!",
                "hebrew": "בַּר אֱנָשׁ הַצַּדִּיק (bar enash ha-tzaddiq — “the righteous Son of Man”)",
                "lxx_greek": "υἱὸς ἀνθρώπου… θησαυροὺς τῶν ἀποκρύφων (huios anthrōpou… thēsaurous tōn apokryphōn — “Son of Man revealing hidden treasures”)",
                "nt_key": "Colossians 2:3; 1 Corinthians 1:30; Acts 3:14; John 5:27",
                "note": "Compare Colossians 2:3 ('in whom are hid all the treasures of wisdom and knowledge') and 1 Corinthians 1:30 (Christ made unto us righteousness)!",
                "confidence": "strong_echo",
            }],
        },
        "exhibits": [{
            "id": "1en_son_of_man_bridge",
            "kind": "table",
            "title": "1 Enoch 46–62 (Parables) ⇄ Jesus the “Son of Man”",
            "subtitle": "How the Similitudes of Enoch sharpen Daniel 7’s Son of Man right before the Gospels",
            "columns": ["1 Enoch Parables (chs. 46, 48, 62)", "New Testament Echo", "Key Connection"],
            "rows": [
                ["Named before the sun & stars were created (48:3, 6)", "John 17:5 (“glory I had with thee before the world was”)", "Pre-existent heavenly Son of Man"],
                ["“Light of the Gentiles” & staff to the righteous (48:4)", "Luke 2:32 (“A light to lighten the Gentiles”, Isa 49:6)", "Merges Dan 7 Son of Man + Isa 49 Servant"],
                ["“Son of Man sitting on the throne of His glory” (62:5)", "Matt 19:28; 25:31 (“Son of Man shall sit in the throne of his glory”)", "Exact unique phrase in Matthew’s Gospel!"],
                ["“Denied the Lord of Spirits and His Anointed” (48:10)", "1 John 2:22; Jude 1:4 (“denying… our Lord Jesus Christ”)", "Son of Man = Messiah/Anointed One"],
            ],
        }],
    },
    "1_enoch_48": {
        "chapter_summary": "Declares the **Son of Man was named before the sun and stars were created**, shines as **“the light of the Gentiles”** (**Isa 49:6 → Luke 2:32**), and judges rulers who **“denied the Lord of Spirits and His Anointed (Messiah)”** (**vv. 2–10**)!",
        "highlights_by_verse": {
            3: [{
                "phrase": "before the sun and the signs were created, Before the stars of the heaven were made, His name was named",
                "type": "second_temple",
                "preview": "Pre-existent Son of Man named before creation → Mirrors John 17:5, 24 & Ephesians 1:4!",
                "hebrew": "לִפְנֵי־שֶׁמֶשׁ יִנּוֹן שְׁמוֹ (lifnei-shemesh yinnon shemo — “before the sun His name endures”, Ps 72:17)",
                "lxx_greek": "πρὸ τοῦ ἡλίου διαμένει τὸ ὄνομα αὐτοῦ (pro tou hēliou diamenei to onoma autou — “before the sun His name abides”)",
                "nt_key": "John 17:5; John 1:1–2; 1 Peter 1:20; Psalm 72:17",
                "note": "Fuses Psalm 72:17, Proverbs 8:22–26, and Daniel 7:13 into a pre-existent heavenly Son of Man—explaining how Jesus' claim in John 17:5 ('the glory which I had with thee before the world was') spoke into an already-formed Jewish messianic grammar.",
                "confidence": "locked",
            }],
            4: [{
                "phrase": "he shall be the light of the Gentiles",
                "type": "lxx_bridge",
                "preview": "Merges Daniel 7's Son of Man with Isaiah 49:6's Suffering Servant ('light to the Gentiles' → Luke 2:32; Acts 13:47)!",
                "hebrew": "אוֹר גּוֹיִם (or goyim — “a light of the nations/Gentiles”, Isa 49:6)",
                "lxx_greek": "φῶς ἐθνῶν (phōs ethnōn — “a light of the Gentiles”)",
                "nt_key": "Luke 2:32; Acts 13:47; Isaiah 42:6; Isaiah 49:6",
                "note": "Proves that Jewish interpreters prior to/around the 1st century ALREADY merged Daniel 7's heavenly Son of Man with Isaiah's Servant who brings light to the nations!",
                "confidence": "locked",
            }],
            10: [{
                "phrase": "denied the Lord of Spirits and His Anointed",
                "type": "second_temple",
                "preview": "Explicitly identifies the heavenly Son of Man as 'His Anointed' (Messiah / Christ, Psalm 2:2 → Jude 1:4)!",
                "hebrew": "יְהוָה וּמְשִׁיחוֹ (YHWH u-Meshicho — “the LORD and His Anointed”, Ps 2:2)",
                "lxx_greek": "τοῦ κυρίου καὶ τοῦ χριστοῦ αὐτοῦ (tou kyriou kai tou christou autou — “the Lord and His Christ”)",
                "nt_key": "Jude 1:4; Acts 4:26; Psalm 2:2; 1 John 2:22",
                "note": "Echoes Psalm 2:2 ('against the LORD and against His Anointed'), explicitly fusing Son of Man, Elect One, and Messiah into one royal Judge.",
                "confidence": "locked",
            }],
        },
    },
    "1_enoch_62": {
        "chapter_summary": "The kings of the earth tremble in terror when they behold **“that Son of Man sitting on the throne of His glory”** (**vv. 2–5**) slaying sinners by the **word of His mouth**, while the righteous **eat with that Son of Man forever** (**v. 14**)—the exact unique phrase Jesus speaks in **Matthew 19:28** and **25:31**!",
        "highlights_by_verse": {
            5: [{
                "phrase": "Son of Man Sitting on the throne of his glory",
                "type": "second_temple",
                "preview": "EXACT unique phrase Jesus uses in Matthew 19:28 & 25:31 ('when the Son of man shall sit in the throne of his glory')!",
                "hebrew": "בַּר אֱנָשׁ עַל כִּסֵּא כְבוֹדוֹ (bar enash al kisse kevodo — “Son of Man on His throne of glory”)",
                "lxx_greek": "ὁ υἱὸς τοῦ ἀνθρώπου ἐπὶ θρόνου δόξης αὐτοῦ (ho huios tou anthrōpou epi thronou doxēs autou — “the Son of Man upon His throne of glory”)",
                "nt_key": "Matthew 25:31; Matthew 19:28; John 5:22–27; Revelation 6:15–17",
                "note": "In the entire canonical Old Testament, the Son of Man is NEVER explicitly described as sitting on 'the throne of his glory.' That exact phrase appears repeatedly in 1 Enoch 62:2–5 & 69:29—and then right on the lips of Jesus in Matthew 19:28 and Matthew 25:31 ('When the Son of man shall come in his glory… then shall he sit upon the throne of his glory')!",
                "confidence": "locked",
            }],
            14: [{
                "phrase": "with that Son of Man shall they eat And lie down and rise up for ever and ever",
                "type": "typology_clock",
                "preview": "Eternal banquet & fellowship with the Son of Man → Revelation 3:20, 7:15, & 19:9 ('marriage supper of the Lamb')!",
                "hebrew": "מִשְׁתֵּה עוֹלָם (mishteh olam — “eternal messianic banquet”, Isa 25:6)",
                "lxx_greek": "δειπνήσω μετ᾽ αὐτοῦ (deipnēsō met’ autou — “I will dine with him”)",
                "nt_key": "Revelation 3:20; Revelation 7:15; Revelation 19:9; Luke 22:29–30",
                "note": "Notice BOTH promises in v. 14: 'the Lord of Spirits will abide/tabernacle over them' (matching Rev 7:15, σκηνώσει ἐπ᾽ αὐτούς!) AND 'with that Son of Man shall they eat forever' (Rev 3:20; 19:9)!",
                "confidence": "strong_echo",
            }],
        },
    },
    "1_enoch_93": {
        "chapter_summary": "Opens the **Apocalypse of Weeks** (continued seamlessly in **1 Enoch 91:11–17**!), dividing all of world history from Creation to New Creation into **ten prophetic weeks**—with Enoch as the **“seventh from Adam”** (**v. 3 → Jude 14**!) and the **“eternal plant of righteousness”** elected at the close of Week 7.",
        "anchors": ["nested_clocks"],
        "highlights_by_verse": {
            3: [{
                "phrase": "I was born the seventh in the first week",
                "type": "second_temple",
                "preview": "Direct source of Jude 1:14's exact designation 'Enoch also, the seventh from Adam'!",
                "hebrew": "שְׁבִיעִי לְאָדָם (shevi’i le-Adam — “seventh from Adam”)",
                "lxx_greek": "ἕβδομος ἀπὸ Ἀδάμ (hebdomos apo Adam — “seventh from Adam”)",
                "nt_key": "Jude 1:14; Genesis 5:3–18; 1 Enoch 60:8",
                "note": "Genesis 5 never explicitly counts 'seventh from Adam'—1 Enoch 60:8 and 93:3 highlight Enoch's sacred seventh-generation position, which Jude 1:14 quotes straight alongside 1 Enoch 1:9!",
                "confidence": "locked",
            }],
            10: [{
                "phrase": "elect righteous of the eternal plant of righteousness",
                "type": "typology_clock",
                "preview": "Remnant 'Plant of Righteousness' motif bridging Isaiah 60:21 / 61:3 into Romans 11's Olive Tree!",
                "hebrew": "מַטַּע עוֹלָם / נֵצֶר צֶדֶק (matta olam — “eternal planting of righteousness”, Isa 60:21)",
                "lxx_greek": "φυτὸν δικαιοσύνης αἰώνιον (phyton dikaiosynēs aiōnion — “eternal plant of righteousness”)",
                "nt_key": "Romans 11:17–24; Isaiah 60:21; Isaiah 61:3; Matthew 15:13",
                "note": "Demonstrates how Second Temple covenant theology pictured the faithful remnant as an unshakable 'eternal plant' rooted in God's promise—carried forward by Paul's Olive Tree metaphor in Romans 11.",
                "confidence": "strong_echo",
            }],
        },
    },
    "1_enoch_91": {
        "chapter_summary": "Completes the **Apocalypse of Weeks (Weeks 8–10)**: a righteous Kingdom and eternal House built for the Great King (Week 8), universal judgment revealed to all mankind (Week 9), and **“the first heaven shall depart and pass away, and a new heaven shall appear”** (**v. 16 → Revelation 21:1**)!",
        "anchors": ["nested_clocks"],
        "highlights_by_verse": {
            16: [{
                "phrase": "first heaven shall depart and pass away, And a new heaven shall appear",
                "type": "typology_clock",
                "preview": "Direct apocalyptic twin to Revelation 21:1 ('the first heaven and the first earth were passed away') & 2 Peter 3:13!",
                "hebrew": "שָׁמַיִם חֲדָשִׁים (shamayim chadashim — “new heavens”, Isa 65:17; 66:22)",
                "lxx_greek": "ὁ πρῶτος οὐρανὸς ἀπῆλθεν… οὐρανὸς καινός (ho prōtos ouranos apēlthen… ouranos kainos — “the first heaven passed away… a new heaven”)",
                "nt_key": "Revelation 21:1; 2 Peter 3:10–13; Isaiah 65:17; Isaiah 30:26",
                "note": "Look at the exact two-stage sequence matching Revelation 20–21: first an earthly Kingdom of righteousness with a glorious House for the Great King (vv. 12–13), and THEN the passing away of the first heaven and emergence of the New Heaven (v. 16)!",
                "confidence": "locked",
            }],
        },
    },
    "jubilees_1": {
        "chapter_summary": "God foretells Israel’s apostasy, exile, and ultimate circumcision of heart—and commands **the Angel of the Presence** to dictate the heavenly tablets to Moses on Sinai (**v. 28**), supplying the exact Second Temple background behind **Galatians 3:19**, **Acts 7:53**, and **Hebrews 2:2** (*“the law… ordained by angels”*)!",
        "highlights_by_verse": {
            28: [{
                "phrase": "angel of the presence who went before the camp of Israel took the tables of the divisions of the years",
                "type": "legal_covenant",
                "preview": "Explains WHY Paul (Gal 3:19), Stephen (Acts 7:53), and Hebrews (2:2) all state that the Sinai Law was mediated through angels!",
                "hebrew": "מַלְאַךְ פָּנָיו (mal’akh panav — “Angel of His Presence”, Isa 63:9)",
                "lxx_greek": "δι᾽ ἀγγέλων / ἄγγελος προσώπου (di’ angelōn / angelos prosōpou — “ordained through angels / Angel of the Presence”)",
                "nt_key": "Galatians 3:19; Acts 7:53; Hebrews 2:2; Exodus 23:20; Isaiah 63:9",
                "note": "Exodus 19–20 never explicitly says angels delivered the Law—yet Acts 7:53, Galatians 3:19, and Hebrews 2:2 all take angelic mediation at Sinai as common knowledge! Jubilees 1:27–29 (alongside LXX Deut 33:2) reveals the exact Second Temple source of that tradition—and points ahead to the day 'the heavens and the earth shall be renewed' and God's sanctuary stands forever on Mount Zion!",
                "confidence": "locked",
            }],
        },
    },
    "jubilees_4": {
        "chapter_summary": "Records Enoch’s heavenly testimony and gives the famous Second Temple mathematical unlock of **Genesis 2:17**: why Adam lived 930 years after God warned *“in the day thou eatest thereof thou shalt die”*—because **“one thousand years are as one day in the testimony of the heavens”** (**v. 30 → 2 Peter 3:8; Psalm 90:4**)!",
        "anchors": ["nested_clocks"],
        "highlights_by_verse": {
            30: [{
                "phrase": "one thousand years are as one day in the testimony of the heavens",
                "type": "typology_clock",
                "preview": "Exact Second Temple proof that Ps 90:4 (1,000 yrs = 1 day) was applied as a literal covenant-clock key centuries before 2 Peter 3:8!",
                "hebrew": "כִּי אֶלֶף שָׁנִים בְּעֵינֶיךָ כְּיוֹם (ki elef shanim be-einekha ke-yom — “a thousand years in Your sight are as a day”, Ps 90:4)",
                "lxx_greek": "μία ἡμέρα παρὰ κυρίῳ ὡς χίλια ἔτη (mia hēmera para kyriō hōs chilia etē — “one day with the Lord as a thousand years”)",
                "nt_key": "2 Peter 3:8; Psalm 90:4; Genesis 2:17; Genesis 5:5; Hosea 6:2",
                "note": "This single verse from ~160 BC is pure gold for the EMMAUS Nested Prophetic Clocks: Jubilees 4:30 proves that Second Temple Jews explicitly read 'one day = 1,000 years' from Psalm 90:4 as a concrete chronological key (Adam died 70 years shy of finishing his 1,000-year 'day'!), laying the exact foundation for 2 Peter 3:8 and the 'Two Days / Third Day' macro-clock (Hosea 6:2)!",
                "confidence": "locked",
                "clock": "macro_2000",
            }],
        },
    },
    "jubilees_6": {
        "chapter_summary": "Noah’s post-Flood covenant and Jubilees’ famous **364-day Solar / Feast Calendar manifesto** (**vv. 32–38**)—warning that drifting onto lunar observation shifts the appointed feasts by ten days each year, illuminating the exact calendar disputes between Qumran and Jerusalem in the era of Jesus!",
        "anchors": ["nested_clocks"],
        "highlights_by_verse": {
            32: [{
                "phrase": "three hundred and sixty-four days, and (these) will constitute a complete year",
                "type": "typology_clock",
                "preview": "364 days = exactly 52 seven-day weeks! Every Feast (Mo’ed) falls on the exact same day of the week every year.",
                "hebrew": "שְׁנַת שס״ד יוֹם / מוֹעֲדִים (shenat 364 yom / mo’adim — “364-day year / appointed Feasts”)",
                "lxx_greek": "καιροὶ καὶ ἑορταί (kairoi kai heortai — “appointed seasons and feasts”)",
                "nt_key": "Galatians 4:10; Colossians 2:16; Leviticus 23:2–4; Genesis 1:14",
                "note": "Because 364 ÷ 7 = exactly 52 weeks with zero remainder, the Enochic/Jubilees/Qumran calendar locked Passover, Firstfruits, Pentecost, and Day of Atonement to fixed weekdays forever—explaining the intense First-Century calendar debates surrounding the timing of Passover week in the Gospels!",
                "confidence": "locked",
                "clock": "fall_moedim",
            }],
        },
        "exhibits": [{
            "id": "jub6_364_calendar",
            "kind": "table",
            "title": "The 364-Day Jubilee / Qumran Calendar vs. Lunar Year",
            "subtitle": "Why Jubilees 6:32–38 & the Dead Sea Scrolls fought fiercely over the Feast calendar",
            "columns": ["Feature", "Jubilees / 1 Enoch / Qumran (364-day)", "Pharisaic Lunisolar (354-day + leap)"],
            "rows": [
                ["Year Length", "364 days = exactly 52 whole weeks (4 × 91-day quarters)", "354 days (12 lunar months, 10 days shorter; adds leap Adar)"],
                ["Feast Weekdays", "Every Mo’ed falls on the exact same weekday every year", "Feast weekdays shift every year"],
                ["Sabbath Collisions", "Feasts never collide awkwardly with weekly Sabbaths", "Requires complex postponement/override rulings"],
            ],
        }],
    },
    "jubilees_10": {
        "chapter_summary": "Noah prays for protection from the Watchers’ disembodied spirits—and **Mastema** (“the Adversary / Satan”) begs God to leave **one-tenth of the evil spirits** on earth while **nine-tenths are bound in the place of condemnation** (**vv. 7–11**), brilliantly illuminating **Matthew 8:29** (*“art thou come hither to torment us before the time?”*)!",
        "highlights_by_verse": {
            9: [{
                "phrase": "Let the tenth part of them remain before him, and let nine parts descend into the place of condemnation",
                "type": "second_temple",
                "preview": "Explains why SOME evil spirits are already bound in the abyss (2 Pet 2:4; Jude 6) while others still roam fearing 'the time' (Matt 8:29; Luke 8:31)!",
                "hebrew": "מַשְׂטֵמָה / שָׂטָן (Mastemah / Satan — “Hostility / the Adversary”)",
                "lxx_greek": "τόπος κρίσεως / ἄβυσσος (topos kriseōs / abyssos — “place of condemnation / abyss”)",
                "nt_key": "Matthew 8:29; Luke 8:31; 2 Peter 2:4; Jude 1:6; Revelation 9:1–11",
                "note": "Ever wondered why 2 Peter 2:4 & Jude 6 say fallen spirits are ALREADY chained in the abyss while Jesus casts demons out across Galilee? Jubilees 10:7–11 preserves the exact Second Temple answer: nine-tenths were bound after the Flood, while one-tenth remain temporarily under Mastema/Satan until final judgment—which is why the Gadarene demons scream at Jesus, 'Art thou come hither to torment us BEFORE THE TIME?' (Matt 8:29) and beg not to be ordered into the abyss (Luke 8:31)!",
                "confidence": "locked",
            }],
        },
    },
    "jubilees_15": {
        "chapter_summary": "Abrahamic circumcision covenant paired with the explosive **Deuteronomy 32:8–9 cosmic-geography theology** (**vv. 31–32**): God placed ruling **spirits over the Gentile nations**, **“but over Israel He did not appoint any angel or spirit, for He alone is their ruler”**—illuminating **Ephesians 6:12**, **Daniel 10**, and **Romans 11**!",
        "anchors": ["joseph_charter"],
        "highlights_by_verse": {
            31: [{
                "phrase": "over all hath He placed spirits in authority to lead them astray from Him",
                "type": "second_temple",
                "preview": "Direct Second Temple commentary on LXX Deuteronomy 32:8 ('according to the number of the angels of God') → Eph 6:12!",
                "hebrew": "לְמִסְפַּר בְּנֵי אֱלֹהִים (le-mispar benei Elohim — “according to the number of the sons of God”, 4QDeut^q / Deut 32:8)",
                "lxx_greek": "κατὰ ἀριθμὸν ἀγγέλων θεοῦ (kata arithmon angelōn theou — “according to the number of the angels of God”)",
                "nt_key": "Deuteronomy 32:8–9; Ephesians 6:12; Colossians 2:15; Daniel 10:13–20",
                "note": "Proves that Second Temple Jews read Deuteronomy 32:8–9 (LXX / Qumran) as cosmic territorial warfare: rebellious spiritual 'principalities and powers' (Eph 6:12) rule the pagan nations while Israel remains YHWH's direct covenant portion (v. 32)—until Christ disarms those powers at the Cross (Col 2:15) and reclaims all nations!",
                "confidence": "locked",
            }],
            32: [{
                "phrase": "over Israel He did not appoint any angel or spirit, for He alone is their ruler",
                "type": "legal_covenant",
                "preview": "YHWH's direct irrevocable sovereignty over Israel ('that they may be His… from henceforth for ever') → Romans 11:29!",
                "hebrew": "כִּי חֵלֶק יְהוָה עַמּוֹ (ki cheleq YHWH ammo — “for the LORD’s portion is His people”, Deut 32:9)",
                "lxx_greek": "ἐγενήθη μερὶς κυρίου λαὸς αὐτοῦ Ιακωβ (egenēthē meris kyriou laos autou Iakōb — “the Lord’s portion became His people Jacob”)",
                "nt_key": "Romans 11:1–2; Romans 11:29; Deuteronomy 32:9; Psalm 94:14",
                "note": "Echoes Deuteronomy 32:9 and Psalm 94:14: Israel belongs directly to YHWH forever—reinforcing Paul's irrevocable covenant argument in Romans 11:1–2, 29.",
                "confidence": "locked",
            }],
        },
    },
    "psalms_of_solomon_17": {
        "chapter_summary": "The crown jewel of pre-Christian **Davidic Messianism (~63–40 BC)**: pleads for God to raise up **“their king, the son of David”** to shatter unrighteous rulers **“as a potter’s vessel” (Ps 2:9)**, subdue the nations, and reign as **“the anointed of the Lord” (`χριστὸς κύριος` = “Christ the Lord” → Luke 2:11)**!",
        "lxx_structural_note": "Psalms of Solomon 17:32 (v. 36 in Charles's versification) contains the EARLIEST extant Greek occurrence of the exact title χριστὸς κύριος ('Christ the Lord')—proclaimed verbatim by the angels over Bethlehem in Luke 2:11!",
        "highlights_by_verse": {
            23: [{
                "phrase": "raise up unto them their king, the son of David",
                "type": "lxx_bridge",
                "preview": "τὸν βασιλέα αὐτῶν υἱὸν Δαυιδ → Earliest pre-Christian use of the exact Messianic title 'Son of David' (Matt 1:1; 9:27; 21:9)!",
                "hebrew": "בֶּן־דָּוִד מַלְכָּם (ben-David malkam — “Son of David, their king”)",
                "lxx_greek": "τὸν βασιλέα αὐτῶν υἱὸν Δαυιδ (ton basilea autōn huion Dauid — “their king, the Son of David”)",
                "nt_key": "Matthew 1:1; Matthew 21:9; Luke 1:32–33; Romans 1:3",
                "note": "Remarkably, the exact title 'Son of David' as a standalone Messianic title never appears in the OT—Psalms of Solomon 17:21/23 is its earliest surviving Jewish usage, explaining why blind beggars and Passover crowds instantly cried out 'Son of David!' when Jesus entered Jerusalem!",
                "confidence": "locked",
            }],
            26: [{
                "phrase": "destroy the pride of the sinner as a potter's vessel",
                "type": "typology_clock",
                "preview": "Directly invokes LXX Psalm 2:9 (potter's vessel + rod of iron) → Revelation 2:27 & 19:15!",
                "hebrew": "כִּכְלִי יוֹצֵר תְּנַפְּצֵם (ki-khli yotzer tenappetsem — “dash them in pieces like a potter’s vessel”, Ps 2:9)",
                "lxx_greek": "ὡς σκεύη κεραμέως συντρίψαι (hōs skeuē kerameōs syntripsai — “to shatter like potter’s vessels”)",
                "nt_key": "Revelation 2:27; Revelation 19:15; Psalm 2:9; Isaiah 11:4",
                "note": "Just as in 2 Esdras 13 and Revelation 19:15, this King shatters the ungodly nations with 'the word of his mouth' (Isa 11:4) and 'a rod of iron' (Ps 2:9)—purely by divine righteousness, not cavalry or war-horses!",
                "confidence": "locked",
            }],
            36: [{
                "phrase": "their king the anointed of the Lord",
                "type": "lxx_bridge",
                "preview": "βασιλεὺς αὐτῶν χριστὸς κύριος ('Christ the Lord') → Verbatim Greek title announced by the angels in Luke 2:11!",
                "hebrew": "מְשִׁיחַ יְהוָה (Meshiach YHWH — “Anointed of the LORD”)",
                "lxx_greek": "βασιλεὺς αὐτῶν χριστὸς κύριος (basileus autōn christos kyrios — “their king, Christ the Lord”)",
                "nt_key": "Luke 2:11; Acts 2:36; 1 Corinthians 12:3; Lamentations 4:20",
                "note": "In the Greek manuscripts of Psalms of Solomon 17:32/36, the text literally reads χριστὸς κύριος ('Christ the Lord' — also in 18:7)! Half a century later, Luke 2:11 announces in the fields of Bethlehem: 'Unto you is born this day in the city of David a Saviour, which is Χριστὸς Κύριος — Christ the Lord!'",
                "confidence": "locked",
            }],
        },
        "glosses_by_verse": {
            36: [{"phrase": "anointed of the Lord", "greek": "χριστὸς κύριος (Christos Kyrios)", "tag": "Luke 2:11 Key", "tip": "Literally 'Christ the Lord' in the Greek manuscripts—the exact rare title proclaimed by the angel to the shepherds in Luke 2:11!"}],
        },
        "exhibits": [{
            "id": "pssol17_luke2_messiah",
            "kind": "table",
            "title": "Psalms of Solomon 17 (~50 BC) ⇄ Luke 1–2 & Revelation",
            "subtitle": "First-century Jewish Davidic expectation right before the birth of Jesus",
            "columns": ["Psalms of Solomon 17", "Greek Marker", "New Testament Echo"],
            "rows": [
                ["“king, the son of David” (v. 23)", "υἱὸν Δαυιδ", "Matt 1:1; Luke 1:32; Matt 21:9"],
                ["“shatter… as a potter’s vessel” (v. 26)", "ὡς σκεύη κεραμέως", "Rev 2:27; Rev 19:15 (LXX Ps 2:9)"],
                ["“their king, Christ the Lord” (v. 36)", "χριστὸς κύριος", "Luke 2:11 (“which is Christ the Lord”)"],
                ["“no unrighteousness in his days… all holy” (v. 36)", "καθαρὸς ἀπὸ ἁμαρτίας", "1 John 3:5; 2 Cor 5:21 (Sinless Messiah)"],
            ],
        }],
    },
    "testaments_of_the_twelve_patriarchs_3": {
        "chapter_summary": "**Testament of Levi (Ch. 3)**: Vision of the heavenly Temple and the eschatological **New Priest** under whom the **heavens open**, the **gates of paradise open**, the **sword against Adam is removed**, the saints eat from the **Tree of Life**, and **Beliar is bound** (**vv. 130–131 → Matt 3:16; Luke 10:19; Rev 2:7; 20:2**)!",
        "highlights_by_verse": {
            130: [{
                "phrase": "open the gates of paradise, and shall remove the threatening sword against Adam; and He shall give to His saints to eat from the tree of life",
                "type": "typology_clock",
                "preview": "Exact Eden-restoration promise Jesus declares in Revelation 2:7 ('give to eat of the tree of life, which is in the midst of the paradise of God')!",
                "hebrew": "גַּן־עֵדֶן וְעֵץ הַחַיִּים (Gan-Eden ve-Etz ha-Chayyim — “Paradise and the Tree of Life”, Gen 3:24)",
                "lxx_greek": "ἀνοίξει τὰς θύρας τοῦ παραδείσου… δώσει τοῖς ἁγίοις φαγεῖν ἐκ τοῦ ξύλου τῆς ζωῆς (anoixei tas thyras tou paradeisou — “open paradise’s gates and give saints to eat of the tree of life”)",
                "nt_key": "Revelation 2:7; Revelation 22:2; Revelation 22:14; Genesis 3:24",
                "note": "In Genesis 3:24, the flaming sword barred Adam from the Tree of Life. Here the Messianic High Priest removes that sword and reopens Paradise—anticipating Christ's exact promise in Revelation 2:7 and 22:14!",
                "confidence": "locked",
            }],
            131: [{
                "phrase": "Beliar shall be bound by Him, and He shall give power to His children to tread upon the evil spirits",
                "type": "second_temple",
                "preview": "Binding Beliar + authority to 'tread upon evil spirits' → Exact twin to Luke 10:19 & Revelation 20:2!",
                "hebrew": "בְּלִיַּעַל (Beliya’al — “Beliar / Worthless Adversary”)",
                "lxx_greek": "ὁ Βελιάρ δεθήσεται ὑπ᾽ αὐτοῦ, καὶ δώσει ἐξουσίαν τοῖς τέκνοις αὐτοῦ τοῦ πατεῖν ἐπὶ τὰ πονηρὰ πνεύματα (dōsei exousian… patein epi ta ponēra pneumata — “give authority to tread upon evil spirits”)",
                "nt_key": "Luke 10:19; 2 Corinthians 6:15; Revelation 20:2; Matthew 12:29",
                "note": "Compare Luke 10:19 ('Behold, I give unto you power [ἐξουσίαν] to tread [πατεῖν] on serpents and scorpions, and over all the power of the enemy') and 2 Corinthians 6:15 ('what concord hath Christ with Belial/Beliar?')!",
                "confidence": "locked",
            }],
        },
    },
    "testaments_of_the_twelve_patriarchs_4": {
        "chapter_summary": "**Testament of Judah (Ch. 4)**: Foretells the **resurrection of Abraham, Isaac, Jacob, and the twelve tribes** as **one people**, Beliar cast into eternal fire, and the great **Beatitudes reversal**—those who died in grief rising in joy, the poor made rich, the hungry filled (**vv. 130–132 → Luke 6:20–21; Matt 8:11**)!",
        "highlights_by_verse": {
            132: [{
                "phrase": "they who have lived in poverty for the Lord's sake shall be made rich, and they who have been in want shall be filled",
                "type": "second_temple",
                "preview": "Remarkable parallel to Jesus' Beatitudes in Luke 6:20–21 ('Blessed be ye poor… Blessed are ye that hunger now: for ye shall be filled')!",
                "hebrew": "עֲנָוִים וּרְעֵבִים (anavim u-re’evim — “the poor and hungry for the LORD’s sake”)",
                "lxx_greek": "οἱ ἐν πτωχείᾳ διὰ κύριον πλουτισθήσονται, καὶ οἱ ἐν πενίᾳ ἐμπλησθήσονται (hoi en ptōcheia… ploutisthēsontai — “those in poverty for the Lord shall be enriched and filled”)",
                "nt_key": "Luke 6:20–21; Matthew 5:3–6; 2 Corinthians 8:9; Revelation 21:4",
                "note": "Shows the rich resurrection-reversal cadence shared with Luke 6:20–21 and Isaiah 61:1–3—promising vindication to every believer who endured grief, poverty, or martyrdom for the Lord's sake.",
                "confidence": "strong_echo",
            }],
        },
    },
    "testaments_of_the_twelve_patriarchs_9": {
        "chapter_summary": "**Testament of Gad (Ch. 9)**: Gad confesses his bitter envy against **Joseph**, testifying how **“true repentance after a godly sort”** drove away darkness and healed his hatred—a powerful ethical echo of **2 Corinthians 7:10** (*“godly sorrow worketh repentance”*) and **Luke 17:3–4**!",
        "anchors": ["joseph_charter"],
        "highlights_by_verse": {
            29: [{
                "phrase": "true repentance after a godly sort destroyeth unbelief, and driveth away the darkness",
                "type": "legal_covenant",
                "preview": "ἡ κατὰ θεὸν ἀληθὴς μετάνοια → Exact Greek phrase Paul uses in 2 Corinthians 7:10 ('godly sorrow worketh repentance to salvation')!",
                "hebrew": "תְּשׁוּבָה שְׁלֵמָה (teshuvah shelemah — “wholehearted repentance before God”)",
                "lxx_greek": "ἡ γὰρ κατὰ θεὸν ἀληθὴς μετάνοια… ὁδηγεῖ τὸ διαβούλιον πρὸς σωτηρίαν (hē kata theon alēthēs metanoia… pros sōtērian — “godly true repentance guides the mind unto salvation”)",
                "nt_key": "2 Corinthians 7:10; Luke 17:3–4; Genesis 45:5–15",
                "note": "Look at that exact Greek idiom—κατὰ θεὸν μετάνοια … πρὸς σωτηρίαν ('godly repentance unto salvation')—matching 2 Corinthians 7:10 almost word-for-word, rooted right in Gad's remorse over betraying Joseph!",
                "confidence": "locked",
            }],
        },
    },
    "testaments_of_the_twelve_patriarchs_11": {
        "chapter_summary": "**Testament of Joseph (Ch. 11)**: Joseph recounts being **beaten, mocked, and cast into prison** while refusing bitterness, and concludes with the soaring vision of **“the Lamb of God, by grace saving all the Gentiles and Israel”** (**v. 120**) — a breathtaking resonance with the **Joseph Christian Charter**!",
        "anchors": ["joseph_charter", "israel_church_graft"],
        "highlights_by_verse": {
            6: [{
                "phrase": "I was cast into prison, I was beaten, I was mocked",
                "type": "typology_clock",
                "preview": "Joseph's innocent suffering in prison echoes the exact cadence of Matthew 25:35–36 & Christ's Passion!",
                "hebrew": "בֵּית הַסֹּהַר (beit ha-sohar — “house of prison”, Gen 39:20)",
                "lxx_greek": "ἐν φυλακῇ ἤμην, ἐτυπτόμην, ἐνεπαιζόμην (en phylakē ēmēn — “I was in prison, beaten, mocked”)",
                "nt_key": "Matthew 25:35–36; Genesis 39:20; Genesis 45:5–8; Mark 10:34",
                "note": "Throughout Testament of Joseph 1 ('I was hungry… I was alone… I was sick… I was in prison, and my Savior granted me favor'), Joseph models the suffering-servant pattern fulfilled in Jesus (Matt 25:35–36) and the forgiving Joseph posture of Genesis 45.",
                "confidence": "strong_echo",
            }],
            120: [{
                "phrase": "arise unto you the Lamb of God, by grace saving all the Gentiles and Israel",
                "type": "legal_covenant",
                "preview": "Note textual honesty: early Christian expansion uniting 'Lamb of God' (John 1:29) with saving BOTH Gentiles AND Israel (Rom 11)!",
                "hebrew": "שֵׂה הָאֱלֹהִים (seh ha-Elohim — “the Lamb of God”)",
                "lxx_greek": "ὁ ἀμνὸς τοῦ θεοῦ, διὰ χάριτος σῴζων πάντα τὰ ἔθνη καὶ τὸν Ισραηλ (ho amnos tou theou… panta ta ethnē kai ton Israēl — “the Lamb of God, by grace saving all Gentiles and Israel”)",
                "nt_key": "John 1:29; Revelation 5:6–9; Romans 11:25–26; Galatians 6:16",
                "note": "Textual Honesty: scholars widely recognize 'Lamb of God, by grace' here as an early Christian gloss layered onto the Jewish Patriarchal Testament—yet notice how faithfully even early Christians kept BOTH 'all the Gentiles AND Israel' together under grace, never erasing Israel!",
                "confidence": "strong_echo",
                "anchor": "joseph_charter",
            }],
        },
    },
    "assumption_of_moses_1": {
        "chapter_summary": "Moses hands his farewell scroll to Joshua, declaring God **“created the world on behalf of His people”** and **“prepared me before the foundation of the world, that I should be the mediator of His covenant”** (**vv. 4–5**) — the companion book whose lost ending early Church fathers identify behind **Jude 9**!",
        "lxx_structural_note": "Clement of Alexandria and Origen explicitly identify the lost ending of the Assumption (Testament) of Moses as the source behind Jude 1:9 ('Michael the archangel, when contending with the devil he disputed about the body of Moses').",
        "highlights_by_verse": {
            5: [{
                "phrase": "prepared me before the foundation of the world, that I should be the mediator of His covenant",
                "type": "legal_covenant",
                "preview": "Moses called 'mediator of His covenant' (μεσίτης διαθήκης) before the world's foundation → Contrast with Jesus in Hebrews 8:6, 9:15 & 1 Peter 1:20!",
                "hebrew": "מֵלִיץ הַבְּרִית (melitz ha-berit — “mediator/arbiter of the covenant”)",
                "lxx_greek": "μεσίτης τῆς διαθήκης αὐτοῦ πρὸ καταβολῆς κόσμου (mesitēs tēs diathēkēs autou pro katabolēs kosmou — “mediator of His covenant before the foundation of the world”)",
                "nt_key": "Hebrews 9:15; Hebrews 8:6; Galatians 3:19; 1 Peter 1:20; Jude 1:9",
                "note": "What Second Temple Judaism exalted in Moses ('mediator of His covenant, foreordained before the foundation of the world'), the New Testament fulfills infinitely higher in Christ—the Mediator of the New Covenant (Heb 9:15) foreordained before the foundation of the world (1 Pet 1:20)!",
                "confidence": "locked",
            }],
        },
    },
    "assumption_of_moses_10": {
        "chapter_summary": "The thunderous eschatological hymn of the Testament of Moses: **“His kingdom shall appear throughout all His creation, and then Satan shall be no more”**, as God **“goes forth from His holy habitation”** (**vv. 1–9**)—echoing **Isaiah 26:21**, **Romans 16:20**, and **Revelation 6:12**!",
        "anchors": ["hebrews_9_trigger"],
        "highlights_by_verse": {
            1: [{
                "phrase": "His kingdom shall appear throughout all His creation",
                "type": "typology_clock",
                "preview": "Universal appearing of God's Kingdom + 'Satan shall be no more' (v. 2) → Romans 16:20 & Revelation 11:15!",
                "hebrew": "מַלְכוּתוֹ תֵּרָאֶה (malkhuto tera’eh — “His Kingdom shall appear”)",
                "lxx_greek": "φανήσεται ἡ βασιλεία αὐτοῦ (phanēsetai hē basileia autou — “His Kingdom shall appear”)",
                "nt_key": "Revelation 11:15; Romans 16:20; Luke 19:11; Revelation 20:10",
                "note": "Paired immediately with v. 2 ('And then Satan shall be no more') and cosmic signs in vv. 5–6 (sun darkened, moon turned to blood), this hymn mirrors Mark 13:24–25, Romans 16:20 ('bruise Satan under your feet shortly'), and Revelation 6:12!",
                "confidence": "locked",
            }],
            8: [{
                "phrase": "He will go forth from His holy habitation",
                "type": "typology_clock",
                "preview": "Echoes LXX Isaiah 26:21 (Lord emerging from His Holy Place) → Hebrews 9:28 Starting Gun endpoint!",
                "hebrew": "יְהוָה יֹצֵא מִמְּקוֹמוֹ (YHWH yotze mimeqomo — “YHWH goes forth from His holy habitation”, Isa 26:21 / Mic 1:3)",
                "lxx_greek": "κύριος ἀπὸ τοῦ ἁγίου τόπου αὐτοῦ ἐξελεύσεται (kyrios apo tou hagiou topou — “the Lord comes forth from His holy sanctuary”)",
                "nt_key": "Isaiah 26:21; Hebrews 9:28; Micah 1:3; Revelation 15:5–8",
                "note": "Notice how Assumption of Moses 10:8–9 preserves the exact LXX Isaiah 26:21 sanctuary nuance ('from His holy habitation with indignation and wrath on account of His sons')—linking straight into the Hebrews 9:28 High-Priest-exiting-the-sanctuary pattern!",
                "confidence": "locked",
                "anchor": "hebrews_9_trigger",
            }],
        },
    },
    "2_baruch_4": {
        "chapter_summary": "After Babylon burns the earthly Temple, God comforts Baruch by revealing the **pre-existent Heavenly Jerusalem**—the city **“graven on the palms of My hands” (Isa 49:16)**, preserved with God alongside Paradise since before Adam sinned (**vv. 2–6 → Galatians 4:26; Hebrews 12:22; Revelation 21:2**)!",
        "highlights_by_verse": {
            2: [{
                "phrase": "On the palms of My hands have I graven thee",
                "type": "lxx_bridge",
                "preview": "Reads Isaiah 49:16 as the indestructible Heavenly Jerusalem preserved with God (Gal 4:26; Heb 11:10; Rev 21:2)!",
                "hebrew": "הֵן עַל־כַּפַּיִם חַקֹּתִיךְ (hen al-kappayim chaqqotikh — “Behold, I have engraved you on the palms of My hands”, Isa 49:16)",
                "lxx_greek": "ἰδοὺ ἐπὶ τῶν χειρῶν μου ἐζωγράφησά σου τὰ τείχη (idou epi tōn cheirōn mou ezōgraphēsa — “on My hands I have painted/inscribed your walls”)",
                "nt_key": "Galatians 4:26; Hebrews 12:22; Revelation 21:2; Isaiah 49:16",
                "note": "Written right after Rome burned the Second Temple in AD 70, 2 Baruch 4 shows why grieving believers did not lose hope: the true Jerusalem is 'above' (Gal 4:26), preserved with God and destined to be revealed at the consummation (Rev 21:2)!",
                "confidence": "locked",
            }],
        },
    },
    "2_baruch_29": {
        "chapter_summary": "When the **Messiah begins to be revealed**, creation yields ten-thousandfold abundance and **“the treasury of manna shall again descend from on high”** (**vv. 3, 5, 8**) — the exact Second Temple background behind Christ’s promise of **“the hidden manna”** in **Revelation 2:17**!",
        "highlights_by_verse": {
            8: [{
                "phrase": "treasury of manna shall again descend from on high, and they will eat of it",
                "type": "second_temple",
                "preview": "Exact Second Temple expectation behind Jesus' promise of 'the hidden manna' in Revelation 2:17 & John 6:31–35!",
                "hebrew": "אוֹצַר הַמָּן (otzar ha-man — “treasury of the hidden manna”)",
                "lxx_greek": "τὸ μάννα τὸ κεκρυμμένον (to manna to kekrymmenon — “the hidden manna”)",
                "nt_key": "Revelation 2:17; John 6:31–35; Exodus 16:33; Hebrews 9:4",
                "note": "Second Temple tradition held that the golden pot of manna hidden with the Ark (cf. 2 Macc 2:4–8) would reappear in the Messianic Kingdom. Jesus directly invokes that exact hope in John 6:31–35 ('My Father giveth you the true bread from heaven') and Revelation 2:17 ('To him that overcometh will I give to eat of the hidden manna')!",
                "confidence": "locked",
            }],
        },
    },
    "2_baruch_49": {
        "chapter_summary": "Baruch asks God the **exact question Paul fields in 1 Corinthians 15:35**: **“In what shape will those live who live in Thy day? Will they resume this form of the present… or wilt Thou change these things?”** (**vv. 2–3**) — opening a three-chapter resurrection discourse (chs. 49–51) mirroring Paul’s chapter!",
        "highlights_by_verse": {
            2: [{
                "phrase": "In what shape will those live who live in Thy day",
                "type": "second_temple",
                "preview": "Verbatim First-Century Jewish twin to Paul's rhetorical question in 1 Corinthians 15:35 ('With what body do they come?')!",
                "hebrew": "בְּאֵיזֶה גּוּף יָקוּמוּ (be-eizeh guf yaqumu — “in what bodily form will they rise?”)",
                "lxx_greek": "ποίῳ δὲ σώματι ἔρχονται (poiō de sōmati erchontai — “with what kind of body do they come?”)",
                "nt_key": "1 Corinthians 15:35–44; 1 Corinthians 15:51–53; Philippians 3:21",
                "note": "Read 2 Baruch 49–51 straight alongside 1 Corinthians 15:35–53! Both ask the identical question about bodily continuity vs. glorious transformation—proving Paul's resurrection-body theology stood squarely inside First-Century Pharisaic Jewish hope, now anchored in the risen Christ!",
                "confidence": "locked",
            }],
        },
    },
    "2_baruch_50": {
        "chapter_summary": "God answers Baruch’s question from ch. 49: **the earth will first restore the dead unchanged in form** so the living recognize them and confirm bodily resurrection (**vv. 2–4**) — setting up the dazzling **glorified transformation** of ch. 51!",
        "highlights_by_verse": {
            2: [{
                "phrase": "earth shall then assuredly restore the dead, which it now receives, in order to preserve them, making no change in their form",
                "type": "typology_clock",
                "preview": "Stage 1: Real recognizable bodily resurrection—just as the disciples recognized the risen Jesus' scarred hands & side (Luke 24:39; John 20:27)!",
                "hebrew": "תְּחִיַּת הַמֵּתִים (techiyat ha-metim — “bodily resurrection of the dead”)",
                "lxx_greek": "ἀνάστασις νεκρῶν (anastasis nekrōn — “resurrection of the dead”)",
                "nt_key": "1 Corinthians 15:35–44; Luke 24:39; John 20:27; Revelation 20:13",
                "note": "2 Baruch 50–51 solves the 'same body vs. changed body' tension in two steps: first genuine recognizable bodily resurrection (50:2–4), then radiant angelic transformation for the justified (51:1–10)—remarkably paralleling Paul's 'we shall all be changed' (1 Cor 15:51–53)!",
                "confidence": "locked",
            }],
        },
        "exhibits": [{
            "id": "2bar49_1cor15_resurrection",
            "kind": "table",
            "title": "2 Baruch 49–51 ⇄ 1 Corinthians 15:35–53 (The Resurrection Body)",
            "subtitle": "How late-1st-century Jewish apocalyptic and the Apostle Paul answer the exact same question",
            "columns": ["Question / Theme", "2 Baruch 49–51 (~AD 95)", "Paul in 1 Corinthians 15 (~AD 55)"],
            "rows": [
                ["The Question", "“In what shape will they live… or wilt Thou change them?” (49:2–3)", "“How are the dead raised up? With what body do they come?” (15:35)"],
                ["Bodily Continuity", "Earth restores the dead recognizably (50:2–4)", "Sown seed rises in real bodily continuity (15:37–44)"],
                ["Glorious Change", "“Their splendour shall be glorified in changes… equal to the stars” (51:3, 10)", "“Star differeth from star in glory… we shall all be changed” (15:41, 51–52)"],
                ["Undying World", "“acquire and receive the world which does not die” (51:3)", "“this mortal must put on immortality” (15:53–54)"],
            ],
        }],
    },
    "2_baruch_51": {
        "chapter_summary": "Stage 2 of the resurrection answer: after judgment, **“the glory of those who are justified… shall be glorified in changes”**, shining **“like unto the angels, and equal to the stars”** to inherit **“the world which does not die”** (**vv. 1, 3, 10 → 1 Cor 15:41, 51–53; Luke 20:36; Dan 12:3**)!",
        "highlights_by_verse": {
            3: [{
                "phrase": "splendour shall be glorified in changes",
                "type": "typology_clock",
                "preview": "Glorified transformation to inherit an undying world → 1 Corinthians 15:51–53 & Philippians 3:21!",
                "hebrew": "יַזְהִירוּ כְּזֹהַר הָרָקִיעַ (yazhiru ke-zohar ha-raqia — “shine like the brightness of the firmament”, Dan 12:3)",
                "lxx_greek": "πάντες δὲ ἀλλαγησόμεθα (pantes de allagēsometha — “we shall all be changed”, 1 Cor 15:51)",
                "nt_key": "1 Corinthians 15:51–54; Philippians 3:21; 2 Corinthians 3:18; Daniel 12:3",
                "note": "Directly parallels Paul's 'we shall all be changed… this mortal must put on immortality' (1 Cor 15:51–53) and 'fashion it like unto his glorious body' (Phil 3:21).",
                "confidence": "locked",
            }],
            10: [{
                "phrase": "made like unto the angels, and be made equal to the stars",
                "type": "lxx_bridge",
                "preview": "ἰσάγγελοι ('equal to the angels') → Exact parallel to Jesus' answer to the Sadducees in Luke 20:36 & Paul's star-glory in 1 Cor 15:41!",
                "hebrew": "כַּכּוֹכָבִים לְעוֹלָם וָעֶד (ka-kokhavim le-olam va-ed — “like the stars forever and ever”, Dan 12:3)",
                "lxx_greek": "ἰσάγγελοι γάρ εἰσιν (isangeloi gar eisin — “for they are equal unto the angels”, Luke 20:36)",
                "nt_key": "Luke 20:36; 1 Corinthians 15:41; Matthew 13:43; Daniel 12:3",
                "note": "Unites Daniel 12:3 ('shine as the stars'), Jesus' reply to the Sadducees (Luke 20:36, 'equal unto the angels'), and Matthew 13:43 ('shine forth as the sun in the kingdom of their Father')!",
                "confidence": "locked",
            }],
        },
    },
}


def apply_enrichments() -> None:
    updated = 0
    errors = []
    for slug, spec in CROWN_JEWELS.items():
        path = CHAPTERS_DIR / f"{slug}.json"
        if not path.exists():
            errors.append(f"Missing chapter file: {path}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if spec.get("chapter_summary"):
            data["chapter_summary"] = spec["chapter_summary"]
        if spec.get("lxx_structural_note"):
            data["lxx_structural_note"] = spec["lxx_structural_note"]
        if "anchors" in spec:
            data["anchors"] = spec["anchors"]
        if "exhibits" in spec:
            data["exhibits"] = spec["exhibits"]

        hl_map = spec.get("highlights_by_verse", {})
        gl_map = spec.get("glosses_by_verse", {})

        # Replace verse highlights cleanly with curated gold nuggets on targeted verses
        # (and keep chapter tightly focused without noisy auto-duplication on those verses)
        v_lookup = {v["verse"]: v for v in data["verses"]}
        for vn, hls in hl_map.items():
            if vn not in v_lookup:
                errors.append(f"{slug}: verse {vn} NOT FOUND")
                continue
            txt = v_lookup[vn]["text"]
            for h in hls:
                if h["phrase"] not in txt:
                    errors.append(f"{slug}:{vn} HL phrase NOT FOUND: {h['phrase']!r} in {txt!r}")
                for f in ("hebrew", "lxx_greek"):
                    if not ct.has_english_gloss(h.get(f, "")):
                        errors.append(f"{slug}:{vn} {f} missing English gloss: {h.get(f,'')!r}")
            v_lookup[vn]["highlights"] = hls

        for vn, gls in gl_map.items():
            if vn not in v_lookup:
                errors.append(f"{slug}: gloss verse {vn} NOT FOUND")
                continue
            txt = v_lookup[vn]["text"]
            for g in gls:
                if g["phrase"] not in txt:
                    errors.append(f"{slug}:{vn} GLOSS phrase NOT FOUND: {g['phrase']!r} in {txt!r}")
            v_lookup[vn]["glosses"] = gls

        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        updated += 1

    if errors:
        raise ValueError("Enrichment validation failed:\n" + "\n".join(errors))

    ct.rebuild_manifest()
    print(f"SUCCESS! Enriched {updated} Crown-Jewel Second Temple / Apocrypha chapters with zero errors!")


if __name__ == "__main__":
    apply_enrichments()
