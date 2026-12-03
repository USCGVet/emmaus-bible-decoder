/* ==========================================================================
   EMMAUS — Bible Study Decoder Engine
   Zero-dependency vanilla JS · Works via HTTP (/chapters/*.json) OR file://
   ========================================================================== */

(() => {
  'use strict';

  /* ------------------------------------------------------------------------
     1. METADATA CATALOGS (Directly anchored to lens.md Sections 4 & 5)
     ------------------------------------------------------------------------ */
  const CATEGORY_META = {
    lxx_bridge: {
      label: 'LXX Bridge',
      glyph: 'α',
      colorVar: 'var(--accent-gold)',
      short: 'Septuagint Greek lifted directly by NT authors'
    },
    legal_covenant: {
      label: 'Legal / Covenant',
      glyph: '§',
      colorVar: 'var(--accent-blue)',
      short: 'Civic, probate, or covenant mechanics (διαθήκη, πολιτεία)'
    },
    second_temple: {
      label: 'Second Temple',
      glyph: '✦',
      colorVar: 'var(--accent-purple)',
      short: 'Intertestamental bridge (Wisdom, Sirach, 1 Enoch, 2 Macc)'
    },
    typology_clock: {
      label: 'Typology & Clock',
      glyph: '◷',
      colorVar: 'var(--accent-emerald)',
      short: 'Christological shadow, Temple pattern, or prophetic clock'
    }
  };

  const CONFIDENCE_META = {
    locked: {
      label: 'Locked Text',
      desc: 'Explicit lexical, grammatical, or verbatim LXX → NT citation locked directly in the text.'
    },
    strong_echo: {
      label: 'Strong Echo',
      desc: 'High-signal structural or typological blueprint held carefully as a working echo.'
    },
    high: {
      label: 'High Confidence',
      desc: 'Verified lexical or structural match grounded in MT/LXX wording.'
    },
    inconclusive: {
      label: 'Inconclusive',
      desc: 'Genuinely open timeline or overlap in the Greek/Hebrew—left unforced (1 Cor 13:12).'
    }
  };

  const ANCHOR_META = {
    politeia_commonwealth: {
      code: 'Anchor A',
      title: 'Non-Supersessionism & Israel’s Commonwealth (πολιτεία)',
      desc: 'Eph 2:12, 19: Gentiles transition from πάροικοι (resident aliens) to συμπολῖται (fellow citizens) of Israel’s existing commonwealth—never replacing it. Distinguishes modern secular statehood from Ezek 37’s resurrected remnant.'
    },
    hebrews_9_trigger: {
      code: 'Anchor B',
      title: 'The Hebrews 9 Starting Gun (διαθήκη)',
      desc: 'Heb 9:16–17, 24–28: Greek διαθήκη means both covenant and last will/testament. The Cross activates probate; the waiting interval runs from the High Priest entering behind the heavenly veil until He emerges a second time.'
    },
    jeremiah_28_blueprint: {
      code: 'Anchor C',
      title: 'Jeremiah 28 (LXX 35): Vessels, Yokes & 2,000-Year Gap',
      desc: 'Stolen temple σκεύη → believers (Rom 9:23; 2 Tim 2:20); Jeremiah’s Ἀληθῶς ratifies the 2-day macro-pattern; snapping the Wooden Yoke of grace triggers Christ’s Iron-Rod reign (Ps 2:9; Rev 19:15).'
    },
    job_ezekiel_shadows: {
      code: 'Anchor D',
      title: 'Christological Shadows in Job & Ezekiel',
      desc: 'Job 3 & 38–41 contrasts mortal inability with Christ’s divine “Yes” in the Gospels; Ezekiel 1–8 blueprints the Son of Man’s 3.5-year mission and Temple inspection.'
    },
    nested_clocks: {
      code: 'Anchor E',
      title: 'Nested Eschatological Clocks & Greek Grammar',
      desc: 'Concentric intervals (2,000-yr → 7-yr → 3.5-yr → 1-yr wrath → Fall Mo’edim) tracked rigorously without forcing ambiguous overlaps into rigid charts.'
    }
  };

  const CLOCK_RINGS = [
    {
      id: 'macro_2000',
      label: '2,000-Yr Gap',
      shortLabel: '2,000 YR',
      radius: 144,
      color: '#e5b95c',
      refs: 'Ps 90:4 · Hos 6:2 · Jer 28:3 (LXX 35:3) · 2 Pet 3:8',
      desc: 'Macro-interval between First Coming probate (Heb 9) and Third-Day national resurrection: “After two days he will revive us; on the third day he will raise us up.”',
      greekNote: 'LXX Jer 35:3 preserves <span class="greek-inline">δύο ἔτη ἡμερῶν</span> (“two years of days”), paralleling the two-day macro gap.',
      epistemic: 'strong_echo'
    },
    {
      id: 'outer_7',
      label: '7-Year Frame',
      shortLabel: '7 YR FRAME',
      radius: 114,
      color: '#62a0ff',
      refs: 'Dan 4 · Dan 9:27 · Gen 41 · Ezek 39:9 (7 yrs burning weapons)',
      desc: 'Outer covenant-cycle frame echoing Shemitah Sabbaths, Joseph’s seven-year famine, Nebuchadnezzar’s “seven times” as a beast, and Ezekiel’s post-Gog cleanup.',
      greekNote: 'Rev 11:7 uses <span class="greek-inline">τὸ ἀναβαῖνον</span> (present participle as title: “the Abyss-Climber”), leaving exact 3.5 vs. 7-year alignment <strong>inconclusive</strong>.',
      epistemic: 'inconclusive'
    },
    {
      id: 'core_3_5',
      label: '3.5-Year Crisis',
      shortLabel: '3.5 YR / 1260D',
      radius: 85,
      color: '#be8cff',
      refs: 'Dan 7:25 · 1 Kings 17 (Elijah) · Rev 11:3, 7 · Rev 12:6, 14',
      desc: 'Core tribulation window (1,260 days / 42 months / time, times, and half a time): Elijah’s drought, the two witnesses’ completed testimony, and the woman’s wilderness shelter.',
      greekNote: 'Rev 11:7 <span class="greek-inline">ὅταν τελέσωσιν</span> (root <span class="greek-inline">τελέω</span>, same as <span class="greek-inline">Τετέλεσται</span>): mission 100% completed, never cut short.',
      epistemic: 'locked'
    },
    {
      id: 'wrath_1',
      label: '1-Year Wrath',
      shortLabel: '1 YR WRATH',
      radius: 56,
      color: '#44d49d',
      refs: 'Isa 34:8 · Isa 61:2 · Isa 26:20 · Ex 9:31–32 · Gen 7:4',
      desc: 'Final “year of recompense” for Zion’s cause—mirrored by the agricultural cycle of the Exodus plagues and Noah’s 1-year deluge preceded by a 7-day shelter inside the shut door.',
      greekNote: 'LXX Isa 26:20 → Heb 10:37 lifts <span class="greek-inline">μικρὸν ὅσον ὅσον</span> (“a very, very little while”) verbatim for the Second Coming shelter window.',
      epistemic: 'strong_echo'
    },
    {
      id: 'moedim',
      label: 'Fall Mo’edim',
      shortLabel: 'מוֹעֵד',
      radius: 28,
      color: '#f29e5e',
      refs: 'Ps 102:13 · Lev 23:23–44 · Jer 28:17 (7th Month)',
      desc: 'Appointed calendar triggers (מוֹעֲדִים): Zion’s restoration locked to the 7th-month Fall Feast sequence — Trumpets → 10 Days of Awe → Day of Atonement → Tabernacles.',
      greekNote: 'LXX Ps 101:14 (MT 102:13) renders <span class="greek-inline">מוֹעֵד</span> as <span class="greek-inline">καιρός</span> — fixed appointed season, not generic duration.',
      epistemic: 'strong_echo'
    }
  ];

  /* ------------------------------------------------------------------------
     2. EMBEDDED FALLBACK CHAPTERS (Allows zero-server file:// preview)
        When served over HTTP, fetch('./chapters/...') loads live files first!
     ------------------------------------------------------------------------ */
  const EMBEDDED_MANIFEST = [
    { id: 'jeremiah_28', file: 'chapters/jeremiah_28.json', label: 'Jeremiah 28', lxxLabel: 'LXX 35' },
    { id: 'isaiah_26', file: 'chapters/isaiah_26.json', label: 'Isaiah 26', lxxLabel: 'LXX 26' }
  ];

  const EMBEDDED_CHAPTERS = {
    jeremiah_28: {
      book: 'Jeremiah',
      chapter: 28,
      lxx_chapter: 35,
      translation: 'WEB',
      lxx_structural_note: 'In the Septuagint, Jeremiah’s Oracles Against the Nations are placed mid-book, shifting MT chapters 25–45. MT Jeremiah 28 maps directly to LXX Jeremiah 35, with tighter phrasing in verses 3–4 and 14.',
      chapter_summary: 'Courtroom clash in the Temple between Jeremiah and Hananiah functioning as a concealed blueprint of the 2,000-year gap, the return of the spiritual vessels, the transition from the Wooden Yoke of grace to Christ’s Iron-Rod reign, and judgment anchored to the seventh month.',
      anchors: ['jeremiah_28_blueprint', 'nested_clocks', 'hebrews_9_trigger'],
      verses: [
        { verse: 1, text: 'That same year, in the beginning of the reign of Zedekiah king of Judah, in the fourth year, in the fifth month, Hananiah the son of Azzur, the prophet, who was of Gibeon, spoke to me in Yahweh’s house, in the presence of the priests and of all the people, saying,', highlights: [] },
        { verse: 2, text: '“Yahweh of Armies, the God of Israel, says, ‘I have broken the yoke of the king of Babylon.', highlights: [] },
        {
          verse: 3,
          text: 'Within two full years will I bring again into this place all the vessels of Yahweh’s house, that Nebuchadnezzar king of Babylon took away from this place, and carried to Babylon:',
          highlights: [
            {
              phrase: 'Within two full years',
              type: 'typology_clock',
              preview: 'שְׁנָתַיִם יָמִים → Idiomatic “two years of days” echoes the 2,000-year macro-gap (Ps 90:4; Hos 6:2)',
              hebrew: 'שְׁנָתַיִם יָמִים (shenatayim yamim — “two years of days”)',
              lxx_greek: 'ἔτι δύο ἔτη ἡμερῶν (eti dyo etē hēmerōn)',
              nt_key: '2 Peter 3:8; Luke 13:32; John 4:40',
              note: 'Both Hebrew and LXX preserve the unusual phrasing “two years of days.” Historically Hananiah’s short clock was false—yet Jeremiah ratifies the ultimate pattern in v. 6. Paired with Psalm 90:4 and Hosea 6:2 (“after two days he will revive us; on the third day he will raise us up”), the “two days” frame echoes the ~2,000-year age preceding Israel’s third-day resurrection.',
              confidence: 'strong_echo',
              clock: 'macro_2000',
              anchor: 'jeremiah_28_blueprint'
            },
            {
              phrase: 'the vessels of Yahweh’s house',
              type: 'lxx_bridge',
              preview: 'σκεύη → Decoded by Paul as believers: “vessels of mercy” (Rom 9:23; 2 Tim 2:20)',
              hebrew: 'כְּלֵי בֵּית־יְהוָה (kele beit-YHWH)',
              lxx_greek: 'τὰ σκεύη οἴκου κυρίου (ta skeuē oikou kyriou)',
              nt_key: 'Romans 9:23; 2 Timothy 2:20–21; 2 Corinthians 4:7',
              note: 'In the LXX, the exiled temple vessels are σκεύη (skeuē). Paul lifts this exact Greek term to identify New Testament believers as “vessels of mercy” and “vessels for honorable use” in the Master’s house—transforming Hananiah’s physical temple inventory into a concealed shadow of the Church’s gathering and return.',
              confidence: 'locked',
              anchor: 'jeremiah_28_blueprint'
            }
          ]
        },
        { verse: 4, text: 'and I will bring again to this place Jeconiah the son of Jehoiakim, king of Judah, with all the captives of Judah, who went to Babylon, says Yahweh; for I will break the yoke of the king of Babylon.’”', highlights: [] },
        { verse: 5, text: 'Then the prophet Jeremiah said to the prophet Hananiah in the presence of the priests, and in the presence of all the people who stood in Yahweh’s house,', highlights: [] },
        {
          verse: 6,
          text: 'even the prophet Jeremiah said, “Amen! May Yahweh do so. May Yahweh perform your words which you have prophesied, to bring again the vessels of Yahweh’s house, and all those who are captives, from Babylon to this place.',
          highlights: [
            {
              phrase: 'Amen! May Yahweh do so',
              type: 'legal_covenant',
              preview: 'אָמֵן / Ἀληθῶς → Legal ratification on a higher prophetic plane (cf. Caiaphas, John 11:51)',
              hebrew: 'אָמֵן כֵּן יַעֲשֶׂה יְהוָה (amen ken ya’aseh YHWH)',
              lxx_greek: 'Ἀληθῶς· οὕτω ποιήσαι κύριος (Alēthōs; houtō poiēsai kyrios)',
              nt_key: 'John 11:49–52; 2 Corinthians 1:20; Revelation 3:14',
              note: 'Instead of rejecting the content outright, Jeremiah pronounces a formal courtroom “Amen” (rendered Ἀληθῶς, “Truly,” in the LXX). Like Caiaphas unwittingly prophesying true redemption in John 11:51, Hananiah speaks a false short-term political date while inadvertently stating a true eschatological outcome—which Jeremiah legally seals.',
              confidence: 'strong_echo',
              anchor: 'jeremiah_28_blueprint'
            },
            {
              phrase: 'to bring again the vessels of Yahweh’s house',
              type: 'second_temple',
              preview: '2 Macc 2:4–8 → Jeremiah hides the sacred vessels until God “gathers his people and shows mercy”',
              hebrew: 'לְהָשִׁיב כְּלֵי בֵּית־יְהוָה (lehashiv kele beit-YHWH)',
              lxx_greek: 'τοῦ ἐπιστρέψαι τὰ σκεύη οἴκου κυρίου (tou epistrepsai ta skeuē)',
              second_temple_bridge: '2 Maccabees 2:4–8 (Jeremiah seals the tabernacle, ark, and altar on Mt. Nebo “until God gathers his people together again and shows his mercy”)',
              nt_key: '2 Thessalonians 2:1 (ἐπισυναγωγή); Romans 9:23; Revelation 11:19',
              note: 'Second Temple tradition explicitly linked Jeremiah’s hidden temple vessels to the final eschatological gathering (ἐπισυναγωγή) and mercy (ἵλεως) of God. That intertestamental bridge explains why Paul seamlessly fuses temple “vessels” (σκεύη) with “mercy” (Rom 9:23) and the Church’s final “gathering” (2 Thess 2:1).',
              confidence: 'locked',
              anchor: 'jeremiah_28_blueprint'
            }
          ]
        },
        { verse: 7, text: 'Nevertheless listen now to this word that I speak in your ears, and in the ears of all the people:', highlights: [] },
        { verse: 8, text: 'The prophets who have been before me and before you of old prophesied against many countries, and against great kingdoms, of war, of evil, and of pestilence.', highlights: [] },
        {
          verse: 9,
          text: 'As for the prophet who prophesies of peace, when the word of the prophet happens, then the prophet will be known, that Yahweh has truly sent him.”',
          highlights: [
            {
              phrase: 'the prophet who prophesies of peace',
              type: 'lxx_bridge',
              preview: 'εἰς εἰρήνην / ἐν πίστει → Hidden pointer to the true Peace-Prophet sent in faithfulness (Christ)',
              hebrew: 'הַנָּבִיא אֲשֶׁר יִנָּבֵא לְשָׁלוֹם... בֶּאֱמֶת (ha-navi... leshalom... be’emet)',
              lxx_greek: 'ὁ προφήτης ὁ προφητεύσας εἰς εἰρήνην... ὃν ἀπέστειλεν κύριος ἐν πίστει',
              nt_key: 'Ephesians 2:14–17; John 6:14; Acts 3:22; Hebrews 3:2 (πιστὸν τῷ ποιήσαντι)',
              note: 'Where Hebrew uses בֶּאֱמֶת (“in truth”), the LXX renders it ἐν πίστει (“in faithfulness/trust”). Combined with “the prophet who prophesies unto peace” (εἰς εἰρήνην), the verse embeds a quiet messianic signature matching Moses’ promised Prophet (Deut 18:15) and Christ who came “preaching peace” (Eph 2:17) as the faithful Apostle (Heb 3:1–2).',
              confidence: 'locked',
              anchor: 'jeremiah_28_blueprint'
            }
          ]
        },
        { verse: 10, text: 'Then Hananiah the prophet took the bar from off the prophet Jeremiah’s neck, and broke it.', highlights: [] },
        { verse: 11, text: 'Hananiah spoke in the presence of all the people, saying, “Yahweh says: ‘Even so I will break the yoke of Nebuchadnezzar king of Babylon from off the neck of all the nations within two full years.’” Then the prophet Jeremiah went his way.', highlights: [] },
        { verse: 12, text: 'Then Yahweh’s word came to Jeremiah, after Hananiah the prophet had broken the bar from off the neck of the prophet Jeremiah, saying,', highlights: [] },
        {
          verse: 13,
          text: '“Go, and tell Hananiah, saying, ‘Thus says Yahweh: You have broken the bars of wood; but you have made in their place bars of iron.’',
          highlights: [
            {
              phrase: 'broken the bars of wood',
              type: 'typology_clock',
              preview: 'κλοιοὺς ξυλίνους → The Wooden Yoke of grace/cross that rebellious nations can currently snap off',
              hebrew: 'מוֹטֹת עֵץ שָׁבָרְתָּ (motot etz shavarta)',
              lxx_greek: 'κλοιοὺς ξυλίνους συνέτριψας (kloious xylinous synetripsas)',
              nt_key: 'Matthew 11:29–30; Acts 5:30 (ξύλον); Psalm 2:3',
              note: 'The wooden yoke/bars represent the current age of invitation and grace—tied to the wooden tree (ξύλον) of the Cross and Jesus’ “easy yoke” (Matt 11:29–30). Because it is wood, nations and individuals retain agency during this age to reject and snap it off (“Let us burst their bonds apart,” Ps 2:3)—triggering the transition to iron.',
              confidence: 'strong_echo',
              clock: 'macro_2000',
              anchor: 'jeremiah_28_blueprint'
            }
          ]
        },
        {
          verse: 14,
          text: 'For thus says Yahweh of Armies, the God of Israel: ‘I have put a yoke of iron on the neck of all these nations, that they may serve Nebuchadnezzar king of Babylon; and they shall serve him. And I have given him the animals of the field also.’”',
          highlights: [
            {
              phrase: 'a yoke of iron on the neck of all these nations',
              type: 'typology_clock',
              preview: 'ζυγὸν σιδηροῦν → Unbreakable millennial rule with the Rod of Iron (Ps 2:9; Rev 19:15)',
              hebrew: 'עֹל בַּרְזֶל נָתַתִּי עַל־צַוַּאר כָּל־הַגּוֹיִם (ol barzel... kol-ha-goyim)',
              lxx_greek: 'Ζυγὸν σιδηροῦν ἔθηκα ἐπὶ τὸν τράχηλον πάντων τῶν ἐθνῶν (Zygon sidēroun)',
              nt_key: 'Revelation 2:27; Revelation 12:5; Revelation 19:15 (ῥάβδῳ σιδηρᾷ); Psalm 2:9',
              note: 'Refusing the wooden yoke does not yield autonomy—it upgrades the sentence to iron. Notice the universal scope (“all these nations” + “beasts of the field,” echoing Adam’s dominion). Typologically, this mirrors the shift from the Church Age to Christ’s unbreakable 1,000-year reign with a rod of iron (ῥάβδῳ σιδηρᾷ).',
              confidence: 'strong_echo',
              clock: 'outer_7',
              anchor: 'jeremiah_28_blueprint'
            }
          ]
        },
        { verse: 15, text: 'Then the prophet Jeremiah said to Hananiah the prophet, “Hear now, Hananiah: Yahweh has not sent you, but you make this people to trust in a lie.', highlights: [] },
        { verse: 16, text: 'Therefore thus says Yahweh, ‘Behold, I will send you away from off the surface of the earth: this year you shall die, because you have spoken rebellion against Yahweh.’”', highlights: [] },
        {
          verse: 17,
          text: 'So Hananiah the prophet died the same year in the seventh month.',
          highlights: [
            {
              phrase: 'in the seventh month',
              type: 'typology_clock',
              preview: 'Tishri (7th Month) → Judgment executed on the Fall Mo’edim calendar (Trumpets → Atonement)',
              hebrew: 'בַּחֹדֶשׁ הַשְּׁבִיעִי (ba-chodesh ha-shevi’i)',
              lxx_greek: 'ἐν τῷ μηνὶ τῷ ἑβδόμῳ (en tō mēni tō hebdomō)',
              nt_key: 'Revelation 11:15–18; 1 Thessalonians 4:16; Hebrews 9:27–28',
              note: 'Hananiah confronts Jeremiah in the 5th month (Av, v. 1 — historically tied to Temple destruction) and dies exactly two months later in the 7th month (Tishri — the Fall Feasts / Mo’edim of Trumpets, Day of Atonement, and Tabernacles). While the exact prophetic calendar mapping remains a working echo, Scripture repeatedly anchors final reckoning to the 7th-month mo’ed (Ps 102:13; Lev 23).',
              confidence: 'inconclusive',
              clock: 'moedim',
              anchor: 'nested_clocks'
            }
          ]
        }
      ]
    },
    isaiah_26: {
      book: 'Isaiah',
      chapter: 26,
      lxx_chapter: 26,
      translation: 'WEB',
      lxx_structural_note: 'Chapter numbering aligns (MT 26 = LXX 26), but the LXX makes decisive interpretive moves in vv. 14 and 19–20—explicitly framing bodily resurrection (ἀναστήσονται οἱ νεκροί) and supplying the exact phrase μικρὸν ὅσον ὅσον lifted by Hebrews 10:37.',
      chapter_summary: 'The prophetic resurrection-and-shelter song of Judah’s redeemed commonwealth: contrasting fallen rebel powers (Rephaim) with the physical resurrection of the righteous dead and a brief pre-wrath hiding chamber before the Lord emerges to judge the earth.',
      anchors: ['politeia_commonwealth', 'nested_clocks', 'hebrews_9_trigger'],
      verses: [
        { verse: 1, text: 'In that day, this song will be sung in the land of Judah: “We have a strong city. God appoints salvation for walls and bulwarks.', highlights: [] },
        {
          verse: 2,
          text: 'Open the gates, that the righteous nation may enter: the one which keeps faith.',
          highlights: [
            {
              phrase: 'the righteous nation may enter: the one which keeps faith',
              type: 'legal_covenant',
              preview: 'ἔθνος φυλάσσον δικαιοσύνην → Citizenship admission into Israel’s redeemed politeia (Eph 2:19; Rev 21:27)',
              hebrew: 'גוֹי־צַדִּיק שֹׁמֵר אֱמֻנִים (goy-tzaddiq shomer emunim)',
              lxx_greek: 'ἔθνος φυλάσσον δικαιοσύνην καὶ φυλάσσον ἀλήθειαν',
              nt_key: 'Ephesians 2:12, 19 (πολιτεία / συμπολῖται); 1 Peter 2:9; Revelation 21:24–27',
              note: 'Entry through the Strong City’s gates is defined constitutionally by covenant faithfulness (emunim) rather than mere secular statehood. Paul preserves this exact civic architecture in Ephesians 2:19: believers do not replace Israel’s city—they become naturalized fellow citizens (συμπολῖται) of the redeemed commonwealth.',
              confidence: 'locked',
              anchor: 'politeia_commonwealth'
            }
          ]
        },
        { verse: 3, text: 'You will keep whoever’s mind is steadfast in perfect peace, because he trusts in you.', highlights: [] },
        { verse: 4, text: 'Trust in Yahweh forever; for in Yah, Yahweh, is an everlasting Rock.', highlights: [] },
        { verse: 5, text: 'For he has brought down those who dwell on high, the lofty city. He lays it low. He lays it low to the ground. He brings it even to the dust.', highlights: [] },
        { verse: 6, text: 'The foot shall tread it down—even the feet of the poor, and the steps of the needy.', highlights: [] },
        { verse: 7, text: 'The way of the righteous is uprightness. You who are upright make the path of the righteous level.', highlights: [] },
        { verse: 8, text: 'Yes, in the way of your judgments, Yahweh, we have waited for you. Your name and your memory are the desire of our soul.', highlights: [] },
        { verse: 9, text: 'With my soul I have desired you in the night. Yes, with my spirit within me I will seek you earnestly; for when your judgments are in the earth, the inhabitants of the world learn righteousness.', highlights: [] },
        { verse: 10, text: 'Let favor be shown to the wicked, yet he will not learn righteousness. In the land of uprightness he will deal wrongfully, and will not see Yahweh’s majesty.', highlights: [] },
        { verse: 11, text: 'Yahweh, your hand is lifted up, yet they don’t see; but they will see your zeal for the people, and be put to shame. Yes, fire will consume your adversaries.', highlights: [] },
        { verse: 12, text: 'Yahweh, you will ordain peace for us, for you have also worked all our works for us.', highlights: [] },
        { verse: 13, text: 'Yahweh our God, lords other than you have had dominion over us, but by you only will we make mention of your name.', highlights: [] },
        {
          verse: 14,
          text: 'They are dead. They shall not live. They are deceased. They shall not rise. Therefore you have visited and destroyed them, and made all memory of them perish.',
          highlights: [
            {
              phrase: 'They are deceased. They shall not rise',
              type: 'second_temple',
              preview: 'רְפָאִים (Rephaim) → Divine Council / departed giant spirits barred from resurrection (1 Enoch 15)',
              hebrew: 'רְפָאִים בַּל־יָקֻמוּ (repha’im bal-yaqumu)',
              lxx_greek: 'οὐδὲ ἰατροὶ οὐ μὴ ἀναστήσωσιν (oude iatroi ou mē anastēsōsin)',
              second_temple_bridge: '1 Enoch 15:8–12 & 10:12–14 (spirits of the giants/Rephaim bound in the earth until judgment, denied bodily resurrection); Wisdom of Solomon 3:1–5',
              nt_key: '2 Peter 2:4; Jude 6; Revelation 17:8',
              note: 'The Hebrew word behind “deceased” is רְפָאִים (Rephaim)—the underworld shades linked to the pre-flood giants and rebel “other lords” of v. 13. Fascinatingly, the LXX misread or played on the root rapha (“to heal”) as ἰατροί (“physicians cannot raise them”). 1 Enoch develops this exact contrast: the Rephaim never rise, setting up the shock of v. 19 where Yahweh’s dead DO rise.',
              confidence: 'locked',
              anchor: 'politeia_commonwealth'
            }
          ]
        },
        { verse: 15, text: 'You have increased the nation, Yahweh. You have increased the nation! You are glorified! You have enlarged all the borders of the land.', highlights: [] },
        { verse: 16, text: 'Yahweh, in trouble they have visited you. They poured out a prayer when your chastisement was on them.', highlights: [] },
        {
          verse: 17,
          text: 'Like as a woman with child, who draws near the time of her delivery, is in pain and cries out in her pangs; so we have been before you, Yahweh.',
          highlights: [
            {
              phrase: 'a woman with child, who draws near the time of her delivery, is in pain',
              type: 'typology_clock',
              preview: 'Birth-pangs motif → Directly lifted into Revelation 12:2 and Paul’s Day-of-the-Lord clock (1 Thess 5:3)',
              hebrew: 'כְּמוֹ הָרָה תַּקְרִיב לָלֶדֶת תָּחִיל (kemo harah taqriv laledet tachil)',
              lxx_greek: 'ὡς ἡ ὠδίνουσα ἐγγίζει τοῦ τεκεῖν (hōs hē ōdinousa engizei tou tekein)',
              nt_key: 'Revelation 12:2 (ὠδίνουσα καὶ βασανιζομένη τεκεῖν); 1 Thessalonians 5:3; Matthew 24:8',
              note: 'Isaiah portrays Israel’s total exhaustion of human strength (“we brought forth wind,” v. 18 — echoing Deut 32:36 “their power is gone”) as labor pangs (ὠδίνουσα) right before resurrection (v. 19). John lifts the identical Greek participle ὠδίνουσα in Revelation 12:2 for the woman’s travail preceding the 1,260-day wilderness shelter.',
              confidence: 'locked',
              clock: 'core_3_5',
              anchor: 'politeia_commonwealth'
            }
          ]
        },
        { verse: 18, text: 'We have been with child. We have been in pain. We have as it were brought forth wind. We haven’t brought any deliverance in the earth; neither have the inhabitants of the world fallen.', highlights: [] },
        {
          verse: 19,
          text: 'Your dead shall live. My dead bodies shall arise. Awake and sing, you who dwell in the dust; for your dew is as the dew of herbs, and the earth will cast forth the dead.',
          highlights: [
            {
              phrase: 'Your dead shall live. My dead bodies shall arise',
              type: 'lxx_bridge',
              preview: 'ἀναστήσονται οἱ νεκροί → Exact Greek resurrection vocabulary echoed in John 5:28 & Ezek 37',
              hebrew: 'יִחְיוּ מֵתֶיךָ נְבֵלָתִי יְקוּמוּן (yichyu metecha nevelati yequmun)',
              lxx_greek: 'ἀναστήσονται οἱ νεκροί, καὶ ἐγερθήσονται οἱ ἐν τοῖς μνημείοις',
              nt_key: 'John 5:28–29 (οἱ ἐν τοῖς μνημείοις); Matthew 27:52; 1 Corinthians 15:52; Ezekiel 37:12',
              note: 'Notice the startling Hebrew pronoun shift: “Your dead” → “MY corpse(s) shall rise”—binding Yahweh’s own body to the slain remnant. The LXX amplifies “dwellers in dust” into “those in the tombs” (οἱ ἐν τοῖς μνημείοις), the exact phrase Jesus speaks in John 5:28 to describe the resurrection.',
              confidence: 'locked',
              clock: 'macro_2000',
              anchor: 'politeia_commonwealth'
            }
          ]
        },
        {
          verse: 20,
          text: 'Come, my people, enter into your rooms, and shut your doors behind you. Hide yourself for a little moment, until the indignation has passed by.',
          highlights: [
            {
              phrase: 'enter into your rooms, and shut your doors behind you',
              type: 'lxx_bridge',
              preview: 'εἴσελθε εἰς τὰ ταμεῖά σου → Exact wording of Matt 6:6 + Noah’s 7-day pre-deluge shelter (Gen 7:4, 16)',
              hebrew: 'בֹּא בַחֲדָרֶיךָ וּסְגֹר דְּלָתֶיךָ בַּעֲדֶךָ (bo vachadarecha usgor delatecha ba’adecha)',
              lxx_greek: 'εἴσελθε εἰς τὰ ταμεῖά σου, ἀπόκλεισον τὴν θύραν σου',
              nt_key: 'Matthew 6:6 (εἴσελθε εἰς τὸ ταμεῖόν σου καὶ κλείσας τὴν θύραν σου); Genesis 7:16; Revelation 12:6',
              note: 'The LXX uses ταμεῖον (inner chamber/bridal room) and κλείω (shut the door)—echoing both the Lord shutting Noah inside the ark for 7 days before the 1-year deluge (Gen 7:4, 16) and the exact Greek idiom Jesus uses in Matthew 6:6. Structurally, shelter happens immediately after resurrection (v. 19) and before wrath (v. 21).',
              confidence: 'strong_echo',
              clock: 'wrath_1',
              anchor: 'nested_clocks'
            },
            {
              phrase: 'for a little moment',
              type: 'lxx_bridge',
              preview: 'μικρὸν ὅσον ὅσον → Verbatim LXX idiom lifted in Hebrews 10:37 for the Second Coming',
              hebrew: 'כִּמְעַט־רֶגַע (kim’at-rega)',
              lxx_greek: 'μικρὸν ὅσον ὅσον (mikron hoson hoson — “a very, very little while”)',
              nt_key: 'Hebrews 10:37 (ἔτι γὰρ μικρὸν ὅσον ὅσον, ὁ ἐρχόμενος ἥξει); Hebrews 9:28',
              note: 'The reduplicated Greek phrase μικρὸν ὅσον ὅσον is extraordinarily rare—and the author of Hebrews lifts it verbatim in Hebrews 10:37 to describe the return of “the Coming One” right after the High Priest emerges from behind the veil (Heb 9:28). Whether this hiding window maps onto the 1-year wrath, 7-day ark pattern, or 3.5-year wilderness shelter remains open in the text.',
              confidence: 'inconclusive',
              clock: 'wrath_1',
              anchor: 'hebrews_9_trigger'
            }
          ]
        },
        {
          verse: 21,
          text: 'For, behold, Yahweh comes forth out of his place to punish the inhabitants of the earth for their iniquity. The earth also will disclose her blood, and will no longer cover her slain.',
          highlights: [
            {
              phrase: 'Yahweh comes forth out of his place',
              type: 'typology_clock',
              preview: 'High Priest emerging from the heavenly sanctuary (Heb 9:28) to execute the 1-year Day of Recompense',
              hebrew: 'יְהוָה יֹצֵא מִמְּקוֹמוֹ (YHWH yotze mimeqomo)',
              lxx_greek: 'κύριος ἀπὸ τοῦ ἁγίου ἐπάγει τὴν ὀργὴν (the Lord from the holy place brings wrath)',
              nt_key: 'Hebrews 9:28; Micah 1:3; Revelation 15:5–8; Revelation 19:11',
              note: 'Notice the LXX interpretive gloss: MT “from his place” becomes ἀπὸ τοῦ ἁγίου (“from the Holy Place / sanctuary”). This locks cleanly into the Hebrews 9 Starting Gun—the waiting interval ends the moment the High Priest exits the heavenly Holy of Holies to avenge the shed blood of the martyrs (Rev 6:10; 19:2).',
              confidence: 'locked',
              clock: 'wrath_1',
              anchor: 'hebrews_9_trigger'
            }
          ]
        }
      ]
    }
  };

  /* ------------------------------------------------------------------------
     2B. CROSS-REFERENCE PARSER & KEY VERSE PEEK LIBRARY
     ------------------------------------------------------------------------ */
  // Book tables, reference parsing/linking and the notes’ markdown renderer live in references.js
  const {
    BOOK_ALIASES, PATRIARCH_CHAPTER_MAP, CANON_66, SECOND_TEMPLE_23, ALL_BOOKS, BOOK_META_BY_NAME,
    SINGLE_CHAPTER_BOOK_SET, getDivergenceNote, escapeHtml, formatInlineMarkdown, linkifyVerseRefsInHtml,
    parseVerseReference, englishVerseNumber, chapterUsesLxxVerseNumbers, mapToCodexVerse, resolveInlineVerseMatch,
    normalizeDssSiglumKey
  } = window.EmmausRefs;

  // A blank line inside a note starts a new paragraph (a block-level gap, so it works inside <p> and <div> alike)
  function formatNoteHtml(text) {
    return formatInlineMarkdown(String(text || '')).replace(/\s*\n\s*\n\s*/g, '<span class="note-gap"></span>');
  }


  const KEY_VERSES = {
    'Romans 9:23': {
      text: '“…in order to make known the riches of his glory on vessels of mercy, which he prepared before for glory.”',
      greek: 'ἐπὶ σκεύη ἐλέους (epi skeuē eleous — “upon vessels of mercy”)'
    },
    'Romans 9:21': {
      text: '“Or hasn’t the potter a right over the clay, from the same lump to make one part a vessel for honor, and another for dishonor? …to make known the riches of his glory on vessels of mercy.”',
      greek: 'σκεῦος εἰς τιμήν … σκεύη ἐλέους (LXX Jer 35:3 & Ps 2:9)'
    },
    '2 Timothy 2:20': {
      text: '“Now in a great house there are not only vessels of gold and of silver, but also of wood and of clay. Some are for honor, and some for dishonor. If anyone therefore purges himself from these, he will be a vessel for honor, sanctified, and suitable for the master’s use.”',
      greek: 'σκεύη χρυσᾶ … σκεῦος εἰς τιμήν (vessels in the Master’s house)'
    },
    '2 Corinthians 4:7': {
      text: '“But we have this treasure in clay vessels, that the exceeding greatness of the power may be of God, and not from ourselves.”',
      greek: 'ἐν ὀστρακίνοις σκεύεσιν (in earthen vessels)'
    },
    '2 Peter 3:8': {
      text: '“But don’t forget this one thing, beloved, that one day is with the Lord as a thousand years, and a thousand years as one day.”',
      greek: 'μία ἡμέρα παρὰ κυρίῳ ὡς χίλια ἔτη (Ps 90:4 macro-clock key)'
    },
    'Luke 13:32': {
      text: '“Behold, I cast out demons and perform cures today and tomorrow, and the third day I complete my mission.”',
      greek: 'σήμερον καὶ αὔριον, καὶ τῇ τρίτῃ τελειοῦμαι'
    },
    'John 11:49': {
      text: '“Caiaphas, being high priest that year, said to them… ‘it is advantageous for us that one man should die for the people.’ Now he didn’t say this of himself, but being high priest that year, he prophesied that Jesus would die for the nation.”',
      greek: 'προεφήτευσεν (unwitting official ratification, parallel to Jer 28:6)'
    },
    '2 Corinthians 1:20': {
      text: '“For however many are the promises of God, in him is the ‘Yes.’ Therefore also through him is the ‘Amen,’ to the glory of God through us.”',
      greek: 'διὸ καὶ δι᾽ αὐτοῦ τὸ ἀμήν'
    },
    'Revelation 3:14': {
      text: '“The Amen, the Faithful and True Witness, the Beginning of God’s creation, says these things…”',
      greek: 'ὁ Ἀμήν, ὁ μάρτυς ὁ πιστὸς καὶ ἀληθινός'
    },
    '2 Thessalonians 2:1': {
      text: '“Now, brothers, concerning the coming of our Lord Jesus Christ, and our gathering together to him…”',
      greek: 'τῆς ἡμῶν ἐπισυναγωγῆς ἐπ᾽ αὐτόν (matching 2 Macc 2:7 ἐπισυναγωγή)'
    },
    'Revelation 11:19': {
      text: '“God’s temple that is in heaven was opened, and the ark of the Lord’s covenant was seen in his temple.”',
      greek: 'ὤφθη ἡ κιβωτὸς τῆς διαθήκης αὐτοῦ (cf. 2 Macc 2:4–8)'
    },
    'Ephesians 2:14': {
      text: '“For he is our peace, who made both one… and came and preached peace to you who were far off and to those who were near.”',
      greek: 'αὐτὸς γάρ ἐστιν ἡ εἰρήνη ἡμῶν … εὐηγγελίσατο εἰρήνην (LXX Jer 35:9)'
    },
    'Ephesians 2:12': {
      text: '“…alienated from the commonwealth of Israel, and strangers from the covenants of the promise… So then you are no longer strangers and resident aliens, but fellow citizens with the saints.”',
      greek: 'πολιτεία (commonwealth) · πάροικοι → συμπολῖται (fellow citizens)'
    },
    'John 6:14': {
      text: '“When therefore the people saw the sign which Jesus did, they said, ‘This is truly the prophet who comes into the world.’”',
      greek: 'οὗτός ἐστιν ἀληθῶς ὁ προφήτης (Deut 18:15; Jer 28:9)'
    },
    'Acts 3:22': {
      text: '“For Moses indeed said to the fathers, ‘The Lord God will raise up a prophet for you from among your brothers, like me.’”',
      greek: 'Προφήτην ὑμῖν ἀναστήσει κύριος (Deut 18:15)'
    },
    'Hebrews 3:2': {
      text: '“…consider the Apostle and High Priest of our confession, Jesus, who was faithful to him who appointed him.”',
      greek: 'πιστὸν ὄντα τῷ ποιήσαντι αὐτόν (LXX Jer 35:9 ἐν πίστει)'
    },
    'Matthew 11:29': {
      text: '“Take my yoke upon you and learn from me, for I am gentle and humble in heart; and you will find rest for your souls. For my yoke is easy, and my burden is light.”',
      greek: 'ἄρατε τὸν ζυγόν μου … ὁ γὰρ ζυγός μου χρηστός'
    },
    'Acts 5:30': {
      text: '“The God of our fathers raised up Jesus, whom you killed, hanging him on a tree.”',
      greek: 'κρεμάσαντες ἐπὶ ξύλου (wood / tree, cf. LXX Jer 35:13 ξυλίνους)'
    },
    'Revelation 2:27': {
      text: '“He will shepherd them with a rod of iron, shattering them like clay vessels, as I also have received of my Father.”',
      greek: 'ποιμανεῖ αὐτοὺς ἐν ῥάβδῳ σιδηρᾷ, ὡς τὰ σκεύη τὰ κεραμικὰ συντρίβεται (verbatim LXX Ps 2:9!)'
    },
    'Revelation 12:5': {
      text: '“She gave birth to a son, a male child, who is to shepherd all the nations with a rod of iron.”',
      greek: 'ὃς μέλλει ποιμαίνειν πάντα τὰ ἔθνη ἐν ῥάβδῳ σιδηρᾷ'
    },
    'Revelation 19:15': {
      text: '“Out of his mouth proceeds a sharp, double-edged sword, that with it he should strike the nations. He will shepherd them with a rod of iron.”',
      greek: 'αὐτὸς ποιμανεῖ αὐτοὺς ἐν ῥάβδῳ σιδηρᾷ (LXX Ps 2:9 + Jer 28:14)'
    },
    'Revelation 11:15': {
      text: '“The seventh angel sounded, and great voices in heaven followed, saying, ‘The kingdom of the world has become the kingdom of our Lord, and of his Christ.’”',
      greek: 'τοῦ κυρίου ἡμῶν καὶ τοῦ χριστοῦ αὐτοῦ (LXX Ps 2:2)'
    },
    '1 Thessalonians 4:16': {
      text: '“For the Lord himself will descend from heaven with a shout, with the voice of the archangel, and with God’s trumpet. The dead in Christ will rise first.”',
      greek: 'ἐν σάλπιγγι θεοῦ (Trumpets / 7th-month Mo’ed echo)'
    },
    'Hebrews 9:27': {
      text: '“Christ also, having been offered once to bear the sins of many, will appear a second time, without sin, to those who are eagerly waiting for him, for salvation.”',
      greek: 'ἐκ δευτέρου χωρὶς ἁμαρτίας ὀφθήσεται (High Priest exiting veil)'
    },
    'Hebrews 9:28': {
      text: '“Christ also, having been offered once to bear the sins of many, will appear a second time, apart from sin, to those who are eagerly waiting for him, for salvation.”',
      greek: 'ἐκ δευτέρου … ὀφθήσεται (Hebrews 9 Starting Gun endpoint)'
    },
    'Hebrews 10:37': {
      text: '“For yet a very, very little while, and he who comes will come, and will not wait.”',
      greek: 'ἔτι γὰρ μικρὸν ὅσον ὅσον, ὁ ἐρχόμενος ἥξει (verbatim LXX Isa 26:20!)'
    },
    'John 5:28': {
      text: '“Don’t marvel at this, for the hour comes in which all that are in the tombs will hear his voice, and will come out…”',
      greek: 'πάντες οἱ ἐν τοῖς μνημείοις (verbatim LXX Isa 26:19!)'
    },
    'Matthew 6:6': {
      text: '“But you, when you pray, enter into your inner room, and having shut your door, pray to your Father who is in secret.”',
      greek: 'εἴσελθε εἰς τὸ ταμεῖόν σου καὶ κλείσας τὴν θύραν σου (LXX Isa 26:20)'
    },
    'Matthew 27:52': {
      text: '“The tombs were opened, and many bodies of the saints who had fallen asleep were raised.”',
      greek: 'τὰ μνημεῖα ἀνεῴχθησαν … ἠγέρθησαν (LXX Isa 26:19)'
    },
    'Revelation 12:2': {
      text: '“She was with child. She cried out in pain, laboring to give birth.”',
      greek: 'κράζει ὠδίνουσα καὶ βασανιζομένη τεκεῖν (exact LXX Isa 26:17 participle!)'
    },
    '1 Thessalonians 5:3': {
      text: '“When they are saying, ‘Peace and safety,’ then sudden destruction will come on them, like birth pains on a pregnant woman.”',
      greek: 'ὥσπερ ἡ ὠδὶν τῇ ἐν γαστρὶ ἐχούσῃ'
    },
    'Matthew 24:8': {
      text: '“But all these things are the beginning of birth pains.”',
      greek: 'ἀρχὴ ὠδίνων'
    },
    'Revelation 12:6': {
      text: '“The woman fled into the wilderness, where she has a place prepared by God, that there they may nourish her one thousand two hundred sixty days.”',
      greek: 'ἡμέρας χιλίας διακοσίας ἑξήκοντα (3.5-year core crisis)'
    },
    'Genesis 7:16': {
      text: '“Those who went in, went in male and female of all flesh, as God commanded him; then Yahweh shut him in.”',
      greek: 'καὶ ἔκλεισεν κύριος ὁ θεὸς ἔξωθεν αὐτοῦ τὴν κιβωτόν (7-day shelter before 1-yr deluge)'
    },
    'Acts 4:25': {
      text: '“…who by the mouth of your servant, David, said, ‘Why do the nations rage, and the peoples plot a vain thing? The kings of the earth take a stand, and the rulers take council together, against the Lord, and against his Christ.’”',
      greek: 'κατὰ τοῦ κυρίου καὶ κατὰ τοῦ χριστοῦ αὐτοῦ (verbatim LXX Ps 2:1–2)'
    },
    'Acts 13:33': {
      text: '“…God has fulfilled the same to us, their children, in that he raised up Jesus. As it is also written in the second psalm, ‘You are my Son. Today I have become your father.’”',
      greek: 'Υἱός μου εἶ σύ, ἐγὼ σήμερον γεγέννηκά σε (resurrection = coronation)'
    },
    'Hebrews 1:5': {
      text: '“For to which of the angels did he say at any time, ‘You are my Son. Today I have become your father?’”',
      greek: 'Υἱός μου εἶ σύ, ἐγὼ σήμερον γεγέννηκά σε'
    },
    'Hebrews 5:5': {
      text: '“So also Christ didn’t glorify himself to be made a high priest, but it was he who said to him, ‘You are my Son. Today I have become your father.’”',
      greek: 'High-priestly installation linked directly to Ps 2:7'
    },
    'Revelation 6:16': {
      text: '“…hide us from the face of him who sits on the throne, and from the wrath of the Lamb, for the great day of his wrath has come.”',
      greek: 'ἀπὸ τῆς ὀργῆς τοῦ ἀρνίου'
    },
    'Revelation 15:5': {
      text: '“After these things I looked, and the temple of the tabernacle of the testimony in heaven was opened… and no one was able to enter into the temple until the seven plagues of the seven angels were finished.”',
      greek: 'ἠνοίγη ὁ ναὸς τῆς σκηνῆς (cf. LXX Isa 26:21 ἀπὸ τοῦ ἁγίου)'
    },
    'Revelation 19:11': {
      text: '“I saw the heaven opened, and behold, a white horse, and he who sat on it is called Faithful and True. In righteousness he judges and makes war.”',
      greek: 'πιστὸς καὶ ἀληθινός (LXX Jer 35:9 ἐν πίστει)'
    },
    '1 Peter 2:9': {
      text: '“But you are a chosen race, a royal priesthood, a holy nation, a people for God’s own possession…”',
      greek: 'ἔθνος ἅγιον (cf. Isa 26:2 righteous nation)'
    },
    'Revelation 21:24': {
      text: '“The nations will walk in its light… Its gates will in no way be shut by day… only those who are written in the Lamb’s book of life.”',
      greek: 'οἱ πυλῶνες αὐτῆς οὐ μὴ κλεισθῶσιν (Isa 26:2 open gates)'
    },
    '2 Peter 2:4': {
      text: '“For if God didn’t spare angels when they sinned, but cast them down to Tartarus, and committed them to pits of darkness, to be reserved for judgment…”',
      greek: 'ταρταρώσας (1 Enoch / Rephaim judgment bridge)'
    },
    'Jude 6': {
      text: '“Angels who didn’t keep their first domain, but deserted their own dwelling place, he has kept in everlasting bonds under darkness for the judgment of the great day.”',
      greek: 'δεσμοῖς ἀϊδίοις ὑπὸ ζόφον (1 Enoch 10:12 bridge)'
    },
    'Revelation 17:8': {
      text: '“The beast that you saw was, and is not; and is about to come up out of the abyss and to go into destruction.”',
      greek: 'μέλλει ἀναβαίνειν ἐκ τῆς ἀβύσσου'
    },
    'Micah 1:3': {
      text: '“For, behold, Yahweh comes out of his place, and will come down and tread on the high places of the earth.”',
      greek: 'κύριος ἐκπορεύεται ἐκ τοῦ τόπου αὐτοῦ (parallel to Isa 26:21)'
    },
    'Hosea 6:2': {
      text: '“After two days he will revive us. On the third day he will raise us up, and we will live before him.”',
      greek: 'ὑγιάσει ἡμᾶς μετὰ δύο ἡμέρας, ἐν τῇ ἡμέρᾳ τῇ τρίτῃ ἀναστησόμεθα'
    },
    'Psalm 90:4': {
      text: '“For a thousand years in your sight are just like yesterday when it is past, like a watch in the night.”',
      greek: 'χίλια ἔτη ἐν ὀφθαλμοῖς σου ὡς ἡ ἡμέρα ἡ ἐχθές (LXX Ps 89:4)'
    },
    'Psalm 102:13': {
      text: '“You will arise and have mercy on Zion; for it is time to have pity on her. Yes, the set time has come.”',
      greek: 'ὅτι καιρὸς τοῦ οἰκτιρῆσαι αὐτήν (מוֹעֵד / appointed feast time)'
    },
    'Isaiah 34:8': {
      text: '“For Yahweh has a day of vengeance, a year of recompense for the cause of Zion.”',
      greek: 'ἐνιαυτὸς ἀνταποδόσεως κρίσεως Σιων (1-year wrath clock)'
    },
    'Revelation 11:7': {
      text: '“When they have finished their testimony, the beast that comes up out of the abyss will make war with them…”',
      greek: 'ὅταν τελέσωσιν (100% completed) · τὸ ἀναβαῖνον (“the Abyss-Climber”)'
    },
    '1 Corinthians 15:4': {
      text: '“…that he was buried, that he was raised on the third day according to the Scriptures…”',
      greek: 'ἐγήγερται τῇ ἡμέρᾳ τῇ τρίτῃ κατὰ τὰς γραφάς (Hosea 6:2 key)'
    },
    'Luke 24:46': {
      text: '“Thus it is written, and thus it was necessary for the Christ to suffer and to rise from the dead the third day…”',
      greek: 'ἀναστῆναι ἐκ νεκρῶν τῇ τρίτῃ ἡμέρᾳ (LXX Hos 6:2 ἀναστησόμεθα)'
    },
    'James 5:7': {
      text: '“Be patient therefore, brothers, until the coming of the Lord. Behold, the farmer waits for the precious fruit of the earth, being patient over it, until it receives the early and late rain.”',
      greek: 'ἕως λάβῃ πρώιμον καὶ ὄψιμον (verbatim LXX Hosea 6:3!)'
    },
    '2 Thessalonians 2:8': {
      text: '“Then the lawless one will be revealed, whom the Lord will kill with the breath of his mouth, and destroy by the manifestation of his coming.”',
      greek: 'ἀνελεῖ τῷ πνεύματι τοῦ στόματος αὐτοῦ (cf. LXX Hos 6:5)'
    },
    'Hebrews 4:12': {
      text: '“For the word of God is living and active, and sharper than any two-edged sword…”',
      greek: 'ζῶν γὰρ ὁ λόγος τοῦ θεοῦ … τομώτερος ὑπὲρ πᾶσαν μάχαιραν'
    },
    'Matthew 9:13': {
      text: '“But you go and learn what this means: ‘I desire mercy, and not sacrifice,’ for I came not to call the righteous, but sinners to repentance.”',
      greek: 'Ἔλεος θέλω καὶ οὐ θυσίαν (verbatim LXX Hosea 6:6!)'
    },
    'Matthew 12:7': {
      text: '“But if you had known what this means, ‘I desire mercy, and not sacrifice,’ you wouldn’t have condemned the guiltless.”',
      greek: 'Ἔλεος θέλω καὶ οὐ θυσίαν (verbatim LXX Hosea 6:6!)'
    },
    'Romans 5:14': {
      text: '“Nevertheless death reigned from Adam until Moses, even over those whose sins weren’t like Adam’s disobedience, who is a foreshadowing of him who was to come.”',
      greek: 'τῆς παραβάσεως Ἀδάμ (matching LXX Hos 6:7 παραβαίνων διαθήκην)'
    },
    'Hebrews 9:15': {
      text: '“For this reason he is the mediator of a new covenant… For where a last will and testament is, there must of necessity be the death of him who made it.”',
      greek: 'διαθήκης καινῆς μεσίτης (covenant / probate will)'
    },
    'Revelation 14:18': {
      text: '“…called with a great voice to him who had the sharp sickle, saying, ‘Send your sharp sickle, and gather the clusters of the vine of the earth, for the earth’s grapes are fully ripe!’”',
      greek: 'τρύγησον τοὺς βότρυας (exact LXX Hosea 6:11 verb τρυγᾶν!)'
    },
    'Acts 17:26': {
      text: '“He made from one blood every nation of men to dwell on all the surface of the earth, having determined appointed seasons, and the boundaries of their dwellings…”',
      greek: 'προστεταγμένους καιροὺς καὶ τὰς ὁροθεσίας (Deut 32:8 Babel bounds)'
    },
    'Ephesians 6:12': {
      text: '“For our wrestling is not against flesh and blood, but against the principalities, against the powers, against the world’s rulers of the darkness of this age…”',
      greek: 'πρὸς τὰς ἀρχάς, πρὸς τὰς ἐξουσίας (rebel cosmic rulers of Deut 32:8)'
    },
    'Colossians 2:15': {
      text: '“Having stripped the principalities and the powers, he made a show of them openly, triumphing over them in it.”',
      greek: 'ἀπεκδυσάμενος τὰς ἀρχὰς καὶ τὰς ἐξουσίας (disarming Deut 32:8 powers)'
    },
    '1 Corinthians 10:20': {
      text: '“But I say that the things which the Gentiles sacrifice, they sacrifice to demons, and not to God…”',
      greek: 'δαιμονίοις καὶ οὐ θεῷ θύουσιν (verbatim LXX Deut 32:17!)'
    },
    'Romans 10:19': {
      text: '“First Moses says, ‘I will provoke you to jealousy with that which is no nation. I will make you angry with a nation void of understanding.’”',
      greek: 'Ἐγὼ παραζηλώσω ὑμᾶς ἐπ᾽ οὐκ ἔθνει (verbatim LXX Deut 32:21!)'
    },
    'Romans 11:11': {
      text: '“Did they stumble that they might fall? May it never be! But by their fall salvation has come to the Gentiles, to provoke them to jealousy.”',
      greek: 'εἰς τὸ παραζηλῶσαι αὐτούς (non-supersessionism key from Deut 32:21)'
    },
    'Romans 11:25': {
      text: '“…a partial hardening has happened to Israel, until the fullness of the Gentiles has come in, and so all Israel will be saved.”',
      greek: 'ἄχρι οὗ τὸ πλήρωμα τῶν ἐθνῶν εἰσέλθῃ'
    },
    'Hebrews 10:30': {
      text: '“For we know him who said, ‘Vengeance belongs to me, I will repay,’ and again, ‘The Lord will judge his people.’”',
      greek: 'Ἐμοὶ ἐκδίκησις … Κρινεῖ κύριος τὸν λαὸν αὐτοῦ (Deut 32:35–36)'
    },
    'Romans 12:19': {
      text: '“‘Vengeance belongs to me; I will repay,’ says the Lord.”',
      greek: 'Ἐμοὶ ἐκδίκησις, ἐγὼ ἀνταποδώσω (Deut 32:35)'
    },
    'John 8:24': {
      text: '“For unless you believe that I am he, you will die in your sins.”',
      greek: 'ἐὰν γὰρ μὴ πιστεύσητε ὅτι ἐγώ εἰμι (LXX Deut 32:39 ἐγώ εἰμι!)'
    },
    'Revelation 1:18': {
      text: '“I was dead, and behold, I am alive forever and ever. Amen. I have the keys of Death and of Hades.”',
      greek: 'ἔχω τὰς κλεῖς τοῦ θανάτου καὶ τοῦ ᾅδου (answers Job 38:17 & Deut 32:39!)'
    },
    'Hebrews 1:6': {
      text: '“When he again brings in the firstborn into the world he says, ‘Let all the angels of God worship him.’”',
      greek: 'Καὶ προσκυνησάτωσαν αὐτῷ πάντες ἄγγελοι θεοῦ (verbatim DSS 4QDeut^q / LXX Deut 32:43!)'
    },
    'Romans 15:10': {
      text: '“Again he says, ‘Rejoice, you Gentiles, with his people.’”',
      greek: 'Εὐφράνθητε, ἔθνη, μετὰ τοῦ λαοῦ αὐτοῦ (verbatim LXX Deut 32:43!)'
    },
    'Revelation 19:2': {
      text: '“…for true and righteous are his judgments… and he has avenged the blood of his servants at her hand.”',
      greek: 'ἐξεδίκησεν τὸ αἷμα τῶν δούλων αὐτοῦ (Deut 32:43 & Isa 26:21)'
    },
    'Hebrews 1:10': {
      text: '“You, Lord, in the beginning, laid the foundation of the earth. The heavens are the works of your hands.”',
      greek: 'Σὺ κατ᾽ ἀρχάς, κύριε, τὴν γῆν ἐθεμελίωσας (answers Job 38:4!)'
    },
    'John 1:1': {
      text: '“In the beginning was the Word… All things were made through him. Without him, nothing was made that has been made.”',
      greek: 'πάντα δι᾽ αὐτοῦ ἐγένετο (Christ answers Job 38:4)'
    },
    'Colossians 1:16': {
      text: '“For by him all things were created in the heavens and on the earth, visible and invisible, whether thrones or dominions or principalities or powers…”',
      greek: 'ἐν αὐτῷ ἐκτίσθη τὰ πάντα'
    },
    'Revelation 22:16': {
      text: '“I, Jesus… am the root and the offspring of David, the Bright and Morning Star.”',
      greek: 'ὁ ἀστὴρ ὁ λαμπρὸς ὁ πρωϊνός (Job 38:7 morning stars)'
    },
    'Mark 4:39': {
      text: '“He awoke, and rebuked the wind, and said to the sea, ‘Peace! Be still!’ The wind ceased and there was a great calm… ‘Who then is this, that even the wind and the sea obey him?’”',
      greek: 'Σιώπα, πεφίμωσο (Christ answers Job 38:8–11!)'
    },
    'Matthew 8:26': {
      text: '“Then he got up, rebuked the wind and the sea, and there was a great calm.”',
      greek: 'ἐπετίμησεν τοῖς ἀνέμοις καὶ τῇ θαλάσσῃ'
    },
    'Matthew 14:25': {
      text: '“In the fourth watch of the night, Jesus came to them, walking on the sea… ‘Cheer up! It is I [I AM]! Don’t be afraid.’”',
      greek: 'περιπατῶν ἐπὶ τῆς θαλάσσης … Ἐγώ εἰμι (answers LXX Job 38:16!)'
    },
    'Mark 6:48': {
      text: '“About the fourth watch of the night he came to them, walking on the sea, and he would have passed by them…”',
      greek: 'περιπατῶν ἐπὶ τῆς θαλάσσης (LXX Job 9:8 & 38:16)'
    },
    'Matthew 16:18': {
      text: '“…on this rock I will build my assembly, and the gates of Hades will not prevail against it.”',
      greek: 'πύλαι ᾅδου οὐ κατισχύσουσιν αὐτῆς (answers LXX Job 38:17!)'
    },
    'Revelation 16:21': {
      text: '“Great hailstones, about the weight of a talent, came down out of the sky on people.”',
      greek: 'χάλαζα μεγάλη ὡς ταλαντιαία (Job 38:22–23 storehouses of hail)'
    },
    'Matthew 24:27': {
      text: '“For as the lightning flashes from the east, and is seen even to the west, so will the coming of the Son of Man be.”',
      greek: 'ὥσπερ γὰρ ἡ ἀστραπὴ ἐξέρχεται ἀπὸ ἀνατολῶν'
    },
    'Luke 10:18': {
      text: '“He said to them, ‘I saw Satan having fallen like lightning from heaven.’”',
      greek: 'ὡς ἀστραπὴν ἐκ τοῦ οὐρανοῦ πεσόντα'
    },
    'Revelation 4:5': {
      text: '“Out of the throne proceed lightnings, sounds, and thunders.”',
      greek: 'ἐκ τοῦ θρόνου ἐκπορεύονται ἀστραπαί'
    },
    'Revelation 9:20': {
      text: '“…that they wouldn’t worship demons, and the idols of gold, and of silver…”',
      greek: 'ἵνα μὴ προσκυνήσουσιν τὰ δαιμόνια (Deut 32:17)'
    }
  };

  /* ------------------------------------------------------------------------
     3. APPLICATION STATE
     ------------------------------------------------------------------------ */
  const SCALE_STEPS = [0.9, 1.0, 1.15, 1.3, 1.45, 1.6];

  function loadSavedBookmarks() {
    try {
      const raw = localStorage.getItem('emmaus_bookmarks');
      const parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [];
    }
  }


  const state = {
    manifest: [],
    cache: {},
    currentId: null,
    chapterData: null,
    flatSignals: [],        // Ordered list of { uid, verseNum, hl }
    selectedUid: null,
    activeFilter: 'all',
    lensMode: 'decoded',    // 'veiled' | 'decoded' | 'xray'
    activeTab: 'decoder',   // 'decoder' | 'notes' | 'blueprint' | 'exhibits' | 'clocks'
    selectedClockId: 'macro_2000',
    canonFilter: 'all',     // 'all' | 'OT' | 'NT'
    pickerView: 'books',    // 'books' | 'chapters'
    pickerBook: null,       // expanded book name in Stage 2
    pickerSearch: '',
    pickerOnlyShifted: false,
    drawerOpen: false,      // mobile/tablet slide-over pull-screen state
    desktopDrawerCollapsed: localStorage.getItem('emmaus_drawer_collapsed') === '1',
    trail: [],              // Full navigable timeline [{ chapterId, book, chapter, verseNum, uid }]
    trailIndex: -1,         // Active pointer inside state.trail
    activePeekRef: null,    // Currently opened inline verse peek ref string
    bookmarks: loadSavedBookmarks(),
    personalNotes: [],      // Recovered Bible Gateway Reflect/Notes + local notes
    personalFavorites: [],  // Recovered Bible Gateway Favorites
    personalHighlights: [], // Recovered Bible Gateway 4-color highlights (grouped by verse/version)
    notesScope: 'chapter',  // 'chapter' | 'all' | 'highlights'
    notesHighlightColor: 'all', // 'all' | 'red' | 'blue' | 'brown' | 'green'
    highlightsLimit: 60,
    notesQuery: '',
    focusedNoteVerse: null,
    composerOpen: false,
    composerVerse: 1,
    editingNoteId: null,
    mtMode: localStorage.getItem('emmaus_mt_mode') || 'off', // 'off' | 'kjv' | 'both'
    mtBookCache: {},
    mtBookFetches: {},
    omittedMap: null,
    omittedFetch: null,
    vrefPopShowMt: false,
    vrefActivePayload: null,
    prophecyTrack: 'daniel', // 'daniel' | 'macro'
    searchScope: 'all',
    searchQuery: '',
    searchCache: {},
    searchFetches: {},
    searchDebounce: null,
    glossMap: {},
    activeGlossId: null,
    pinnedGlossId: null,
    glossHideTimer: null,
    activeTooltipUid: null,
    tooltipHideTimer: null,
    activeVerseRefKey: null,
    activeVerseRefTarget: null,
    vrefHideTimer: null,
    decoderView: 'signals', // 'signals' | 'popups' | 'glosses'
    popupColorFilter: 'all', // 'all' | 'lxx_bridge' | 'legal_covenant' | 'second_temple' | 'typology_clock' | 'gloss'
    focusedGlossId: null,
    focusedPopupUid: null,
    theme: localStorage.getItem('emmaus_theme') || 'vigil',
    textScale: parseFloat(localStorage.getItem('emmaus_scale')) || 1.0
  };

  const BG_COLOR_META = {
    red:   { label: 'God-related', short: 'God', css: 'red' },
    blue:  { label: 'Important',   short: 'Important', css: 'blue' },
    brown: { label: 'Bad / Evil',  short: 'Bad / Evil', css: 'brown' },
    green: { label: 'Good',        short: 'Good', css: 'green' }
  };

  /* ------------------------------------------------------------------------
     4. DOM REFERENCES
     ------------------------------------------------------------------------ */
  const $ = (sel) => document.querySelector(sel);
  window.EmmausRefs.setContext(() => state); // bare “v. N” links resolve against the open chapter

  const dom = {
    workspace: $('#workspace'),
    bookPickerTrigger: $('#bookPickerTrigger'),
    pickerTriggerLabel: $('#pickerTriggerLabel'),
    pickerTriggerLxx: $('#pickerTriggerLxx'),
    pickerBackBtn: $('#pickerBackBtn'),
    pickerKicker: $('#pickerKicker'),
    pickerSearchInput: $('#pickerSearchInput'),
    pickerFilterBar: $('#pickerFilterBar'),
    pickerCurrentBookBtn: $('#pickerCurrentBookBtn'),
    inspectorPane: $('#inspectorPane'),
    drawerBackdrop: $('#drawerBackdrop'),
    drawerPullTab: $('#drawerPullTab'),
    pullTabBadge: $('#pullTabBadge'),
    closeDrawerBtn: $('#closeDrawerBtn'),
    notesPullTopBtn: $('#notesPullTopBtn'),
    notesTopBadge: $('#notesTopBadge'),
    mobileMenuBtn: $('#mobileMenuBtn'),
    mobileToolsMenu: $('#mobileToolsMenu'),
    mobileScaleReadout: $('#mobileScaleReadout'),
    mobileThemeIcon: $('#mobileThemeIcon'),
    mobileThemeLabel: $('#mobileThemeLabel'),
    mobileBmCount: $('#mobileBmCount'),
    navBackBtn: $('#navBackBtn'),
    navForwardBtn: $('#navForwardBtn'),
    trailBar: $('#trailBar'),
    trailCrumbs: $('#trailCrumbs'),
    clearTrailBtn: $('#clearTrailBtn'),
    metaTranslation: $('#metaTranslation'),
    metaMapping: $('#metaMapping'),
    mtParallelToggle: $('#mtParallelToggle'),
    mtParallelLabel: $('#mtParallelLabel'),
    chapterPagerTop: $('#chapterPagerTop'),
    chapterPagerBottom: $('#chapterPagerBottom'),
    chapterTitle: $('#chapterTitle'),
    densityBadge: $('#densityBadge'),
    chapterSummary: $('#chapterSummary'),
    lxxNoteBar: $('#lxxNoteBar'),
    filterStrip: $('#filterStrip'),
    versesList: $('#versesList'),
    inspectorBody: $('#inspectorBody'),
    notesCount: $('#notesCount'),
    exhibitsTabBtn: $('#exhibitsTabBtn'),
    exhibitsCount: $('#exhibitsCount'),
    prevSignalBtn: $('#prevSignalBtn'),
    nextSignalBtn: $('#nextSignalBtn'),
    stepCounter: $('#stepCounter'),
    tooltip: $('#microTooltip'),
    tooltipType: $('#tooltipType'),
    tooltipConf: $('#tooltipConf'),
    tooltipScroll: $('#tooltipScroll'),
    tooltipPhrase: $('#tooltipPhrase'),
    tooltipBody: $('#tooltipBody'),
    tooltipNote: $('#tooltipNote'),
    tooltipCloseBtn: $('#tooltipCloseBtn'),
    tooltipAllPopupsBtn: $('#tooltipAllPopupsBtn'),
    tooltipFullCardBtn: $('#tooltipFullCardBtn'),
    glossPopover: $('#glossPopover'),
    glossPopNum: $('#glossPopNum'),
    glossPopTag: $('#glossPopTag'),
    glossPopGreek: $('#glossPopGreek'),
    glossPopHebrew: $('#glossPopHebrew'),
    glossPopPhrase: $('#glossPopPhrase'),
    glossPopTip: $('#glossPopTip'),
    glossPopClose: $('#glossPopClose'),
    glossPopOpenPanel: $('#glossPopOpenPanel'),
    vrefPopover: $('#verseRefPopover'),
    vrefPopTitle: $('#vrefPopTitle'),
    vrefPopBadge: $('#vrefPopBadge'),
    vrefPopScroll: $('#vrefPopScroll'),
    vrefPopClose: $('#vrefPopClose'),
    vrefPopMtBtn: $('#vrefPopMtBtn'),
    vrefPopHint: $('#vrefPopHint'),
    vrefPopGoBtn: $('#vrefPopGoBtn'),
    globalSearchBtn: $('#globalSearchBtn'),
    mobileSearchBtn: $('#mobileSearchBtn'),
    globalSearchModal: $('#globalSearchModal'),
    closeGlobalSearchBtn: $('#closeGlobalSearchBtn'),
    globalSearchInput: $('#globalSearchInput'),
    globalSearchScopes: $('#globalSearchScopes'),
    globalSearchStatus: $('#globalSearchStatus'),
    globalSearchResults: $('#globalSearchResults'),
    themeToggleBtn: $('#themeToggleBtn'),
    themeIcon: $('#themeIcon'),
    themeLabel: $('#themeLabel'),
    scaleDownBtn: $('#scaleDownBtn'),
    scaleResetBtn: $('#scaleResetBtn'),
    scaleUpBtn: $('#scaleUpBtn'),
    bookmarksBtn: $('#bookmarksBtn'),
    bookmarksCount: $('#bookmarksCount'),
    bookmarksPopover: $('#bookmarksPopover'),
    canonBadgeText: $('#canonBadgeText'),
    canonModal: $('#canonModal'),
    canonProgressLine: $('#canonProgressLine'),
    canonBody: $('#canonBody'),
    exhibitLightbox: $('#exhibitLightbox'),
    lightboxKicker: $('#lightboxKicker'),
    lightboxTitle: $('#lightboxTitle'),
    lightboxSubtitle: $('#lightboxSubtitle'),
    lightboxBody: $('#lightboxBody'),
    lightboxFooter: $('#lightboxFooter'),
    importModal: $('#importModal'),
    dropzone: $('#dropzone'),
    fileInput: $('#fileInput'),
    jsonTextarea: $('#jsonTextarea'),
    importStatus: $('#importStatus'),
    aboutModal: $('#aboutModal'),
    shortcutsModal: $('#shortcutsModal')
  };

  /* ------------------------------------------------------------------------
     5. UTILITIES
     ------------------------------------------------------------------------ */

  /** Split "כְּלֵי בֵּית־יְהוָה (kele beit-YHWH)" into RTL script + transliteration */
  function splitScriptAndGloss(raw = '') {
    const match = raw.match(/^(.*?)\s*\(([^()]+)\)\s*$/);
    if (match) {
      return { script: match[1].trim(), gloss: match[2].trim() };
    }
    return { script: raw.trim(), gloss: '' };
  }

  function sanitizeSvg(svgStr = '') {
    return String(svgStr)
      .replace(/<script[\s\S]*?<\/script>/gi, '')
      .replace(/\son\w+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '');
  }

  function getChapterExhibits() {
    return Array.isArray(state.chapterData?.exhibits) ? state.chapterData.exhibits : [];
  }

  function getExhibitById(id) {
    return getChapterExhibits().find((ex) => ex.id === id) || null;
  }

  const EXHIBIT_KIND_LABELS = {
    table: 'Comparison Matrix',
    timeline: 'Prophetic Sequence',
    diagram: 'Vector Schematic',
    image: 'Visual Plate',
    chiasm: 'Literary Chiasm'
  };


  function hasChapterInCodex(chapterId) {
    return (
      Boolean(state.cache[chapterId]) ||
      state.manifest.some((m) => m.id === chapterId)
    );
  }

  function renderRefChips(refList = []) {
    let lastBook = '';
    return refList
      .map((ref) => {
        const isBareChVerse = /^\d{1,3}:\d{1,3}/.test(ref);
        const parsed = parseVerseReference(ref, isBareChVerse && lastBook ? { defaultBook: lastBook } : {});
        if (!parsed) {
          return `<span class="nt-chip" style="cursor:default;">${escapeHtml(ref)}</span>`;
        }
        if (!isBareChVerse && parsed.canonicalBook) {
          lastBook = parsed.canonicalBook;
        }
        const jumpRef = isBareChVerse && lastBook ? `${lastBook} ${ref}` : ref;
        const inCodex = hasChapterInCodex(parsed.chapterId);
        const isActivePeek = !inCodex && state.activePeekRef === parsed.raw;
        const cls = [
          'nt-chip',
          inCodex ? 'is-codex-link' : 'is-peek-link',
          isActivePeek ? 'is-active-peek' : ''
        ]
          .filter(Boolean)
          .join(' ');
        const arrow = inCodex ? '↗' : isActivePeek ? '▾' : '▸';
        const tip = inCodex ? `Jump to ${parsed.label} in Decoder` : `Peek ${parsed.label}`;
        return `<button class="${cls}" data-ref-jump="${escapeHtml(jumpRef)}" title="${escapeHtml(tip)}"><span>${escapeHtml(ref)}</span><span class="chip-arrow" aria-hidden="true">${arrow}</span></button>`;
      })
      .join('');
  }

  function renderPeekCard(rawRef) {
    if (!rawRef) return '';
    const parsed = parseVerseReference(rawRef);
    if (!parsed) return '';

    const entry = KEY_VERSES[parsed.lookupKey];
    const bodyHtml = entry
      ? `
        <p class="ref-peek-text">${escapeHtml(entry.text)}</p>
        ${entry.greek ? `<div class="ref-peek-greek">${escapeHtml(entry.greek)}</div>` : ''}
      `
      : `
        <p class="ref-peek-text" style="color:var(--ink-secondary);font-style:italic;">
          Full chapter <code>chapters/${escapeHtml(parsed.chapterId)}.json</code> is not decoded in this workspace yet.
        </p>
      `;

    return `
      <div class="ref-peek-card">
        <div class="ref-peek-head">
          <span class="ref-peek-title">${escapeHtml(parsed.raw)}</span>
          <button class="ref-peek-close" data-close-peek="1" aria-label="Close verse preview">✕</button>
        </div>
        ${bodyHtml}
        <div class="ref-peek-foot">
          <span>${entry ? 'Key Verse Peek (WEB)' : 'Not yet in /chapters/'}</span>
          <button class="chiasm-verse-btn" data-open-import-for="${escapeHtml(parsed.chapterId)}">+ Load ${escapeHtml(parsed.canonicalBook)} ${parsed.chapter} JSON</button>
        </div>
      </div>
    `;
  }

  function snapshotCurrentStop() {
    if (!state.chapterData || !state.currentId) return null;
    const curSig = getSignalByUid(state.selectedUid);
    return {
      chapterId: state.currentId,
      book: state.chapterData.book,
      chapter: state.chapterData.chapter,
      verseNum: curSig ? curSig.verseNum : 1,
      uid: state.selectedUid || null
    };
  }

  function syncCurrentTrailStop() {
    const snap = snapshotCurrentStop();
    if (!snap) return;
    if (state.trailIndex === -1) {
      state.trail = [snap];
      state.trailIndex = 0;
    } else if (state.trail[state.trailIndex]?.chapterId === snap.chapterId) {
      state.trail[state.trailIndex] = snap;
    }
    renderTrailBar();
  }

  function pushTrailStop(snap, { pushBrowserHistory = true } = {}) {
    if (!snap) return;
    // Update departure verse on the current stop before branching forward
    syncCurrentTrailStop();
    const cur = state.trail[state.trailIndex];
    if (cur && cur.chapterId === snap.chapterId && cur.verseNum === snap.verseNum && cur.uid === snap.uid) {
      if (pushBrowserHistory) {
        const wantHash = `#${snap.chapterId}:${snap.verseNum}`;
        try {
          if (window.location.hash !== wantHash) {
            window.history.replaceState({ trailIndex: state.trailIndex }, '', wantHash);
          }
        } catch {}
      }
      renderTrailBar();
      return;
    }
    state.trail = state.trail.slice(0, state.trailIndex + 1);
    state.trail.push(snap);
    if (state.trail.length > 24) state.trail.shift();
    state.trailIndex = state.trail.length - 1;

    if (pushBrowserHistory) {
      try {
        window.history.pushState({ trailIndex: state.trailIndex }, '', `#${snap.chapterId}:${snap.verseNum}`);
      } catch {
        // Ignore under restricted file:// origins
      }
    }
    renderTrailBar();
  }

  function renderTrailBar() {
    const canBack = state.trailIndex > 0;
    const canForward = state.trailIndex >= 0 && state.trailIndex < state.trail.length - 1;
    const prevStop = canBack ? state.trail[state.trailIndex - 1] : null;
    const nextStop = canForward ? state.trail[state.trailIndex + 1] : null;

    dom.navBackBtn.disabled = !canBack;
    dom.navForwardBtn.disabled = !canForward;
    dom.navBackBtn.title = prevStop
      ? `Back to ${prevStop.book} ${prevStop.chapter}:${prevStop.verseNum} (Backspace)`
      : 'Go back in study trail (Backspace)';
    dom.navForwardBtn.title = nextStop
      ? `Forward to ${nextStop.book} ${nextStop.chapter}:${nextStop.verseNum}`
      : 'Go forward in study trail';

    const showBar = state.trail.length > 1;
    dom.trailBar.hidden = !showBar;
    document.body.classList.toggle('has-trail', showBar);

    if (!showBar) return;

    dom.trailCrumbs.innerHTML = state.trail
      .map((stop, idx) => {
        const cls = [
          'trail-crumb',
          idx === state.trailIndex ? 'is-current' : '',
          idx > state.trailIndex ? 'is-future' : ''
        ]
          .filter(Boolean)
          .join(' ');
        const sep = idx > 0 ? '<span class="trail-sep" aria-hidden="true">›</span>' : '';
        return `${sep}<button class="${cls}" data-trail-index="${idx}" title="Jump to ${escapeHtml(stop.book)} ${stop.chapter}:${stop.verseNum}">${escapeHtml(stop.book)} ${stop.chapter}:${stop.verseNum}</button>`;
      })
      .join('');

    // Keep active crumb visible in horizontal scroll
    const activeCrumb = dom.trailCrumbs.querySelector('.trail-crumb.is-current');
    if (activeCrumb) {
      activeCrumb.scrollIntoView({ behavior: 'smooth', inline: 'nearest', block: 'nearest' });
    }
  }

  async function jumpToTrailIndex(idx, { syncBrowser = false } = {}) {
    if (idx < 0 || idx >= state.trail.length) return;
    state.trailIndex = idx;
    const stop = state.trail[idx];
    await navigateToVerseBookmark({
      chapterId: stop.chapterId,
      verseNum: stop.verseNum,
      uid: stop.uid,
      pushHistory: false
    });
    if (syncBrowser) {
      try {
        window.history.replaceState({ trailIndex: state.trailIndex }, '', `#${stop.chapterId}:${stop.verseNum}`);
      } catch {}
    }
    renderTrailBar();
  }

  async function navigateToVerseBookmark({ chapterId, verseNum = 1, uid = null, pushHistory = true }) {
    if (!chapterId) return;

    if (pushHistory) syncCurrentTrailStop();

    state.activePeekRef = null;
    state.activeTab = 'decoder';

    if (state.currentId !== chapterId) {
      await loadChapter(chapterId);
    }

    // Focus exact uid if provided, otherwise first highlight on target verse, otherwise chapter's first highlight
    let targetSig = uid ? getSignalByUid(uid) : null;
    if (!targetSig && verseNum != null) {
      targetSig = state.flatSignals.find((s) => s.verseNum === Number(verseNum)) || null;
    }
    if (!targetSig && verseNum == null && state.flatSignals.length) {
      targetSig = state.flatSignals[0];
    }

    if (targetSig) {
      selectSignal(targetSig.uid, { scrollIntoView: verseNum != null, switchToDecoder: true, syncTrail: false });
      if (verseNum == null) window.scrollTo({ top: 0, behavior: 'smooth' });
      dom.inspectorBody.scrollTop = 0;
    } else {
      renderInspector();
      dom.inspectorBody.scrollTop = 0;
      if (verseNum != null) {
        const row = dom.versesList.querySelector(`.verse-row[data-verse="${verseNum}"]`);
        if (row) {
          row.scrollIntoView({ behavior: 'smooth', block: 'center' });
          row.classList.remove('clock-pulse');
          void row.offsetWidth;
          row.classList.add('clock-pulse');
        }
      } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }

    if (pushHistory) {
      pushTrailStop({
        chapterId: state.currentId,
        book: state.chapterData.book,
        chapter: state.chapterData.chapter,
        verseNum: targetSig ? targetSig.verseNum : Number(verseNum || 1),
        uid: targetSig ? targetSig.uid : null
      });
      if (state.activeTab === 'decoder') renderDecoderTab();
    } else {
      renderTrailBar();
      if (state.activeTab === 'decoder') renderDecoderTab();
    }
  }

  async function goBackInTrail() {
    if (state.trailIndex <= 0) return;
    await jumpToTrailIndex(state.trailIndex - 1, { syncBrowser: true });
  }

  async function goForwardInTrail() {
    if (state.trailIndex >= state.trail.length - 1) return;
    await jumpToTrailIndex(state.trailIndex + 1, { syncBrowser: true });
  }

  function isCurrentSignalPinned() {
    if (!state.currentId || !state.selectedUid) return false;
    return state.bookmarks.some(
      (b) => b.chapterId === state.currentId && b.uid === state.selectedUid
    );
  }

  function saveBookmarks() {
    localStorage.setItem('emmaus_bookmarks', JSON.stringify(state.bookmarks));
    renderBookmarksBadge();
  }

  function toggleCurrentBookmark() {
    const sig = getSignalByUid(state.selectedUid);
    if (!sig || !state.chapterData || !state.currentId) return;

    const existingIdx = state.bookmarks.findIndex(
      (b) => b.chapterId === state.currentId && b.uid === sig.uid
    );
    if (existingIdx !== -1) {
      state.bookmarks.splice(existingIdx, 1);
    } else {
      state.bookmarks.unshift({
        chapterId: state.currentId,
        book: state.chapterData.book,
        chapter: state.chapterData.chapter,
        verseNum: sig.verseNum,
        uid: sig.uid,
        phrase: sig.hl.phrase,
        type: sig.hl.type
      });
    }
    saveBookmarks();
    if (state.activeTab === 'decoder') renderDecoderTab();
    if (!dom.bookmarksPopover.hidden) renderBookmarksPopover();
  }

  function renderBookmarksBadge() {
    dom.bookmarksCount.textContent = String(state.bookmarks.length);
    if (dom.mobileBmCount) dom.mobileBmCount.textContent = String(state.bookmarks.length);
  }

  function renderBookmarksPopover() {
    if (!state.bookmarks.length) {
      dom.bookmarksPopover.innerHTML = `
        <div class="section-kicker" style="margin-bottom:6px;">Decoder Bookmarks</div>
        <p style="margin:0;font-size:12.5px;line-height:1.5;color:var(--ink-secondary);">
          No pinned verses yet. Click <strong>Pin</strong> inside the Decoder tab (or press <kbd>B</kbd>) to bookmark any decoded verse for 1-click return.
        </p>
      `;
      return;
    }

    dom.bookmarksPopover.innerHTML = `
      <div class="section-kicker" style="margin-bottom:8px;">Pinned Decoder Bookmarks (${state.bookmarks.length})</div>
      ${state.bookmarks
        .map(
          (bm, i) => `
          <div class="bm-item" data-bm-jump="${i}" role="button" tabindex="0">
            <div>
              <div class="bm-item-ref">${escapeHtml(bm.book)} ${bm.chapter}:${bm.verseNum}</div>
              <div class="bm-item-phrase">“${escapeHtml(bm.phrase)}”</div>
            </div>
            <button class="bm-remove-btn" data-bm-remove="${i}" title="Remove bookmark" aria-label="Remove bookmark">✕</button>
          </div>
        `
        )
        .join('')}
    `;
  }

  function getVisibleSignals() {
    if (state.activeFilter === 'all') return state.flatSignals;
    return state.flatSignals.filter((s) => s.hl.type === state.activeFilter);
  }

  function getSignalByUid(uid) {
    return state.flatSignals.find((s) => s.uid === uid) || null;
  }

  /* ------------------------------------------------------------------------
     6. DATA LOADING (Live HTTP /chapters/*.json + Embedded file:// fallback)
     ------------------------------------------------------------------------ */
  async function loadManifest() {
    try {
      const res = await fetch('chapters/manifest.json', { cache: 'no-store' });
      if (!res.ok) throw new Error('Manifest fetch failed');
      const data = await res.json();
      state.manifest = data.chapters || EMBEDDED_MANIFEST;
    } catch {
      state.manifest = [...EMBEDDED_MANIFEST];
    }
    populateChapterSelector();
  }

  /* ------------------------------------------------------------------------
     6b. PERSONAL NOTES (Recovered Bible Gateway Reflect Backup + Local Notes)
     ------------------------------------------------------------------------ */
  function loadSavedLocalNotes() {
    try {
      const raw = localStorage.getItem('emmaus_local_notes');
      const parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [];
    }
  }

  function saveLocalNotesStore(notesArr) {
    try {
      localStorage.setItem('emmaus_local_notes', JSON.stringify(notesArr));
    } catch {}
  }

  async function loadPersonalNotes() {
    let remoteNotes = [];
    let remoteFavs = [];
    try {
      const res = await fetch('notes/my_notes.json', { cache: 'no-store' });
      if (res.ok) {
        const data = await res.json();
        remoteNotes = (data.notes || []).map((n) => ({ ...n, isLocal: false }));
        remoteFavs = data.favorites || [];
      }
    } catch {
      // Offline / file:// fallback: keep any local notes
    }
    const localNotes = loadSavedLocalNotes().map((n) => ({ ...n, isLocal: true }));
    state.personalNotes = [...localNotes, ...remoteNotes];
    state.personalFavorites = remoteFavs;
    updateNotesTabBadge();
  }

  async function loadPersonalHighlights() {
    try {
      const res = await fetch('notes/my_highlights.json', { cache: 'no-store' });
      if (res.ok) {
        const data = await res.json();
        state.personalHighlights = data.verses || [];
      }
    } catch {
      state.personalHighlights = [];
    }
    updateNotesTabBadge();
  }

  function getNotesForChapter(chapterId) {
    if (!chapterId) return [];
    return state.personalNotes
      .filter((n) => n.chapterId === chapterId)
      .sort((a, b) => (Number(a.verse) || 0) - (Number(b.verse) || 0));
  }

  function getNotesForVerse(chapterId, verseNum) {
    if (!chapterId || verseNum == null) return [];
    const target = Number(verseNum);
    return state.personalNotes.filter((n) => n.chapterId === chapterId && Number(n.verse) === target);
  }

  function getHighlightsForChapter(chapterId) {
    if (!chapterId) return [];
    return state.personalHighlights.filter((h) => h.chapterId === chapterId);
  }

  function getHighlightsForVerse(chapterId, verseNum) {
    if (!chapterId || verseNum == null) return [];
    const target = Number(verseNum);
    return state.personalHighlights.filter((h) => h.chapterId === chapterId && Number(h.verse) === target);
  }

  function updateNotesTabBadge() {
    const chNotes = getNotesForChapter(state.currentId).length;
    const chHls = getHighlightsForChapter(state.currentId).length;
    const badgeVal = chNotes > 0 ? String(chNotes) : chHls > 0 ? `${chHls}h` : '';
    const hasBadge = Boolean(badgeVal);

    if (dom.notesCount) {
      dom.notesCount.hidden = !hasBadge;
      dom.notesCount.textContent = badgeVal || '0';
    }
    if (dom.notesTopBadge) {
      dom.notesTopBadge.hidden = !hasBadge;
      dom.notesTopBadge.textContent = badgeVal || '0';
    }
    if (dom.pullTabBadge) {
      dom.pullTabBadge.hidden = !hasBadge;
      dom.pullTabBadge.textContent = badgeVal || '0';
    }
  }

  function linkifyNoteText(rawText = '') {
    const escaped = escapeHtml(rawText);
    const withUrls = escaped.replace(
      /(https?:\/\/[^\s<>"']+)/g,
      (url) => `<a href="${url}" target="_blank" rel="noopener noreferrer" style="color:var(--accent-gold);text-decoration:underline;text-underline-offset:2px;">${url}</a>`
    );
    return linkifyVerseRefsInHtml(withUrls);
  }

  function saveNewLocalNote(verseNum, text) {
    const trimmed = String(text || '').trim();
    if (!trimmed || !state.chapterData) return;
    const d = state.chapterData;
    const vNum = Math.max(1, parseInt(verseNum, 10) || 1);
    const nowStr = new Date().toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });

    if (state.editingNoteId) {
      const targetId = state.editingNoteId;
      const localOnly = loadSavedLocalNotes().map((n) =>
        n.id === targetId
          ? { ...n, verse: vNum, ref: `${d.book} ${d.chapter}:${vNum}`, text: trimmed, date: `${nowStr} (edited)` }
          : n
      );
      saveLocalNotesStore(localOnly);
      state.personalNotes = state.personalNotes.map((n) =>
        n.id === targetId
          ? { ...n, verse: vNum, ref: `${d.book} ${d.chapter}:${vNum}`, text: trimmed, date: `${nowStr} (edited)` }
          : n
      );
      state.editingNoteId = null;
      state.composerOpen = false;
      state.notesScope = 'chapter';
      state.focusedNoteVerse = vNum;
      updateNotesTabBadge();
      renderVerses();
      renderInspector();
      return;
    }

    const note = {
      id: `local_${state.currentId}_v${vNum}_${Date.now()}`,
      book: d.book,
      chapter: d.chapter,
      verse: vNum,
      chapterId: state.currentId,
      ref: `${d.book} ${d.chapter}:${vNum}`,
      version: d.translation || 'LXX/KJV',
      date: nowStr,
      text: trimmed,
      source: 'EMMAUS Local Note',
      isLocal: true
    };
    const localOnly = loadSavedLocalNotes();
    localOnly.unshift(note);
    saveLocalNotesStore(localOnly);
    state.personalNotes.unshift(note);
    state.composerOpen = false;
    state.notesScope = 'chapter';
    state.focusedNoteVerse = vNum;
    updateNotesTabBadge();
    renderVerses();
    renderInspector();
  }

  function startEditLocalNote(noteId) {
    const target = state.personalNotes.find((n) => n.id === noteId && n.isLocal);
    if (!target) return;
    if (target.chapterId !== state.currentId && hasChapterInCodex(target.chapterId)) {
      navigateToVerseBookmark({ chapterId: target.chapterId, verseNum: target.verse, pushHistory: true }).then(() => {
        state.activeTab = 'notes';
        state.notesScope = 'chapter';
        state.editingNoteId = noteId;
        state.composerOpen = true;
        state.composerVerse = Number(target.verse) || 1;
        renderInspector();
        const ta = $('#noteComposerText');
        if (ta) {
          ta.value = target.text || '';
          ta.focus();
        }
      });
      return;
    }
    state.editingNoteId = noteId;
    state.composerOpen = true;
    state.composerVerse = Number(target.verse) || 1;
    renderNotesTab();
    const ta = $('#noteComposerText');
    if (ta) {
      ta.value = target.text || '';
      ta.focus();
    }
  }

  function deleteLocalNote(noteId) {
    const localOnly = loadSavedLocalNotes().filter((n) => n.id !== noteId);
    saveLocalNotesStore(localOnly);
    state.personalNotes = state.personalNotes.filter((n) => n.id !== noteId);
    if (state.editingNoteId === noteId) {
      state.editingNoteId = null;
      state.composerOpen = false;
    }
    updateNotesTabBadge();
    renderVerses();
    renderInspector();
  }

  function exportPersonalNotesJson() {
    const payload = {
      owner: 'EMMAUS Study Archive',
      exported_at: new Date().toISOString(),
      total_notes: state.personalNotes.length,
      total_favorites: state.personalFavorites.length,
      total_highlighted_verses: state.personalHighlights.length,
      color_legend: BG_COLOR_META,
      notes: state.personalNotes.map(({ isLocal, ...rest }) => rest),
      favorites: state.personalFavorites,
      highlights: state.personalHighlights
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `emmaus_my_notes_backup_${new Date().toISOString().slice(0, 10)}.json`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function exportPersonalNotesMarkdown() {
    const lines = [
      `# EMMAUS — Personal Bible Study Notes`,
      `_Exported ${new Date().toISOString().slice(0, 10)} · ${state.personalNotes.length} notes_`,
      ''
    ];
    const byBook = new Map();
    for (const n of state.personalNotes) {
      const bk = n.book || 'General';
      if (!byBook.has(bk)) byBook.set(bk, []);
      byBook.get(bk).push(n);
    }
    for (const [bk, notes] of byBook.entries()) {
      lines.push(`## ${bk}`, '');
      notes
        .slice()
        .sort((a, b) => (Number(a.chapter) || 0) - (Number(b.chapter) || 0) || (Number(a.verse) || 0) - (Number(b.verse) || 0))
        .forEach((n) => {
          const meta = [n.version, n.date].filter(Boolean).join(' · ');
          lines.push(`### ${n.ref || `${bk} ${n.chapter}:${n.verse}`}${meta ? ` _(${meta})_` : ''}`);
          lines.push('');
          lines.push(String(n.text || '').trim());
          lines.push('');
        });
    }
    const blob = new Blob([lines.join('\n')], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `emmaus_study_notes_${new Date().toISOString().slice(0, 10)}.md`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function importPersonalNotesJsonText(rawText) {
    try {
      const parsed = JSON.parse(rawText);
      const incoming = Array.isArray(parsed) ? parsed : Array.isArray(parsed.notes) ? parsed.notes : [];
      if (!incoming.length) return { added: 0, error: 'No notes array found in JSON file.' };
      const existingIds = new Set(state.personalNotes.map((n) => n.id));
      const existingSigs = new Set(
        state.personalNotes.map((n) => `${n.chapterId || ''}:${n.verse || ''}:${(n.text || '').trim()}`)
      );
      const localOnly = loadSavedLocalNotes();
      let added = 0;
      for (const item of incoming) {
        const text = String(item.text || '').trim();
        if (!text) continue;
        const chId = item.chapterId || (item.book && item.chapter ? `${String(item.book).toLowerCase().replace(/\s+/g, '_')}_${item.chapter}` : '');
        const verse = Math.max(1, parseInt(item.verse, 10) || 1);
        const sig = `${chId}:${verse}:${text}`;
        if ((item.id && existingIds.has(item.id)) || existingSigs.has(sig)) continue;
        const note = {
          id: item.id || `local_${chId || 'note'}_v${verse}_${Date.now()}_${added}`,
          book: item.book || '',
          chapter: Number(item.chapter) || 1,
          verse,
          chapterId: chId,
          ref: item.ref || `${item.book || chId} ${item.chapter || 1}:${verse}`,
          version: item.version || 'LXX/KJV',
          date: item.date || new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }),
          text,
          source: item.source || 'EMMAUS Imported Note',
          isLocal: true
        };
        localOnly.unshift(note);
        state.personalNotes.unshift(note);
        existingIds.add(note.id);
        existingSigs.add(sig);
        added++;
      }
      if (added > 0) {
        saveLocalNotesStore(localOnly);
        updateNotesTabBadge();
        renderVerses();
        renderInspector();
      }
      return { added, error: '' };
    } catch (err) {
      return { added: 0, error: 'Invalid JSON file.' };
    }
  }

  const PICKER_SECTIONS = [
    { name: 'Torah (Law of Moses)', testament: 'OT', books: ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy'] },
    { name: 'Historical Books', testament: 'OT', books: ['Joshua', 'Judges', 'Ruth', '1 Samuel', '2 Samuel', '1 Kings', '2 Kings', '1 Chronicles', '2 Chronicles', 'Ezra', 'Nehemiah', 'Esther'] },
    { name: 'Poetry & Wisdom', testament: 'OT', books: ['Job', 'Psalm', 'Proverbs', 'Ecclesiastes', 'Song of Solomon'] },
    { name: 'Major Prophets', testament: 'OT', books: ['Isaiah', 'Jeremiah', 'Lamentations', 'Ezekiel', 'Daniel'] },
    { name: 'Minor Prophets', testament: 'OT', books: ['Hosea', 'Joel', 'Amos', 'Obadiah', 'Jonah', 'Micah', 'Nahum', 'Habakkuk', 'Zephaniah', 'Haggai', 'Zechariah', 'Malachi'] },
    { name: 'Gospels & Acts', testament: 'NT', books: ['Matthew', 'Mark', 'Luke', 'John', 'Acts'] },
    { name: 'Epistles', testament: 'NT', books: ['Romans', '1 Corinthians', '2 Corinthians', 'Galatians', 'Ephesians', 'Philippians', 'Colossians', '1 Thessalonians', '2 Thessalonians', '1 Timothy', '2 Timothy', 'Titus', 'Philemon', 'Hebrews', 'James', '1 Peter', '2 Peter', '1 John', '2 John', '3 John', 'Jude'] },
    { name: 'Revelation', testament: 'NT', books: ['Revelation'] },
    // Non-Canonical Second Temple & Apocrypha Historical Witnesses
    { name: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', books: ['Tobit', 'Judith', 'Wisdom of Solomon', 'Sirach', 'Baruch', 'Letter of Jeremiah', 'Psalm 151'] },
    { name: 'LXX Apocrypha · Additions & Histories', testament: 'ST', books: ['Prayer of Azariah', 'Susanna', 'Bel and the Dragon', '1 Esdras', 'Prayer of Manasseh', '1 Maccabees', '2 Maccabees', '3 Maccabees', '4 Maccabees', '2 Esdras'] },
    { name: 'Enochic & Calendar Witnesses', testament: 'ST', books: ['1 Enoch', 'Jubilees'] },
    { name: 'Additional Second Temple Witnesses', testament: 'ST', books: ['Psalms of Solomon', 'Testaments of the Twelve Patriarchs', 'Assumption of Moses', '2 Baruch'] }
  ];

  function getManifestById(id) {
    return state.manifest.find((m) => m.id === id) || null;
  }

  function getManifestByBook(bookName) {
    return state.manifest
      .filter((m) => getEntryBook(m) === bookName)
      .sort((a, b) => (a.chapter || 0) - (b.chapter || 0));
  }

  function updateCanonBadge() {
    if (dom.canonBadgeText) {
      const hasST = state.manifest.some((m) => m.testament === 'ST');
      dom.canonBadgeText.textContent = hasST ? '66 + 23 ST' : '66 Books';
    }
  }

  function updatePickerTrigger() {
    const entry = getManifestById(state.currentId);
    const label = entry
      ? entry.label
      : state.chapterData
      ? `${state.chapterData.book} ${state.chapterData.chapter}`
      : 'Select Chapter';

    if (dom.pickerTriggerLabel) dom.pickerTriggerLabel.textContent = label;

    if (dom.pickerTriggerLxx) {
      let lxxText = '';
      let isShifted = false;
      const isST = (entry?.testament || state.chapterData?.testament) === 'ST';
      if (isST) {
        lxxText = entry?.lxxLabel || '2T Witness';
      } else if (entry && entry.lxxLabel) {
        isShifted = Boolean(entry.lxxDiff);
        lxxText = isShifted ? `⇄ ${entry.lxxLabel}` : entry.lxxLabel;
      } else if (state.chapterData) {
        if (state.chapterData.testament === 'NT') {
          lxxText = 'GNT';
        } else {
          const lxxCh = state.chapterData.lxx_chapter ?? state.chapterData.chapter;
          isShifted = String(lxxCh) !== String(state.chapterData.chapter);
          lxxText = isShifted ? `⇄ LXX ${lxxCh}` : `LXX ${lxxCh}`;
        }
      }
      dom.pickerTriggerLxx.hidden = !lxxText;
      dom.pickerTriggerLxx.textContent = lxxText;
      dom.pickerTriggerLxx.classList.toggle('is-shifted', !isST && isShifted);
      dom.pickerTriggerLxx.classList.toggle('is-st', isST);
    }
  }

  function openBookPicker({ view = 'books', book = null } = {}) {
    state.pickerView = view;
    state.pickerBook = book || (state.chapterData ? state.chapterData.book : null);
    state.pickerSearch = '';
    state.pickerOnlyShifted = false;
    if (dom.pickerSearchInput) dom.pickerSearchInput.value = '';
    if (dom.bookPickerTrigger) dom.bookPickerTrigger.setAttribute('aria-expanded', 'true');
    renderCanonModal();
    openModal(dom.canonModal);
    if (dom.pickerSearchInput && window.innerWidth > 768) {
      setTimeout(() => dom.pickerSearchInput.focus(), 40);
    }
  }

  function closeBookPicker() {
    closeModal(dom.canonModal);
    if (dom.bookPickerTrigger) dom.bookPickerTrigger.setAttribute('aria-expanded', 'false');
  }

  function parsePickerQuickJump(rawQuery) {
    const q = String(rawQuery || '').trim();
    if (!q) return null;
    const parsedRef = parseVerseReference(q);
    if (parsedRef) {
      const direct = getManifestById(parsedRef.chapterId);
      if (direct) return { entry: direct, verseNum: q.includes(':') ? parsedRef.codexVerse : null };
    }
    const m = q.match(/^([1-4]?\s*[a-zA-Z]+(?:\s+[a-zA-Z]+){0,3})\s+(\d+)(?::(\d+))?$/);
    if (!m) return null;
    const bkPart = m[1].trim().toLowerCase().replace(/\./g, '');
    const chNum = parseInt(m[2], 10);
    const vNum = m[3] ? parseInt(m[3], 10) : null;
    const matchBook = ALL_BOOKS.find(
      (b) =>
        b.book.toLowerCase() === bkPart ||
        b.book.toLowerCase().startsWith(bkPart) ||
        BOOK_ALIASES[bkPart] === b.book
    );
    if (!matchBook) return null;
    const slug = `${matchBook.book.toLowerCase().replace(/\s+/g, '_')}_${chNum}`;
    const entry = getManifestById(slug);
    if (!entry) return null;
    return { entry, verseNum: vNum };
  }

  const DSS_VAULT_SECTIONS = [
    {
      name: 'Major Biblical Scrolls (MT ⇄ DSS ⇄ LXX)',
      items: [
        {
          siglum: '1QIsaᵃ',
          date: 'Cave 1 · ~125 BC',
          title: 'Great Isaiah Scroll — “He Shall See Light”',
          script: 'יִרְאֶה אוֹר יִשְׂבָּע (Isa 53:11)',
          summary: 'Complete 24-foot Isaiah scroll proving Isaiah 53 predates Christ by >125 years — and preserving the word “light” (אוֹר) matching LXX φῶς!',
          jumps: [{ id: 'isaiah_53', v: 11, label: 'Isaiah 53:11' }]
        },
        {
          siglum: '4QDeutʲ',
          date: 'Cave 4 · ~50 BC',
          title: 'Deuteronomy 32:8 — “Sons of God” Divine Council',
          script: 'לְמִסְפַּר בְּנֵי אֱלוֹהִים (Deut 32:8)',
          summary: 'Confirms the older Hebrew Vorlage behind LXX “angels of God” (over MT “sons of Israel”) — nations allotted at Babel until reclaimed at Pentecost!',
          jumps: [{ id: 'deuteronomy_32', v: 8, label: 'Deut 32:8' }, { id: 'acts_2', v: 5, label: 'Acts 2:5' }]
        },
        {
          siglum: '4QSamᵃ',
          date: 'Cave 4 · ~50 BC',
          title: 'Cave 4 Samuel — Nahash’s Missing Paragraph & Goliath’s Height',
          script: 'אַרְבַּע אַמּוֹת וָזָרֶת (1 Sam 17:4)',
          summary: 'Restores the lost opening paragraph explaining Nahash gouging out right eyes (1 Sam 11:1) and reads Goliath as 4 cubits & a span (~6’9”), matching LXX & Josephus!',
          jumps: [{ id: '1_samuel_11', v: 1, label: '1 Sam 11:1' }, { id: '1_samuel_17', v: 4, label: '1 Sam 17:4' }]
        },
        {
          siglum: '5/6ḤevPs',
          date: 'Nahal Hever · 1st c. AD',
          title: 'Psalm 22:16 — “They Pierced My Hands and Feet”',
          script: 'כארו ידי ורגלי (Ps 22:17)',
          summary: 'Reads verb “they pierced” (כארו) matching pre-Christian LXX ὤρυξαν, settling the medieval MT “like a lion” (כָּאֲרִי) debate!',
          jumps: [{ id: 'psalm_22', v: 16, label: 'Psalm 22:16' }]
        },
        {
          siglum: '11QPsᵃ (11Q5)',
          date: 'Cave 11 · ~50 AD',
          title: 'Great Psalms Scroll — Missing Nun-Verse & Hebrew Psalm 151',
          script: 'נֶאֱמָן אֱלוֹהִים בִּדְבָרָיו (Ps 145:13b)',
          summary: 'Restores the missing Hebrew nun-line in alphabetical Psalm 145 (matching LXX) AND rediscovered Psalm 151 in original Hebrew after 2,000 years!',
          jumps: [{ id: 'psalm_145', v: 13, label: 'Psalm 145:13' }, { id: 'psalm_151_1', v: 1, label: 'Psalm 151:1' }]
        },
        {
          siglum: '4QJerᵇ,ᵈ',
          date: 'Cave 4 · ~200 BC',
          title: 'Cave 4 Jeremiah — Solving Why LXX Jeremiah Is Shorter',
          script: 'Shorter Hebrew Edition · Nations Oracles at ch. 25',
          summary: 'Proves the Septuagint did NOT shorten or scramble Jeremiah — two distinct ancient Hebrew editions circulated side by side at Qumran!',
          jumps: [{ id: 'jeremiah_25', v: 11, label: 'Jeremiah 25:11' }]
        },
        {
          siglum: '4QDanᵃ,ᶜ',
          date: 'Cave 4 · ~125–100 BC',
          title: 'Cave 4 Daniel Scrolls — Pre-Christian Bilingual Witness',
          script: '4QDanᶜ (Dan 10–11) · 4QDanᵃ (Dan 2–11 Hebrew/Aramaic)',
          summary: 'Copies of Daniel written within decades of the Maccabean era, preserving the exact Hebrew/Aramaic language switch and Daniel 9–11 prophetic sequence long before Christ.',
          jumps: [{ id: 'daniel_9', v: 25, label: 'Daniel 9:25' }, { id: 'daniel_11', v: 31, label: 'Daniel 11:31' }]
        }
      ]
    },
    {
      name: 'Messianic & Apostolic Game-Changers',
      items: [
        {
          siglum: '4QMMT',
          date: 'Cave 4 · ~150 BC',
          title: 'Miqsat Ma’ase ha-Torah — “Works of the Law”',
          script: 'מִקְצָת מַעֲשֵׂי הַתּוֹרָה (4Q394–399)',
          summary: 'The ONLY pre-Pauline Hebrew text containing the literal phrase “works of the law” (ἔργα νόμου) — directly unlocking Galatians 2:16 & Romans 3:20!',
          jumps: [{ id: 'galatians_2', v: 16, label: 'Galatians 2:16' }, { id: 'romans_3', v: 20, label: 'Romans 3:20' }]
        },
        {
          siglum: '4Q521',
          date: 'Cave 4 · ~100 BC',
          title: 'Messianic Apocalypse — Messiah Raises the Dead',
          script: 'יְרַפֵּא חֲלָלִים וּמֵתִים יְחַיֶּה עֲנָוִים יְבַשֵּׂר',
          summary: 'Isaiah 61 never mentions raising the dead — 4Q521 DOES! Explains Jesus’ exact coded reply to John the Baptist in Matthew 11:5 & Luke 7:22.',
          jumps: [{ id: 'matthew_11', v: 5, label: 'Matthew 11:5' }, { id: 'luke_7', v: 22, label: 'Luke 7:22' }]
        },
        {
          siglum: '4Q246',
          date: 'Cave 4 · ~25 BC',
          title: 'Aramaic “Son of God” & “Son of the Most High” Scroll',
          script: 'בְּרֵהּ דִּי אֵל יִתְאֲמַר וּבַר עֶלְיוֹן יִקְרוֹנֵהּ',
          summary: 'Pre-Christian Aramaic scroll calling a coming royal ruler “Son of God” and “Son of the Most High” with an eternal kingdom — verbatim Gabriel’s words in Luke 1:32–35!',
          jumps: [{ id: 'luke_1', v: 32, label: 'Luke 1:32' }, { id: 'luke_1', v: 35, label: 'Luke 1:35' }]
        },
        {
          siglum: '11Q13',
          date: 'Cave 11 · ~100 BC',
          title: '11QMelchizedek — Heavenly Jubilee & 490-Year Atonement',
          script: 'מַלְכִּי־צֶדֶק · יוֹבֵל הָעֲשִׂירִי (10th Jubilee)',
          summary: 'Identifies Melchizedek as a heavenly divine deliverer proclaiming Isaiah 61 Jubilee atonement at the close of the 10th Jubilee (490 years = Daniel 9)!',
          jumps: [{ id: 'hebrews_7', v: 3, label: 'Hebrews 7:3' }, { id: 'psalm_82', v: 1, label: 'Psalm 82:1' }, { id: 'isaiah_61', v: 1, label: 'Isaiah 61:1' }]
        },
        {
          siglum: '4Q174 & 4Q175',
          date: 'Cave 4 · ~50 BC',
          title: 'Florilegium & Testimonia — Qumran Messianic Proof-Texts',
          script: '2 Sam 7:14 + Ps 2:1 + Amos 9:11 + Deut 18:18 + Num 24:17',
          summary: 'Pre-Christian Qumran “cheat-sheets” chaining together the exact same Messianic verses the Apostles quote in Hebrews 1:5 & Acts 15:16!',
          jumps: [{ id: '2_samuel_7', v: 14, label: '2 Sam 7:14' }, { id: 'hebrews_1', v: 5, label: 'Hebrews 1:5' }]
        },
        {
          siglum: '1QpHab',
          date: 'Cave 1 · ~50 BC',
          title: 'Habakkuk Pesher — “This Is That” & Faithfulness',
          script: 'פִּשְׁרוֹ (pishro — “its interpretation”) · בֶּאֱמוּנָתוֹ',
          summary: 'Reveals Qumran’s prophetic pesher method on Habakkuk 2:4 (“the righteous shall live by faith”) — illuminating Paul’s gospel manifesto in Romans 1:17!',
          jumps: [{ id: 'habakkuk_2', v: 4, label: 'Habakkuk 2:4' }, { id: 'romans_1', v: 17, label: 'Romans 1:17' }]
        },
        {
          siglum: '1QS & 1QM',
          date: 'Cave 1 · ~100 BC',
          title: 'Community Rule & War Scroll — Sons of Light vs. Beliar',
          script: 'בְּנֵי אוֹר / בְּנֵי חוֹשֶׁךְ · בְּלִיַּעַל (Beliar)',
          summary: 'Unlocks why John 1:5 and 2 Corinthians 6:14–16 suddenly speak of “Light vs. Darkness,” “Christ vs. Beliar,” and a living Temple of God!',
          jumps: [{ id: '2_corinthians_6', v: 15, label: '2 Cor 6:15' }, { id: 'john_1', v: 5, label: 'John 1:5' }]
        },
        {
          siglum: 'CD (Damascus Document)',
          date: 'Cave 4 (4Q266–273) & Genizah · ~100 BC',
          title: 'Damascus Document — Jannes Opposing Moses & The New Covenant',
          script: 'יחנה ואת אחיהו (CD 5:18) · בְּרִית הַחֲדָשָׁה (New Covenant)',
          summary: 'Earliest surviving pre-Christian witness naming Jannes and his brother opposing Moses (CD 5:17–19 → 2 Tim 3:8) and quoting Jeremiah’s New Covenant & Amos’s Star of Jacob!',
          jumps: [{ id: '2_timothy_3', v: 8, label: '2 Tim 3:8' }, { id: 'acts_15', v: 16, label: 'Acts 15:16' }]
        }
      ]
    },
    {
      name: 'Full Qumran Cave Books Readable Inside EMMAUS',
      items: [
        {
          siglum: '4Q201–212',
          date: '11 Aramaic MSS · Cave 4',
          title: '1 Enoch — Watchers, Mount Hermon & Sheol’s Chambers',
          script: 'Aramaic Book of the Watchers & Book of Dreams',
          summary: 'Read all 108 Public Domain chapters directly inside EMMAUS — including the Mount Hermon oath (ch. 6), Demon origins (ch. 15), and Sheol map (ch. 22)!',
          jumps: [{ id: '1_enoch_22', v: 7, label: '1 Enoch 22:7' }, { id: '1_enoch_6', v: 6, label: '1 Enoch 6:6' }]
        },
        {
          siglum: '4Q216–224',
          date: '14+ Hebrew MSS · Caves 1–4',
          title: 'Book of Jubilees — Mastema, 364-Day Calendar & 22 Works',
          script: 'Original Hebrew fragments across 5 Qumran caves',
          summary: 'Read all 50 Public Domain chapters inside EMMAUS — unlocking Mastema/Satan’s 9/10 Abyss binding (ch. 10) and Qumran Sabbath fencing (ch. 50)!',
          jumps: [{ id: 'jubilees_10', v: 11, label: 'Jubilees 10:11' }, { id: 'jubilees_2', v: 23, label: 'Jubilees 2:23' }]
        }
      ]
    }
  ];

  function findDssVaultItem(siglumKey = '') {
    const k = String(siglumKey || '').toLowerCase();
    if (!k) return null;
    for (const sec of DSS_VAULT_SECTIONS) {
      for (const it of sec.items) {
        const norm = normalizeDssSiglumKey(it.siglum.split(/[\s(]/)[0]);
        if (norm && norm === k) return it;
      }
    }
    return null;
  }

  /* ------------------------------------------------------------------------
     6c. MASORETIC (KJV) + POINTED HEBREW PARALLEL & OMITTED-IN-LXX FALLBACK
     ------------------------------------------------------------------------ */
  function getBookSlugFromChapterId(chapterId = '') {
    return String(chapterId).replace(/_\d+$/, '');
  }

  function fetchOmittedMap() {
    if (state.omittedMap) return Promise.resolve(state.omittedMap);
    if (!state.omittedFetch) {
      state.omittedFetch = fetch('mt/omitted.json', { cache: 'no-cache' })
        .then((res) => (res.ok ? res.json() : {}))
        .catch(() => ({}))
        .then((d) => {
          state.omittedMap = d || {};
          state.omittedFetch = null;
          return state.omittedMap;
        });
    }
    return state.omittedFetch;
  }

  function formatKjvText(str = '') {
    return escapeHtml(str).replace(/\[([^\]]+)\]/g, '<em>$1</em>');
  }

  function fetchMtBook(slug) {
    if (!slug) return Promise.resolve(null);
    if (Object.prototype.hasOwnProperty.call(state.mtBookCache, slug)) {
      return Promise.resolve(state.mtBookCache[slug]);
    }
    if (!state.mtBookFetches[slug]) {
      state.mtBookFetches[slug] = fetch(`mt/${slug}.json`, { cache: 'no-cache' })
        .then((res) => (res.ok ? res.json() : null))
        .catch(() => null)
        .then((d) => {
          state.mtBookCache[slug] = d && (d.k || d.h) ? d : null;
          delete state.mtBookFetches[slug];
          return state.mtBookCache[slug];
        });
    }
    return state.mtBookFetches[slug];
  }

  function getMtEntryFromBook(bookData, chKey, verseNum) {
    if (!bookData) return null;
    const vKey = String(verseNum);
    const k = bookData.k && bookData.k[chKey] ? bookData.k[chKey][vKey] || '' : '';
    const h = bookData.h && bookData.h[chKey] ? bookData.h[chKey][vKey] || '' : '';
    const r = bookData.r && bookData.r[chKey] ? bookData.r[chKey][vKey] || '' : '';
    if (!k && !h) return null;
    return { k, h, r };
  }

  function getMtEntry(chapterId, verseNum) {
    const slug = getBookSlugFromChapterId(chapterId);
    const m = String(chapterId).match(/_(\d+)$/);
    if (!slug || !m) return null;
    return getMtEntryFromBook(state.mtBookCache[slug], m[1], verseNum);
  }

  function updateMtToggleUI() {
    if (!dom.mtParallelToggle) return;
    const isOT = state.chapterData && state.chapterData.testament === 'OT';
    dom.mtParallelToggle.hidden = !isOT;
    if (!isOT) return;
    const mode = state.mtMode || 'off';
    dom.mtParallelToggle.classList.toggle('is-active', mode !== 'off');
    dom.mtParallelToggle.classList.toggle('is-both', mode === 'both');
    if (dom.mtParallelLabel) {
      dom.mtParallelLabel.textContent =
        mode === 'both' ? 'LXX + MT + עב' : mode === 'kjv' ? 'LXX + MT/KJV' : 'MT Parallel: Off';
    }
  }

  async function cycleMtMode() {
    if (!state.chapterData || state.chapterData.testament !== 'OT') return;
    const order = ['off', 'kjv', 'both'];
    const idx = order.indexOf(state.mtMode);
    state.mtMode = order[(idx + 1) % order.length];
    try {
      localStorage.setItem('emmaus_mt_mode', state.mtMode);
    } catch {}
    updateMtToggleUI();
    if (state.mtMode !== 'off') {
      const slug = getBookSlugFromChapterId(state.currentId);
      if (slug && !state.mtBookCache[slug]) {
        await fetchMtBook(slug);
      }
    }
    renderVerses();
  }

  function renderDssVaultHtml(ql = '') {
    const sections = DSS_VAULT_SECTIONS.map((sec) => {
      const matched = sec.items.filter((it) => {
        if (!ql) return true;
        const hay = `${it.siglum} ${it.date} ${it.title} ${it.script} ${it.summary} ${it.jumps.map((j) => j.label).join(' ')} qumran dead sea dss`.toLowerCase();
        return hay.includes(ql);
      });
      if (!matched.length) return '';
      const cards = matched
        .map(
          (it) => `
          <article class="dss-vault-card">
            <div class="dss-vault-head">
              <span class="dss-siglum-badge">⛨ ${escapeHtml(it.siglum)}</span>
              <span class="dss-date-tag">${escapeHtml(it.date)}</span>
            </div>
            <div class="dss-vault-title">${escapeHtml(it.title)}</div>
            <div class="dss-vault-script">${escapeHtml(it.script)}</div>
            <p class="dss-vault-summary">${escapeHtml(it.summary)}</p>
            <div class="dss-jump-row">
              ${it.jumps
                .map(
                  (j) =>
                    `<button type="button" class="dss-jump-chip" data-canon-jump="${escapeHtml(j.id)}" data-canon-verse="${j.v}">${escapeHtml(j.label)} →</button>`
                )
                .join('')}
            </div>
          </article>
        `
        )
        .join('');
      return `
        <section>
          <h3 class="canon-section-title" style="color:var(--accent-dss);">${escapeHtml(sec.name)}</h3>
          <div class="dss-vault-grid">${cards}</div>
        </section>
      `;
    })
      .filter(Boolean)
      .join('');
    return sections;
  }

  function normalizeDssWitness(raw) {
    if (!raw) return null;
    if (typeof raw === 'string') return { scroll: 'Qumran Scroll', date: 'Dead Sea Scrolls', text: raw };
    if (typeof raw === 'object' && raw.text) {
      return {
        scroll: raw.scroll || 'Qumran Scroll',
        date: raw.date || 'Dead Sea Scrolls',
        text: raw.text
      };
    }
    return null;
  }

  function renderCanonModal() {
    const noteChSet = new Set(state.personalNotes.map((n) => n.chapterId));
    const noteBookSet = new Set(state.personalNotes.map((n) => n.book));
    const curBook = state.chapterData ? state.chapterData.book : null;
    const isChaptersView = state.pickerView === 'chapters' && state.pickerBook;

    if (dom.pickerBackBtn) dom.pickerBackBtn.hidden = !isChaptersView;
    if (dom.pickerFilterBar) dom.pickerFilterBar.hidden = isChaptersView;

    if (isChaptersView) {
      const bookMeta = ALL_BOOKS.find((b) => b.book === state.pickerBook);
      const chList = getManifestByBook(state.pickerBook);
      const shiftedCount = chList.filter((c) => c.lxxDiff).length;
      const lxxAltBook = chList.find((c) => c.lxxBook)?.lxxBook || '';
      const bkTest = bookMeta?.testament || chList[0]?.testament || 'OT';
      const isOT = bkTest === 'OT';
      const isST = bkTest === 'ST';

      if (dom.pickerKicker) {
        dom.pickerKicker.textContent = isST
          ? `✦ Second Temple / Apocrypha Witness (Non-Canonical) · ${bookMeta?.sourceTag || 'Public Domain'}`
          : isOT
          ? `Old Testament · Brenton LXX${lxxAltBook ? ` (${lxxAltBook})` : ''}`
          : 'New Testament · KJV / GNT';
      }
      $('#canonModalTitle').textContent = state.pickerBook;
      dom.canonProgressLine.innerHTML = isST
        ? `<strong>${chList.length}</strong> chapters · Historical Second Temple / Apocrypha witness (${escapeHtml(bookMeta?.sourceTag || 'Public Domain')}) — separate from the 66-book Canon`
        : isOT
        ? `<strong>${chList.length}</strong> chapters · ${
            shiftedCount
              ? `<strong>${shiftedCount}</strong> chapters shift in LXX numbering (highlighted in gold)`
              : 'All chapter numbers align 1:1 with Brenton LXX'
          }`
        : `<strong>${chList.length}</strong> chapters · New Testament Apostolic Witness (GNT)`;

      if (dom.pickerSearchInput) {
        dom.pickerSearchInput.placeholder = `Filter chapter # in ${state.pickerBook} or type any book + chapter…`;
      }

      const q = (state.pickerSearch || '').trim();
      const quickJump = parsePickerQuickJump(q);
      let visibleChs = chList;
      if (state.pickerOnlyShifted && shiftedCount > 0) {
        visibleChs = visibleChs.filter((c) => c.lxxDiff);
      }
      if (q && !quickJump) {
        const ql = q.toLowerCase();
        visibleChs = visibleChs.filter(
          (c) => String(c.chapter).includes(ql) || String(c.lxxLabel || '').toLowerCase().includes(ql)
        );
      }

      const quickHtml = quickJump
        ? `<button type="button" class="picker-quick-jump" data-canon-jump="${escapeHtml(quickJump.entry.id)}" ${
            quickJump.verseNum ? `data-canon-verse="${quickJump.verseNum}"` : ''
          }><span>Jump straight to <strong>${escapeHtml(quickJump.entry.label)}${
            quickJump.verseNum ? `:${quickJump.verseNum}` : ''
          }</strong></span><span style="font-family:var(--font-mono);font-size:0.88em;color:var(--accent-gold);">${escapeHtml(
            quickJump.entry.lxxLabel || ''
          )} ↵</span></button>`
        : '';

      const shiftToggleHtml =
        shiftedCount > 0
          ? `<button type="button" class="picker-shift-toggle ${state.pickerOnlyShifted ? 'active' : ''}" data-toggle-shifted="1">${
              state.pickerOnlyShifted ? `Showing ${shiftedCount} LXX-Shifted ✓` : `Highlight / Filter LXX-Shifted (${shiftedCount})`
            }</button>`
          : '';

      const tilesHtml = visibleChs
        .map((c) => {
          const isCur = state.currentId === c.id;
          const hasNote = noteChSet.has(c.id);
          const lxxSub = c.testament === 'ST'
            ? c.lxxLabel || '2T Witness'
            : c.testament === 'OT'
            ? c.lxxDiff
              ? `⇄ ${c.lxxLabel}`
              : c.lxxLabel || `LXX ${c.chapter}`
            : 'GNT';
          const cls = ['picker-ch-tile', c.lxxDiff ? 'is-shifted' : '', c.testament === 'ST' ? 'is-st' : '', isCur ? 'is-current' : '']
            .filter(Boolean)
            .join(' ');
          const tip = `${c.label} (${c.lxxLabel || ''})${hasNote ? ' · Has personal notes' : ''}`;
          return `
            <button type="button" class="${cls}" data-canon-jump="${escapeHtml(c.id)}" title="${escapeHtml(tip)}">
              ${hasNote ? '<span class="picker-ch-note-dot" aria-hidden="true"></span>' : ''}
              <span class="picker-ch-num">${c.chapter}</span>
              <span class="picker-ch-lxx">${escapeHtml(lxxSub)}</span>
            </button>
          `;
        })
        .join('');

      const stChBanner = isST
        ? `<div class="st-witness-banner"><strong>✦ Non-Canonical Second Temple Witness:</strong> Included for historical background, Septuagint Greek vocabulary, and Apostolic echoes — distinct from the 66-book inspired Canon.</div>`
        : '';

      dom.canonBody.innerHTML = `
        ${quickHtml}
        ${stChBanner}
        <div class="picker-chapters-bar">
          <div class="picker-chapters-note">
            Tap any chapter to open${!isST ? ' · <span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--accent-emerald);vertical-align:middle;margin:0 3px;"></span> = your study notes' : ''}
          </div>
          ${shiftToggleHtml}
        </div>
        <div class="picker-chapters-grid">${tilesHtml || '<div style="color:var(--ink-muted);font-size:13px;">No matching chapters.</div>'}</div>
      `;
      return;
    }

    // STAGE 1: 2D BOOK SELECTOR GRID
    const canonChCount = state.manifest.filter((m) => m.testament !== 'ST').length;
    const stChCount = state.manifest.filter((m) => m.testament === 'ST').length;
    if (dom.pickerKicker) {
      dom.pickerKicker.textContent = stChCount
        ? '2D Book → Chapter Navigator · 66 Canon + 23 Second Temple Witnesses'
        : '2D Book → Chapter Navigator · 66 Books';
    }
    $('#canonModalTitle').textContent =
      state.canonFilter === 'DSS'
        ? 'Dead Sea Scrolls · Qumran Vault'
        : state.canonFilter === 'ST'
        ? 'Second Temple & Apocrypha'
        : 'Select a Book';
    dom.canonProgressLine.innerHTML =
      state.canonFilter === 'DSS'
        ? '<strong>15</strong> landmark Qumran scroll discoveries wired directly into the Decoder pipeline · 100% copyright-clean original synthesis &amp; ancient Hebrew/Aramaic excerpts'
        : stChCount
        ? `<strong>${canonChCount.toLocaleString()}</strong> canonical chapters + <strong>${stChCount.toLocaleString()}</strong> non-canonical Second Temple witness chapters decoded`
        : `<strong>${state.manifest.length.toLocaleString()}</strong> chapters decoded · Tap a book to expand its aligned MT ⇄ LXX chapter grid`;

    if (dom.pickerSearchInput) {
      dom.pickerSearchInput.placeholder =
        state.canonFilter === 'DSS'
          ? 'Search scroll siglum or topic (e.g. 4QMMT, 4Q521, 11Q13, Melchizedek, Isaiah 53)…'
          : 'Filter book, scroll, or jump (e.g. Ps 23, 4Q521, 1 Enoch 22, Rev 11)…';
    }

    document.querySelectorAll('[data-canon-filter]').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.canonFilter === state.canonFilter);
    });

    if (dom.pickerCurrentBookBtn) {
      if (curBook) {
        dom.pickerCurrentBookBtn.hidden = false;
        dom.pickerCurrentBookBtn.textContent = `${curBook} Chapters →`;
      } else {
        dom.pickerCurrentBookBtn.hidden = true;
      }
    }

    const q = (state.pickerSearch || '').trim();
    const ql = q.toLowerCase();
    const quickJump = parsePickerQuickJump(q);

    if (state.canonFilter === 'DSS') {
      const vaultHtml = renderDssVaultHtml(ql);
      const dssBanner = `<div class="dss-witness-banner"><strong>⛨ Dead Sea Scrolls · Qumran Witness Vault (250 BC – AD 68):</strong> Tap any verse pill below to jump straight to the exact Scripture chapter, inspect the terracotta <strong>DSS · Qumran Scroll</strong> node inside the Decoder pipeline, and open its Tri-Witness Study Exhibit (MT ⇄ DSS ⇄ LXX ⇄ NT).</div>`;
      dom.canonBody.innerHTML =
        dssBanner +
        (vaultHtml || '<div style="color:var(--ink-muted);font-size:13px;padding:12px 0;">No Dead Sea Scrolls match that search.</div>');
      return;
    }

    const quickHtml = quickJump
      ? `<button type="button" class="picker-quick-jump" data-canon-jump="${escapeHtml(quickJump.entry.id)}" ${
          quickJump.verseNum ? `data-canon-verse="${quickJump.verseNum}"` : ''
        }><span>Jump straight to <strong>${escapeHtml(quickJump.entry.label)}${
          quickJump.verseNum ? `:${quickJump.verseNum}` : ''
        }</strong></span><span style="font-family:var(--font-mono);font-size:0.88em;color:var(--accent-gold);">${escapeHtml(
          quickJump.entry.lxxLabel || ''
        )} ↵</span></button>`
      : '';

    let stBannerEmitted = false;
    const sectionsHtml = PICKER_SECTIONS.filter((sec) => {
      if (state.canonFilter === 'OT') return sec.testament === 'OT';
      if (state.canonFilter === 'NT') return sec.testament === 'NT';
      if (state.canonFilter === 'ST') return sec.testament === 'ST';
      return true;
    })
      .map((sec) => {
        const isSTSec = sec.testament === 'ST';
        const tiles = sec.books
          .filter((bName) => !ql || bName.toLowerCase().includes(ql) || (BOOK_ALIASES[ql] === bName))
          .map((bName) => {
            const chs = getManifestByBook(bName);
            if (isSTSec && !chs.length) return '';
            const meta = ALL_BOOKS.find((b) => b.book === bName);
            const chCount = chs.length || meta?.chapters || 0;
            const shifted = chs.filter((c) => c.lxxDiff).length;
            const lxxAlt = chs.find((c) => c.lxxBook)?.lxxBook || '';
            const isCur = curBook === bName;
            const hasNotes = noteBookSet.has(bName);
            return `
              <button type="button" class="picker-book-tile ${isSTSec ? 'is-st' : ''} ${isCur ? 'is-current' : ''}" data-pick-book="${escapeHtml(bName)}" title="Open ${escapeHtml(bName)} chapters (${chCount})">
                <div>
                  <div class="picker-book-name">${escapeHtml(bName)}</div>
                  ${lxxAlt ? `<div class="picker-book-lxx-alt">LXX: ${escapeHtml(lxxAlt)}</div>` : isSTSec && meta?.sourceTag ? `<div class="picker-book-lxx-alt" style="color:var(--accent-purple);">${escapeHtml(meta.sourceTag)}</div>` : ''}
                </div>
                <div class="picker-book-meta">
                  <span>${chCount} ch</span>
                  <span>${shifted ? '<span class="picker-shift-tag" title="Has shifted LXX chapter numbering">⇄ LXX</span>' : isSTSec ? '<span style="color:var(--accent-purple);font-weight:700;">✦ 2T</span>' : ''}${
                    hasNotes ? ' <span style="color:var(--accent-emerald);" title="Contains personal notes">●</span>' : ''
                  }</span>
                </div>
              </button>
            `;
          })
          .join('');
        if (!tiles) return '';
        let bannerHtml = '';
        if (isSTSec && !stBannerEmitted) {
          stBannerEmitted = true;
          bannerHtml = `<div class="st-witness-banner"><strong>✦ Second Temple &amp; Apocrypha (Non-Canonical Historical Witnesses · 100% Public Domain):</strong> Preserved alongside the 66-book inspired Canon to illuminate Septuagint Greek idioms, Jewish intertestamental history, and direct Apostolic echoes (Brenton 1851 LXX · WEB 2 Esdras · R. H. Charles · ANF 1885).</div>`;
        }
        return `
          ${bannerHtml}
          <section>
            <h3 class="canon-section-title" ${isSTSec ? 'style="color:var(--accent-purple);"' : ''}>${escapeHtml(sec.name)}</h3>
            <div class="picker-books-grid">${tiles}</div>
          </section>
        `;
      })
      .filter(Boolean)
      .join('');

    const dssSearchHtml =
      ql && state.canonFilter === 'all' && /4q|1q|11q|5\/6|qumran|dead sea|dss|mmt|melchizedek|pesher|beliar|florilegium|testimonia/i.test(ql)
        ? renderDssVaultHtml(ql)
        : '';

    dom.canonBody.innerHTML =
      quickHtml +
      sectionsHtml +
      dssSearchHtml +
      (!sectionsHtml && !dssSearchHtml ? '<div style="color:var(--ink-muted);font-size:13px;padding:12px 0;">No books or Dead Sea Scrolls match that filter.</div>' : '');
  }

  function populateChapterSelector() {
    updateCanonBadge();
    updatePickerTrigger();
  }

  /* ------------------------------------------------------------------------
     6c. RIGHT PULL-SCREEN DRAWER (Mobile Slide-Over + Desktop Collapsible)
     ------------------------------------------------------------------------ */
  function isDrawerOverlayMode() {
    return window.innerWidth <= 960;
  }

  function syncDrawerUI() {
    const overlay = isDrawerOverlayMode();
    if (overlay) {
      document.body.classList.remove('desktop-drawer-collapsed');
      document.body.classList.toggle('drawer-open', Boolean(state.drawerOpen));
      if (dom.drawerPullTab) dom.drawerPullTab.setAttribute('aria-expanded', String(Boolean(state.drawerOpen)));
      if (dom.closeDrawerBtn) {
        dom.closeDrawerBtn.textContent = '✕';
        dom.closeDrawerBtn.title = 'Close Notes & Decoder panel (Esc)';
      }
    } else {
      document.body.classList.remove('drawer-open');
      state.drawerOpen = false;
      document.body.classList.toggle('desktop-drawer-collapsed', Boolean(state.desktopDrawerCollapsed));
      if (dom.drawerPullTab) dom.drawerPullTab.setAttribute('aria-expanded', String(!state.desktopDrawerCollapsed));
      if (dom.closeDrawerBtn) {
        dom.closeDrawerBtn.textContent = '⇥';
        dom.closeDrawerBtn.title = 'Tuck right panel away for wide Scripture view (Shortcut: N)';
      }
    }
  }

  function openInspectorDrawer({ tab = null } = {}) {
    if (tab) {
      state.activeTab = tab;
      renderInspector();
    }
    if (isDrawerOverlayMode()) {
      state.drawerOpen = true;
    } else {
      state.desktopDrawerCollapsed = false;
      localStorage.setItem('emmaus_drawer_collapsed', '0');
    }
    syncDrawerUI();
  }

  function closeInspectorDrawer() {
    if (isDrawerOverlayMode()) {
      state.drawerOpen = false;
    } else {
      state.desktopDrawerCollapsed = true;
      localStorage.setItem('emmaus_drawer_collapsed', '1');
    }
    syncDrawerUI();
  }

  function toggleInspectorDrawer(preferredTab = null) {
    const isCurrentlyOpen = isDrawerOverlayMode() ? state.drawerOpen : !state.desktopDrawerCollapsed;
    if (isCurrentlyOpen && (!preferredTab || state.activeTab === preferredTab)) {
      closeInspectorDrawer();
    } else {
      openInspectorDrawer({ tab: preferredTab });
    }
  }

  async function loadChapter(id) {
    state.currentId = id;
    updatePickerTrigger();

    let data = state.cache[id];
    if (!data) {
      const entry = state.manifest.find((m) => m.id === id);
      if (entry && entry.file) {
        try {
          const res = await fetch(entry.file, { cache: 'no-store' });
          if (!res.ok) throw new Error('Chapter fetch failed');
          data = await res.json();
        } catch {
          data = EMBEDDED_CHAPTERS[id];
        }
      } else {
        data = EMBEDDED_CHAPTERS[id];
      }
      if (data) state.cache[id] = data;
    }

    if (!data) return;
    applyChapterData(data);
  }

  function normalizeHighlightType(rawType, tag = '') {
    if (rawType && CATEGORY_META[rawType]) return rawType;
    const t = `${rawType || ''} ${tag || ''}`.toLowerCase();
    if (/second|enoch|wisdom|sirach|macc|qumran|targum|temple|josephus|intertest/.test(t)) return 'second_temple';
    if (/clock|typol|prophe|messia|shadow|resurrect|day|feast|calendar|millen|third|temple/.test(t)) return 'typology_clock';
    if (/covenant|legal|charter|graft|israel|law|justice|blood|personal|hebrews_9|politeia|mercy|faith|oath/.test(t)) return 'legal_covenant';
    return 'lxx_bridge';
  }

  function applyChapterData(data) {
    state.chapterData = data;
    state.activeFilter = 'all';

    // Flatten signals in narrative verse order & index concise LXX glosses sequentially
    const flat = [];
    const glossMap = {};
    let glossCounter = 0;
    (data.verses || []).forEach((v) => {
      (v.highlights || []).forEach((hl, idx) => {
        hl.type = normalizeHighlightType(hl.type, hl.tag);
        flat.push({
          uid: `v${v.verse}_h${idx}`,
          verseNum: v.verse,
          lxxVerse: v.lxx_verse || v.verse,
          hl
        });
      });
      (v.glosses || []).forEach((g, idx) => {
        glossCounter += 1;
        const gid = `v${v.verse}_g${idx}`;
        glossMap[gid] = {
          id: gid,
          num: glossCounter,
          verseNum: v.verse,
          gloss: g
        };
      });
    });
    state.flatSignals = flat;
    state.glossMap = glossMap;
    state.decoderView = 'signals';
    state.popupColorFilter = 'all';
    state.focusedGlossId = null;
    state.focusedPopupUid = null;
    hideTooltip(true);
    hideGlossPopover(true);
    hideVerseRefPopover(true);
    state.selectedUid = flat.length ? flat[0].uid : null;

    // Pick first matching clock for this chapter if any
    const firstClockSignal = flat.find((s) => s.hl.clock);
    if (firstClockSignal) state.selectedClockId = firstClockSignal.hl.clock;

    // Show/hide dynamic Exhibits tab based on whether this chapter includes exhibits
    const exhibits = getChapterExhibits();
    if (exhibits.length > 0) {
      dom.exhibitsTabBtn.hidden = false;
      dom.exhibitsCount.textContent = String(exhibits.length);
    } else {
      dom.exhibitsTabBtn.hidden = true;
      if (state.activeTab === 'exhibits') state.activeTab = 'decoder';
    }

    state.focusedNoteVerse = null;
    state.composerOpen = false;
    state.editingNoteId = null;
    updateNotesTabBadge();

    renderChapterMasthead();
    renderChapterPagers();
    renderFilterStrip();
    renderVerses();
    renderInspector();
    updateStepper();

    // Auto-fetch omitted-in-LXX fallback text or OT MT/KJV + Hebrew parallel book if active
    const cid = state.currentId;
    const hasOmitted = (data.verses || []).some((v) => String(v.text || '').includes('[Omitted in the Septuagint]'));
    if (hasOmitted && !state.omittedMap) {
      fetchOmittedMap().then(() => {
        if (state.currentId === cid) renderVerses();
      });
    }
    if (data.testament === 'OT' && state.mtMode !== 'off') {
      const slug = getBookSlugFromChapterId(cid);
      if (slug && !Object.prototype.hasOwnProperty.call(state.mtBookCache, slug)) {
        fetchMtBook(slug).then(() => {
          if (state.currentId === cid) renderVerses();
        });
      }
    }
  }

  /* ------------------------------------------------------------------------
     7. RENDERING — LEFT CODEX CANVAS
     ------------------------------------------------------------------------ */
  function renderChapterMasthead() {
    const d = state.chapterData;
    const isNT = d.testament === 'NT';
    const isST = d.testament === 'ST';
    const totalVerses = (d.verses || []).length;
    const totalSignals = state.flatSignals.length;
    const lxxCh = d.lxx_chapter ?? d.chapter;
    const entry = getManifestById(state.currentId);
    const lxxBookPrefix = entry?.lxxBook ? `${entry.lxxBook} · ` : '';

    dom.metaTranslation.textContent = d.translation || (isST ? 'Second Temple Witness (PD)' : isNT ? 'NT' : 'OT');
    dom.metaMapping.classList.toggle('is-st', isST);
    dom.metaMapping.textContent = isST
      ? `✦ ${d.st_category || 'SECOND TEMPLE WITNESS'} · NON-CANONICAL`
      : isNT
      ? `NT DECODER KEY · GNT`
      : String(lxxCh) !== String(d.chapter)
      ? `${lxxBookPrefix}MT ${d.chapter} ⇄ LXX ${lxxCh}`
      : `${lxxBookPrefix}MT ${d.chapter} = LXX ${lxxCh}`;
    const lxxVerseNums = !isST && !isNT && chapterUsesLxxVerseNumbers(d.book, d.chapter);
    if (lxxVerseNums) dom.metaMapping.textContent += ' · LXX verse numbers';
    dom.metaMapping.title = lxxVerseNums
      ? 'Verses here are numbered as in Brenton’s Septuagint; the small “Eng.” number under a verse number gives its English (KJV) verse.'
      : '';
    updateMtToggleUI();
    updatePickerTrigger();

    const titleSuffix = d.chapter_subtitle ? ` — ${d.chapter_subtitle}` : '';
    dom.chapterTitle.textContent = `${d.book} ${d.chapter}${titleSuffix}`;
    document.title = `${d.book} ${d.chapter} — EMMAUS`;
    dom.densityBadge.innerHTML = `<strong>${totalSignals}</strong> High-Signal Decodes · ${totalVerses} Verses`;
    dom.chapterSummary.innerHTML = formatInlineMarkdown(d.chapter_summary || '');

    dom.lxxNoteBar.classList.toggle('is-st', isST);
    if (d.lxx_structural_note || isST) {
      dom.lxxNoteBar.hidden = false;
      const prefix = isST
        ? '✦ Non-Canonical Second Temple Witness:'
        : isNT
        ? 'Apostolic Key:'
        : 'MT ⇄ LXX Alignment:';
      const noteText =
        d.lxx_structural_note ||
        'Preserved as a Public Domain intertestamental witness for Septuagint vocabulary and Apostolic background — distinct from the 66-book inspired Canon.';
      dom.lxxNoteBar.innerHTML = `<strong>${prefix}</strong> ${formatInlineMarkdown(noteText)}`;
    } else {
      dom.lxxNoteBar.hidden = true;
    }
  }

  function getEntryBook(item) {
    if (!item) return '';
    return item.book || String(item.label || '').replace(/\s+\d+$/, '').trim();
  }

  function getEntryMeta(item) {
    if (!item) return '';
    if (item.testament === 'ST') return `✦ 2T · ${item.lxxLabel || 'Non-Canonical'}`;
    if (item.testament === 'NT') return 'NT · KJV';
    if (item.lxxLabel) {
      if (item.chapter && item.lxxLabel !== `LXX ${item.chapter}`) {
        return `MT ${item.chapter} ⇄ ${item.lxxLabel}`;
      }
      return `OT · ${item.lxxLabel}`;
    }
    return item.testament === 'OT' ? 'OT · Brenton LXX' : '';
  }

  function getAdjacentChapterNav() {
    const list = state.manifest || [];
    const idx = list.findIndex((m) => m.id === state.currentId);
    if (idx === -1) {
      return { prev: null, next: null, prevBook: null, nextBook: null, currentBook: '' };
    }

    const cur = list[idx];
    const currentBook = getEntryBook(cur);
    const prevEntry = idx > 0 ? list[idx - 1] : null;
    const nextEntry = idx < list.length - 1 ? list[idx + 1] : null;

    const prev = prevEntry
      ? {
          ...prevEntry,
          bookName: getEntryBook(prevEntry),
          isBookChange: getEntryBook(prevEntry) !== currentBook
        }
      : null;

    const next = nextEntry
      ? {
          ...nextEntry,
          bookName: getEntryBook(nextEntry),
          isBookChange: getEntryBook(nextEntry) !== currentBook
        }
      : null;

    // Locate first decoded chapter of previous distinct book & next distinct book
    let prevBook = null;
    for (let i = idx - 1; i >= 0; i--) {
      const b = getEntryBook(list[i]);
      if (b !== currentBook) {
        let firstIdx = i;
        while (firstIdx > 0 && getEntryBook(list[firstIdx - 1]) === b) {
          firstIdx--;
        }
        prevBook = { ...list[firstIdx], bookName: b };
        break;
      }
    }

    let nextBook = null;
    for (let i = idx + 1; i < list.length; i++) {
      const b = getEntryBook(list[i]);
      if (b !== currentBook) {
        nextBook = { ...list[i], bookName: b };
        break;
      }
    }

    return { prev, next, prevBook, nextBook, currentBook };
  }

  function stepChapter(delta) {
    const { prev, next } = getAdjacentChapterNav();
    const target = delta < 0 ? prev : next;
    if (!target) return;
    navigateToVerseBookmark({ chapterId: target.id, verseNum: null, pushHistory: true });
  }

  function renderChapterPagers() {
    if (!dom.chapterPagerTop && !dom.chapterPagerBottom) return;
    const { prev, next, prevBook, nextBook } = getAdjacentChapterNav();

    // Compact top masthead stepper (always visible above the fold)
    if (dom.chapterPagerTop) {
      const topPrev = prev
        ? `<button type="button" class="pager-top-btn${prev.isBookChange ? ' is-book-boundary' : ''}" data-chapter-jump="${escapeHtml(prev.id)}" title="${prev.isBookChange ? 'Previous book' : 'Previous chapter'}: ${escapeHtml(prev.label)} ([)">← <span>${escapeHtml(prev.label)}</span></button>`
        : `<span class="pager-top-btn is-disabled" aria-disabled="true">← Start</span>`;

      const topNext = next
        ? `<button type="button" class="pager-top-btn${next.isBookChange ? ' is-book-boundary' : ''}" data-chapter-jump="${escapeHtml(next.id)}" title="${next.isBookChange ? 'Next book' : 'Next chapter'}: ${escapeHtml(next.label)} (])"><span>${escapeHtml(next.label)}</span> →</button>`
        : `<span class="pager-top-btn is-disabled" aria-disabled="true">End →</span>`;

      dom.chapterPagerTop.innerHTML = `${topPrev}<span class="pager-top-sep" aria-hidden="true"></span>${topNext}`;
    }

    // Full bottom chapter & book navigation cards (right beneath the last verse)
    if (dom.chapterPagerBottom) {
      const prevMeta = getEntryMeta(prev);
      const nextMeta = getEntryMeta(next);

      const prevCard = prev
        ? `
          <button type="button" class="chapter-pager-card is-prev${prev.isBookChange ? ' is-book-boundary' : ''}" data-chapter-jump="${escapeHtml(prev.id)}" title="Open ${escapeHtml(prev.label)} ([)">
            <span class="pager-kicker">← ${prev.isBookChange ? 'Previous Book' : 'Previous Chapter'}</span>
            <span class="pager-label">${escapeHtml(prev.label)}</span>
            ${prevMeta ? `<span class="pager-meta">${escapeHtml(prevMeta)}</span>` : ''}
          </button>
        `
        : `
          <div class="chapter-pager-card is-prev is-disabled" aria-disabled="true">
            <span class="pager-kicker">Beginning of Codex</span>
            <span class="pager-label">${escapeHtml(state.chapterData ? `${state.chapterData.book} ${state.chapterData.chapter}` : 'Genesis 1')}</span>
          </div>
        `;

      const nextCard = next
        ? `
          <button type="button" class="chapter-pager-card is-next${next.isBookChange ? ' is-book-boundary' : ''}" data-chapter-jump="${escapeHtml(next.id)}" title="Open ${escapeHtml(next.label)} (])">
            <span class="pager-kicker">${next.isBookChange ? 'Next Book' : 'Next Chapter'} →</span>
            <span class="pager-label">${escapeHtml(next.label)}</span>
            ${nextMeta ? `<span class="pager-meta">${escapeHtml(nextMeta)}</span>` : ''}
          </button>
        `
        : `
          <div class="chapter-pager-card is-next is-disabled" aria-disabled="true">
            <span class="pager-kicker">End of Codex</span>
            <span class="pager-label">${escapeHtml(state.chapterData ? `${state.chapterData.book} ${state.chapterData.chapter}` : 'Revelation 22')}</span>
          </div>
        `;

      // Show direct Prev Book / Next Book jump pills whenever they point to a distinct chapter from the main Prev/Next cards
      const showPrevBookPill = prevBook && (!prev || prevBook.id !== prev.id);
      const showNextBookPill = nextBook && (!next || nextBook.id !== next.id);

      const prevBookHtml = showPrevBookPill
        ? `<button type="button" class="chapter-book-pill" data-chapter-jump="${escapeHtml(prevBook.id)}" title="Jump to previous book: ${escapeHtml(prevBook.label)}">« Prev Book: <strong>${escapeHtml(prevBook.label)}</strong></button>`
        : '';

      const canonBtnHtml = `<button type="button" class="chapter-book-pill is-canon" data-open-canon-from-pager="1" title="Browse all 66 books (Shortcut: C)">All Books · Canon (${state.manifest.length})</button>`;

      const nextBookHtml = showNextBookPill
        ? `<button type="button" class="chapter-book-pill" data-chapter-jump="${escapeHtml(nextBook.id)}" title="Jump to next book: ${escapeHtml(nextBook.label)}">Next Book: <strong>${escapeHtml(nextBook.label)}</strong> »</button>`
        : '';

      dom.chapterPagerBottom.innerHTML = `
        <div class="chapter-pager-grid">
          ${prevCard}
          ${nextCard}
        </div>
        <div class="chapter-pager-books">
          ${prevBookHtml}
          ${canonBtnHtml}
          ${nextBookHtml}
        </div>
      `;
    }
  }

  function renderFilterStrip() {
    const counts = {
      all: state.flatSignals.length,
      lxx_bridge: 0,
      legal_covenant: 0,
      second_temple: 0,
      typology_clock: 0
    };
    state.flatSignals.forEach((s) => {
      if (counts[s.hl.type] !== undefined) counts[s.hl.type]++;
    });

    const items = [
      { key: 'all', label: 'All Signals' },
      ...Object.keys(CATEGORY_META).map((k) => ({ key: k, label: CATEGORY_META[k].label }))
    ];

    dom.filterStrip.innerHTML = items
      .map((item) => {
        const active = state.activeFilter === item.key ? 'active' : '';
        return `
          <button class="filter-chip ${active}" data-filter="${item.key}">
            <span class="swatch swatch-${item.key}"></span>
            <span>${escapeHtml(item.label)}</span>
            <span class="count">${counts[item.key]}</span>
          </button>
        `;
      })
      .join('');
  }

  /** Locate non-overlapping phrase ranges inside rawText */
  function findNonOverlappingRanges(rawText, items, makeEntry) {
    const found = [];
    items.forEach((item, idx) => {
      if (!item || !item.phrase) return;
      const targetOcc = item.occurrence || 1;
      let searchFrom = 0;
      let foundIdx = -1;
      for (let c = 0; c < targetOcc; c++) {
        foundIdx = rawText.indexOf(item.phrase, searchFrom);
        if (foundIdx === -1) break;
        searchFrom = foundIdx + item.phrase.length;
      }
      if (foundIdx !== -1) {
        found.push(makeEntry(foundIdx, foundIdx + item.phrase.length, item, idx));
      }
    });
    found.sort((a, b) => a.start - b.start || (b.end - b.start) - (a.end - a.start));
    const clean = [];
    let cursor = 0;
    found.forEach((r) => {
      if (r.start < cursor) return;
      clean.push(r);
      cursor = r.end;
    });
    return clean;
  }

  /** Safely annotate a verse string with non-overlapping highlight spans & nested LXX word glosses */
  /** Brenton’s lettered LXX verses are stored inline as “⟦24a⟧ text”; show the marker as a small superscript */
  function renderLetteredMarkers(html = '') {
    return String(html).replace(
      /⟦((?:\d{1,3}:)?\d{1,3}[a-z])⟧/g,
      (m, id) => `<sup class="lxx-lettered" title="Brenton’s lettered LXX verse ${id} (LXX-only text)">${id}</sup>`
    );
  }

  function buildAnnotatedVerseHtml(verseObj) {
    const rawText = verseObj.text || '';
    const highlights = verseObj.highlights || [];
    const glosses = verseObj.glosses || [];
    if (!highlights.length && !glosses.length) return escapeHtml(rawText);

    const hlRanges = findNonOverlappingRanges(rawText, highlights, (start, end, hl, idx) => ({
      start,
      end,
      uid: `v${verseObj.verse}_h${idx}`,
      hl
    }));

    const glossRanges = findNonOverlappingRanges(rawText, glosses, (start, end, g, idx) => {
      const gid = `v${verseObj.verse}_g${idx}`;
      const meta = state.glossMap[gid];
      return {
        start,
        end,
        gid,
        num: meta ? meta.num : idx + 1,
        gloss: g
      };
    });

    function renderSliceWithGlosses(sliceStart, sliceEnd, insideHl) {
      if (sliceStart >= sliceEnd) return '';
      // Select glosses whose midpoint falls inside this slice, clamped cleanly to slice bounds
      const localGlosses = glossRanges
        .filter((g) => {
          const mid = (g.start + g.end) / 2;
          return mid >= sliceStart && mid < sliceEnd;
        })
        .map((g) => ({
          ...g,
          cStart: Math.max(sliceStart, g.start),
          cEnd: Math.min(sliceEnd, g.end)
        }))
        .filter((g) => g.cStart < g.cEnd);

      if (!localGlosses.length) return escapeHtml(rawText.slice(sliceStart, sliceEnd));

      let segCursor = sliceStart;
      let html = '';
      localGlosses.forEach((g) => {
        if (g.cStart < segCursor) return;
        html += escapeHtml(rawText.slice(segCursor, g.cStart));
        const isActive = state.activeGlossId === g.gid || state.pinnedGlossId === g.gid;
        const gCls = ['lxx-gloss', insideHl ? 'in-hl' : '', isActive ? 'is-active' : '']
          .filter(Boolean)
          .join(' ');
        const wordText = escapeHtml(rawText.slice(g.cStart, g.cEnd));
        html += `<span class="${gCls}" data-gloss-id="${g.gid}"><span class="lxx-gloss-word">${wordText}</span><button class="lxx-gloss-num" type="button" data-gloss-id="${g.gid}" aria-label="LXX note ${g.num}: ${escapeHtml(g.gloss.phrase)}">${g.num}</button></span>`;
        if (/^[.,;:!?'"”’)\]]/.test(rawText.slice(g.cEnd, g.cEnd + 1))) {
          html += '&#8288;';
        }
        segCursor = g.cEnd;
      });
      html += escapeHtml(rawText.slice(segCursor, sliceEnd));
      return html;
    }

    let cursor = 0;
    let out = '';

    hlRanges.forEach((r) => {
      if (r.start < cursor) return;
      out += renderSliceWithGlosses(cursor, r.start, false);

      const cat = CATEGORY_META[r.hl.type] || CATEGORY_META.lxx_bridge;
      const conf = r.hl.confidence || 'high';
      const isFilteredOut = state.activeFilter !== 'all' && r.hl.type !== state.activeFilter;
      const isSelected = state.selectedUid === r.uid && !isFilteredOut;

      const cls = [
        'hl',
        `type-${r.hl.type}`,
        `conf-${conf}`,
        isFilteredOut ? 'is-filtered-out' : '',
        isSelected ? 'is-selected' : ''
      ]
        .filter(Boolean)
        .join(' ');

      const innerHtml = renderSliceWithGlosses(r.start, r.end, !isFilteredOut);
      out += `<span class="${cls}" data-uid="${r.uid}" tabindex="${isFilteredOut ? '-1' : '0'}" role="button" aria-label="${escapeHtml(cat.label)}: ${escapeHtml(r.hl.phrase)}">${innerHtml}<sup class="hl-glyph" aria-hidden="true">${cat.glyph}</sup></span>`;
      // Word-joiner prevents trailing punctuation (.,;:!?”’) from orphaning onto a new line
      if (/^[.,;:!?'"”’)\]]/.test(rawText.slice(r.end, r.end + 1))) {
        out += '&#8288;';
      }
      cursor = r.end;
    });

    out += renderSliceWithGlosses(cursor, rawText.length, false);
    return out;
  }

  function renderVerses() {
    const selectedSignal = getSignalByUid(state.selectedUid);
    const activeVerseNum = selectedSignal ? selectedSignal.verseNum : null;

    dom.versesList.innerHTML = (state.chapterData.verses || [])
      .map((v) => {
        const visibleHls = (v.highlights || [])
          .map((hl, idx) => ({ hl, uid: `v${v.verse}_h${idx}` }))
          .filter((item) => state.activeFilter === 'all' || item.hl.type === state.activeFilter);

        const verseNotes = getNotesForVerse(state.currentId, v.verse);
        const notePipHtml = verseNotes.length
          ? `<button class="verse-note-pip" type="button" data-open-verse-notes="${v.verse}" title="View your ${verseNotes.length} Reflect note${verseNotes.length > 1 ? 's' : ''} on v.${v.verse}" aria-label="View your Reflect notes on verse ${v.verse}">✎</button>`
          : '';

        const verseBgHls = getHighlightsForVerse(state.currentId, v.verse);
        let bgDotsHtml = '';
        if (verseBgHls.length) {
          const colorSet = [];
          verseBgHls.forEach((h) => {
            (h.colors || []).forEach((c) => {
              if (!colorSet.includes(c)) colorSet.push(c);
            });
          });
          const colorNames = colorSet.map((c) => (BG_COLOR_META[c] ? BG_COLOR_META[c].label : c)).join(', ');
          bgDotsHtml = `<button class="verse-bg-dots" type="button" data-open-verse-notes="${v.verse}" title="Your Bible Gateway highlights on v.${v.verse}: ${escapeHtml(colorNames)}" aria-label="View your colored highlights on verse ${v.verse}">${colorSet
            .map((c) => `<span class="bg-dot c-${escapeHtml(c)}"></span>`)
            .join('')}</button>`;
        }

        const railHtml =
          notePipHtml +
          bgDotsHtml +
          visibleHls
            .map(
              (item) =>
                `<span class="rail-pip type-${item.hl.type}" data-uid="${item.uid}" title="${escapeHtml(item.hl.preview || item.hl.phrase)}"></span>`
            )
            .join('');

        const isActive = activeVerseNum === v.verse && state.lensMode !== 'veiled';
        const hasVisible = visibleHls.length > 0;
        const engNum = englishVerseNumber(state.chapterData.book, state.chapterData.chapter, v.verse);
        const engHtml = engNum
          ? `<span class="verse-eng" title="In English (KJV) Bibles this is ${escapeHtml(
              `${state.chapterData.book} ${engNum.includes(':') ? engNum : `${state.chapterData.chapter}:${engNum}`}`
            )}">Eng.<br />${escapeHtml(engNum)}</span>`
          : '';

        const isOT = state.chapterData.testament === 'OT';
        const isOmitted = String(v.text || '').includes('[Omitted in the Septuagint]');
        let omittedFallbackHtml = '';
        if (isOmitted && state.omittedMap) {
          const om = state.omittedMap[`${state.currentId}:${v.verse}`];
          if (om && om.k) {
            const refTag = om.r ? ` (${escapeHtml(om.r)})` : '';
            omittedFallbackHtml = `<span class="omitted-mt-fallback"><span class="omitted-mt-tag">MT/KJV${refTag}:</span> ${formatKjvText(om.k)}${
              state.mtMode === 'both' && om.h ? `<span class="verse-heb-inline" lang="he" dir="rtl">${escapeHtml(om.h)}</span>` : ''
            }</span>`;
          }
        }

        let mtParallelHtml = '';
        if (isOT && state.mtMode !== 'off' && !isOmitted) {
          const mtEntry = getMtEntry(state.currentId, v.verse);
          if (mtEntry && (mtEntry.k || mtEntry.h)) {
            const rLabel = mtEntry.r ? ` ${escapeHtml(mtEntry.r)}` : '';
            mtParallelHtml = `<div class="verse-mt-parallel">
              ${mtEntry.k ? `<div class="verse-mt-line"><span class="mt-tag">MT/KJV${rLabel}</span>${formatKjvText(mtEntry.k)}</div>` : ''}
              ${state.mtMode === 'both' && mtEntry.h ? `<div class="verse-heb-line" lang="he" dir="rtl">${escapeHtml(mtEntry.h)}</div>` : ''}
            </div>`;
          }
        }

        return `
          <div class="verse-row ${isActive ? 'is-active' : ''} ${hasVisible ? 'has-visible-hl' : ''}" data-verse="${v.verse}">
            <div class="verse-rail">${railHtml}</div>
            <div class="verse-num">${v.verse}${engHtml}</div>
            <div class="verse-text">${renderLetteredMarkers(buildAnnotatedVerseHtml(v))}${omittedFallbackHtml}${mtParallelHtml}</div>
          </div>
        `;
      })
      .join('');
  }

  /* ------------------------------------------------------------------------
     8. RENDERING — RIGHT DECODER INSTRUMENT (TABS)
     ------------------------------------------------------------------------ */
  function renderInspector() {
    document.querySelectorAll('.tab-btn').forEach((btn) => {
      const isActive = btn.dataset.tab === state.activeTab;
      btn.classList.toggle('active', isActive);
      btn.setAttribute('aria-selected', String(isActive));
    });

    if (state.activeTab === 'decoder') renderDecoderTab();
    else if (state.activeTab === 'notes') renderNotesTab();
    else if (state.activeTab === 'blueprint') renderBlueprintTab();
    else if (state.activeTab === 'exhibits') renderExhibitsTab();
    else if (state.activeTab === 'clocks') renderClocksTab();
  }

  function normalizeGloss(g = {}, isNT = false) {
    return {
      phrase: g.phrase || '',
      tag: g.tag || (isNT ? 'GNT Note' : 'LXX Note'),
      greek: g.greek || g.lxx_greek || '',
      hebrew: g.hebrew || '',
      tip: g.tip || g.note || ''
    };
  }

  function getOrderedGlossEntries() {
    return Object.values(state.glossMap || {}).sort((a, b) => a.num - b.num);
  }

  function renderGlossPanelCard(entry, { focused = false } = {}) {
    const isNT = state.chapterData?.testament === 'NT';
    const g = normalizeGloss(entry.gloss, isNT);
    const heb = g.hebrew ? splitScriptAndGloss(g.hebrew) : { script: '', gloss: '' };
    const grk = g.greek ? splitScriptAndGloss(g.greek) : { script: '', gloss: '' };
    return `
      <article class="gloss-panel-card ${focused ? 'is-focused' : ''}" data-gloss-panel-id="${escapeHtml(entry.id)}">
        <div class="gloss-panel-head">
          <div class="gloss-panel-left">
            <span class="gloss-pop-num">${entry.num}</span>
            <span class="gloss-pop-tag">${escapeHtml(g.tag)}</span>
          </div>
          <button class="meta-pill-btn" type="button" data-jump-verse="${entry.verseNum}" style="border-color:rgba(68,212,157,0.4);color:var(--accent-emerald);" title="Scroll Scripture to verse ${entry.verseNum}">v. ${entry.verseNum} ↗</button>
        </div>
        <h3 class="gloss-panel-phrase">“${escapeHtml(g.phrase)}”</h3>
        ${
          heb.script || grk.script
            ? `<div class="gloss-panel-langs">
                ${heb.script ? `<div class="gloss-panel-hebrew">${escapeHtml(heb.script)}</div>` : ''}
                ${heb.gloss ? `<div class="pipe-translit" style="margin-top:0;">${escapeHtml(heb.gloss)}</div>` : ''}
                ${grk.script ? `<div class="gloss-panel-greek">${escapeHtml(grk.script)}</div>` : ''}
                ${grk.gloss ? `<div class="pipe-translit" style="margin-top:0;">${escapeHtml(grk.gloss)}</div>` : ''}
              </div>`
            : ''
        }
        <p class="gloss-panel-body">${formatInlineMarkdown(g.tip)}</p>
      </article>
    `;
  }

  function renderDecoderSubbar() {
    const glossList = getOrderedGlossEntries();
    const totalPopups = state.flatSignals.length + glossList.length;
    if (!totalPopups) return '';
    return `
      <div class="decoder-subbar" role="group" aria-label="Decoder view mode">
        <button type="button" class="decoder-sub-btn ${state.decoderView === 'signals' ? 'active' : ''}" data-decoder-view="signals">
          <span>Active Card</span>
        </button>
        <button type="button" class="decoder-sub-btn ${state.decoderView === 'popups' ? 'active' : ''}" data-decoder-view="popups">
          <span>All Popups (${totalPopups})</span>
        </button>
        ${
          glossList.length
            ? `<button type="button" class="decoder-sub-btn is-gloss-tab ${state.decoderView === 'glosses' ? 'active' : ''}" data-decoder-view="glosses">
                <span class="gloss-sample" aria-hidden="true">1</span>
                <span>Words (${glossList.length})</span>
              </button>`
            : ''
        }
      </div>
    `;
  }

  function renderAllPopupsPanelView() {
    const glossList = getOrderedGlossEntries();
    const cf = state.popupColorFilter || 'all';

    // Build combined verse-ordered list of ALL colored highlight popups + green Word Notes
    const items = [];
    state.flatSignals.forEach((sig) => {
      items.push({ kind: 'signal', verseNum: sig.verseNum, type: sig.hl.type, sig });
    });
    glossList.forEach((entry) => {
      items.push({ kind: 'gloss', verseNum: entry.verseNum, type: 'gloss', entry });
    });
    items.sort((a, b) => a.verseNum - b.verseNum || (a.kind === 'signal' ? -1 : 1));

    const counts = {
      all: items.length,
      lxx_bridge: state.flatSignals.filter((s) => s.hl.type === 'lxx_bridge').length,
      legal_covenant: state.flatSignals.filter((s) => s.hl.type === 'legal_covenant').length,
      second_temple: state.flatSignals.filter((s) => s.hl.type === 'second_temple').length,
      typology_clock: state.flatSignals.filter((s) => s.hl.type === 'typology_clock').length,
      gloss: glossList.length
    };

    const filterBtns = [
      { key: 'all', label: `All (${counts.all})`, dot: 'swatch-all' },
      counts.lxx_bridge ? { key: 'lxx_bridge', label: `Gold (${counts.lxx_bridge})`, dot: 'swatch-lxx_bridge' } : null,
      counts.legal_covenant ? { key: 'legal_covenant', label: `Blue (${counts.legal_covenant})`, dot: 'swatch-legal_covenant' } : null,
      counts.second_temple ? { key: 'second_temple', label: `Purple (${counts.second_temple})`, dot: 'swatch-second_temple' } : null,
      counts.typology_clock ? { key: 'typology_clock', label: `Green (${counts.typology_clock})`, dot: 'swatch-typology_clock' } : null,
      counts.gloss ? { key: 'gloss', label: `¹ Words (${counts.gloss})`, dot: 'swatch-typology_clock' } : null
    ]
      .filter(Boolean)
      .map(
        (b) => `
          <button type="button" class="popup-filter-pill ${cf === b.key ? 'active' : ''}" data-popup-color-filter="${b.key}">
            <span class="swatch ${b.dot}" style="width:7px;height:7px;border-radius:50%;display:inline-block;"></span>
            <span>${escapeHtml(b.label)}</span>
          </button>
        `
      )
      .join('');

    const visible = cf === 'all' ? items : items.filter((it) => it.type === cf);

    const cardsHtml = visible
      .map((it) => {
        if (it.kind === 'gloss') {
          return renderGlossPanelCard(it.entry, { focused: state.focusedGlossId === it.entry.id });
        }
        const sig = it.sig;
        const hl = sig.hl;
        const cat = CATEGORY_META[hl.type] || CATEGORY_META.lxx_bridge;
        const isSel = state.selectedUid === sig.uid;
        const isFocused = state.focusedPopupUid === sig.uid;
        const previewTxt = String(hl.preview || '').trim();
        const noteTxt = String(hl.note || '').trim();
        const showBoth = Boolean(previewTxt && noteTxt && noteTxt !== previewTxt);
        const bodyHtml = showBoth
          ? `<p class="popup-panel-lead">${formatInlineMarkdown(previewTxt)}</p><p class="popup-panel-note">${formatNoteHtml(noteTxt)}</p>`
          : `<p class="gloss-panel-body">${formatInlineMarkdown(noteTxt || previewTxt)}</p>`;
        const dssInfo = normalizeDssWitness(hl.dss_witness);
        const dssBadgeHtml = dssInfo
          ? `<span class="dss-mini-pill" title="Includes Dead Sea Scrolls Witness">⛨ ${escapeHtml(dssInfo.scroll)}</span>`
          : '';
        const dssBodyHtml = dssInfo
          ? `<div class="tooltip-dss-line" style="color:var(--ink-primary);"><strong>⛨ DSS (${escapeHtml(dssInfo.scroll)} · ${escapeHtml(dssInfo.date)}):</strong> ${formatInlineMarkdown(dssInfo.text)}</div>`
          : '';
        return `
          <article class="popup-panel-card type-${escapeHtml(hl.type)} ${isSel ? 'is-selected' : ''} ${isFocused ? 'is-focused' : ''}" data-popup-signal-id="${escapeHtml(sig.uid)}" data-select-signal="${escapeHtml(sig.uid)}">
            <div class="gloss-panel-head">
              <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                <span class="type-badge type-${escapeHtml(hl.type)}" style="padding:2px 8px;font-size:calc(10px * var(--text-scale));">
                  <span class="badge-glyph">${cat.glyph}</span>
                  <span>${escapeHtml(cat.label)}</span>
                </span>
                ${dssBadgeHtml}
              </div>
              <span class="signal-verse-tag">v.${sig.verseNum} · Full Card →</span>
            </div>
            <h3 class="gloss-panel-phrase">“${escapeHtml(hl.phrase)}”</h3>
            ${bodyHtml}
            ${dssBodyHtml}
          </article>
        `;
      })
      .join('');

    const d = state.chapterData;
    return `
      <div class="section-kicker" style="margin-bottom:8px;">All Hover Popups · ${escapeHtml(d.book)} ${d.chapter}</div>
      <div class="popup-filter-bar" role="group" aria-label="Filter popups by color">${filterBtns}</div>
      <div class="gloss-panel-list">${cardsHtml || '<p style="color:var(--ink-muted);font-size:13px;">No popups in this category.</p>'}</div>
    `;
  }

  function renderDecoderVerseGlossesBlock(verseNum) {
    const glossList = getOrderedGlossEntries();
    const verseGlosses = glossList.filter((e) => e.verseNum === verseNum);
    if (!verseGlosses.length) return '';
    return `
      <div class="decoder-verse-glosses">
        <div class="personal-note-head" style="margin-bottom:10px;">
          <div class="section-kicker" style="margin:0;color:var(--accent-emerald);">Word Notes on v.${verseNum} (${verseGlosses.length})</div>
          <button class="meta-pill-btn" type="button" data-decoder-view="glosses" style="border-color:rgba(68,212,157,0.4);color:var(--accent-emerald);">All ${glossList.length} Word Notes →</button>
        </div>
        <div class="gloss-panel-list">
          ${verseGlosses.map((entry) => renderGlossPanelCard(entry)).join('')}
        </div>
      </div>
    `;
  }

  function openPopupInSidePanel(uid) {
    const sig = getSignalByUid(uid);
    if (!sig) return;
    hideTooltip(true);
    hideGlossPopover(true);
    hideVerseRefPopover(true);
    state.selectedUid = uid;
    state.activeTab = 'decoder';
    state.decoderView = 'popups';
    state.popupColorFilter = 'all';
    state.focusedPopupUid = uid;
    state.focusedGlossId = null;
    openInspectorDrawer({ tab: 'decoder' });
    requestAnimationFrame(() => {
      const card = dom.inspectorBody.querySelector(`[data-popup-signal-id="${uid}"]`);
      if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  }

  function openGlossInSidePanel(gid) {
    const entry = state.glossMap[gid];
    if (!entry) return;
    hideGlossPopover(true);
    hideTooltip(true);
    state.activeTab = 'decoder';
    state.decoderView = 'popups';
    state.popupColorFilter = 'all';
    state.focusedGlossId = gid;
    state.focusedPopupUid = null;
    openInspectorDrawer({ tab: 'decoder' });
    requestAnimationFrame(() => {
      const card = dom.inspectorBody.querySelector(`[data-gloss-panel-id="${gid}"]`);
      if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  }

  function renderDecoderTab() {
    const glossList = getOrderedGlossEntries();
    const subbarHtml = renderDecoderSubbar();

    if (state.decoderView === 'popups') {
      dom.inspectorBody.innerHTML = `${subbarHtml}${renderAllPopupsPanelView()}`;
      return;
    }

    if (state.decoderView === 'glosses' && glossList.length) {
      const d = state.chapterData;
      dom.inspectorBody.innerHTML = `
        ${subbarHtml}
        <div class="section-kicker" style="margin-bottom:10px;color:var(--accent-emerald);">
          Green Inline Word Notes · ${escapeHtml(d.book)} ${d.chapter} (${glossList.length})
        </div>
        <div class="gloss-panel-list">
          ${glossList.map((entry) => renderGlossPanelCard(entry, { focused: state.focusedGlossId === entry.id })).join('')}
        </div>
      `;
      return;
    }

    const sig = getSignalByUid(state.selectedUid);
    if (!sig) {
      dom.inspectorBody.innerHTML = `
        ${subbarHtml}
        <div style="padding:32px 8px;text-align:center;color:var(--ink-muted);">
          <p style="font-family:var(--font-display);font-size:22px;color:var(--ink-primary);margin-bottom:8px;">Select an Illuminated Phrase</p>
          <p style="font-size:13px;line-height:1.6;">Click any highlighted phrase in the chapter to trace its Hebrew (MT) → Septuagint (LXX) → New Testament Key transmission.</p>
        </div>
      `;
      return;
    }

    const d = state.chapterData;
    const hl = sig.hl;
    const cat = CATEGORY_META[hl.type] || CATEGORY_META.lxx_bridge;
    const confKey = hl.confidence || 'high';
    const conf = CONFIDENCE_META[confKey] || CONFIDENCE_META.high;
    const heb = splitScriptAndGloss(hl.hebrew || '');
    const lxx = splitScriptAndGloss(hl.lxx_greek || '');
    const lxxCh = d.lxx_chapter ?? d.chapter;

    const ntRefs = (hl.nt_key || '')
      .split(';')
      .map((s) => s.trim())
      .filter(Boolean);

    const dssInfo = normalizeDssWitness(hl.dss_witness);
    const dssBlock = dssInfo
      ? `
        <div class="pipe-connector">Dead Sea Scrolls Witness (${escapeHtml(dssInfo.date)})</div>
        <div class="pipe-node node-dss">
          <div class="pipe-label">
            <span>⛨ DSS · ${escapeHtml(dssInfo.scroll)}</span>
            <span style="color:var(--accent-dss);">${escapeHtml(dssInfo.date)}</span>
          </div>
          <div class="pipe-dss-text">${formatInlineMarkdown(dssInfo.text)}</div>
        </div>
      `
      : '';

    const secondTempleBlock = hl.second_temple_bridge
      ? `
        <div class="pipe-connector">Intertestamental Development</div>
        <div class="pipe-node node-2t">
          <div class="pipe-label">
            <span>2T · Second Temple Bridge</span>
            <span style="color:var(--accent-purple);">✦ Motif</span>
          </div>
          <div class="pipe-2t-text">${formatInlineMarkdown(hl.second_temple_bridge)}</div>
        </div>
      `
      : '';

    const clockInfo = hl.clock ? CLOCK_RINGS.find((c) => c.id === hl.clock) : null;
    const anchorInfo = hl.anchor ? ANCHOR_META[hl.anchor] : null;
    const exhibitInfo = hl.exhibit_id ? getExhibitById(hl.exhibit_id) : null;
    const lastTrail = state.trailIndex > 0 ? state.trail[state.trailIndex - 1] : null;
    const pinned = isCurrentSignalPinned();

    const returnBarHtml = lastTrail
      ? `
        <div class="return-trail-bar">
          <button class="return-trail-btn" data-trail-back="1" title="Return to previous verse (Shortcut: Backspace)">
            ← Back to ${escapeHtml(lastTrail.book)} ${lastTrail.chapter}:${lastTrail.verseNum}
          </button>
          <span class="trail-depth">${state.trailIndex + 1} / ${state.trail.length}</span>
        </div>
      `
      : '';

    const activePeekInThisCard =
      state.activePeekRef && ntRefs.includes(state.activePeekRef) ? state.activePeekRef : null;

    const isNT = d.testament === 'NT';
    const isST = d.testament === 'ST';
    const refMetaRight = isST
      ? (d.st_category || 'Second Temple Witness')
      : isNT
      ? 'GNT Decoder Key'
      : `LXX ${lxxCh}:${sig.lxxVerse}`;
    const stage1Title = isST
      ? '01 · Canonical OT / Hebrew Root'
      : isNT
      ? '01 · New Testament Greek (GNT)'
      : '01 · Hebrew (MT)';
    const stage1Sub = isST ? 'Scriptural Background' : isNT ? 'Apostolic Text' : 'Primary Text';
    const stage1Class = isNT ? 'pipe-greek-text' : 'pipe-hebrew-text';
    const conn1Text = isST
      ? 'Second Temple / LXX Formulation'
      : isNT
      ? 'Old Testament / Septuagint Source'
      : 'Septuagint Translation (~200 BC)';
    const stage2Title = isST
      ? '02 · Second Temple / LXX Witness'
      : isNT
      ? '02 · OT / Septuagint Source'
      : '02 · Septuagint (LXX)';
    const stage2Sub = isST
      ? `${d.book} ${d.chapter}:${sig.verseNum}`
      : isNT
      ? 'OT Blueprint'
      : `LXX ${lxxCh}:${sig.lxxVerse}`;
    const conn2Text = isST
      ? 'New Testament & Apostolic Echoes'
      : isNT
      ? 'Linked Codex Chapters & Cross-Refs'
      : 'Apostolic Unlock (NT Key)';
    const stage3Title = isST
      ? '03 · Apostolic NT Echoes & Canonical Links'
      : isNT
      ? '03 · Linked OT & NT Anchors'
      : '03 · New Testament & Cross-Ref Keys';

    dom.inspectorBody.innerHTML = `
      ${subbarHtml}
      ${returnBarHtml}

      <div class="badge-row">
        <span class="type-badge type-${hl.type}">
          <span class="badge-glyph">${cat.glyph}</span>
          <span>${escapeHtml(cat.label)}</span>
        </span>
        <span class="confidence-badge conf-${confKey}" title="${escapeHtml(conf.desc)}">
          ${escapeHtml(conf.label)}
        </span>
      </div>

      <div class="decoded-ref-row">
        <div class="decoded-ref">
          ${escapeHtml(d.book)} ${d.chapter}:${sig.verseNum}
          &nbsp;·&nbsp;
          ${escapeHtml(refMetaRight)}
        </div>
        <button class="pin-bookmark-btn ${pinned ? 'is-pinned' : ''}" data-toggle-bookmark="1" title="Pin this decoded verse as a bookmark (Shortcut: B)">
          <span>${pinned ? '★ Pinned' : '☆ Pin'}</span>
        </button>
      </div>

      <h2 class="decoded-phrase">“${escapeHtml(hl.phrase)}”</h2>

      <!-- 3-STAGE DIRECTIONAL TRANSMISSION PIPELINE -->
      <div class="pipeline">
        <div class="pipe-node node-hebrew">
          <div class="pipe-label">
            <span>${stage1Title}</span>
            <span>${stage1Sub}</span>
          </div>
          <div class="${stage1Class}">${escapeHtml(heb.script)}</div>
          ${heb.gloss ? `<div class="pipe-translit">${escapeHtml(heb.gloss)}</div>` : ''}
        </div>

        ${!isNT ? dssBlock : ''}

        <div class="pipe-connector">${conn1Text}</div>

        <div class="pipe-node node-lxx">
          <div class="pipe-label">
            <span>${stage2Title}</span>
            <span>${stage2Sub}</span>
          </div>
          <div class="pipe-greek-text">${escapeHtml(lxx.script)}</div>
          ${lxx.gloss ? `<div class="pipe-translit">${escapeHtml(lxx.gloss)}</div>` : ''}
        </div>

        ${isNT ? dssBlock : ''}
        ${secondTempleBlock}

        <div class="pipe-connector">${conn2Text}</div>

        <div class="pipe-node node-nt">
          <div class="pipe-label">
            <span>${stage3Title}</span>
            <span>↗ Jump · ▸ Peek</span>
          </div>
          <div class="nt-chips">
            ${renderRefChips(ntRefs)}
          </div>
          ${activePeekInThisCard ? renderPeekCard(activePeekInThisCard) : ''}
        </div>
      </div>

      <div class="analysis-box">
        <div class="section-kicker">Decoder Analysis</div>
        <p class="analysis-text">${formatNoteHtml(hl.note)}</p>

        ${(() => {
          const mentionsCharter = /Joseph Christian|Joseph posture|Replacement Theology|supersession/i.test(
            `${hl.note || ''} ${hl.preview || ''} ${d.chapter_summary || ''}`
          );
          if (!exhibitInfo && !clockInfo && !anchorInfo && !mentionsCharter) return '';
          return `<div class="anchor-link-row">
            ${
              mentionsCharter
                ? `<button class="meta-pill-btn" data-open-about="1" style="border-color:var(--border-gold);color:var(--accent-gold);" title="Open The Joseph Christian Charter (#about)">✦ Joseph Christian Charter</button>`
                : ''
            }
            ${
              exhibitInfo
                ? `<button class="meta-pill-btn" data-open-exhibit="${escapeHtml(exhibitInfo.id)}" style="border-color:var(--border-gold);color:var(--accent-gold);">◫ Exhibit: ${escapeHtml(exhibitInfo.title)}</button>`
                : ''
            }
            ${
              clockInfo
                ? `<button class="meta-pill-btn" data-jump-clock="${clockInfo.id}">◷ Clock: ${escapeHtml(clockInfo.label)}</button>`
                : ''
            }
            ${
              anchorInfo
                ? `<button class="meta-pill-btn" data-jump-blueprint="1">⚓ ${escapeHtml(anchorInfo.code)}: ${escapeHtml(anchorInfo.title.split('(')[0].trim())}</button>`
                : ''
            }
          </div>`;
        })()}
      </div>

      ${renderDecoderVerseGlossesBlock(sig.verseNum)}
      ${renderDecoderPersonalNotesBlock(sig.verseNum)}
    `;
  }

  function renderPersonalNoteCard(n, { focused = false } = {}) {
    const isCurrentChapter = n.chapterId === state.currentId;
    const isDecoded = hasChapterInCodex(n.chapterId);

    let refControlHtml = '';
    if (isCurrentChapter) {
      refControlHtml = `<button class="meta-pill-btn" data-jump-verse="${n.verse}" style="border-color:var(--border-gold);color:var(--accent-gold);" title="Scroll to ${escapeHtml(n.ref)}">${escapeHtml(n.ref)}</button>`;
    } else if (isDecoded) {
      refControlHtml = `<button class="meta-pill-btn" data-note-jump-chapter="${escapeHtml(n.chapterId)}" data-note-jump-verse="${n.verse}" style="border-color:var(--border-gold);color:var(--accent-gold);" title="Open ${escapeHtml(n.ref)} in Codex">${escapeHtml(n.ref)} ↗</button>`;
    } else {
      refControlHtml = `<span class="personal-note-ref">${escapeHtml(n.ref)}</span>`;
    }

    const metaParts = [n.version, n.date].filter(Boolean).join(' · ');
    const localActionsHtml = n.isLocal
      ? `<button class="btn-ghost" data-edit-local-note="${escapeHtml(n.id)}" style="padding:2px 7px;font-size:10px;color:var(--accent-gold);" title="Edit local note">✎</button><button class="btn-ghost" data-delete-local-note="${escapeHtml(n.id)}" style="padding:2px 7px;font-size:10px;color:var(--ink-muted);" title="Delete local note">✕</button>`
      : '';

    return `
      <article class="personal-note-card ${focused ? 'is-focused' : ''}" data-note-verse="${n.verse}">
        <div class="personal-note-head">
          ${refControlHtml}
          <div style="display:flex;align-items:center;gap:5px;">
            <span class="personal-note-meta">${escapeHtml(metaParts)}</span>
            ${localActionsHtml}
          </div>
        </div>
        <div class="personal-note-body">${linkifyNoteText(n.text)}</div>
      </article>
    `;
  }

  function renderPersonalHighlightCard(h, { focused = false } = {}) {
    const isCurrentChapter = h.chapterId === state.currentId;
    const isDecoded = hasChapterInCodex(h.chapterId);

    let refControlHtml = '';
    if (isCurrentChapter) {
      refControlHtml = `<button class="meta-pill-btn" data-jump-verse="${h.verse}" style="border-color:var(--border-gold);color:var(--accent-gold);" title="Scroll to ${escapeHtml(h.ref)}">${escapeHtml(h.ref)}</button>`;
    } else if (isDecoded) {
      refControlHtml = `<button class="meta-pill-btn" data-note-jump-chapter="${escapeHtml(h.chapterId)}" data-note-jump-verse="${h.verse}" style="border-color:var(--border-gold);color:var(--accent-gold);" title="Open ${escapeHtml(h.ref)} in Codex">${escapeHtml(h.ref)} ↗</button>`;
    } else {
      refControlHtml = `<span class="personal-note-ref">${escapeHtml(h.ref)}</span>`;
    }

    const segsHtml = (h.segments || [])
      .map((seg) => {
        const meta = BG_COLOR_META[seg.color] || BG_COLOR_META.blue;
        return `<span class="bg-hl-seg seg-${escapeHtml(seg.color)}" title="${escapeHtml(meta.label)}">${escapeHtml(seg.text)}</span>`;
      })
      .join(' ');

    return `
      <article class="bg-hl-card ${focused ? 'is-focused' : ''}" data-hl-verse="${h.verse}">
        <div class="personal-note-head">
          ${refControlHtml}
          <span class="personal-note-meta">${escapeHtml(h.version || 'KJV')}</span>
        </div>
        <div class="bg-hl-flow">${segsHtml}</div>
      </article>
    `;
  }

  function renderBgColorFilterBar() {
    const active = state.notesHighlightColor || 'all';
    const colors = ['red', 'blue', 'brown', 'green'];
    return `
      <div class="bg-color-bar" role="group" aria-label="Filter by personal highlight color">
        <button class="bg-color-chip ${active === 'all' ? 'active' : ''}" data-bg-color-filter="all">All Colors</button>
        ${colors
          .map((c) => {
            const m = BG_COLOR_META[c];
            return `<button class="bg-color-chip ${active === c ? 'active' : ''}" data-bg-color-filter="${c}"><span class="bg-dot c-${c}"></span>${escapeHtml(m.short)}</button>`;
          })
          .join('')}
      </div>
    `;
  }

  function renderDecoderPersonalNotesBlock(verseNum) {
    const verseNotes = getNotesForVerse(state.currentId, verseNum);
    const verseHls = getHighlightsForVerse(state.currentId, verseNum);
    if (!verseNotes.length && !verseHls.length) return '';
    const d = state.chapterData;
    let html = '';

    if (verseNotes.length) {
      html += `
        <div class="decoder-personal-notes">
          <div class="personal-note-head" style="margin-bottom:10px;">
            <div class="section-kicker" style="margin:0;color:var(--accent-gold);">✎ Your Reflect Note${verseNotes.length > 1 ? 's' : ''} · ${escapeHtml(d.book)} ${d.chapter}:${verseNum}</div>
            <button class="meta-pill-btn" data-open-notes-tab="${verseNum}">Open in My Notes →</button>
          </div>
          ${verseNotes.map((n) => renderPersonalNoteCard(n)).join('')}
        </div>
      `;
    }

    if (verseHls.length) {
      html += `
        <div class="decoder-personal-notes">
          <div class="personal-note-head" style="margin-bottom:10px;">
            <div class="section-kicker" style="margin:0;color:var(--ink-secondary);">● Your Bible Gateway Highlights · ${escapeHtml(d.book)} ${d.chapter}:${verseNum}</div>
            ${!verseNotes.length ? `<button class="meta-pill-btn" data-open-notes-tab="${verseNum}">Open in My Notes →</button>` : ''}
          </div>
          ${verseHls.map((h) => renderPersonalHighlightCard(h)).join('')}
        </div>
      `;
    }

    return html;
  }

  function renderNotesListContent() {
    const q = (state.notesQuery || '').trim().toLowerCase();
    const colorFilter = state.notesHighlightColor || 'all';
    let html = '';

    // 1. HIGHLIGHTS ARCHIVE VIEW
    if (state.notesScope === 'highlights') {
      html += renderBgColorFilterBar();
      let list = state.personalHighlights;
      if (colorFilter !== 'all') {
        list = list.filter((h) => (h.colors || []).includes(colorFilter));
      }
      if (q) {
        list = list.filter(
          (h) =>
            (h.ref || '').toLowerCase().includes(q) ||
            (h.segments || []).some((s) => (s.text || '').toLowerCase().includes(q))
        );
      }

      if (!list.length) {
        html += `<p style="font-size:13px;color:var(--ink-muted);padding:16px 4px;text-align:center;">No highlights matched your current filter.</p>`;
        return html;
      }

      const shown = list.slice(0, state.highlightsLimit);
      html += shown.map((h) => renderPersonalHighlightCard(h)).join('');
      if (list.length > shown.length) {
        html += `
          <div style="text-align:center;margin:10px 0 4px;">
            <button class="btn-ghost" data-more-highlights="1" style="padding:6px 14px;font-size:12px;">
              Show More (${shown.length} of ${list.length})
            </button>
          </div>
        `;
      }
      return html;
    }

    // 2. CHAPTER VIEW or ALL NOTES VIEW
    const baseList =
      state.notesScope === 'chapter'
        ? getNotesForChapter(state.currentId)
        : state.personalNotes;

    const filtered = q
      ? baseList.filter(
          (n) =>
            (n.ref || '').toLowerCase().includes(q) ||
            (n.text || '').toLowerCase().includes(q) ||
            (n.date || '').toLowerCase().includes(q)
        )
      : baseList;

    const chapterHls = state.notesScope === 'chapter' ? getHighlightsForChapter(state.currentId) : [];

    if (!filtered.length) {
      if (state.notesScope === 'chapter' && !q) {
        const d = state.chapterData;
        if (!chapterHls.length) {
          html += `
            <div style="padding:22px 12px;text-align:center;border:1px dashed var(--border-subtle);border-radius:var(--radius-md);margin-bottom:14px;">
              <p style="font-family:var(--font-display);font-size:20px;color:var(--ink-primary);margin:0 0 6px;">No Reflect Notes Saved on ${escapeHtml(d.book)} ${d.chapter}</p>
              <p style="font-size:13px;color:var(--ink-muted);margin:0 0 14px;line-height:1.55;">Add a personal study note for any verse in this chapter, or browse your ${state.personalNotes.length} recovered notes and ${state.personalHighlights.length} highlighted verses.</p>
              <div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;">
                <button class="btn-primary" data-toggle-composer="1" style="padding:6px 12px;font-size:12px;">+ Add Note Here</button>
                <button class="btn-ghost" data-notes-scope="all" style="padding:6px 12px;font-size:12px;">All Notes (${state.personalNotes.length})</button>
              </div>
            </div>
          `;
        }
      } else {
        html += `<p style="font-size:13px;color:var(--ink-muted);padding:16px 4px;text-align:center;">No notes matched “${escapeHtml(state.notesQuery)}”.</p>`;
      }
    } else {
      html += filtered
        .map((n) =>
          renderPersonalNoteCard(n, {
            focused:
              state.notesScope === 'chapter' &&
              state.focusedNoteVerse != null &&
              Number(n.verse) === Number(state.focusedNoteVerse)
          })
        )
        .join('');
    }

    // Chapter-level colored Bible Gateway Highlights beneath Reflect notes
    if (state.notesScope === 'chapter' && chapterHls.length) {
      let hlList = chapterHls;
      if (colorFilter !== 'all') {
        hlList = hlList.filter((h) => (h.colors || []).includes(colorFilter));
      }
      if (q) {
        hlList = hlList.filter(
          (h) =>
            (h.ref || '').toLowerCase().includes(q) ||
            (h.segments || []).some((s) => (s.text || '').toLowerCase().includes(q))
        );
      }

      html += `
        <div style="margin-top:16px;padding-top:14px;border-top:1px solid var(--border-hairline);">
          <div class="section-kicker" style="margin-bottom:8px;">● Your Bible Gateway Highlights (${chapterHls.length})</div>
          ${renderBgColorFilterBar()}
          ${
            hlList.length
              ? hlList
                  .map((h) =>
                    renderPersonalHighlightCard(h, {
                      focused:
                        state.focusedNoteVerse != null &&
                        Number(h.verse) === Number(state.focusedNoteVerse)
                    })
                  )
                  .join('')
              : `<p style="font-size:12.5px;color:var(--ink-muted);padding:8px 2px;">No highlights in this chapter matched that color/search.</p>`
          }
        </div>
      `;
    }

    // Show recovered Bible Gateway Favorites in "All Notes" view
    if (state.notesScope === 'all' && state.personalFavorites.length) {
      const favs = q
        ? state.personalFavorites.filter(
            (f) =>
              (f.ref || '').toLowerCase().includes(q) ||
              (f.text || '').toLowerCase().includes(q)
          )
        : state.personalFavorites;
      if (favs.length) {
        html += `
          <div style="margin-top:18px;padding-top:14px;border-top:1px solid var(--border-hairline);">
            <div class="section-kicker" style="margin-bottom:10px;">★ Favorited Verses · Bible Gateway (${favs.length})</div>
            ${favs
              .map((f) => {
                const isDecoded = hasChapterInCodex(f.chapterId);
                const refHtml = isDecoded
                  ? `<button class="meta-pill-btn" data-note-jump-chapter="${escapeHtml(f.chapterId)}" data-note-jump-verse="${f.verse}" style="border-color:var(--border-gold);color:var(--accent-gold);">${escapeHtml(f.ref)} ↗</button>`
                  : `<span class="personal-note-ref">${escapeHtml(f.ref)}</span>`;
                return `
                  <article class="personal-note-card" style="border-left-color:var(--accent-blue);">
                    <div class="personal-note-head">
                      ${refHtml}
                      <span class="personal-note-meta">${escapeHtml([f.version, f.date].filter(Boolean).join(' · '))}</span>
                    </div>
                    <div class="personal-note-body">“${escapeHtml(f.text)}”</div>
                  </article>
                `;
              })
              .join('')}
          </div>
        `;
      }
    }

    return html;
  }

  function renderNotesTab() {
    const d = state.chapterData;
    const chapterNotes = getNotesForChapter(state.currentId);
    const totalNotes = state.personalNotes.length;
    const totalHls = state.personalHighlights.length;
    const totalVerses = (d.verses || []).length || 1;

    const verseOptions = Array.from({ length: totalVerses }, (_, i) => {
      const vNum = i + 1;
      const sel = vNum === state.composerVerse ? 'selected' : '';
      return `<option value="${vNum}" ${sel}>${escapeHtml(d.book)} ${d.chapter}:${vNum}</option>`;
    }).join('');

    const editingNote = state.editingNoteId
      ? state.personalNotes.find((n) => n.id === state.editingNoteId)
      : null;

    const composerHtml = state.composerOpen
      ? `
        <div class="note-composer">
          <div class="note-composer-row">
            <label for="noteComposerVerse" class="section-kicker" style="margin:0;">${editingNote ? 'Editing Verse:' : 'Verse:'}</label>
            <select id="noteComposerVerse" class="chapter-select" style="max-width:190px;padding:4px 8px;font-size:12px;">
              ${verseOptions}
            </select>
          </div>
          <textarea id="noteComposerText" placeholder="Write your personal study reflection, cross-references (e.g. Isaiah 53:11, 11Q13), or links...">${escapeHtml(editingNote ? editingNote.text : '')}</textarea>
          <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:8px;">
            <button class="btn-ghost" data-toggle-composer="1" style="padding:5px 11px;font-size:12px;">Cancel</button>
            <button class="btn-primary" data-save-note="1" style="padding:5px 13px;font-size:12px;">${editingNote ? 'Update Note' : 'Save Note'}</button>
          </div>
        </div>
      `
      : '';

    const searchPlaceholder =
      state.notesScope === 'chapter'
        ? `Search ${d.book} ${d.chapter} notes & highlights...`
        : state.notesScope === 'highlights'
        ? `Search ${totalHls} colored verse highlights (e.g. Genesis 7, covenant, seed)...`
        : `Search all ${totalNotes} USCG notes (verse, keyword, scripture)...`;

    dom.inspectorBody.innerHTML = `
      <div class="notes-toolbar">
        <div class="lens-switch" role="group" aria-label="Notes scope">
          <button class="lens-btn ${state.notesScope === 'chapter' ? 'active' : ''}" data-notes-scope="chapter">Chapter (${chapterNotes.length})</button>
          <button class="lens-btn ${state.notesScope === 'all' ? 'active' : ''}" data-notes-scope="all">Notes (${totalNotes})</button>
          <button class="lens-btn ${state.notesScope === 'highlights' ? 'active' : ''}" data-notes-scope="highlights">Colors (${totalHls})</button>
        </div>
        <div class="notes-toolbar-actions">
          <button class="btn-ghost" data-toggle-composer="1" style="padding:5px 9px;font-size:11px;border-color:var(--border-gold);color:var(--accent-gold);">+ Add</button>
          <button class="btn-ghost" data-export-notes="1" style="padding:5px 8px;font-size:11px;" title="Download a complete local JSON backup of all your notes &amp; highlights">↓ JSON</button>
          <button class="btn-ghost" data-export-notes-md="1" style="padding:5px 8px;font-size:11px;" title="Export all personal study notes as clean Markdown (.md)">↓ .md</button>
          <button class="btn-ghost" data-import-notes="1" style="padding:5px 8px;font-size:11px;" title="Restore or merge a previously exported JSON notes backup">↑ Import</button>
          <input id="notesImportFile" type="file" accept=".json,application/json" hidden />
        </div>
      </div>
      <div id="notesImportStatus" class="notes-import-status" hidden></div>

      ${composerHtml}

      <input
        id="notesSearchInput"
        class="notes-search"
        type="search"
        value="${escapeHtml(state.notesQuery)}"
        placeholder="${escapeHtml(searchPlaceholder)}"
        aria-label="Search personal study notes and highlights"
      />

      <div id="notesResultsList">
        ${renderNotesListContent()}
      </div>
    `;
  }

  function renderBlueprintTab() {
    const d = state.chapterData;
    const signals = state.flatSignals;

    const signalItemsHtml = signals
      .map((s) => {
        const cat = CATEGORY_META[s.hl.type] || CATEGORY_META.lxx_bridge;
        const selected = s.uid === state.selectedUid ? 'is-selected' : '';
        return `
          <button class="signal-item ${selected}" data-select-signal="${s.uid}">
            <div class="signal-item-head">
              <span class="type-badge type-${s.hl.type}" style="padding:2px 8px;font-size:9.5px;"><span class="badge-glyph">${cat.glyph}</span> ${escapeHtml(cat.label)}</span>
              <span class="signal-verse-tag">v.${s.verseNum}</span>
            </div>
            <div class="signal-phrase-title">“${escapeHtml(s.hl.phrase)}”</div>
            <div class="signal-preview-line">${escapeHtml(s.hl.preview || '')}</div>
          </button>
        `;
      })
      .join('');

    const activeAnchors = Array.from(
      new Set([
        ...(d.anchors || []),
        ...signals.map((s) => s.hl.anchor).filter(Boolean)
      ])
    );

    const anchorsHtml = activeAnchors
      .map((key) => ANCHOR_META[key])
      .filter(Boolean)
      .map(
        (a) => `
          <div class="anchor-card">
            <div class="section-kicker" style="margin-bottom:3px;color:var(--accent-gold);">${escapeHtml(a.code)}</div>
            <div class="anchor-card-title">${escapeHtml(a.title)}</div>
            <div class="anchor-card-desc">${escapeHtml(a.desc)}</div>
          </div>
        `
      )
      .join('');

    dom.inspectorBody.innerHTML = `
      <div class="section-kicker">Chapter Signal Sequence</div>
      <div class="signal-list">${signalItemsHtml}</div>

      ${
        anchorsHtml
          ? `<div class="section-kicker">Active Theological Anchors</div>${anchorsHtml}`
          : ''
      }
    `;
  }

  function renderExhibitContent(ex) {
    if (!ex) return '';
    const exType = ex.type || ex.kind;

    if (exType === 'table') {
      const cols = ex.columns || [];
      const rows = ex.rows || [];
      return `
        <div class="exhibit-table-wrap">
          <table class="exhibit-table">
            <thead>
              <tr>${cols.map((c) => `<th>${escapeHtml(c)}</th>`).join('')}</tr>
            </thead>
            <tbody>
              ${rows
                .map((r) => `<tr>${r.map((cell) => `<td>${formatInlineMarkdown(cell)}</td>`).join('')}</tr>`)
                .join('')}
            </tbody>
          </table>
        </div>
      `;
    }

    if (exType === 'timeline') {
      const steps = ex.steps || [];
      return `
        <div class="exhibit-timeline">
          ${steps
            .map(
              (st) => `
              <div class="tl-step">
                <div class="tl-step-head">
                  <span class="tl-marker">${escapeHtml(st.marker || st.phase || '')}</span>
                  ${st.verse ? `<button class="chiasm-verse-btn" data-jump-verse="${escapeHtml(st.verse)}">v.${escapeHtml(st.verse)}</button>` : ''}
                </div>
                <div class="tl-title">${escapeHtml(st.title || '')}</div>
                <div class="tl-detail">${formatInlineMarkdown(st.detail || '')}</div>
              </div>
            `
            )
            .join('')}
        </div>
      `;
    }

    if (exType === 'diagram') {
      return `
        <div class="exhibit-diagram-frame">${sanitizeSvg(ex.svg || '')}</div>
        ${ex.caption ? `<p class="exhibit-caption">${formatInlineMarkdown(ex.caption)}</p>` : ''}
      `;
    }

    if (exType === 'image') {
      return `
        <figure class="exhibit-image-frame">
          <img src="${escapeHtml(ex.src || '')}" alt="${escapeHtml(ex.alt || ex.title || 'Study illustration')}" data-open-exhibit="${escapeHtml(ex.id)}" />
          ${ex.caption ? `<figcaption class="exhibit-caption">${formatInlineMarkdown(ex.caption)}</figcaption>` : ''}
          ${ex.credit ? `<div class="exhibit-credit">${escapeHtml(ex.credit)}</div>` : ''}
        </figure>
      `;
    }

    if (exType === 'chiasm') {
      const levels = ex.levels || [];
      return `
        <div class="exhibit-chiasm">
          ${levels
            .map((lv) => {
              const indentPx = Math.min(4, Number(lv.indent) || 0) * 16;
              return `
                <div class="chiasm-row ${lv.hinge ? 'is-hinge' : ''}" style="margin-left:${indentPx}px;">
                  <span class="chiasm-code">${escapeHtml(lv.code || '')}</span>
                  <span class="chiasm-text">${formatInlineMarkdown(lv.text || '')}</span>
                  ${lv.verse ? `<button class="chiasm-verse-btn" data-jump-verse="${escapeHtml(lv.verse)}">v.${escapeHtml(lv.verse)}</button>` : ''}
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    return `<p class="analysis-text">${escapeHtml(ex.caption || '')}</p>`;
  }

  function renderExhibitsTab() {
    const exhibits = getChapterExhibits();
    if (!exhibits.length) {
      dom.inspectorBody.innerHTML = `
        <div style="padding:28px 8px;text-align:center;color:var(--ink-muted);">
          <p style="font-size:13px;line-height:1.6;">No study plates attached to this chapter.</p>
        </div>
      `;
      return;
    }

    dom.inspectorBody.innerHTML = `
      <div class="section-kicker">${escapeHtml(state.chapterData.book)} ${state.chapterData.chapter} · Study Plates (${exhibits.length})</div>
      <div class="exhibits-stack">
        ${exhibits
          .map((ex) => {
            const kindLabel = EXHIBIT_KIND_LABELS[ex.type] || 'Study Plate';
            const verseChips = (ex.verses || [])
              .map((v) => `<button class="chiasm-verse-btn" data-jump-verse="${escapeHtml(v)}">v.${escapeHtml(v)}</button>`)
              .join('');

            return `
              <article class="exhibit-card">
                <div class="exhibit-card-head">
                  <div>
                    <div class="exhibit-kind">${escapeHtml(kindLabel)}</div>
                    <h3 class="exhibit-title">${escapeHtml(ex.title || '')}</h3>
                    ${ex.subtitle ? `<p class="exhibit-subtitle">${escapeHtml(ex.subtitle)}</p>` : ''}
                  </div>
                  <button class="exhibit-expand-btn" data-open-exhibit="${escapeHtml(ex.id)}" title="Open full-width view">⤢ Expand</button>
                </div>
                <div class="exhibit-card-body">
                  ${renderExhibitContent(ex)}
                </div>
                ${
                  verseChips
                    ? `<div class="exhibit-card-foot"><span style="font-family:var(--font-mono);font-size:10px;color:var(--ink-muted);margin-right:4px;">Linked Verses:</span>${verseChips}</div>`
                    : ''
                }
              </article>
            `;
          })
          .join('')}
      </div>
    `;
  }

  function openExhibitLightbox(exhibitId) {
    const ex = getExhibitById(exhibitId);
    if (!ex) return;

    const kindLabel = EXHIBIT_KIND_LABELS[ex.type] || 'Study Plate';
    dom.lightboxKicker.textContent = `${state.chapterData.book} ${state.chapterData.chapter} · ${kindLabel}`;
    dom.lightboxTitle.textContent = ex.title || '';
    dom.lightboxSubtitle.textContent = ex.subtitle || '';
    dom.lightboxSubtitle.hidden = !ex.subtitle;
    dom.lightboxBody.innerHTML = renderExhibitContent(ex);

    const verseChips = (ex.verses || [])
      .map((v) => `<button class="meta-pill-btn" data-jump-verse="${escapeHtml(v)}">Jump to v.${escapeHtml(v)}</button>`)
      .join('');

    dom.lightboxFooter.innerHTML = `
      <div style="display:flex;align-items:center;flex-wrap:wrap;gap:6px;">
        ${verseChips}
      </div>
      <span style="font-family:var(--font-mono);font-size:10.5px;color:var(--ink-muted);">Press Esc or click outside to close</span>
    `;

    openModal(dom.exhibitLightbox);
  }

  function jumpToVerse(verseRef, { keepTab = false } = {}) {
    const num = parseInt(String(verseRef), 10);
    if (Number.isNaN(num)) return;

    closeModal(dom.exhibitLightbox);

    const matchSig = state.flatSignals.find((s) => s.verseNum === num);
    if (matchSig && !keepTab) {
      selectSignal(matchSig.uid, { scrollIntoView: true, switchToDecoder: true });
      return;
    }

    const row = dom.versesList.querySelector(`.verse-row[data-verse="${num}"]`);
    if (row) {
      row.scrollIntoView({ behavior: 'smooth', block: 'center' });
      row.classList.remove('clock-pulse');
      void row.offsetWidth;
      row.classList.add('clock-pulse');
    }
  }

  const PROPHECY_MAP_TRACKS = {
    daniel: {
      label: 'Daniel & End-Time Pivots',
      nodes: [
        { era: 'Stage 1 · Head of Gold', title: 'Babylon & Seven Times', ref: 'Daniel 4:16', ch: 'daniel_4', v: 16, desc: 'Nebuchadnezzar’s “seven times” humbling establishes heaven’s rule over every empire (Dan 2:38; 4:25).' },
        { era: 'Stage 2 · Silver & Ram', title: 'Medo-Persia & Cyrus’s Decree', ref: 'Daniel 8:20', ch: 'daniel_8', v: 20, desc: 'Medes and Persians topple Babylon; Cyrus’s decree unlocks the 70-Weeks countdown (Isa 45:1; Dan 9:25).' },
        { era: 'Stage 3 · Bronze & 4 Horns', title: 'Greece → 4 Generals (North / South)', ref: 'Daniel 11:3–4', ch: 'daniel_11', v: 4, desc: 'Alexander’s empire fractures to the four winds; Seleucid North vs. Ptolemaic South frame Judea.' },
        { era: 'Stage 4 · Raiser of Taxes', title: 'The Exactor Before the Vile Person', ref: 'Daniel 11:20', ch: 'daniel_11', v: 20, desc: 'Immediately preceding the contemptible ruler stands one sending a tax-collector through the glory of the kingdom.' },
        { era: 'Stage 5 · Abomination Pivot', title: 'Lawless One & Restrained Hour', ref: '2 Thess 2:3–8', ch: '2_thessalonians_2', v: 3, desc: 'Antiochus IV (Dan 11:31) foreshadows the final man of lawlessness seated in the sanctuary (Matt 24:15; Dan 9:27).' },
        { era: 'Stage 6 · Olivet & Regrafting', title: 'Times of the Gentiles Fulfilled', ref: 'Luke 21:24', ch: 'luke_21', v: 24, desc: 'Jerusalem’s treading down ends, the partial hardening lifts, and Judah looks on the Pierced One (Rom 11:25; Zech 12:10).' },
        { era: 'Stage 7 · Stone Cut Without Hands', title: 'Son of Man & Iron-Rod Kingdom', ref: 'Daniel 7:13–14', ch: 'daniel_7', v: 13, desc: 'The Kingdom is given to the Son of Man and the saints forever, shattering the metallic image (Ps 2:9; Rev 19–20).' }
      ]
    },
    macro: {
      label: 'Macro-Clocks & Covenants',
      nodes: [
        { era: 'Clock 1 · 7-Day Blueprint', title: 'Creation Week & 1,000-Year Day', ref: 'Psalm 90:4', ch: 'psalm_90', v: 4, desc: 'A thousand years in God’s sight are as yesterday — echoed by 2 Peter 3:8 and the Sabbath Millennium (Rev 20).' },
        { era: 'Clock 2 · Jubilee Mathematics', title: '490 Years & 11Q13 Tenth Jubilee', ref: 'Daniel 9:24', ch: 'daniel_9', v: 24, desc: 'Seventy weeks of years (10 Jubilees) decree the end of transgression, sealed atonement, and Messiah the Prince.' },
        { era: 'Clock 3 · Two Days → Third Day', title: 'Hosea 6:2 & Road to Emmaus', ref: 'Luke 24:21', ch: 'luke_24', v: 21, desc: '“Today is the third day” — linking Jonah’s sign, Hosea 6:2, and Jeremiah 28’s “two full years” to Resurrection & national revival.' },
        { era: 'Clock 4 · Dry Bones & Two Sticks', title: 'Israel’s Breath & Re-unification', ref: 'Ezekiel 37:11', ch: 'ezekiel_37', v: 11, desc: 'Bones assemble before breath enters — Israel’s physical return precedes national spiritual awakening under One Shepherd (Ezek 34:23).' },
        { era: 'Clock 5 · Gog & Final Harvest', title: 'Latter-Years Invasion & Day of YHWH', ref: 'Ezekiel 38:8', ch: 'ezekiel_38', v: 8, desc: 'In the latter years a northern coalition moves against unwalled Israel, answered directly by the Lord’s own intervention (Isa 34; Rev 20).' }
      ]
    }
  };

  function renderClocksTab() {
    const cx = 170;
    const cy = 170;

    // Determine which clocks have matching verses in the current chapter
    const matchesByClock = {};
    CLOCK_RINGS.forEach((c) => (matchesByClock[c.id] = []));
    state.flatSignals.forEach((s) => {
      if (s.hl.clock && matchesByClock[s.hl.clock]) {
        matchesByClock[s.hl.clock].push(s);
      }
    });

    // Build SVG concentric rings (outermost to innermost so inner rings receive clicks cleanly)
    const ringsSvg = CLOCK_RINGS.map((ring) => {
      const isActive = state.selectedClockId === ring.id;
      const hasMatch = matchesByClock[ring.id].length > 0;
      const strokeDash = ring.epistemic === 'inconclusive' ? 'stroke-dasharray="4 4"' : '';

      // Place a luminous indicator dot on the right horizon if this chapter triggers that clock
      const matchDot = hasMatch
        ? `<circle cx="${cx + ring.radius}" cy="${cy}" r="4.5" fill="${ring.color}" stroke="var(--bg-surface)" stroke-width="1.5"/>`
        : '';

      return `
        <g class="clock-ring ${isActive ? 'active' : ''} ${hasMatch ? 'has-match' : ''}" data-clock-id="${ring.id}" style="color:${ring.color}">
          <circle class="ring-fill" cx="${cx}" cy="${cy}" r="${ring.radius}" fill="${ring.color}" fill-opacity="${isActive ? 0.14 : 0.035}" />
          <circle class="ring-stroke" cx="${cx}" cy="${cy}" r="${ring.radius}" fill="none" stroke="${ring.color}" stroke-opacity="${isActive ? 1 : 0.42}" stroke-width="${isActive ? 3 : 1.5}" ${strokeDash} />
          <text class="clock-label" x="${cx}" y="${cy - ring.radius + 16}" text-anchor="middle">${escapeHtml(ring.shortLabel)}</text>
          ${matchDot}
        </g>
      `;
    }).join('');

    // Subtle astrolabe crosshairs
    const crosshairs = `
      <line x1="${cx}" y1="16" x2="${cx}" y2="324" stroke="var(--border-hairline)" stroke-dasharray="2 4"/>
      <line x1="16" y1="${cy}" x2="324" y2="${cy}" stroke="var(--border-hairline)" stroke-dasharray="2 4"/>
    `;

    const activeRing = CLOCK_RINGS.find((r) => r.id === state.selectedClockId) || CLOCK_RINGS[0];
    const conf = CONFIDENCE_META[activeRing.epistemic] || CONFIDENCE_META.strong_echo;
    const chapterMatches = matchesByClock[activeRing.id] || [];

    const matchesHtml = chapterMatches.length
      ? `
        <div class="section-kicker" style="margin-top:12px;">Triggered in ${escapeHtml(state.chapterData.book)} ${state.chapterData.chapter}</div>
        <div class="clock-matches">
          ${chapterMatches
            .map(
              (s) =>
                `<button class="meta-pill-btn" data-select-signal="${s.uid}">v.${s.verseNum} · “${escapeHtml(s.hl.phrase.slice(0, 32))}${s.hl.phrase.length > 32 ? '…' : ''}”</button>`
            )
            .join('')}
        </div>
      `
      : `<div style="font-size:11.5px;color:var(--ink-muted);margin-top:8px;">No direct verse triggers on this ring in ${escapeHtml(state.chapterData.book)} ${state.chapterData.chapter}.</div>`;

    const clockRefList = (activeRing.refs || '')
      .split('·')
      .map((s) => s.trim())
      .filter(Boolean);
    const activeClockPeek =
      state.activePeekRef && clockRefList.includes(state.activePeekRef) ? state.activePeekRef : null;

    dom.inspectorBody.innerHTML = `
      <div class="section-kicker" style="text-align:center;">Nested Prophetic Clocks Astrolabe</div>
      <div class="astrolabe-wrap">
        <svg class="astrolabe-svg" viewBox="0 0 340 340" role="img" aria-label="Interactive Nested Eschatological Clocks">
          ${crosshairs}
          ${ringsSvg}
        </svg>
        <div style="font-family:var(--font-mono);font-size:10px;color:var(--ink-muted);margin-top:4px;">
          Click any concentric ring · Solid dots = active in this chapter
        </div>
      </div>

      <div class="clock-detail-card">
        <div class="badge-row" style="margin-bottom:8px;">
          <span style="font-family:var(--font-mono);font-size:10px;text-transform:uppercase;letter-spacing:0.08em;color:${activeRing.color};font-weight:700;">Active Interval</span>
          <span class="confidence-badge conf-${activeRing.epistemic}">${escapeHtml(conf.label)}</span>
        </div>
        <h3 class="clock-detail-title">${escapeHtml(activeRing.label)}</h3>
        <div class="nt-chips" style="margin-bottom:10px;">
          ${renderRefChips(clockRefList)}
        </div>
        ${activeClockPeek ? `<div style="margin-bottom:12px;">${renderPeekCard(activeClockPeek)}</div>` : ''}
        <p class="clock-detail-desc">${escapeHtml(activeRing.desc)}</p>

        <div class="greek-marker-box">
          <strong>Greek / Lexical Marker:</strong> ${activeRing.greekNote}
        </div>

        ${matchesHtml}
      </div>

      <section class="prophecy-map-section" aria-label="Interactive Prophetic Sequence Map">
        <div class="prophecy-map-head">
          <div class="section-kicker" style="margin:0;">Interactive Prophecy &amp; Typology Trail</div>
          <div class="lens-switch prophecy-track-switch" role="group" aria-label="Prophecy track">
            <button type="button" class="lens-btn ${state.prophecyTrack === 'daniel' ? 'active' : ''}" data-prophecy-track="daniel">Daniel &amp; End-Times</button>
            <button type="button" class="lens-btn ${state.prophecyTrack === 'macro' ? 'active' : ''}" data-prophecy-track="macro">Macro-Clocks</button>
          </div>
        </div>
        <div class="prophecy-timeline">
          ${(PROPHECY_MAP_TRACKS[state.prophecyTrack] || PROPHECY_MAP_TRACKS.daniel).nodes
            .map((node, idx) => {
              const isHere = state.currentId === node.ch;
              return `
                <button type="button" class="prophecy-node ${isHere ? 'is-current' : ''}" data-prophecy-jump="${escapeHtml(node.ch)}" data-prophecy-verse="${node.v}">
                  <span class="prophecy-node-rail" aria-hidden="true">
                    <span class="prophecy-node-dot">${idx + 1}</span>
                    <span class="prophecy-node-line"></span>
                  </span>
                  <span class="prophecy-node-body">
                    <span class="prophecy-node-top">
                      <span class="prophecy-node-era">${escapeHtml(node.era)}</span>
                      <span class="prophecy-node-ref">${escapeHtml(node.ref)} ↗</span>
                    </span>
                    <span class="prophecy-node-title">${escapeHtml(node.title)}</span>
                    <span class="prophecy-node-desc">${escapeHtml(node.desc)}</span>
                  </span>
                </button>
              `;
            })
            .join('')}
        </div>
      </section>
    `;
  }

  /* ------------------------------------------------------------------------
     9. SELECTION, STEPPER & TOOLTIP INTERACTIONS
     ------------------------------------------------------------------------ */
  function selectSignal(uid, { scrollIntoView = false, switchToDecoder = true, syncTrail = true } = {}) {
    if (!uid) return;
    state.selectedUid = uid;
    state.activePeekRef = null;
    if (switchToDecoder) {
      state.activeTab = 'decoder';
      state.decoderView = 'signals';
      state.focusedGlossId = null;
    }

    // Ensure lens isn't veiled when actively inspecting a signal
    if (state.lensMode === 'veiled') setLensMode('decoded');

    if (syncTrail) syncCurrentTrailStop();

    renderVerses();
    renderInspector();
    updateStepper();

    if (scrollIntoView) {
      const sig = getSignalByUid(uid);
      if (sig) {
        const row = dom.versesList.querySelector(`.verse-row[data-verse="${sig.verseNum}"]`);
        if (row) row.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    }
  }

  function stepSignal(delta) {
    const list = getVisibleSignals();
    if (!list.length) return;
    const idx = list.findIndex((s) => s.uid === state.selectedUid);
    const nextIdx = idx === -1 ? 0 : (idx + delta + list.length) % list.length;
    selectSignal(list[nextIdx].uid, { scrollIntoView: true, switchToDecoder: true });
  }

  function updateStepper() {
    const list = getVisibleSignals();
    const idx = list.findIndex((s) => s.uid === state.selectedUid);
    dom.stepCounter.textContent = list.length ? `${idx === -1 ? 0 : idx + 1} / ${list.length}` : '0 / 0';
    dom.prevSignalBtn.disabled = list.length <= 1;
    dom.nextSignalBtn.disabled = list.length <= 1;
  }

  function setLensMode(mode) {
    if (!mode) return;
    state.lensMode = mode;
    dom.workspace.classList.remove('mode-veiled', 'mode-decoded', 'mode-xray');
    dom.workspace.classList.add(`mode-${mode}`);
    document.querySelectorAll('.lens-btn[data-mode]').forEach((b) => {
      b.classList.toggle('active', b.dataset.mode === mode);
    });
    hideTooltip();
    renderVerses();
  }

  function applyScale(scale) {
    const clamped = Math.min(1.6, Math.max(0.9, Number(scale) || 1.0));
    state.textScale = clamped;
    document.documentElement.style.setProperty('--text-scale', String(clamped));
    localStorage.setItem('emmaus_scale', String(clamped));
    const pct = `${Math.round(clamped * 100)}%`;
    dom.scaleResetBtn.textContent = pct;
    if (dom.mobileScaleReadout) dom.mobileScaleReadout.textContent = pct;
    dom.scaleDownBtn.disabled = clamped <= SCALE_STEPS[0] + 0.001;
    dom.scaleUpBtn.disabled = clamped >= SCALE_STEPS[SCALE_STEPS.length - 1] - 0.001;
  }

  function stepScale(dir) {
    let idx = SCALE_STEPS.findIndex((s) => Math.abs(s - state.textScale) < 0.02);
    if (idx === -1) idx = 1;
    const nextIdx = Math.min(SCALE_STEPS.length - 1, Math.max(0, idx + dir));
    applyScale(SCALE_STEPS[nextIdx]);
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('emmaus_theme', theme);
    if (theme === 'parchment') {
      dom.themeIcon.textContent = '☾';
      dom.themeLabel.textContent = 'Vigil';
      if (dom.mobileThemeIcon) dom.mobileThemeIcon.textContent = '☾';
      if (dom.mobileThemeLabel) dom.mobileThemeLabel.textContent = 'Switch to Vigil Dark';
    } else {
      dom.themeIcon.textContent = '☀';
      dom.themeLabel.textContent = 'Parchment';
      if (dom.mobileThemeIcon) dom.mobileThemeIcon.textContent = '☀';
      if (dom.mobileThemeLabel) dom.mobileThemeLabel.textContent = 'Switch to Parchment';
    }
  }

  function showTooltip(targetEl, uid, evt = null) {
    if (state.lensMode === 'veiled') return;
    const sig = getSignalByUid(uid);
    if (!sig) return;

    if (state.tooltipHideTimer) {
      clearTimeout(state.tooltipHideTimer);
      state.tooltipHideTimer = null;
    }
    hideGlossPopover(false);

    // Avoid jarring reposition when cursor moves across child nodes of the same open highlight
    const alreadyOpenSame = state.activeTooltipUid === uid && dom.tooltip.classList.contains('visible');
    state.activeTooltipUid = uid;

    const cat = CATEGORY_META[sig.hl.type] || CATEGORY_META.lxx_bridge;
    const conf = CONFIDENCE_META[sig.hl.confidence || 'high'] || CONFIDENCE_META.high;

    dom.tooltip.classList.remove('type-lxx_bridge', 'type-legal_covenant', 'type-second_temple', 'type-typology_clock');
    dom.tooltip.classList.add(`type-${sig.hl.type}`);

    const dssTip = normalizeDssWitness(sig.hl.dss_witness);
    dom.tooltipType.innerHTML = `<span style="color:${cat.colorVar};">${cat.glyph}</span> <span style="color:${cat.colorVar};">${escapeHtml(cat.label)}</span>${
      dssTip ? ` <span class="dss-mini-pill" style="margin-left:5px;">⛨ ${escapeHtml(dssTip.scroll)}</span>` : ''
    }`;
    dom.tooltipConf.textContent = `v.${sig.verseNum} · ${conf.label}`;

    if (dom.tooltipPhrase) {
      dom.tooltipPhrase.textContent = `“${sig.hl.phrase || ''}”`;
      dom.tooltipPhrase.hidden = !sig.hl.phrase;
    }

    const previewTxt = String(sig.hl.preview || '').trim();
    const noteTxt = String(sig.hl.note || '').trim();
    const primaryTxt = previewTxt || noteTxt;
    dom.tooltipBody.innerHTML = formatInlineMarkdown(primaryTxt);

    if (dom.tooltipNote) {
      const hasExtraNote = Boolean(noteTxt && noteTxt !== previewTxt);
      const dssTipHtml = dssTip
        ? `<div class="tooltip-dss-line"><strong>⛨ DSS (${escapeHtml(dssTip.scroll)} · ${escapeHtml(dssTip.date)}):</strong> ${formatInlineMarkdown(dssTip.text)}</div>`
        : '';
      dom.tooltipNote.hidden = !hasExtraNote && !dssTipHtml;
      dom.tooltipNote.innerHTML = (hasExtraNote ? formatNoteHtml(noteTxt) : '') + dssTipHtml;
    }

    if (!alreadyOpenSame && dom.tooltipScroll) {
      dom.tooltipScroll.scrollTop = 0;
    }

    dom.tooltip.classList.add('visible');
    dom.tooltip.setAttribute('aria-hidden', 'false');

    if (alreadyOpenSame) return;

    const rect = targetEl.getBoundingClientRect();
    const tipRect = dom.tooltip.getBoundingClientRect();
    const minTop = Math.max(64, (document.querySelector('.topbar')?.offsetHeight || 58) + 8);
    const maxTop = Math.max(minTop, window.innerHeight - tipRect.height - 12);

    const anchorX = evt && typeof evt.clientX === 'number' ? evt.clientX : rect.left + rect.width / 2;
    const anchorTopY = evt && typeof evt.clientY === 'number' ? evt.clientY - 10 : rect.top;
    const anchorBotY = evt && typeof evt.clientY === 'number' ? evt.clientY + 14 : rect.bottom;

    let left = anchorX - tipRect.width / 2;
    left = Math.max(12, Math.min(left, window.innerWidth - tipRect.width - 12));

    let top = anchorTopY - tipRect.height - 6;
    if (top < minTop) top = anchorBotY + 6;
    top = Math.max(minTop, Math.min(top, maxTop));

    dom.tooltip.style.left = `${left}px`;
    dom.tooltip.style.top = `${top}px`;
  }

  function scheduleHideTooltip() {
    if (state.tooltipHideTimer) clearTimeout(state.tooltipHideTimer);
    state.tooltipHideTimer = setTimeout(() => {
      hideTooltip(true);
    }, 220);
  }

  function hideTooltip(force = true) {
    if (state.tooltipHideTimer) {
      clearTimeout(state.tooltipHideTimer);
      state.tooltipHideTimer = null;
    }
    state.activeTooltipUid = null;
    dom.tooltip.classList.remove('visible');
    dom.tooltip.setAttribute('aria-hidden', 'true');
  }

  function clearGlossActiveMarkers() {
    dom.versesList.querySelectorAll('.lxx-gloss.is-active').forEach((el) => el.classList.remove('is-active'));
  }

  function showGlossPopover(anchorEl, gid, { pin = false } = {}) {
    const entry = state.glossMap[gid];
    if (!entry || !dom.glossPopover) return;

    if (state.glossHideTimer) {
      clearTimeout(state.glossHideTimer);
      state.glossHideTimer = null;
    }

    hideTooltip();
    state.activeGlossId = gid;
    if (pin) state.pinnedGlossId = gid;

    const isNT = state.chapterData?.testament === 'NT';
    const g = normalizeGloss(entry.gloss, isNT);
    const heb = g.hebrew ? splitScriptAndGloss(g.hebrew) : { script: '', gloss: '' };
    const grk = g.greek ? splitScriptAndGloss(g.greek) : { script: '', gloss: '' };
    if (dom.glossPopNum) dom.glossPopNum.textContent = String(entry.num);
    dom.glossPopTag.textContent = g.tag;
    dom.glossPopGreek.textContent = grk.script || '';
    dom.glossPopGreek.hidden = !grk.script;
    if (dom.glossPopHebrew) {
      dom.glossPopHebrew.textContent = heb.script || '';
      dom.glossPopHebrew.hidden = !heb.script;
    }
    dom.glossPopPhrase.textContent = `“${g.phrase}”`;
    dom.glossPopTip.innerHTML = formatInlineMarkdown(g.tip);

    const scrollBox = dom.glossPopover.querySelector('.gloss-pop-scroll');
    if (scrollBox) scrollBox.scrollTop = 0;

    dom.glossPopover.classList.toggle('is-pinned', Boolean(state.pinnedGlossId));
    dom.glossPopover.classList.add('visible');
    dom.glossPopover.setAttribute('aria-hidden', 'false');

    clearGlossActiveMarkers();
    const wrap = anchorEl.closest('.lxx-gloss') || anchorEl;
    wrap.classList.add('is-active');

    const rect = anchorEl.getBoundingClientRect();
    const popRect = dom.glossPopover.getBoundingClientRect();
    const minTop = Math.max(64, (document.querySelector('.topbar')?.offsetHeight || 58) + 8);
    const maxTop = Math.max(minTop, window.innerHeight - popRect.height - 12);

    let left = rect.left + rect.width / 2 - popRect.width / 2;
    left = Math.max(12, Math.min(left, window.innerWidth - popRect.width - 12));

    let top = rect.top - popRect.height - 10;
    if (top < minTop) top = rect.bottom + 10;
    top = Math.max(minTop, Math.min(top, maxTop));

    dom.glossPopover.style.left = `${left}px`;
    dom.glossPopover.style.top = `${top}px`;
  }

  function scheduleHideGlossPopover() {
    if (state.pinnedGlossId) return;
    if (state.glossHideTimer) clearTimeout(state.glossHideTimer);
    state.glossHideTimer = setTimeout(() => {
      hideGlossPopover(false);
    }, 140);
  }

  function hideGlossPopover(force = false) {
    if (!force && state.pinnedGlossId) return;
    if (state.glossHideTimer) {
      clearTimeout(state.glossHideTimer);
      state.glossHideTimer = null;
    }
    state.activeGlossId = null;
    if (force) state.pinnedGlossId = null;
    if (dom.glossPopover) {
      dom.glossPopover.classList.remove('visible', 'is-pinned');
      dom.glossPopover.setAttribute('aria-hidden', 'true');
    }
    clearGlossActiveMarkers();
  }

  /* ------------------------------------------------------------------------
     9b. FLOATING VERSE REFERENCE SUB-POPUP (Live Scripture Preview + Jump)
     ------------------------------------------------------------------------ */
  const vrefFetchPromises = {};

  async function fetchChapterDataForPreview(chapterId) {
    if (!chapterId) return null;
    if (state.cache[chapterId]) return state.cache[chapterId];
    if (vrefFetchPromises[chapterId]) return vrefFetchPromises[chapterId];

    // Live Brenton/KJV chapter file first; the embedded (WEB) samples are only an offline file:// fallback
    const entry = getManifestById(chapterId);
    const fileUrl = entry?.file || `chapters/${chapterId}.json`;
    vrefFetchPromises[chapterId] = fetch(fileUrl, { cache: 'no-cache' })
      .then((res) => (res.ok ? res.json() : null))
      .catch(() => null)
      .then((data) => {
        const result = data || EMBEDDED_CHAPTERS[chapterId] || null;
        if (result) state.cache[chapterId] = result;
        return result;
      })
      .finally(() => {
        delete vrefFetchPromises[chapterId];
      });
    return vrefFetchPromises[chapterId];
  }

  function positionVerseRefPopover(anchorEl) {
    if (!dom.vrefPopover || !anchorEl) return;
    const rect = anchorEl.getBoundingClientRect();
    const popRect = dom.vrefPopover.getBoundingClientRect();
    const minTop = Math.max(64, (document.querySelector('.topbar')?.offsetHeight || 58) + 8);
    const maxTop = Math.max(minTop, window.innerHeight - popRect.height - 12);

    let left = rect.left + rect.width / 2 - popRect.width / 2;
    left = Math.max(12, Math.min(left, window.innerWidth - popRect.width - 12));

    let top = rect.bottom + 8;
    if (top + popRect.height > window.innerHeight - 12) {
      const above = rect.top - popRect.height - 8;
      if (above >= minTop) top = above;
    }
    top = Math.max(minTop, Math.min(top, maxTop));

    dom.vrefPopover.style.left = `${left}px`;
    dom.vrefPopover.style.top = `${top}px`;
  }

  /* ---- Wording clusters: highlight in a verse preview the words the note around the link is quoting ---- */
  const GREEK_LETTER_RE = /[Ͱ-Ͽἀ-῿]/g;
  const greekChapterCache = {};
  const greekChapterFetches = {};

  function isMostlyGreek(str = '') {
    const greek = (str.match(GREEK_LETTER_RE) || []).length;
    const latin = (str.match(/[A-Za-z]/g) || []).length;
    return greek > latin;
  }

  /** Greek text of a codex chapter (greek/<chapterId>.json, built by tools/build_greek.py), fetched on demand */
  function fetchGreekChapter(chapterId) {
    if (Object.prototype.hasOwnProperty.call(greekChapterCache, chapterId)) return Promise.resolve(greekChapterCache[chapterId]);
    if (!greekChapterFetches[chapterId]) {
      greekChapterFetches[chapterId] = fetch(`greek/${chapterId}.json`, { cache: 'no-cache' })
        .then((res) => (res.ok ? res.json() : null))
        .catch(() => null)
        .then((d) => {
          greekChapterCache[chapterId] = d && d.v ? d.v : null;
          delete greekChapterFetches[chapterId];
          return greekChapterCache[chapterId];
        });
    }
    return greekChapterFetches[chapterId];
  }

  /**
   * Quoted wording near a verse link: English “…” quotations and runs of ≥2 Greek words, from about 120 characters
   * before to 240 after the link inside its text block. Returns { block, quotes: [{ text, start, end, greek }] }.
   */
  function collectNearbyQuotes(anchor) {
    let block = anchor.parentElement;
    while (block && block !== document.body && /^(inline|contents)$/.test(getComputedStyle(block).display)) {
      block = block.parentElement;
    }
    if (!block || block === document.body) return null;
    const full = block.textContent || '';
    const pre = document.createRange();
    pre.setStart(block, 0);
    pre.setEndBefore(anchor);
    const at = pre.toString().length;
    const lo = Math.max(0, at - 120);
    const hi = Math.min(full.length, at + (anchor.textContent || '').length + 240);
    const quotes = [];
    const push = (text, start, greek) => {
      const end = start + text.length;
      if (end < lo || start > hi || text.trim().length < 5) return;
      quotes.push({ text, start, end, greek, dist: start >= at ? start - at : at - end });
    };
    let m;
    const enRe = /[“"]([^”"]{5,240})[”"]/g;
    while ((m = enRe.exec(full))) if (!isMostlyGreek(m[1])) push(m[1], m.index + 1, false);
    const gw = '[\\u0370-\\u03FF\\u1F00-\\u1FFF][\\u0370-\\u03FF\\u1F00-\\u1FFF\\u0300-\\u036f’\'᾽ʼ]*';
    const grRe = new RegExp(`${gw}(?:[\\s,·;.]+${gw})+`, 'g');
    while ((m = grRe.exec(full))) push(m[0], m.index, true);
    quotes.sort((a, b) => a.dist - b.dist);
    return quotes.length ? { block, quotes: quotes.slice(0, 8) } : null;
  }

  /** Best wording match across the previewed verses: { verse, start, end, quoteIndex, score } or null */
  function bestClusterInVerses(verses, quotes) {
    const M = window.EmmausWordingMatch;
    if (!M || !quotes.length) return null;
    let best = null;
    for (const v of verses) {
      if (!v.text) continue;
      const r = M.findCluster(v.text, quotes.map((q) => q.text));
      if (r && (!best || r.score > best.score)) best = { ...r, verse: v.verse, key: v.key, chapterId: v.chapterId };
    }
    return best;
  }

  function markedVerseHtml(text, match) {
    if (!match) return renderLetteredMarkers(escapeHtml(text));
    return renderLetteredMarkers(
      `${escapeHtml(text.slice(0, match.start))}<mark class="vref-cluster">${escapeHtml(
        text.slice(match.start, match.end)
      )}</mark>${escapeHtml(text.slice(match.end))}`
    );
  }

  /** Tint the quoted words in the parent note that the preview matched (CSS Custom Highlight API; no DOM changes) */
  function setParentClusterHighlight(block, quotes) {
    if (typeof CSS === 'undefined' || !CSS.highlights || typeof Highlight === 'undefined') return;
    CSS.highlights.delete('emmaus-cluster');
    if (!block || !quotes.length || !block.isConnected) return;
    const ranges = [];
    for (const q of quotes) {
      const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
      const range = document.createRange();
      let pos = 0;
      let started = false;
      let node;
      while ((node = walker.nextNode())) {
        const len = node.nodeValue.length;
        if (!started && q.start <= pos + len) {
          range.setStart(node, q.start - pos);
          started = true;
        }
        if (started && q.end <= pos + len) {
          range.setEnd(node, q.end - pos);
          ranges.push(range);
          break;
        }
        pos += len;
      }
    }
    if (ranges.length) CSS.highlights.set('emmaus-cluster', new Highlight(...ranges));
  }

  function clearParentClusterHighlight() {
    if (typeof CSS !== 'undefined' && CSS.highlights) CSS.highlights.delete('emmaus-cluster');
  }

  function parseExtraRefRanges(str = '') {
    if (!str) return [];
    return String(str)
      .split(',')
      .map((item) => {
        const m = item.trim().match(/^([a-z0-9_]+):(\d+)-(\d+)$/);
        if (!m) return null;
        return { chapterId: m[1], startVerse: parseInt(m[2], 10) || 1, endVerse: parseInt(m[3], 10) || 1 };
      })
      .filter(Boolean);
  }

  function renderVerseRefPopoverSegments(segments, matches = {}) {
    if (!segments || !segments.length) {
      return '<p class="vref-pop-line" style="color:#aba496;">Verse preview unavailable offline — click to open chapter.</p>';
    }
    const { english, greek, greekText, mtByCh } = matches;
    const MAX_SHOWN = 8;
    const htmlParts = [];
    let shownCount = 0;
    let remainingTotal = 0;
    let lastChId = null;
    let lastVNum = null;

    for (const seg of segments) {
      const { chapterId, data, startVerse, endVerse } = seg;
      if (!data || !Array.isArray(data.verses)) {
        if (shownCount === 0) {
          return '<p class="vref-pop-line" style="color:#aba496;">Verse preview unavailable offline — click to open chapter.</p>';
        }
        continue;
      }
      const inRange = data.verses.filter((v) => v.verse >= startVerse && v.verse <= endVerse);
      const list = inRange.length
        ? inRange
        : [data.verses.find((v) => v.verse >= startVerse) || data.verses[0]].filter(Boolean);
      if (!list.length) continue;

      const slots = Math.max(0, MAX_SHOWN - shownCount);
      const take = list.slice(0, slots);
      remainingTotal += Math.max(0, list.length - take.length);
      if (!take.length) continue;

      if (lastChId && lastChId !== chapterId) {
        const chEntry = getManifestById(chapterId);
        const chHeading = chEntry ? chEntry.label : chapterId.replace(/_/g, ' ');
        htmlParts.push(`<p class="vref-pop-more" style="margin:6px 0 3px;opacity:0.85;">— ${escapeHtml(chHeading)} —</p>`);
      } else if (lastChId === chapterId && lastVNum != null && take[0].verse > lastVNum + 1) {
        htmlParts.push('<p class="vref-pop-more" style="margin:2px 0;opacity:0.65;">···</p>');
      }

      for (const v of take) {
        const key = `${chapterId}:${v.verse}`;
        const isOmitted = String(v.text || '').includes('[Omitted in the Septuagint]');
        let omittedHtml = '';
        if (isOmitted && state.omittedMap && state.omittedMap[key] && state.omittedMap[key].k) {
          const om = state.omittedMap[key];
          omittedHtml = `<span class="vref-pop-omitted-mt"> · <em>MT/KJV${om.r ? ` (${escapeHtml(om.r)})` : ''}:</em> ${formatKjvText(om.k)}</span>`;
        }
        let lineHtml = `<p class="vref-pop-line"><span class="vref-pop-vnum">${v.verse}</span>${markedVerseHtml(
          v.text,
          english && english.key === key ? english : null
        )}${omittedHtml}</p>`;
        if (greek && greek.key === key && greekText) {
          lineHtml += `<p class="vref-pop-greek" lang="grc">${markedVerseHtml(greekText, greek)}</p>`;
        }
        if (mtByCh && mtByCh[chapterId]) {
          const m = String(chapterId).match(/_(\d+)$/);
          const mtRec = m ? getMtEntryFromBook(mtByCh[chapterId], m[1], v.verse) : null;
          if (mtRec && (mtRec.k || mtRec.h)) {
            const refBadge = mtRec.r ? ` ${escapeHtml(mtRec.r)}` : '';
            lineHtml += `<div class="vref-pop-mt">${mtRec.k ? `<p class="vref-pop-mt-kjv"><span class="mt-tag">MT/KJV${refBadge}</span>${formatKjvText(mtRec.k)}</p>` : ''}${mtRec.h ? `<p class="vref-pop-mt-heb" lang="he" dir="rtl">${escapeHtml(mtRec.h)}</p>` : ''}</div>`;
          }
        }
        htmlParts.push(lineHtml);
        shownCount++;
        lastChId = chapterId;
        lastVNum = v.verse;
      }
    }

    if (!htmlParts.length) {
      return '<p class="vref-pop-line" style="color:#aba496;">Click to open chapter.</p>';
    }
    if (remainingTotal > 0) {
      htmlParts.push(
        `<p class="vref-pop-more">+${remainingTotal} more verse${remainingTotal > 1 ? 's' : ''} in range — click to open full chapter</p>`
      );
    }
    return htmlParts.join('');
  }

  async function showVerseRefPopover(
    anchorEl,
    { chapterId, startVerse = 1, endVerse = 1, label = '', note = '', extraRanges = [], forceRepaint = false }
  ) {
    if (!dom.vrefPopover || !chapterId) return;
    if (state.vrefHideTimer) {
      clearTimeout(state.vrefHideTimer);
      state.vrefHideTimer = null;
    }
    // Keep parent floating popup open while inspecting a sub-popup link inside it
    if (state.tooltipHideTimer) {
      clearTimeout(state.tooltipHideTimer);
      state.tooltipHideTimer = null;
    }
    if (state.glossHideTimer) {
      clearTimeout(state.glossHideTimer);
      state.glossHideTimer = null;
    }

    const vStart = Math.max(1, Number(startVerse) || 1);
    const vEnd = Math.max(vStart, Number(endVerse) || vStart);
    const allRanges = [{ chapterId, startVerse: vStart, endVerse: vEnd }].concat(
      Array.isArray(extraRanges) ? extraRanges : []
    );
    const refKey = allRanges.map((r) => `${r.chapterId}:${r.startVerse}-${r.endVerse}`).join(',');
    const alreadySame = state.activeVerseRefKey === refKey && dom.vrefPopover.classList.contains('visible');
    // mouseover repeats while the pointer moves inside the same link — nothing to redo
    if (!forceRepaint && alreadySame && state.activeVerseRefAnchor === anchorEl) return;

    state.activeVerseRefKey = refKey;
    state.activeVerseRefAnchor = anchorEl;
    state.activeVerseRefTarget = { chapterId, verseNum: vStart, label };
    state.vrefActivePayload = { anchorEl, chapterId, startVerse: vStart, endVerse: vEnd, label, note, extraRanges };

    const entry = getManifestById(chapterId);
    const isST = entry?.testament === 'ST';
    const isOT = entry?.testament === 'OT';
    const displayLabel = label || (entry ? `${entry.label}:${vStart}${vEnd > vStart ? `–${vEnd}` : ''}` : chapterId);

    dom.vrefPopover.classList.remove('is-dss');
    dom.vrefPopover.classList.toggle('is-st', isST);
    dom.vrefPopTitle.textContent = displayLabel;
    dom.vrefPopBadge.textContent = entry
      ? isST
        ? `✦ ${entry.lxxLabel || '2T Witness'}`
        : entry.testament === 'NT'
        ? 'KJV · GNT'
        : entry.lxxDiff
        ? `MT ${entry.chapter} ⇄ ${entry.lxxLabel}`
        : `Brenton ${entry.lxxLabel || 'LXX'}${chapterUsesLxxVerseNumbers(entry.book, entry.chapter) ? ' · LXX verse nos.' : ''}`
      : 'Codex';
    if (dom.vrefPopMtBtn) {
      dom.vrefPopMtBtn.hidden = !isOT;
      dom.vrefPopMtBtn.classList.toggle('is-active', Boolean(isOT && state.vrefPopShowMt));
      dom.vrefPopMtBtn.textContent = state.vrefPopShowMt ? 'Hide MT / עב' : '+ MT / KJV';
    }
    if (dom.vrefPopHint) {
      dom.vrefPopHint.textContent = isOT ? 'Click reference to jump' : 'Click reference to jump & bookmark trail';
    }
    if (dom.vrefPopGoBtn) {
      dom.vrefPopGoBtn.textContent = `Open ${displayLabel} →`;
    }

    let resolvedNote = note || '';
    if (!resolvedNote) {
      for (const r of allRanges) {
        const divNote = getDivergenceNote(r.chapterId, r.startVerse, r.endVerse);
        if (divNote) {
          resolvedNote = divNote;
          break;
        }
      }
    }
    const noteHtml = resolvedNote ? `<p class="vref-pop-more">${escapeHtml(resolvedNote)}</p>` : '';
    // Quoted wording around the link (inline links only; ref chips carry no quotations)
    const cluster = anchorEl.classList.contains('inline-verse-ref') ? collectNearbyQuotes(anchorEl) : null;
    const enQuotes = cluster ? cluster.quotes.filter((q) => !q.greek) : [];
    const grQuotes = cluster ? cluster.quotes.filter((q) => q.greek) : [];
    const isCurrent = () => state.activeVerseRefKey === refKey && state.activeVerseRefAnchor === anchorEl;

    let lastGreekByCh = null;
    let lastMtByCh = null;

    const paint = (dataByCh, greekByCh = lastGreekByCh, mtByCh = lastMtByCh) => {
      lastGreekByCh = greekByCh;
      lastMtByCh = mtByCh;
      const primaryData = dataByCh[chapterId];
      if (!primaryData || !Array.isArray(primaryData.verses)) {
        dom.vrefPopScroll.innerHTML = noteHtml + renderVerseRefPopoverSegments([]);
        return;
      }
      const segments = allRanges.map((r) => ({
        chapterId: r.chapterId,
        data: dataByCh[r.chapterId],
        startVerse: r.startVerse,
        endVerse: r.endVerse
      }));
      const flatShown = [];
      for (const seg of segments) {
        if (!seg.data || !Array.isArray(seg.data.verses)) continue;
        const rows = seg.data.verses.filter((v) => v.verse >= seg.startVerse && v.verse <= seg.endVerse);
        for (const v of rows) {
          if (flatShown.length >= 8) break;
          flatShown.push({ key: `${seg.chapterId}:${v.verse}`, chapterId: seg.chapterId, verse: v.verse, text: v.text });
        }
      }
      let english = null;
      if (enQuotes.length && flatShown.length) {
        const hit = bestClusterInVerses(flatShown, enQuotes);
        if (hit) {
          const matchedRow = flatShown.find((r) => r.verse === hit.verse && (!hit.chapterId || r.chapterId === hit.chapterId));
          english = { ...hit, key: matchedRow ? matchedRow.key : `${chapterId}:${hit.verse}` };
        }
      }
      let greek = null;
      let greekText = '';
      if (greekByCh && grQuotes.length && flatShown.length) {
        const grShown = flatShown.map((r) => ({
          key: r.key,
          chapterId: r.chapterId,
          verse: r.verse,
          text: (greekByCh[r.chapterId] && greekByCh[r.chapterId][r.verse]) || ''
        }));
        const hit = bestClusterInVerses(grShown, grQuotes);
        if (hit) {
          const matchedRow = grShown.find((r) => r.verse === hit.verse && r.text);
          if (matchedRow) {
            greek = { ...hit, key: matchedRow.key };
            greekText = matchedRow.text;
          }
        }
      }
      dom.vrefPopScroll.innerHTML =
        noteHtml + renderVerseRefPopoverSegments(segments, { english, greek, greekText, mtByCh });
      const matchedQuotes = [];
      if (english) matchedQuotes.push(enQuotes[english.quoteIndex]);
      if (greek) matchedQuotes.push(grQuotes[greek.quoteIndex]);
      setParentClusterHighlight(cluster && cluster.block, matchedQuotes);
    };

    clearParentClusterHighlight();
    const uniqueChIds = Array.from(new Set(allRanges.map((r) => r.chapterId)));
    const dataByCh = {};
    const missingChIds = [];
    for (const cid of uniqueChIds) {
      if (state.cache[cid]) dataByCh[cid] = state.cache[cid];
      else missingChIds.push(cid);
    }
    if (!missingChIds.length) {
      paint(dataByCh);
    } else {
      dom.vrefPopScroll.innerHTML = noteHtml + '<p class="vref-pop-line" style="color:#aba496;">Loading verse…</p>';
    }

    if (!alreadySame) dom.vrefPopScroll.scrollTop = 0;
    dom.vrefPopover.classList.add('visible');
    dom.vrefPopover.setAttribute('aria-hidden', 'false');
    if (!alreadySame) positionVerseRefPopover(anchorEl);

    if (missingChIds.length) {
      const loaded = await Promise.all(missingChIds.map((cid) => fetchChapterDataForPreview(cid)));
      if (!isCurrent()) return;
      missingChIds.forEach((cid, idx) => {
        dataByCh[cid] = loaded[idx];
      });
      paint(dataByCh);
      positionVerseRefPopover(anchorEl);
    }

    // Auto-resolve any [Omitted in the Septuagint] verses via mt/omitted.json
    const needsOmitted = uniqueChIds.some((cid) =>
      (dataByCh[cid]?.verses || []).some((v) => String(v.text || '').includes('[Omitted in the Septuagint]'))
    );
    if (needsOmitted && !state.omittedMap) {
      await fetchOmittedMap();
      if (!isCurrent()) return;
      paint(dataByCh);
      positionVerseRefPopover(anchorEl);
    }

    // Inline MT/KJV + Pointed Hebrew expansion on OT popovers when toggled on
    if (isOT && state.vrefPopShowMt) {
      const slugs = Array.from(new Set(uniqueChIds.map((cid) => getBookSlugFromChapterId(cid))));
      const loadedBooks = await Promise.all(slugs.map((sl) => fetchMtBook(sl)));
      if (!isCurrent()) return;
      const mtByCh = {};
      uniqueChIds.forEach((cid) => {
        const sl = getBookSlugFromChapterId(cid);
        const bIdx = slugs.indexOf(sl);
        if (bIdx >= 0 && loadedBooks[bIdx]) mtByCh[cid] = loadedBooks[bIdx];
      });
      paint(dataByCh, lastGreekByCh, mtByCh);
      positionVerseRefPopover(anchorEl);
    }

    // Greek quote next to the link: add the verse’s Greek line with the quoted words highlighted
    if (grQuotes.length && dataByCh[chapterId] && window.EmmausWordingMatch) {
      const grLoaded = await Promise.all(uniqueChIds.map((cid) => fetchGreekChapter(cid)));
      if (!isCurrent()) return;
      const greekByCh = {};
      let anyGr = false;
      uniqueChIds.forEach((cid, idx) => {
        if (grLoaded[idx]) {
          greekByCh[cid] = grLoaded[idx];
          anyGr = true;
        }
      });
      if (!anyGr) return;
      paint(dataByCh, greekByCh, lastMtByCh);
      positionVerseRefPopover(anchorEl);
    }
  }

  function showDssPopover(anchorEl, siglumKey) {
    const it = findDssVaultItem(siglumKey);
    if (!dom.vrefPopover || !it) return;
    if (state.vrefHideTimer) {
      clearTimeout(state.vrefHideTimer);
      state.vrefHideTimer = null;
    }
    if (state.tooltipHideTimer) {
      clearTimeout(state.tooltipHideTimer);
      state.tooltipHideTimer = null;
    }
    if (state.glossHideTimer) {
      clearTimeout(state.glossHideTimer);
      state.glossHideTimer = null;
    }

    const refKey = `dss:${siglumKey}`;
    if (state.activeVerseRefKey === refKey && state.activeVerseRefAnchor === anchorEl && dom.vrefPopover.classList.contains('visible')) {
      return;
    }

    clearParentClusterHighlight();
    state.activeVerseRefKey = refKey;
    state.activeVerseRefAnchor = anchorEl;
    state.activeVerseRefTarget = { isDss: true, siglumKey };
    state.vrefActivePayload = null;

    dom.vrefPopover.classList.remove('is-st');
    dom.vrefPopover.classList.add('is-dss');
    dom.vrefPopTitle.textContent = `⛨ ${it.siglum}`;
    dom.vrefPopBadge.textContent = it.date;
    if (dom.vrefPopMtBtn) dom.vrefPopMtBtn.hidden = true;
    if (dom.vrefPopHint) dom.vrefPopHint.textContent = 'Dead Sea Scrolls Vault Witness';
    if (dom.vrefPopGoBtn) dom.vrefPopGoBtn.textContent = 'Open DSS Vault →';

    const jumpsHtml = (it.jumps || [])
      .map(
        (j) =>
          `<button type="button" class="dss-jump-chip" data-dss-pop-jump="${escapeHtml(j.id)}" data-dss-pop-verse="${j.v}">${escapeHtml(j.label)} →</button>`
      )
      .join('');

    dom.vrefPopScroll.innerHTML = `
      <div class="vref-dss-title">${escapeHtml(it.title)}</div>
      <div class="vref-dss-script">${escapeHtml(it.script)}</div>
      <p class="vref-dss-summary">${escapeHtml(it.summary)}</p>
      ${jumpsHtml ? `<div class="vref-dss-jumps">${jumpsHtml}</div>` : ''}
    `;
    dom.vrefPopScroll.scrollTop = 0;
    dom.vrefPopover.classList.add('visible');
    dom.vrefPopover.setAttribute('aria-hidden', 'false');
    positionVerseRefPopover(anchorEl);
  }

  /* ------------------------------------------------------------------------
     9b. GLOBAL FULL-BIBLE CONCORDANCE SEARCH (All 89 Books + Decoder + Notes)
     ------------------------------------------------------------------------ */
  function stripSearchMarks(str = '') {
    return String(str)
      .normalize('NFD')
      .replace(/[\u0300-\u036f\u0591-\u05C7]/g, '')
      .toLowerCase();
  }

  function fetchSearchShard(name) {
    if (Object.prototype.hasOwnProperty.call(state.searchCache, name)) {
      return Promise.resolve(state.searchCache[name]);
    }
    if (!state.searchFetches[name]) {
      state.searchFetches[name] = fetch(`search/${name}.json`, { cache: 'no-cache' })
        .then((res) => (res.ok ? res.json() : null))
        .catch(() => null)
        .then((d) => {
          state.searchCache[name] = d;
          delete state.searchFetches[name];
          return d;
        });
    }
    return state.searchFetches[name];
  }

  function buildSearchSnippet(rawText = '', tokens = []) {
    const text = String(rawText || '').trim();
    if (!text) return '';
    const norm = stripSearchMarks(text);
    let firstIdx = -1;
    for (const tk of tokens) {
      const idx = norm.indexOf(tk);
      if (idx !== -1 && (firstIdx === -1 || idx < firstIdx)) firstIdx = idx;
    }
    let slice = text;
    if (text.length > 210) {
      const start = Math.max(0, (firstIdx > 45 ? firstIdx - 45 : 0));
      slice = (start > 0 ? '…' : '') + text.slice(start, start + 210) + (start + 210 < text.length ? '…' : '');
    }
    // Lightweight exact ASCII/Unicode highlight on safe escaped string
    let escaped = escapeHtml(slice);
    tokens
      .filter((t) => t.length >= 2 && /^[a-z0-9']+$/i.test(t))
      .slice(0, 4)
      .forEach((tk) => {
        const re = new RegExp(`(${tk.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
        escaped = escaped.replace(re, '<mark>$1</mark>');
      });
    return escaped;
  }

  function openGlobalSearch(prefill = '') {
    if (!dom.globalSearchModal) return;
    openModal(dom.globalSearchModal);
    if (dom.globalSearchInput) {
      if (prefill) {
        dom.globalSearchInput.value = prefill;
        state.searchQuery = prefill;
      }
      setTimeout(() => {
        dom.globalSearchInput.focus();
        dom.globalSearchInput.select();
      }, 30);
    }
    // Pre-warm the Decoder index right as the modal opens
    fetchSearchShard('decoder-index');
    if ((state.searchQuery || '').trim().length >= 2) {
      runGlobalSearch();
    }
  }

  function closeGlobalSearch() {
    if (!dom.globalSearchModal) return;
    closeModal(dom.globalSearchModal);
  }

  async function runGlobalSearch() {
    if (!dom.globalSearchStatus || !dom.globalSearchResults) return;
    const raw = (state.searchQuery || '').trim();
    const normQ = stripSearchMarks(raw);
    const tokens = normQ.split(/\s+/).filter((t) => t.length >= 2);
    if (!tokens.length) {
      dom.globalSearchStatus.textContent =
        'Type 2+ characters to search 41,774 verses, 5,515 Decoder cards, 1,245 Exhibits & personal notes.';
      dom.globalSearchResults.innerHTML = '';
      return;
    }

    const scope = state.searchScope || 'all';
    dom.globalSearchStatus.textContent = 'Searching codex…';

    const shardsNeeded = [];
    if (scope === 'all' || scope === 'decoder') shardsNeeded.push('decoder-index');
    if (scope === 'all' || scope === 'ot') shardsNeeded.push('verses-ot');
    if (scope === 'all' || scope === 'nt') shardsNeeded.push('verses-nt');
    if (scope === 'all' || scope === 'st') shardsNeeded.push('verses-st');

    const loaded = await Promise.all(shardsNeeded.map((s) => fetchSearchShard(s)));
    // Abort if query changed mid-fetch
    if (stripSearchMarks((state.searchQuery || '').trim()) !== normQ || state.searchScope !== scope) return;

    const shardMap = {};
    shardsNeeded.forEach((s, i) => {
      shardMap[s] = loaded[i];
    });

    const matchesAll = (hayNorm) => {
      for (let i = 0; i < tokens.length; i++) {
        if (!hayNorm.includes(tokens[i])) return false;
      }
      return true;
    };

    const hits = [];
    const MAX_COLLECT = 400;

    // 1. Personal Notes
    if (scope === 'all' || scope === 'notes') {
      for (const n of state.personalNotes) {
        const hay = stripSearchMarks(`${n.ref || ''} ${n.text || ''}`);
        if (matchesAll(hay)) {
          const exact = hay.includes(normQ) ? 20 : 0;
          hits.push({
            kind: 'note',
            badge: '✎ My Note',
            score: 120 + exact,
            chapterId: n.chapterId,
            verse: Number(n.verse) || 1,
            ref: n.ref || n.chapterId,
            title: n.date || 'Personal Note',
            snippet: n.text || ''
          });
          if (hits.length >= MAX_COLLECT) break;
        }
      }
    }

    // 2. Decoder Highlights & Exhibits (compact tuple schema: h=[ch,label,v,type,phrase,preview,body], e=[ch,label,title,sub,v])
    const dec = shardMap['decoder-index'];
    if (dec) {
      for (const h of dec.h || []) {
        const [cid, lbl, vNum, ty, phrase, preview, body] = h;
        const hay = stripSearchMarks(`${lbl} ${phrase || ''} ${preview || ''} ${body || ''}`);
        if (matchesAll(hay)) {
          const phraseHit = stripSearchMarks(`${phrase || ''} ${preview || ''}`).includes(normQ) ? 35 : 0;
          const exact = hay.includes(normQ) ? 15 : 0;
          const cat = CATEGORY_META[ty] || CATEGORY_META.lxx_bridge;
          const previewMatches = matchesAll(stripSearchMarks(preview || ''));
          hits.push({
            kind: 'hl',
            badge: `${cat.glyph} ${cat.label}`,
            hlType: ty,
            score: 100 + phraseHit + exact,
            chapterId: cid,
            verse: vNum || 1,
            ref: `${lbl}:${vNum || 1}`,
            title: phrase || preview || lbl,
            snippet: previewMatches ? (preview || body || '') : (body || preview || '')
          });
          if (hits.length >= MAX_COLLECT) break;
        }
      }
      for (const ex of dec.e || []) {
        const [cid, lbl, title, sub, vNum] = ex;
        const hay = stripSearchMarks(`${lbl} ${title || ''} ${sub || ''}`);
        if (matchesAll(hay)) {
          const exact = hay.includes(normQ) ? 20 : 0;
          hits.push({
            kind: 'exhibit',
            badge: '◫ Exhibit',
            score: 95 + exact,
            chapterId: cid,
            verse: vNum || 1,
            ref: lbl,
            title: title || lbl,
            snippet: sub || ''
          });
          if (hits.length >= MAX_COLLECT) break;
        }
      }
    }

    // 3. Scripture Verses (NT, OT, 2T — chapter-keyed dict: { chapterId: [label, [[vNum, text], ...]] })
    const verseShards = [
      { key: 'verses-nt', label: 'NT · KJV', kind: 'nt', base: 80 },
      { key: 'verses-ot', label: 'OT · LXX', kind: 'ot', base: 78 },
      { key: 'verses-st', label: '✦ 2T', kind: 'st', base: 72 }
    ];
    for (const vs of verseShards) {
      const data = shardMap[vs.key];
      if (!data || typeof data !== 'object') continue;
      for (const [cid, entry] of Object.entries(data)) {
        if (!Array.isArray(entry) || !Array.isArray(entry[1])) continue;
        const lbl = entry[0] || cid;
        for (const [vNum, vText] of entry[1]) {
          const hay = stripSearchMarks(`${lbl}:${vNum} ${vText || ''}`);
          if (matchesAll(hay)) {
            const exact = hay.includes(normQ) ? 18 : 0;
            hits.push({
              kind: vs.kind,
              badge: vs.label,
              score: vs.base + exact,
              chapterId: cid,
              verse: vNum || 1,
              ref: `${lbl}:${vNum || 1}`,
              title: '',
              snippet: vText || ''
            });
            if (hits.length >= MAX_COLLECT) break;
          }
        }
        if (hits.length >= MAX_COLLECT) break;
      }
    }

    hits.sort((a, b) => b.score - a.score);
    const SHOWN_CAP = 80;
    const shown = hits.slice(0, SHOWN_CAP);
    const capNote = hits.length >= MAX_COLLECT ? `${MAX_COLLECT}+` : String(hits.length);
    dom.globalSearchStatus.textContent = hits.length
      ? `Showing ${shown.length} of ${capNote} matches for “${raw}”`
      : `No matches found for “${raw}” in this scope.`;

    if (!shown.length) {
      dom.globalSearchResults.innerHTML = `
        <div class="gsearch-empty">
          Try a shorter keyword, switch scope to <strong>All</strong>, or search unaccented Greek (e.g. <code>κατεχω</code>) or Hebrew consonants (e.g. <code>שער</code>).
        </div>
      `;
      return;
    }

    dom.globalSearchResults.innerHTML = shown
      .map((item) => {
        const badgeCls = item.hlType ? `type-${item.hlType}` : `kind-${item.kind}`;
        return `
          <button
            type="button"
            class="gsearch-item"
            data-gsearch-ch="${escapeHtml(item.chapterId)}"
            data-gsearch-v="${item.verse}"
            data-gsearch-kind="${escapeHtml(item.kind)}"
            ${item.uid ? `data-gsearch-uid="${escapeHtml(item.uid)}"` : ''}
          >
            <div class="gsearch-item-head">
              <span class="gsearch-ref">${escapeHtml(item.ref)}</span>
              <span class="gsearch-badge ${escapeHtml(badgeCls)}">${escapeHtml(item.badge)}</span>
            </div>
            ${item.title ? `<div class="gsearch-item-title">${buildSearchSnippet(item.title, tokens)}</div>` : ''}
            ${item.script ? `<div class="gsearch-item-script">${escapeHtml(item.script)}</div>` : ''}
            <div class="gsearch-item-snippet">${buildSearchSnippet(item.snippet, tokens)}</div>
          </button>
        `;
      })
      .join('');
  }

  function scheduleHideVerseRefPopover() {
    if (state.vrefHideTimer) clearTimeout(state.vrefHideTimer);
    state.vrefHideTimer = setTimeout(() => {
      hideVerseRefPopover(true);
    }, 200);
  }

  function hideVerseRefPopover(force = true) {
    if (state.vrefHideTimer) {
      clearTimeout(state.vrefHideTimer);
      state.vrefHideTimer = null;
    }
    state.activeVerseRefKey = null;
    state.activeVerseRefAnchor = null;
    state.activeVerseRefTarget = null;
    clearParentClusterHighlight();
    if (dom.vrefPopover) {
      dom.vrefPopover.classList.remove('visible');
      dom.vrefPopover.setAttribute('aria-hidden', 'true');
    }
  }

  function jumpToVerseRefBookmark(chapterId, verseNum) {
    if (!chapterId) return;
    hideVerseRefPopover(true);
    hideTooltip(true);
    hideGlossPopover(true);
    closeModal(dom.exhibitLightbox);
    if (isDrawerOverlayMode() && state.drawerOpen) closeInspectorDrawer();
    navigateToVerseBookmark({
      chapterId,
      verseNum: Number(verseNum) || 1,
      pushHistory: true
    });
  }

  /* ------------------------------------------------------------------------
     10. CUSTOM JSON IMPORT (Validates & Loads any lens.md Chapter JSON)
     ------------------------------------------------------------------------ */
  function openModal(el) {
    el.classList.add('open');
    el.setAttribute('aria-hidden', 'false');
  }

  function closeModal(el) {
    el.classList.remove('open');
    el.setAttribute('aria-hidden', 'true');
  }

  function importChapterJson(rawString) {
    dom.importStatus.className = 'status-msg';
    try {
      const parsed = JSON.parse(rawString);
      if (!parsed.book || !parsed.chapter || !Array.isArray(parsed.verses)) {
        throw new Error('JSON must include "book", "chapter", and a "verses" array.');
      }

      const slug = `${parsed.book.toLowerCase().replace(/\s+/g, '_')}_${parsed.chapter}`;
      state.cache[slug] = parsed;

      if (!state.manifest.some((m) => m.id === slug)) {
        state.manifest.push({
          id: slug,
          label: `${parsed.book} ${parsed.chapter}`,
          lxxLabel: parsed.lxx_chapter ? `LXX ${parsed.lxx_chapter}` : ''
        });
        populateChapterSelector();
      }

      dom.importStatus.textContent = `Loaded ${parsed.book} ${parsed.chapter} (${parsed.verses.length} verses).`;
      dom.importStatus.classList.add('ok');

      state.currentId = slug;
      updatePickerTrigger();
      applyChapterData(parsed);

      setTimeout(() => closeModal(dom.importModal), 380);
    } catch (err) {
      dom.importStatus.textContent = `Invalid JSON: ${err.message}`;
      dom.importStatus.classList.add('error');
    }
  }

  /* ------------------------------------------------------------------------
     11. EVENT WIRING
     ------------------------------------------------------------------------ */
  function bindEvents() {
    // 2D Book -> Chapter Picker trigger in Topbar
    if (dom.bookPickerTrigger) {
      dom.bookPickerTrigger.addEventListener('click', () => {
        openBookPicker({ view: 'books' });
      });
    }

    // Right Pull-Screen Notes & Decoder controls
    if (dom.notesPullTopBtn) {
      dom.notesPullTopBtn.addEventListener('click', () => {
        toggleInspectorDrawer('notes');
      });
    }
    if (dom.drawerPullTab) {
      dom.drawerPullTab.addEventListener('click', () => {
        openInspectorDrawer({ tab: state.activeTab === 'decoder' && getNotesForChapter(state.currentId).length ? 'notes' : null });
      });
    }
    if (dom.closeDrawerBtn) {
      dom.closeDrawerBtn.addEventListener('click', () => closeInspectorDrawer());
    }
    if (dom.drawerBackdrop) {
      dom.drawerBackdrop.addEventListener('click', () => closeInspectorDrawer());
    }

    // Touch Swipe Gesture: Swipe LEFT from right edge to pull open Notes/Decoder; Swipe RIGHT inside drawer to tuck away
    let touchStartX = 0;
    let touchStartY = 0;
    let swipeMode = null;
    document.addEventListener(
      'touchstart',
      (e) => {
        if (!e.touches || e.touches.length !== 1) return;
        const t = e.touches[0];
        touchStartX = t.clientX;
        touchStartY = t.clientY;
        const openModalExists = Boolean(document.querySelector('.modal-backdrop.open'));
        if (openModalExists) {
          swipeMode = null;
          return;
        }
        if (state.drawerOpen && e.target.closest('#inspectorPane')) {
          swipeMode = 'close';
        } else if (isDrawerOverlayMode() && !state.drawerOpen && touchStartX >= window.innerWidth - 38) {
          swipeMode = 'open';
        } else {
          swipeMode = null;
        }
      },
      { passive: true }
    );
    document.addEventListener(
      'touchend',
      (e) => {
        if (!swipeMode || !e.changedTouches || !e.changedTouches.length) return;
        const t = e.changedTouches[0];
        const dx = t.clientX - touchStartX;
        const dy = t.clientY - touchStartY;
        if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.35) {
          if (swipeMode === 'open' && dx < -48) {
            openInspectorDrawer();
          } else if (swipeMode === 'close' && dx > 54) {
            closeInspectorDrawer();
          }
        }
        swipeMode = null;
      },
      { passive: true }
    );

    window.addEventListener('resize', () => syncDrawerUI());

    // Mobile Overflow Tools Menu
    if (dom.mobileMenuBtn && dom.mobileToolsMenu) {
      dom.mobileMenuBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const willOpen = dom.mobileToolsMenu.hidden;
        dom.mobileToolsMenu.hidden = !willOpen;
        dom.mobileMenuBtn.setAttribute('aria-expanded', String(willOpen));
      });
      dom.mobileToolsMenu.addEventListener('click', (e) => {
        e.stopPropagation();
        const scaleBtn = e.target.closest('[data-mobile-scale]');
        if (scaleBtn) {
          const v = parseInt(scaleBtn.dataset.mobileScale, 10);
          if (v === 0) applyScale(1.0);
          else stepScale(v);
        }
      });
      $('#mobileSearchBtn')?.addEventListener('click', () => {
        dom.mobileToolsMenu.hidden = true;
        openGlobalSearch();
      });
      $('#mobileThemeBtn')?.addEventListener('click', () => {
        applyTheme(state.theme === 'vigil' ? 'parchment' : 'vigil');
        dom.mobileToolsMenu.hidden = true;
      });
      $('#mobileBookmarksBtn')?.addEventListener('click', () => {
        dom.mobileToolsMenu.hidden = true;
        renderBookmarksPopover();
        dom.bookmarksPopover.hidden = false;
      });
      $('#mobileAboutBtn')?.addEventListener('click', () => {
        dom.mobileToolsMenu.hidden = true;
        openModal(dom.aboutModal);
      });
      $('#mobileImportBtn')?.addEventListener('click', () => {
        dom.mobileToolsMenu.hidden = true;
        dom.importStatus.textContent = '';
        openModal(dom.importModal);
      });
    }

    // Previous / Next Chapter & Book pagers (top masthead + bottom of page)
    const handlePagerClick = (e) => {
      const jumpBtn = e.target.closest('[data-chapter-jump]');
      if (jumpBtn) {
        navigateToVerseBookmark({
          chapterId: jumpBtn.dataset.chapterJump,
          verseNum: null,
          pushHistory: true
        });
        return;
      }
      if (e.target.closest('[data-open-canon-from-pager]')) {
        openBookPicker({ view: 'books' });
      }
    };
    if (dom.chapterPagerTop) dom.chapterPagerTop.addEventListener('click', handlePagerClick);
    if (dom.chapterPagerBottom) dom.chapterPagerBottom.addEventListener('click', handlePagerClick);

    // Topbar Back / Forward & Breadcrumb Trail
    dom.navBackBtn.addEventListener('click', () => goBackInTrail());
    dom.navForwardBtn.addEventListener('click', () => goForwardInTrail());
    dom.trailCrumbs.addEventListener('click', (e) => {
      const crumb = e.target.closest('[data-trail-index]');
      if (!crumb) return;
      jumpToTrailIndex(parseInt(crumb.dataset.trailIndex, 10), { syncBrowser: true });
    });
    dom.clearTrailBtn.addEventListener('click', () => {
      const snap = snapshotCurrentStop();
      state.trail = snap ? [snap] : [];
      state.trailIndex = snap ? 0 : -1;
      renderTrailBar();
      if (state.activeTab === 'decoder') renderDecoderTab();
    });

    // Browser Back / Forward button integration
    window.addEventListener('popstate', (e) => {
      const idx = e.state?.trailIndex;
      if (typeof idx === 'number' && idx >= 0 && idx < state.trail.length) {
        jumpToTrailIndex(idx, { syncBrowser: false });
      }
    });

    // Lens mode buttons (topbar + mobile menu)
    document.querySelectorAll('.lens-btn[data-mode]').forEach((btn) => {
      btn.addEventListener('click', () => setLensMode(btn.dataset.mode));
    });

    // Theme toggle
    dom.themeToggleBtn.addEventListener('click', () => {
      applyTheme(state.theme === 'vigil' ? 'parchment' : 'vigil');
    });

    // Font size / reading scale controls
    dom.scaleDownBtn.addEventListener('click', () => stepScale(-1));
    dom.scaleUpBtn.addEventListener('click', () => stepScale(1));
    dom.scaleResetBtn.addEventListener('click', () => applyScale(1.0));

    // Category filter chips
    dom.filterStrip.addEventListener('click', (e) => {
      const chip = e.target.closest('.filter-chip');
      if (!chip) return;
      state.activeFilter = chip.dataset.filter;
      const visible = getVisibleSignals();
      if (visible.length && !visible.some((s) => s.uid === state.selectedUid)) {
        state.selectedUid = visible[0].uid;
      }
      renderFilterStrip();
      renderVerses();
      renderInspector();
      updateStepper();
    });

    // Inline highlight click + verse note pip + LXX gloss hover/pin + hover tooltip
    dom.versesList.addEventListener('click', (e) => {
      const glossBtn = e.target.closest('.lxx-gloss-num');
      if (glossBtn) {
        e.stopPropagation();
        const gid = glossBtn.dataset.glossId;
        if (state.pinnedGlossId === gid) {
          hideGlossPopover(true);
        } else {
          showGlossPopover(glossBtn, gid, { pin: true });
        }
        return;
      }

      const glossSpan = e.target.closest('.lxx-gloss');
      if (glossSpan && !glossSpan.classList.contains('in-hl')) {
        e.stopPropagation();
        const gid = glossSpan.dataset.glossId;
        if (state.pinnedGlossId === gid) {
          hideGlossPopover(true);
        } else {
          showGlossPopover(glossSpan, gid, { pin: true });
        }
        return;
      }

      const notePip = e.target.closest('[data-open-verse-notes]');
      if (notePip) {
        const vNum = parseInt(notePip.dataset.openVerseNotes, 10);
        state.activeTab = 'notes';
        state.notesScope = 'chapter';
        state.notesQuery = '';
        state.focusedNoteVerse = vNum;
        renderInspector();
        openInspectorDrawer({ tab: 'notes' });
        const focusedCard = dom.inspectorBody.querySelector('.personal-note-card.is-focused, .bg-hl-card.is-focused');
        if (focusedCard) focusedCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        jumpToVerse(vNum, { keepTab: true });
        return;
      }

      if (state.lensMode === 'veiled') return;
      const target = e.target.closest('.hl, .rail-pip');
      if (!target || target.classList.contains('is-filtered-out')) return;
      hideTooltip();
      hideGlossPopover(true);
      selectSignal(target.dataset.uid, { scrollIntoView: false, switchToDecoder: true });
      if (isDrawerOverlayMode() || state.desktopDrawerCollapsed) {
        openInspectorDrawer({ tab: 'decoder' });
      }
    });

    dom.versesList.addEventListener('mouseover', (e) => {
      const glossTarget = e.target.closest('.lxx-gloss, .lxx-gloss-num');
      if (glossTarget) {
        const gid = glossTarget.dataset.glossId;
        if (!state.pinnedGlossId || state.pinnedGlossId === gid) {
          showGlossPopover(glossTarget, gid, { pin: false });
        }
        return;
      }
      const hl = e.target.closest('.hl');
      if (hl && !hl.classList.contains('is-filtered-out') && !state.pinnedGlossId) {
        showTooltip(hl, hl.dataset.uid, e);
      }
    });

    dom.versesList.addEventListener('mouseout', (e) => {
      const glossLeaving = e.target.closest('.lxx-gloss, .lxx-gloss-num');
      if (glossLeaving) {
        const nextEl = e.relatedTarget;
        if (!nextEl || (!nextEl.closest('.lxx-gloss') && !nextEl.closest('#glossPopover'))) {
          scheduleHideGlossPopover();
        }
        return;
      }
      const hlLeaving = e.target.closest('.hl');
      if (hlLeaving) {
        const nextEl = e.relatedTarget;
        if (!nextEl || (!nextEl.closest('.hl') && !nextEl.closest('#microTooltip'))) {
          scheduleHideTooltip();
        }
      }
    });

    dom.tooltip.addEventListener('mouseenter', () => {
      if (state.tooltipHideTimer) {
        clearTimeout(state.tooltipHideTimer);
        state.tooltipHideTimer = null;
      }
    });

    dom.tooltip.addEventListener('mouseleave', (e) => {
      if (e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('#verseRefPopover')) return;
      scheduleHideTooltip();
    });

    dom.tooltip.addEventListener('click', (e) => {
      e.stopPropagation();
    });

    if (dom.tooltipCloseBtn) {
      dom.tooltipCloseBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        hideTooltip(true);
      });
    }

    if (dom.tooltipAllPopupsBtn) {
      dom.tooltipAllPopupsBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const uid = state.activeTooltipUid;
        if (uid) openPopupInSidePanel(uid);
      });
    }

    if (dom.tooltipFullCardBtn) {
      dom.tooltipFullCardBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const uid = state.activeTooltipUid;
        if (!uid) return;
        hideTooltip(true);
        hideGlossPopover(true);
        selectSignal(uid, { scrollIntoView: false, switchToDecoder: true });
        openInspectorDrawer({ tab: 'decoder' });
        dom.inspectorBody.scrollTop = 0;
      });
    }

    dom.glossPopover.addEventListener('mouseenter', () => {
      if (state.glossHideTimer) {
        clearTimeout(state.glossHideTimer);
        state.glossHideTimer = null;
      }
    });

    dom.glossPopover.addEventListener('mouseleave', (e) => {
      if (e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('#verseRefPopover')) return;
      scheduleHideGlossPopover();
    });

    dom.glossPopover.addEventListener('click', (e) => {
      e.stopPropagation();
    });

    dom.glossPopClose.addEventListener('click', (e) => {
      e.stopPropagation();
      hideGlossPopover(true);
    });

    if (dom.glossPopOpenPanel) {
      dom.glossPopOpenPanel.addEventListener('click', (e) => {
        e.stopPropagation();
        const gid = state.pinnedGlossId || state.activeGlossId;
        if (gid) openGlossInSidePanel(gid);
      });
    }

    // Floating Verse Reference Sub-Popup (inline verse links + Stage 03 .nt-chip hover previews)
    document.addEventListener('mouseover', (e) => {
      if (!e.target || typeof e.target.closest !== 'function') return;
      const inlineRef = e.target.closest('.inline-verse-ref');
      if (inlineRef) {
        showVerseRefPopover(inlineRef, {
          chapterId: inlineRef.dataset.refChapter,
          startVerse: parseInt(inlineRef.dataset.refStart, 10) || 1,
          endVerse: parseInt(inlineRef.dataset.refEnd, 10) || 1,
          label: inlineRef.dataset.refLabel || inlineRef.textContent.trim(),
          note: inlineRef.dataset.refNote || '',
          extraRanges: parseExtraRefRanges(inlineRef.dataset.refExtra || '')
        });
        return;
      }
      const dssRef = e.target.closest('.inline-dss-ref');
      if (dssRef) {
        showDssPopover(dssRef, dssRef.dataset.dssSiglum);
        return;
      }
      const chipRef = e.target.closest('.nt-chip[data-ref-jump]');
      if (chipRef) {
        const parsed = parseVerseReference(chipRef.dataset.refJump);
        if (parsed && hasChapterInCodex(parsed.chapterId)) {
          showVerseRefPopover(chipRef, {
            chapterId: parsed.chapterId,
            startVerse: parsed.codexVerse,
            endVerse: parsed.codexEndVerse || parsed.codexVerse,
            label: parsed.label,
            note: parsed.note || '',
            extraRanges: parsed.extraRanges || []
          });
        }
      }
    });

    document.addEventListener('mouseout', (e) => {
      if (!e.target || typeof e.target.closest !== 'function') return;
      const refLeaving = e.target.closest('.inline-verse-ref, .inline-dss-ref, .nt-chip[data-ref-jump]');
      if (!refLeaving) return;
      const nextEl = e.relatedTarget;
      if (
        !nextEl ||
        !nextEl.closest ||
        (!nextEl.closest('#verseRefPopover') &&
          !nextEl.closest('.inline-verse-ref') &&
          !nextEl.closest('.inline-dss-ref') &&
          !nextEl.closest('.nt-chip[data-ref-jump]'))
      ) {
        scheduleHideVerseRefPopover();
      }
    });

    document.addEventListener(
      'click',
      (e) => {
        const dssRef = e.target.closest('.inline-dss-ref');
        if (dssRef) {
          e.preventDefault();
          e.stopPropagation();
          showDssPopover(dssRef, dssRef.dataset.dssSiglum);
          return;
        }
        const inlineRef = e.target.closest('.inline-verse-ref');
        if (!inlineRef) return;
        e.preventDefault();
        e.stopPropagation();
        jumpToVerseRefBookmark(
          inlineRef.dataset.refChapter,
          parseInt(inlineRef.dataset.refStart, 10) || 1
        );
      },
      true
    );

    if (dom.vrefPopover) {
      dom.vrefPopover.addEventListener('mouseenter', () => {
        if (state.vrefHideTimer) {
          clearTimeout(state.vrefHideTimer);
          state.vrefHideTimer = null;
        }
        if (state.tooltipHideTimer) {
          clearTimeout(state.tooltipHideTimer);
          state.tooltipHideTimer = null;
        }
        if (state.glossHideTimer) {
          clearTimeout(state.glossHideTimer);
          state.glossHideTimer = null;
        }
      });

      dom.vrefPopover.addEventListener('mouseleave', (e) => {
        scheduleHideVerseRefPopover();
        const nextEl = e.relatedTarget;
        if (!nextEl || !nextEl.closest || !nextEl.closest('#microTooltip')) {
          if (state.activeTooltipUid) scheduleHideTooltip();
        }
        if (!nextEl || !nextEl.closest || !nextEl.closest('#glossPopover')) {
          if (state.activeGlossId && !state.pinnedGlossId) scheduleHideGlossPopover();
        }
      });

      dom.vrefPopover.addEventListener('click', (e) => {
        e.stopPropagation();
        const dssJump = e.target.closest('[data-dss-pop-jump]');
        if (dssJump) {
          const chId = dssJump.dataset.dssPopJump;
          const vNum = parseInt(dssJump.dataset.dssPopVerse, 10) || 1;
          hideVerseRefPopover(true);
          jumpToVerseRefBookmark(chId, vNum);
        }
      });
    }

    if (dom.vrefPopClose) {
      dom.vrefPopClose.addEventListener('click', (e) => {
        e.stopPropagation();
        hideVerseRefPopover(true);
      });
    }

    if (dom.vrefPopMtBtn) {
      dom.vrefPopMtBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        state.vrefPopShowMt = !state.vrefPopShowMt;
        const p = state.vrefActivePayload;
        if (p && p.anchorEl) {
          showVerseRefPopover(p.anchorEl, { ...p, forceRepaint: true });
        }
      });
    }

    if (dom.vrefPopGoBtn) {
      dom.vrefPopGoBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const t = state.activeVerseRefTarget;
        if (t && t.isDss) {
          hideVerseRefPopover(true);
          state.canonFilter = 'DSS';
          openBookPicker({ view: 'books' });
          return;
        }
        if (t && t.chapterId) jumpToVerseRefBookmark(t.chapterId, t.verseNum);
      });
    }

    // Masthead OT MT/KJV + Pointed Hebrew parallel toggle
    if (dom.mtParallelToggle) {
      dom.mtParallelToggle.addEventListener('click', () => {
        cycleMtMode();
      });
    }

    // Global Concordance Search modal triggers
    if (dom.globalSearchBtn) {
      dom.globalSearchBtn.addEventListener('click', () => openGlobalSearch());
    }
    if (dom.closeGlobalSearchBtn) {
      dom.closeGlobalSearchBtn.addEventListener('click', () => closeGlobalSearch());
    }
    if (dom.globalSearchModal) {
      dom.globalSearchModal.addEventListener('click', (e) => {
        if (e.target === dom.globalSearchModal) {
          closeGlobalSearch();
          return;
        }
        const scopeBtn = e.target.closest('[data-gsearch-scope]');
        if (scopeBtn) {
          state.searchScope = scopeBtn.dataset.gsearchScope;
          dom.globalSearchScopes.querySelectorAll('[data-gsearch-scope]').forEach((b) => {
            b.classList.toggle('active', b.dataset.gsearchScope === state.searchScope);
          });
          runGlobalSearch();
          return;
        }
        const hitBtn = e.target.closest('[data-gsearch-ch]');
        if (hitBtn) {
          const chId = hitBtn.dataset.gsearchCh;
          const vNum = parseInt(hitBtn.dataset.gsearchV, 10) || 1;
          const kind = hitBtn.dataset.gsearchKind;
          const uid = hitBtn.dataset.gsearchUid || null;
          closeGlobalSearch();
          navigateToVerseBookmark({ chapterId: chId, verseNum: vNum, uid, pushHistory: true }).then(() => {
            if (kind === 'exhibit' && getChapterExhibits().length) {
              state.activeTab = 'exhibits';
              renderInspector();
            } else if (kind === 'note') {
              state.activeTab = 'notes';
              state.notesScope = 'chapter';
              state.focusedNoteVerse = vNum;
              renderInspector();
            }
          });
        }
      });
    }
    if (dom.globalSearchInput) {
      dom.globalSearchInput.addEventListener('input', (e) => {
        state.searchQuery = e.target.value;
        if (state.searchDebounce) clearTimeout(state.searchDebounce);
        state.searchDebounce = setTimeout(() => runGlobalSearch(), 140);
      });
      dom.globalSearchInput.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
          closeGlobalSearch();
        } else if (e.key === 'Enter') {
          const firstHit = dom.globalSearchResults?.querySelector('[data-gsearch-ch]');
          if (firstHit) {
            e.preventDefault();
            firstHit.click();
          }
        }
      });
    }

    // Inspector tabs
    document.querySelectorAll('.tab-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.activeTab = btn.dataset.tab;
        renderInspector();
      });
    });

    // Delegated clicks inside Inspector (Blueprint items, Clock rings, Jump pills, Verse Ref Chips, Word Notes toggle)
    dom.inspectorBody.addEventListener('click', (e) => {
      const decViewBtn = e.target.closest('[data-decoder-view]');
      if (decViewBtn) {
        state.decoderView = decViewBtn.dataset.decoderView;
        if (state.decoderView === 'signals') state.focusedGlossId = null;
        renderDecoderTab();
        dom.inspectorBody.scrollTop = 0;
        return;
      }

      const popupFilterBtn = e.target.closest('[data-popup-color-filter]');
      if (popupFilterBtn) {
        state.popupColorFilter = popupFilterBtn.dataset.popupColorFilter;
        renderDecoderTab();
        return;
      }

      const refChip = e.target.closest('[data-ref-jump]');
      if (refChip) {
        const rawRef = refChip.dataset.refJump;
        const parsed = parseVerseReference(rawRef);
        if (parsed && hasChapterInCodex(parsed.chapterId)) {
          navigateToVerseBookmark({
            chapterId: parsed.chapterId,
            verseNum: parsed.codexVerse,
            pushHistory: true
          });
        } else {
          state.activePeekRef = state.activePeekRef === rawRef ? null : rawRef;
          renderInspector();
        }
        return;
      }

      if (e.target.closest('[data-close-peek]')) {
        state.activePeekRef = null;
        renderInspector();
        return;
      }

      if (e.target.closest('[data-open-import-for]')) {
        dom.importStatus.textContent = '';
        openModal(dom.importModal);
        return;
      }

      if (e.target.closest('[data-trail-back]')) {
        goBackInTrail();
        return;
      }

      if (e.target.closest('[data-toggle-bookmark]')) {
        toggleCurrentBookmark();
        return;
      }

      const sigBtn = e.target.closest('[data-select-signal]');
      if (sigBtn) {
        selectSignal(sigBtn.dataset.selectSignal, { scrollIntoView: true, switchToDecoder: true });
        return;
      }

      const openEx = e.target.closest('[data-open-exhibit]');
      if (openEx) {
        openExhibitLightbox(openEx.dataset.openExhibit);
        return;
      }

      const jumpV = e.target.closest('[data-jump-verse]');
      if (jumpV) {
        jumpToVerse(jumpV.dataset.jumpVerse, { keepTab: state.activeTab === 'notes' });
        return;
      }

      const openNotesTabBtn = e.target.closest('[data-open-notes-tab]');
      if (openNotesTabBtn) {
        const vNum = parseInt(openNotesTabBtn.dataset.openNotesTab, 10);
        state.activeTab = 'notes';
        state.notesScope = 'chapter';
        state.notesQuery = '';
        state.focusedNoteVerse = Number.isNaN(vNum) ? null : vNum;
        renderInspector();
        const focusedCard = dom.inspectorBody.querySelector('.personal-note-card.is-focused');
        if (focusedCard) focusedCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        return;
      }

      const scopeBtn = e.target.closest('[data-notes-scope]');
      if (scopeBtn) {
        state.notesScope = scopeBtn.dataset.notesScope;
        state.focusedNoteVerse = null;
        state.highlightsLimit = 60;
        renderNotesTab();
        return;
      }

      const bgColorBtn = e.target.closest('[data-bg-color-filter]');
      if (bgColorBtn) {
        state.notesHighlightColor = bgColorBtn.dataset.bgColorFilter;
        state.highlightsLimit = 60;
        const listEl = $('#notesResultsList');
        if (listEl) listEl.innerHTML = renderNotesListContent();
        return;
      }

      if (e.target.closest('[data-more-highlights]')) {
        state.highlightsLimit += 80;
        const listEl = $('#notesResultsList');
        if (listEl) listEl.innerHTML = renderNotesListContent();
        return;
      }

      if (e.target.closest('[data-toggle-composer]')) {
        state.composerOpen = !state.composerOpen;
        if (!state.composerOpen) {
          state.editingNoteId = null;
        } else {
          state.editingNoteId = null;
          const curSig = getSignalByUid(state.selectedUid);
          state.composerVerse = curSig ? curSig.verseNum : 1;
        }
        renderNotesTab();
        if (state.composerOpen) {
          const ta = $('#noteComposerText');
          if (ta) ta.focus();
        }
        return;
      }

      if (e.target.closest('[data-save-note]')) {
        const sel = $('#noteComposerVerse');
        const ta = $('#noteComposerText');
        if (ta && ta.value.trim()) {
          saveNewLocalNote(sel ? sel.value : 1, ta.value);
        }
        return;
      }

      const editNoteBtn = e.target.closest('[data-edit-local-note]');
      if (editNoteBtn) {
        startEditLocalNote(editNoteBtn.dataset.editLocalNote);
        return;
      }

      const delNoteBtn = e.target.closest('[data-delete-local-note]');
      if (delNoteBtn) {
        deleteLocalNote(delNoteBtn.dataset.deleteLocalNote);
        return;
      }

      if (e.target.closest('[data-export-notes]')) {
        exportPersonalNotesJson();
        return;
      }

      if (e.target.closest('[data-export-notes-md]')) {
        exportPersonalNotesMarkdown();
        return;
      }

      if (e.target.closest('[data-import-notes]')) {
        const inp = $('#notesImportFile');
        if (inp) inp.click();
        return;
      }

      const propTrackBtn = e.target.closest('[data-prophecy-track]');
      if (propTrackBtn) {
        state.prophecyTrack = propTrackBtn.dataset.prophecyTrack;
        renderClocksTab();
        return;
      }

      const propJumpBtn = e.target.closest('[data-prophecy-jump]');
      if (propJumpBtn) {
        const targetCh = propJumpBtn.dataset.prophecyJump;
        const targetV = parseInt(propJumpBtn.dataset.prophecyVerse, 10) || 1;
        if (targetCh && hasChapterInCodex(targetCh)) {
          navigateToVerseBookmark({ chapterId: targetCh, verseNum: targetV, pushHistory: true });
        }
        return;
      }

      const noteJumpBtn = e.target.closest('[data-note-jump-chapter]');
      if (noteJumpBtn) {
        const targetCh = noteJumpBtn.dataset.noteJumpChapter;
        const targetV = parseInt(noteJumpBtn.dataset.noteJumpVerse, 10) || 1;
        navigateToVerseBookmark({
          chapterId: targetCh,
          verseNum: targetV,
          pushHistory: true
        }).then(() => {
          state.activeTab = 'notes';
          state.notesScope = 'chapter';
          state.notesQuery = '';
          state.focusedNoteVerse = targetV;
          renderInspector();
          const focusedCard = dom.inspectorBody.querySelector('.personal-note-card.is-focused');
          if (focusedCard) focusedCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        });
        return;
      }

      const jumpClock = e.target.closest('[data-jump-clock]');
      if (jumpClock) {
        state.selectedClockId = jumpClock.dataset.jumpClock;
        state.activeTab = 'clocks';
        renderInspector();
        return;
      }

      const jumpBp = e.target.closest('[data-jump-blueprint]');
      if (jumpBp) {
        state.activeTab = 'blueprint';
        renderInspector();
        return;
      }

      const ring = e.target.closest('[data-clock-id]');
      if (ring) {
        state.selectedClockId = ring.dataset.clockId;
        renderClocksTab();
        // Pulse any matching verses in the left pane
        state.flatSignals
          .filter((s) => s.hl.clock === state.selectedClockId)
          .forEach((s) => {
            const row = dom.versesList.querySelector(`.verse-row[data-verse="${s.verseNum}"]`);
            if (row) {
              row.classList.remove('clock-pulse');
              void row.offsetWidth;
              row.classList.add('clock-pulse');
            }
          });
      }
    });

    // Live search inside My Notes tab (updates list without blurring search input)
    dom.inspectorBody.addEventListener('input', (e) => {
      if (e.target && e.target.id === 'notesSearchInput') {
        state.notesQuery = e.target.value;
        const listEl = $('#notesResultsList');
        if (listEl) listEl.innerHTML = renderNotesListContent();
      }
    });

    // Import JSON backup inside My Notes tab
    dom.inspectorBody.addEventListener('change', (e) => {
      if (e.target && e.target.id === 'notesImportFile' && e.target.files && e.target.files[0]) {
        const file = e.target.files[0];
        const reader = new FileReader();
        reader.onload = () => {
          const res = importPersonalNotesJsonText(reader.result);
          const statusEl = $('#notesImportStatus');
          if (statusEl) {
            statusEl.hidden = false;
            statusEl.textContent = res.error
              ? res.error
              : res.added > 0
              ? `Imported ${res.added} new note${res.added > 1 ? 's' : ''} into local storage.`
              : 'All notes in that backup are already present.';
          }
        };
        reader.readAsText(file);
        e.target.value = '';
      }
    });

    // Stepper buttons
    dom.prevSignalBtn.addEventListener('click', () => stepSignal(-1));
    dom.nextSignalBtn.addEventListener('click', () => stepSignal(1));

    // Modals: Import JSON
    $('#openImportBtn').addEventListener('click', () => {
      dom.importStatus.textContent = '';
      openModal(dom.importModal);
    });
    $('#closeImportBtn').addEventListener('click', () => closeModal(dom.importModal));
    $('#cancelImportBtn').addEventListener('click', () => closeModal(dom.importModal));
    dom.importModal.addEventListener('click', (e) => {
      if (e.target === dom.importModal) closeModal(dom.importModal);
    });

    dom.dropzone.addEventListener('click', () => dom.fileInput.click());
    dom.dropzone.addEventListener('dragover', (e) => {
      e.preventDefault();
      dom.dropzone.classList.add('dragover');
    });
    dom.dropzone.addEventListener('dragleave', () => dom.dropzone.classList.remove('dragover'));
    dom.dropzone.addEventListener('drop', (e) => {
      e.preventDefault();
      dom.dropzone.classList.remove('dragover');
      const file = e.dataTransfer.files[0];
      if (file) readJsonFile(file);
    });
    dom.fileInput.addEventListener('change', (e) => {
      if (e.target.files[0]) readJsonFile(e.target.files[0]);
    });
    $('#loadPastedBtn').addEventListener('click', () => importChapterJson(dom.jsonTextarea.value));

    // Modals: 2D Book -> Chapter Navigator
    $('#openCanonBtn').addEventListener('click', () => {
      openBookPicker({ view: 'books' });
    });
    $('#closeCanonBtn').addEventListener('click', () => closeBookPicker());
    if (dom.pickerBackBtn) {
      dom.pickerBackBtn.addEventListener('click', () => {
        state.pickerView = 'books';
        state.pickerOnlyShifted = false;
        state.pickerSearch = '';
        if (dom.pickerSearchInput) dom.pickerSearchInput.value = '';
        renderCanonModal();
      });
    }
    if (dom.pickerCurrentBookBtn) {
      dom.pickerCurrentBookBtn.addEventListener('click', () => {
        if (!state.chapterData) return;
        state.pickerView = 'chapters';
        state.pickerBook = state.chapterData.book;
        state.pickerOnlyShifted = false;
        state.pickerSearch = '';
        if (dom.pickerSearchInput) dom.pickerSearchInput.value = '';
        renderCanonModal();
      });
    }
    if (dom.pickerSearchInput) {
      dom.pickerSearchInput.addEventListener('input', (e) => {
        state.pickerSearch = e.target.value;
        renderCanonModal();
      });
      dom.pickerSearchInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          const qj = parsePickerQuickJump(dom.pickerSearchInput.value);
          if (qj) {
            e.preventDefault();
            closeBookPicker();
            navigateToVerseBookmark({ chapterId: qj.entry.id, verseNum: qj.verseNum, pushHistory: true });
          }
        } else if (e.key === 'Escape') {
          closeBookPicker();
        }
      });
    }
    dom.canonModal.addEventListener('click', (e) => {
      if (e.target === dom.canonModal) {
        closeBookPicker();
        return;
      }
      const fBtn = e.target.closest('[data-canon-filter]');
      if (fBtn) {
        state.canonFilter = fBtn.dataset.canonFilter;
        renderCanonModal();
        return;
      }
      const pickBk = e.target.closest('[data-pick-book]');
      if (pickBk) {
        state.pickerView = 'chapters';
        state.pickerBook = pickBk.dataset.pickBook;
        state.pickerOnlyShifted = false;
        state.pickerSearch = '';
        if (dom.pickerSearchInput) dom.pickerSearchInput.value = '';
        renderCanonModal();
        dom.canonBody.scrollTop = 0;
        return;
      }
      if (e.target.closest('[data-toggle-shifted]')) {
        state.pickerOnlyShifted = !state.pickerOnlyShifted;
        renderCanonModal();
        return;
      }
      const jBtn = e.target.closest('[data-canon-jump]');
      if (jBtn) {
        const vAttr = jBtn.dataset.canonVerse ? parseInt(jBtn.dataset.canonVerse, 10) : null;
        closeBookPicker();
        navigateToVerseBookmark({ chapterId: jBtn.dataset.canonJump, verseNum: vAttr, pushHistory: true });
      }
    });

    // Modals: Exhibit Lightbox
    $('#closeLightboxBtn').addEventListener('click', () => closeModal(dom.exhibitLightbox));
    dom.exhibitLightbox.addEventListener('click', (e) => {
      if (e.target === dom.exhibitLightbox) {
        closeModal(dom.exhibitLightbox);
        return;
      }
      const jumpV = e.target.closest('[data-jump-verse]');
      if (jumpV) jumpToVerse(jumpV.dataset.jumpVerse);
    });

    // Topbar Bookmarks popover
    dom.bookmarksBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const willOpen = dom.bookmarksPopover.hidden;
      if (willOpen) renderBookmarksPopover();
      dom.bookmarksPopover.hidden = !willOpen;
    });

    dom.bookmarksPopover.addEventListener('click', (e) => {
      e.stopPropagation();
      const rem = e.target.closest('[data-bm-remove]');
      if (rem) {
        const idx = parseInt(rem.dataset.bmRemove, 10);
        if (!Number.isNaN(idx)) {
          state.bookmarks.splice(idx, 1);
          saveBookmarks();
          renderBookmarksPopover();
          if (state.activeTab === 'decoder') renderDecoderTab();
        }
        return;
      }
      const item = e.target.closest('[data-bm-jump]');
      if (item) {
        const bm = state.bookmarks[parseInt(item.dataset.bmJump, 10)];
        if (bm) {
          dom.bookmarksPopover.hidden = true;
          navigateToVerseBookmark({
            chapterId: bm.chapterId,
            verseNum: bm.verseNum,
            uid: bm.uid,
            pushHistory: true
          });
        }
      }
    });

    document.addEventListener('click', () => {
      if (!dom.bookmarksPopover.hidden) dom.bookmarksPopover.hidden = true;
      if (dom.mobileToolsMenu && !dom.mobileToolsMenu.hidden) {
        dom.mobileToolsMenu.hidden = true;
        if (dom.mobileMenuBtn) dom.mobileMenuBtn.setAttribute('aria-expanded', 'false');
      }
      if (state.pinnedGlossId) hideGlossPopover(true);
      if (state.activeTooltipUid) hideTooltip(true);
      if (state.activeVerseRefKey) hideVerseRefPopover(true);
    });

    // Modals: About (Joseph Christian Charter) & Shortcuts
    const openAbout = ({ syncHash = true } = {}) => {
      openModal(dom.aboutModal);
      if (syncHash) {
        try {
          if (window.location.hash !== '#about') {
            window.history.replaceState(window.history.state, '', '#about');
          }
        } catch {}
      }
    };
    const closeAbout = () => {
      closeModal(dom.aboutModal);
      try {
        if (window.location.hash === '#about' || window.location.hash === '#charter') {
          const snap = snapshotCurrentStop();
          if (snap) window.history.replaceState(window.history.state, '', `#${snap.chapterId}:${snap.verseNum}`);
        }
      } catch {}
    };

    $('#aboutBtn').addEventListener('click', () => openAbout());
    $('#brandAboutBtn').addEventListener('click', () => openAbout());
    $('#brandAboutBtn').addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        openAbout();
      }
    });
    $('#closeAboutBtn').addEventListener('click', closeAbout);
    dom.aboutModal.addEventListener('click', (e) => {
      if (e.target === dom.aboutModal) {
        closeAbout();
        return;
      }
      const jumpBtn = e.target.closest('[data-about-jump]');
      if (jumpBtn) {
        const [chId, vStr] = jumpBtn.dataset.aboutJump.split(':');
        closeModal(dom.aboutModal);
        if (chId && hasChapterInCodex(chId)) {
          navigateToVerseBookmark({
            chapterId: chId,
            verseNum: parseInt(vStr, 10) || 1,
            pushHistory: true
          });
        }
      }
    });

    const copyCharterBtn = $('#copyCharterLinkBtn');
    if (copyCharterBtn) {
      copyCharterBtn.addEventListener('click', async () => {
        const url = `${window.location.origin}${window.location.pathname}#about`;
        try {
          await navigator.clipboard.writeText(url);
          copyCharterBtn.textContent = 'Copied ✓';
          setTimeout(() => {
            copyCharterBtn.textContent = 'Copy Link';
          }, 1800);
        } catch {
          window.prompt('Copy direct link to the Joseph Christian Charter:', url);
        }
      });
    }

    document.addEventListener('click', (e) => {
      const openAboutTrigger = e.target.closest('[data-open-about]');
      if (openAboutTrigger) {
        e.stopPropagation();
        openAbout();
      }
    });

    window.addEventListener('hashchange', () => {
      const h = (window.location.hash || '').replace(/^#/, '').trim();
      if (!h) return;
      const lower = h.toLowerCase();
      if (lower === 'about' || lower === 'charter') {
        openAbout({ syncHash: false });
        return;
      }
      const [chId, vStr] = h.split(':');
      if (chId && hasChapterInCodex(chId)) {
        closeModal(dom.aboutModal);
        navigateToVerseBookmark({
          chapterId: chId,
          verseNum: parseInt(vStr, 10) || 1,
          pushHistory: false
        });
      }
    });

    $('#shortcutsBtn').addEventListener('click', () => openModal(dom.shortcutsModal));
    $('#closeShortcutsBtn').addEventListener('click', () => closeModal(dom.shortcutsModal));
    dom.shortcutsModal.addEventListener('click', (e) => {
      if (e.target === dom.shortcutsModal) closeModal(dom.shortcutsModal);
    });

    // Global Keyboard Shortcuts
    window.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) {
        e.preventDefault();
        openGlobalSearch();
        return;
      }
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName)) return;

      if (e.key === 'Escape') {
        closeBookPicker();
        closeGlobalSearch();
        closeModal(dom.exhibitLightbox);
        closeModal(dom.importModal);
        closeModal(dom.aboutModal);
        closeModal(dom.shortcutsModal);
        if (state.drawerOpen) closeInspectorDrawer();
        if (dom.mobileToolsMenu && !dom.mobileToolsMenu.hidden) dom.mobileToolsMenu.hidden = true;
        dom.bookmarksPopover.hidden = true;
        hideTooltip();
        hideGlossPopover(true);
        hideVerseRefPopover(true);
      } else if (e.key === '/') {
        e.preventDefault();
        openGlobalSearch();
      } else if (e.key === 'm' || e.key === 'M') {
        cycleMtMode();
      } else if (e.key === 'Backspace' && state.trailIndex > 0) {
        e.preventDefault();
        goBackInTrail();
      } else if (e.key === 'c' || e.key === 'C' || e.key === 'g' || e.key === 'G') {
        openBookPicker({ view: 'books' });
      } else if (e.key === 'n' || e.key === 'N') {
        toggleInspectorDrawer('notes');
      } else if (e.key === 'b' || e.key === 'B') {
        toggleCurrentBookmark();
      } else if (e.key === 'j' || e.key === 'J' || e.key === 'ArrowRight') {
        stepSignal(1);
      } else if (e.key === 'k' || e.key === 'K' || e.key === 'ArrowLeft') {
        stepSignal(-1);
      } else if (e.key === '[') {
        stepChapter(-1);
      } else if (e.key === ']') {
        stepChapter(1);
      } else if (e.key === '1') {
        setLensMode('veiled');
      } else if (e.key === '2') {
        setLensMode('decoded');
      } else if (e.key === '3') {
        setLensMode('xray');
      } else if (e.key === 't' || e.key === 'T') {
        applyTheme(state.theme === 'vigil' ? 'parchment' : 'vigil');
      } else if (e.key === '+' || e.key === '=') {
        stepScale(1);
      } else if (e.key === '-' || e.key === '_') {
        stepScale(-1);
      } else if (e.key === '0') {
        applyScale(1.0);
      } else if (e.key === '?') {
        openModal(dom.shortcutsModal);
      }
    });
  }

  function readJsonFile(file) {
    const reader = new FileReader();
    reader.onload = () => {
      dom.jsonTextarea.value = reader.result;
      importChapterJson(reader.result);
    };
    reader.readAsText(file);
  }

  /* ------------------------------------------------------------------------
     12. BOOTSTRAP
     ------------------------------------------------------------------------ */
  async function init() {
    applyTheme(state.theme);
    applyScale(state.textScale);
    syncDrawerUI();
    renderBookmarksBadge();
    bindEvents();
    await Promise.all([loadManifest(), loadPersonalNotes(), loadPersonalHighlights()]);
    if (state.manifest.length) {
      const rawHash = (window.location.hash || '').replace(/^#/, '').trim();
      const lowerHash = rawHash.toLowerCase();
      const wantsAbout = lowerHash === 'about' || lowerHash === 'charter';

      let startCh = state.manifest[0].id;
      let startVerse = null;
      if (rawHash && !wantsAbout) {
        const [chPart, vPart] = rawHash.split(':');
        if (chPart && hasChapterInCodex(chPart)) {
          startCh = chPart;
          const vNum = parseInt(vPart, 10);
          if (!Number.isNaN(vNum)) startVerse = vNum;
        }
      }

      await loadChapter(startCh);
      if (startVerse != null) {
        const matchSig = state.flatSignals.find((s) => s.verseNum === startVerse);
        if (matchSig) {
          selectSignal(matchSig.uid, { scrollIntoView: true, switchToDecoder: true, syncTrail: false });
        } else {
          jumpToVerse(startVerse, { keepTab: true });
        }
      }
      syncCurrentTrailStop();

      if (wantsAbout) {
        openModal(dom.aboutModal);
      } else {
        try {
          const snap = snapshotCurrentStop();
          if (snap) window.history.replaceState({ trailIndex: 0 }, '', `#${snap.chapterId}:${snap.verseNum}`);
        } catch {}
      }
    }
  }

  init();
})();
