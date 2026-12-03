/* ==========================================================================
   EMMAUS — Reference tables, parsing & linking
   --------------------------------------------------------------------------
   Book tables (canon + Second Temple, aliases), verse-reference parsing, and
   the inline linker that turns “Micah 5:2”, “Deut 13:6; 17:7” or “v. 5” in
   notes into hover links (resolved through versification.js), plus the small
   markdown renderer notes use. Moved out of app.js so it can be tested on its
   own: tools/audit_verse_refs.js runs exactly this code over every chapter.

   app.js reads everything back from window.EmmausRefs and supplies its live
   state (the open chapter, for bare “v. N” links) with setContext(() => state).
   ========================================================================== */
(function (root) {
  'use strict';
  const window = root; // browser: the real window; Node: globalThis (tests set EmmausVersification on it)
  let getState = () => ({});
  const state = new Proxy({}, { get: (_, key) => getState()[key] });
  const BOOK_ALIASES = {
    gen: 'Genesis', genesis: 'Genesis',
    ex: 'Exodus', exod: 'Exodus', exodus: 'Exodus',
    lev: 'Leviticus', leviticus: 'Leviticus',
    num: 'Numbers', numb: 'Numbers', numbers: 'Numbers',
    deut: 'Deuteronomy', deu: 'Deuteronomy', deuteronomy: 'Deuteronomy',
    josh: 'Joshua', joshua: 'Joshua',
    judg: 'Judges', jdg: 'Judges', judges: 'Judges',
    ruth: 'Ruth',
    '1 sam': '1 Samuel', '1 sa': '1 Samuel', '1 samuel': '1 Samuel',
    '2 sam': '2 Samuel', '2 sa': '2 Samuel', '2 samuel': '2 Samuel',
    '1 kgs': '1 Kings', '1 ki': '1 Kings', '1 kings': '1 Kings',
    '2 kgs': '2 Kings', '2 ki': '2 Kings', '2 kings': '2 Kings',
    '1 chr': '1 Chronicles', '1 chron': '1 Chronicles', '1 chronicles': '1 Chronicles',
    '2 chr': '2 Chronicles', '2 chron': '2 Chronicles', '2 chronicles': '2 Chronicles',
    ezra: 'Ezra',
    neh: 'Nehemiah', nehemiah: 'Nehemiah',
    esth: 'Esther', est: 'Esther', esther: 'Esther',
    job: 'Job',
    ps: 'Psalm', pss: 'Psalm', psa: 'Psalm', psalm: 'Psalm', psalms: 'Psalm',
    prov: 'Proverbs', pro: 'Proverbs', proverbs: 'Proverbs',
    eccl: 'Ecclesiastes', ecc: 'Ecclesiastes', ecclesiastes: 'Ecclesiastes',
    song: 'Song of Solomon', 'song of sol': 'Song of Solomon', 'song of songs': 'Song of Solomon', 'song of solomon': 'Song of Solomon', cant: 'Song of Solomon',
    isa: 'Isaiah', isaiah: 'Isaiah',
    jer: 'Jeremiah', jeremiah: 'Jeremiah',
    lam: 'Lamentations', lamentations: 'Lamentations',
    ezek: 'Ezekiel', eze: 'Ezekiel', ezekiel: 'Ezekiel',
    dan: 'Daniel', daniel: 'Daniel',
    hos: 'Hosea', hosea: 'Hosea',
    joel: 'Joel',
    amos: 'Amos',
    obad: 'Obadiah', obadiah: 'Obadiah',
    jonah: 'Jonah', jon: 'Jonah',
    mic: 'Micah', micah: 'Micah',
    nah: 'Nahum', nahum: 'Nahum',
    hab: 'Habakkuk', habakkuk: 'Habakkuk',
    zeph: 'Zephaniah', zephaniah: 'Zephaniah',
    hag: 'Haggai', haggai: 'Haggai',
    zech: 'Zechariah', zec: 'Zechariah', zechariah: 'Zechariah',
    mal: 'Malachi', malachi: 'Malachi',
    matt: 'Matthew', mt: 'Matthew', matthew: 'Matthew',
    mark: 'Mark', mk: 'Mark',
    luke: 'Luke', lk: 'Luke',
    john: 'John', jn: 'John',
    acts: 'Acts',
    rom: 'Romans', romans: 'Romans',
    '1 cor': '1 Corinthians', '1 corinthians': '1 Corinthians',
    '2 cor': '2 Corinthians', '2 corinthians': '2 Corinthians',
    gal: 'Galatians', galatians: 'Galatians',
    eph: 'Ephesians', ephesians: 'Ephesians',
    phil: 'Philippians', php: 'Philippians', philippians: 'Philippians',
    col: 'Colossians', colossians: 'Colossians',
    '1 thess': '1 Thessalonians', '1 th': '1 Thessalonians', '1 thessalonians': '1 Thessalonians',
    '2 thess': '2 Thessalonians', '2 th': '2 Thessalonians', '2 thessalonians': '2 Thessalonians',
    '1 tim': '1 Timothy', '1 timothy': '1 Timothy',
    '2 tim': '2 Timothy', '2 timothy': '2 Timothy',
    tit: 'Titus', titus: 'Titus',
    phlm: 'Philemon', philem: 'Philemon', philemon: 'Philemon',
    heb: 'Hebrews', hebrews: 'Hebrews',
    jas: 'James', james: 'James',
    '1 pet': '1 Peter', '1 pe': '1 Peter', '1 peter': '1 Peter',
    '2 pet': '2 Peter', '2 pe': '2 Peter', '2 peter': '2 Peter',
    '1 jn': '1 John', '1 john': '1 John',
    '2 jn': '2 John', '2 john': '2 John',
    '3 jn': '3 John', '3 john': '3 John',
    jude: 'Jude',
    rev: 'Revelation', revelation: 'Revelation',
    // Second Temple / Apocrypha historical witnesses
    tob: 'Tobit', tobit: 'Tobit',
    jdt: 'Judith', judith: 'Judith',
    wis: 'Wisdom of Solomon', wisdom: 'Wisdom of Solomon', 'wisdom of solomon': 'Wisdom of Solomon',
    sir: 'Sirach', sirach: 'Sirach', ecclus: 'Sirach', ecclesiasticus: 'Sirach', 'ben sira': 'Sirach',
    bar: 'Baruch', baruch: 'Baruch', '1 baruch': 'Baruch',
    'ep jer': 'Letter of Jeremiah', 'let jer': 'Letter of Jeremiah', 'letter of jeremiah': 'Letter of Jeremiah', 'epistle of jeremiah': 'Letter of Jeremiah',
    'pr azar': 'Prayer of Azariah', azar: 'Prayer of Azariah', 'prayer of azariah': 'Prayer of Azariah', 'song of the three': 'Prayer of Azariah',
    sus: 'Susanna', susanna: 'Susanna',
    bel: 'Bel and the Dragon', 'bel and the dragon': 'Bel and the Dragon',
    '1 macc': '1 Maccabees', '1 mac': '1 Maccabees', '1 maccabees': '1 Maccabees',
    '2 macc': '2 Maccabees', '2 mac': '2 Maccabees', '2 maccabees': '2 Maccabees',
    '3 macc': '3 Maccabees', '3 mac': '3 Maccabees', '3 maccabees': '3 Maccabees',
    '4 macc': '4 Maccabees', '4 mac': '4 Maccabees', '4 maccabees': '4 Maccabees',
    '1 esd': '1 Esdras', '1 esdras': '1 Esdras',
    '2 esd': '2 Esdras', '2 esdras': '2 Esdras', '4 ezra': '2 Esdras', '4 esdras': '2 Esdras',
    'pr man': 'Prayer of Manasseh', 'prayer of manasseh': 'Prayer of Manasseh', manasseh: 'Prayer of Manasseh',
    'ps 151': 'Psalm 151', 'psalm 151': 'Psalm 151',
    '1 en': '1 Enoch', '1 enoch': '1 Enoch', enoch: '1 Enoch',
    jub: 'Jubilees', jubilees: 'Jubilees', 'book of jubilees': 'Jubilees',
    'ps sol': 'Psalms of Solomon', 'pss sol': 'Psalms of Solomon', 'psalms of solomon': 'Psalms of Solomon',
    'testaments of the twelve patriarchs': 'Testaments of the Twelve Patriarchs', 'twelve patriarchs': 'Testaments of the Twelve Patriarchs', testaments: 'Testaments of the Twelve Patriarchs',
    'assump mos': 'Assumption of Moses', 'as mos': 'Assumption of Moses', 'assumption of moses': 'Assumption of Moses', 'testament of moses': 'Assumption of Moses', 't moses': 'Assumption of Moses',
    '2 bar': '2 Baruch', '2 baruch': '2 Baruch', 'syriac baruch': '2 Baruch'
  };

  const PATRIARCH_CHAPTER_MAP = {
    reuben: 1, simeon: 2, levi: 3, judah: 4, issachar: 5, zebulun: 6,
    dan: 7, naphtali: 8, gad: 9, asher: 10, joseph: 11, benjamin: 12
  };

  const CANON_66 = [
    // Law of Moses (5)
    { book: 'Genesis', chapters: 50, section: 'Law of Moses', testament: 'OT' },
    { book: 'Exodus', chapters: 40, section: 'Law of Moses', testament: 'OT' },
    { book: 'Leviticus', chapters: 27, section: 'Law of Moses', testament: 'OT' },
    { book: 'Numbers', chapters: 36, section: 'Law of Moses', testament: 'OT' },
    { book: 'Deuteronomy', chapters: 34, section: 'Law of Moses', testament: 'OT' },
    // Historical & Former Prophets
    { book: 'Joshua', chapters: 24, section: 'The Prophets', testament: 'OT' },
    { book: 'Judges', chapters: 21, section: 'The Prophets', testament: 'OT' },
    { book: '1 Samuel', chapters: 31, section: 'The Prophets', testament: 'OT' },
    { book: '2 Samuel', chapters: 24, section: 'The Prophets', testament: 'OT' },
    { book: '1 Kings', chapters: 22, section: 'The Prophets', testament: 'OT' },
    { book: '2 Kings', chapters: 25, section: 'The Prophets', testament: 'OT' },
    { book: 'Isaiah', chapters: 66, section: 'The Prophets', testament: 'OT' },
    { book: 'Jeremiah', chapters: 52, section: 'The Prophets', testament: 'OT' },
    { book: 'Ezekiel', chapters: 48, section: 'The Prophets', testament: 'OT' },
    { book: 'Daniel', chapters: 12, section: 'The Prophets', testament: 'OT' },
    { book: 'Hosea', chapters: 14, section: 'The Prophets', testament: 'OT' },
    { book: 'Joel', chapters: 4, section: 'The Prophets', testament: 'OT' }, // MT & LXX divide Joel into 4 chapters (ch. 3 = Pentecost, ch. 4 = Valley of Jehoshaphat)
    { book: 'Amos', chapters: 9, section: 'The Prophets', testament: 'OT' },
    { book: 'Obadiah', chapters: 1, section: 'The Prophets', testament: 'OT' },
    { book: 'Jonah', chapters: 4, section: 'The Prophets', testament: 'OT' },
    { book: 'Micah', chapters: 7, section: 'The Prophets', testament: 'OT' },
    { book: 'Nahum', chapters: 3, section: 'The Prophets', testament: 'OT' },
    { book: 'Habakkuk', chapters: 3, section: 'The Prophets', testament: 'OT' },
    { book: 'Zephaniah', chapters: 3, section: 'The Prophets', testament: 'OT' },
    { book: 'Haggai', chapters: 2, section: 'The Prophets', testament: 'OT' },
    { book: 'Zechariah', chapters: 14, section: 'The Prophets', testament: 'OT' },
    { book: 'Malachi', chapters: 4, section: 'The Prophets', testament: 'OT' },
    // Psalms, Wisdom & Writings
    { book: 'Job', chapters: 42, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Psalm', chapters: 150, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Proverbs', chapters: 31, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Ecclesiastes', chapters: 12, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Song of Solomon', chapters: 8, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Ruth', chapters: 4, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Lamentations', chapters: 5, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Esther', chapters: 10, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Ezra', chapters: 10, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: 'Nehemiah', chapters: 13, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: '1 Chronicles', chapters: 29, section: 'Psalms & Wisdom', testament: 'OT' },
    { book: '2 Chronicles', chapters: 36, section: 'Psalms & Wisdom', testament: 'OT' },
    // New Testament (27)
    { book: 'Matthew', chapters: 28, section: 'NT · Gospels & Acts', testament: 'NT' },
    { book: 'Mark', chapters: 16, section: 'NT · Gospels & Acts', testament: 'NT' },
    { book: 'Luke', chapters: 24, section: 'NT · Gospels & Acts', testament: 'NT' },
    { book: 'John', chapters: 21, section: 'NT · Gospels & Acts', testament: 'NT' },
    { book: 'Acts', chapters: 28, section: 'NT · Gospels & Acts', testament: 'NT' },
    { book: 'Romans', chapters: 16, section: 'NT · Epistles', testament: 'NT' },
    { book: '1 Corinthians', chapters: 16, section: 'NT · Epistles', testament: 'NT' },
    { book: '2 Corinthians', chapters: 13, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Galatians', chapters: 6, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Ephesians', chapters: 6, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Philippians', chapters: 4, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Colossians', chapters: 4, section: 'NT · Epistles', testament: 'NT' },
    { book: '1 Thessalonians', chapters: 5, section: 'NT · Epistles', testament: 'NT' },
    { book: '2 Thessalonians', chapters: 3, section: 'NT · Epistles', testament: 'NT' },
    { book: '1 Timothy', chapters: 6, section: 'NT · Epistles', testament: 'NT' },
    { book: '2 Timothy', chapters: 4, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Titus', chapters: 3, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Philemon', chapters: 1, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Hebrews', chapters: 13, section: 'NT · Epistles', testament: 'NT' },
    { book: 'James', chapters: 5, section: 'NT · Epistles', testament: 'NT' },
    { book: '1 Peter', chapters: 5, section: 'NT · Epistles', testament: 'NT' },
    { book: '2 Peter', chapters: 3, section: 'NT · Epistles', testament: 'NT' },
    { book: '1 John', chapters: 5, section: 'NT · Epistles', testament: 'NT' },
    { book: '2 John', chapters: 1, section: 'NT · Epistles', testament: 'NT' },
    { book: '3 John', chapters: 1, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Jude', chapters: 1, section: 'NT · Epistles', testament: 'NT' },
    { book: 'Revelation', chapters: 22, section: 'NT · Revelation', testament: 'NT' }
  ];

  const SECOND_TEMPLE_23 = [
    // LXX Apocrypha · Narrative & Wisdom (Brenton 1851 Public Domain)
    { book: 'Tobit', chapters: 14, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Judith', chapters: 16, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Wisdom of Solomon', chapters: 19, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Sirach', chapters: 51, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Baruch', chapters: 5, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Letter of Jeremiah', chapters: 1, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Psalm 151', chapters: 1, section: 'LXX Apocrypha · Narrative & Wisdom', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    // LXX Apocrypha · Additions & Histories (Brenton 1851 + WEB Public Domain)
    { book: 'Prayer of Azariah', chapters: 1, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX Dan 3 · Brenton' },
    { book: 'Susanna', chapters: 1, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Bel and the Dragon', chapters: 1, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '1 Esdras', chapters: 9, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: 'Prayer of Manasseh', chapters: 1, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '1 Maccabees', chapters: 16, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '2 Maccabees', chapters: 15, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '3 Maccabees', chapters: 7, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '4 Maccabees', chapters: 18, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: 'LXX · Brenton 1851' },
    { book: '2 Esdras', chapters: 16, section: 'LXX Apocrypha · Additions & Histories', testament: 'ST', sourceTag: '4 Ezra · WEB PD' },
    // Enochic & Calendar Witnesses (R. H. Charles Public Domain)
    { book: '1 Enoch', chapters: 108, section: 'Enochic & Calendar Witnesses', testament: 'ST', sourceTag: 'R. H. Charles 1912' },
    { book: 'Jubilees', chapters: 50, section: 'Enochic & Calendar Witnesses', testament: 'ST', sourceTag: 'R. H. Charles 1917' },
    // Additional Second Temple Witnesses (Public Domain)
    { book: 'Psalms of Solomon', chapters: 18, section: 'Additional Second Temple Witnesses', testament: 'ST', sourceTag: 'G. B. Gray 1913' },
    { book: 'Testaments of the Twelve Patriarchs', chapters: 12, section: 'Additional Second Temple Witnesses', testament: 'ST', sourceTag: 'ANF 1885 PD' },
    { book: 'Assumption of Moses', chapters: 12, section: 'Additional Second Temple Witnesses', testament: 'ST', sourceTag: 'R. H. Charles 1897' },
    { book: '2 Baruch', chapters: 87, section: 'Additional Second Temple Witnesses', testament: 'ST', sourceTag: 'R. H. Charles 1896' }
  ];

  const ALL_BOOKS = [...CANON_66, ...SECOND_TEMPLE_23];

  function escapeHtml(str = '') {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  /** Safely render lightweight inline markdown (`code`, **bold**, *italic*) after HTML escaping */
  const BOOK_META_BY_NAME = Object.fromEntries(ALL_BOOKS.map((b) => [b.book, b]));
  const SINGLE_CHAPTER_BOOK_SET = new Set(ALL_BOOKS.filter((b) => b.chapters === 1).map((b) => b.book));

  // Famous OT verses frequently cited in NT cards where Brenton's LXX translation differs sharply from the
  // familiar Hebrew MT / KJV wording (even at the exact same verse number), shown as a brief popover note.
  const MT_LXX_DIVERGENCE_NOTES = {
    'proverbs_23:7':
      'MT/KJV: “For as he thinketh in his heart, so is he.” Brenton’s LXX reads the same unpointed Hebrew consonants (שער) as “a hair” (שֵׂעָר) rather than “reckons/thinks” (שָׁעַר).',
    'isaiah_42:21':
      'MT/KJV: “he will magnify the law [Torah], and make it honourable.” Brenton’s LXX translates “magnify [his] praise” (αἴνεσιν) instead of “law.”',
    'proverbs_10:12':
      'MT/KJV: “Hatred stirreth up strifes: but love covereth all sins” (cf. 1 Pet 4:8). Brenton’s LXX paraphrases “covers all that do not love strife.”',
    'isaiah_53:4':
      'MT/KJV: “Surely he hath borne our griefs [sicknesses], and carried our sorrows.” Brenton’s LXX renders it spiritually (“bears our sins”), while Matthew 8:17 translates directly from the Hebrew.',
    'zechariah_12:10':
      'MT/KJV: “they shall look upon me whom they have pierced.” Brenton’s LXX reads “because they have mocked [me]” (κατωρχήσαντο), while John 19:37 & Rev 1:7 follow the Hebrew/Theodotion “pierced.”',
    'jeremiah_23:6':
      'MT/KJV: “THE LORD OUR RIGHTEOUSNESS” (YHWH Tsidkenu). Brenton’s LXX transliterates the compound Hebrew name as “Josedec.”',
    'ezekiel_27:32':
      'MT/KJV continues: “What city is like Tyrus, like the destroyed in the midst of the sea?” — omitted at the end of Brenton’s LXX v. 32.'
  };

  function getDivergenceNote(chapterId, startVerse, endVerse) {
    if (!chapterId) return '';
    const vStart = Number(startVerse) || 1;
    const vEnd = Math.max(vStart, Number(endVerse) || vStart);
    for (let v = vStart; v <= Math.min(vEnd, vStart + 7); v++) {
      const hit = MT_LXX_DIVERGENCE_NOTES[`${chapterId}:${v}`];
      if (hit) return hit;
    }
    return '';
  }

  function buildInlineVerseRefRegex() {
    const names = new Set([...Object.keys(BOOK_ALIASES), ...ALL_BOOKS.map((b) => b.book.toLowerCase())]);
    const sorted = Array.from(names)
      .filter((k) => k.length >= 2)
      .sort((a, b) => b.length - a.length)
      .map((s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+'));
    // Match either:
    //  (a) <Book> <chapter>:<vStart>[-–[endCh:]<vEnd>]  (e.g. Psalm 22:8, Isaiah 52:13–53:12, 1 Cor 15:35–53)
    //  (b) <SingleChapterBook> <vStart>[-–<vEnd>] (e.g. Jude 14–15, Jude 9)
    //  (c) Psalm 151:<vStart>[-–<vEnd>]
    // Spaced em-dashes ("Deuteronomy 2:14 — 38 years") are NOT treated as verse ranges.
    return new RegExp(
      `\\b((?:${sorted.join('|')})\\.?)\\s+(\\d{1,3})(?::(\\d{1,3}))?(?:(?:\\s*[\\-\\u2013]\\s*|\\u2014)(?:(\\d{1,3}):)?(\\d{1,3}))?\\b`,
      'gi'
    );
  }

  const INLINE_VERSE_REF_REGEX = buildInlineVerseRefRegex();

  /**
   * Map a written OT reference onto the codex verse it actually points at. The codex mixes English (KJV)
   * and Brenton LXX numbering per chapter, so e.g. “Micah 5:2” lives at micah_5 verse 1 (LXX 5:1).
   * See versification.js. `before` / `after` are the plain-text surroundings of the reference
   * (used to honour an “LXX …” prefix or a bracketed alternate such as “[MT 16:10]”).
   */
  function mapToCodexVerse(canonicalBook, chapter, startVerse, endVerse, ctx = {}) {
    const slug = canonicalBook.toLowerCase().replace(/\s+/g, '_');
    const V = window.EmmausVersification;
    if (!V || !V.hasBook(slug)) return null;
    return V.resolve({
      slug,
      book: canonicalBook,
      chapter,
      startVerse,
      endVerse,
      endChapter: ctx.endChapter || undefined,
      before: ctx.before || '',
      after: ctx.after || ''
    });
  }

  /** For OT chapters numbered like Brenton’s LXX: the English (KJV) number of a codex verse, or null if identical */
  function englishVerseNumber(book, chapter, verse) {
    const V = window.EmmausVersification;
    const slug = String(book || '').toLowerCase().replace(/\s+/g, '_');
    if (!V || !V.hasBook(slug)) return null;
    const e = V.codexToKjv(slug, Number(chapter), Number(verse));
    if (e.c === Number(chapter) && e.v === Number(verse)) return null;
    return e.c === Number(chapter) ? `${e.v}` : `${e.c}:${e.v}`;
  }

  function chapterUsesLxxVerseNumbers(book, chapter) {
    const V = window.EmmausVersification;
    const slug = String(book || '').toLowerCase().replace(/\s+/g, '_');
    return Boolean(V && V.hasBook(slug) && V.chapterShifted(slug, Number(chapter)));
  }

  function resolveInlineVerseMatch(rawBookStr, num1Str, num2Str, num3Str, ctx = {}) {
    const rawToken = String(rawBookStr || '').trim().replace(/\.$/, '');
    if (rawToken === 'MT') return null; // "MT 24:1" = Masoretic Text numbering, never the Gospel of Matthew
    const cleanBk = rawToken.toLowerCase().replace(/\./g, '').replace(/\s+/g, ' ');
    const n1 = parseInt(num1Str, 10);
    const n2 = num2Str ? parseInt(num2Str, 10) : null;
    const n3 = num3Str ? parseInt(num3Str, 10) : null;
    const endChRaw = ctx.endChapter ? parseInt(ctx.endChapter, 10) : null;

    // Special case: Psalm 151:v
    if ((cleanBk === 'ps' || cleanBk === 'psa' || cleanBk === 'psalm' || cleanBk === 'psalms') && n1 === 151) {
      const startV = n2 || 1;
      const endV = n3 && n3 >= startV ? n3 : startV;
      return {
        canonicalBook: 'Psalm 151',
        chapterId: 'psalm_151_1',
        chapter: 1,
        startVerse: startV,
        endVerse: endV,
        extraChapters: [],
        isST: true,
        label: endV > startV ? `Psalm 151:${startV}–${endV}` : `Psalm 151:${startV}`
      };
    }

    let canonicalBook = BOOK_ALIASES[cleanBk] || ALL_BOOKS.find((b) => b.book.toLowerCase() === cleanBk)?.book;
    if (!canonicalBook) return null;
    // KJV Apocrypha prints the Letter of Jeremiah as “Baruch 6”
    if (canonicalBook === 'Baruch' && n1 === 6 && n2 != null) {
      return resolveInlineVerseMatch('Letter of Jeremiah', String(n2), null, num3Str, ctx);
    }
    const meta = BOOK_META_BY_NAME[canonicalBook];
    if (!meta) return null;

    let chapter;
    let startVerse;
    let endVerse;
    let endChapter = null;
    if (n2 != null) {
      // Explicit Book ch:v[-endCh:vEnd] or Book ch:v[-vEnd]
      chapter = n1;
      startVerse = n2;
      if (endChRaw && endChRaw > chapter && endChRaw <= meta.chapters && n3 != null) {
        endChapter = endChRaw;
        endVerse = n3;
      } else {
        endVerse = n3 && n3 >= startVerse ? n3 : startVerse;
      }
    } else if (SINGLE_CHAPTER_BOOK_SET.has(canonicalBook)) {
      // Single-chapter book like "Jude 14–15" or "Jude 9"
      chapter = 1;
      startVerse = n1;
      endVerse = n3 && n3 >= startVerse ? n3 : startVerse;
    } else {
      // Avoid noisy false positives on plain chapter-only prose like "Wisdom 2" or "Romans 11" unless explicit ch:v
      return null;
    }

    if (chapter < 1 || chapter > meta.chapters || startVerse < 1) return null;
    const slug = canonicalBook.toLowerCase().replace(/\s+/g, '_');
    let label = endChapter
      ? `${canonicalBook} ${chapter}:${startVerse}–${endChapter}:${endVerse}`
      : endVerse > startVerse
      ? `${canonicalBook} ${chapter}:${startVerse}–${endVerse}`
      : `${canonicalBook} ${chapter}:${startVerse}`;
    let note = '';
    let extraChapters = [];
    const mapped =
      meta.testament !== 'NT'
        ? mapToCodexVerse(canonicalBook, chapter, startVerse, endVerse, { ...ctx, endChapter })
        : null;
    if (mapped) {
      chapter = mapped.chapter;
      startVerse = mapped.startVerse;
      endVerse = mapped.endVerse;
      label = mapped.label;
      if (Array.isArray(mapped.extraChapters) && mapped.extraChapters.length) {
        extraChapters = mapped.extraChapters.map((ec) => ({
          chapterId: `${slug}_${ec.chapter}`,
          chapter: ec.chapter,
          startVerse: ec.startVerse,
          endVerse: ec.endVerse
        }));
      }
      if (mapped.letteredLxx) {
        note = `Brenton prints this as LXX ${mapped.letteredLxx}, a lettered verse this codex chapter does not include yet; the closest codex verse is shown.`;
      } else if (mapped.notInLxx) {
        note = 'This verse has no exact counterpart in Brenton’s LXX; the closest codex verse is shown.';
      }
    } else if (endChapter && endChapter > chapter) {
      // NT / unmapped ST explicit cross-chapter range (e.g. Matthew 5:43–6:4)
      extraChapters = [{ chapterId: `${slug}_${endChapter}`, chapter: endChapter, startVerse: 1, endVerse }];
      endVerse = 999;
    }
    const chapterId = `${slug}_${chapter}`;
    return {
      canonicalBook,
      chapterId,
      chapter,
      startVerse,
      endVerse,
      extraChapters,
      isST: meta.testament === 'ST',
      label,
      note
    };
  }

  function decodeBasicEntities(str = '') {
    return String(str)
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'")
      .replace(/&amp;/g, '&');
  }

  /** Plain text of the HTML parts before index i (up to `max` chars, closest last) */
  function textBeforePart(parts, i, max = 24) {
    let out = '';
    for (let j = i - 1; j >= 0 && out.length < max; j--) {
      if (parts[j] && !parts[j].startsWith('<')) out = decodeBasicEntities(parts[j]) + out;
    }
    return out.slice(-max);
  }

  /** Plain text of the HTML parts after index i (up to `max` chars) */
  function textAfterPart(parts, i, max = 64) {
    let out = '';
    for (let j = i + 1; j < parts.length && out.length < max; j++) {
      if (parts[j] && !parts[j].startsWith('<')) out += decodeBasicEntities(parts[j]);
    }
    return out.slice(0, max);
  }

  function linkifyVerseRefsInHtml(html = '') {
    if (!html) return '';
    const parts = String(html).split(/(<[^>]+>)/g);
    let insideAnchor = 0;
    for (let i = 0; i < parts.length; i++) {
      const part = parts[i];
      if (!part) continue;
      if (part.startsWith('<')) {
        if (/^<(?:a|button)\b/i.test(part)) insideAnchor++;
        else if (/^<\/(?:a|button)\b/i.test(part) && insideAnchor > 0) insideAnchor--;
        continue;
      }
      if (insideAnchor > 0) continue;
      parts[i] = linkifyTextPart(parts, i);
    }
    return parts.join('');
  }

  // Qumran Dead Sea Scrolls sigla linked inline to DSS Vault hover popovers
  const DSS_SIGLUM_RE =
    /(?<![A-Za-z0-9])(1QIsa(?:[ᵃᵇab]|(?:\^[ab]))?|4QDeut(?:[ʲᵠjq]|(?:\^[jq]))?|4QSam(?:[ᵃᵇab]|(?:\^[ab]))?|5\/6[ḤH]evPs|11QPs(?:[ᵃa])?|11Q5|4QJer(?:[ᵇᵈbd](?:,[ᵇᵈbd])?)?|4QDan(?:[ᵃᵇᶜabc](?:,[ᵃᵇᶜabc])?)?|4QMMT|4Q39[4-9](?:[–-]399)?|4Q521|4Q246|11Q13|11QMelch(?:izedek)?|4Q174|4Q175|1QpHab|1QSa?|1QM|4Q20[1-9](?:[–-]212)?|4Q21[0-2]|4Q21[6-9](?:[–-]224)?|4Q22[0-4]|CD(?:-[AB]|\s+(?:[IVX]+|\d{1,2})[:.,]\s*\d+(?:[–-]\d+)?))(?![A-Za-z0-9])/g;

  function normalizeDssSiglumKey(raw = '') {
    const s = String(raw).toLowerCase();
    if (s.startsWith('1qisa')) return '1qisa';
    if (s.startsWith('4qdeut')) return '4qdeut';
    if (s.startsWith('4qsam')) return '4qsam';
    if (s.includes('evps')) return '5/6hevps';
    if (s.startsWith('11qps') || s === '11q5') return '11qps';
    if (s.startsWith('4qjer')) return '4qjer';
    if (s.startsWith('4qdan')) return '4qdan';
    if (s.startsWith('4qmmt') || s.startsWith('4q39')) return '4qmmt';
    if (s.startsWith('4q521')) return '4q521';
    if (s.startsWith('4q246')) return '4q246';
    if (s.startsWith('11q13') || s.startsWith('11qmelch')) return '11q13';
    if (s.startsWith('4q174') || s.startsWith('4q175')) return '4q174';
    if (s.startsWith('1qphab')) return '1qphab';
    if (s.startsWith('1qs') || s.startsWith('1qm')) return '1qs';
    if (s.startsWith('cd')) return 'cd';
    if (/^4q2(?:0\d|1[0-2])/.test(s)) return '4q201';
    if (/^4q2(?:1[6-9]|2[0-4])/.test(s)) return '4q216';
    return '';
  }

  function verseRefAnchor(resolved, text) {
    const cls = resolved.isST ? 'inline-verse-ref is-st-ref' : 'inline-verse-ref';
    const noteAttr = resolved.note ? ` data-ref-note="${escapeHtml(resolved.note)}"` : '';
    const extraAttr =
      resolved.extraChapters && resolved.extraChapters.length
        ? ` data-ref-extra="${escapeHtml(
            resolved.extraChapters.map((ec) => `${ec.chapterId}:${ec.startVerse}-${ec.endVerse}`).join(',')
          )}"`
        : '';
    return `<a href="#${escapeHtml(resolved.chapterId)}:${resolved.startVerse}" class="${cls}" data-ref-chapter="${escapeHtml(
      resolved.chapterId
    )}" data-ref-start="${resolved.startVerse}" data-ref-end="${resolved.endVerse}" data-ref-label="${escapeHtml(
      resolved.label
    )}"${noteAttr}${extraAttr}>${text}</a>`;
  }

  // “; 17:7” / “, 13” right after a reference continues it with the same book (and chapter for a bare verse).
  // A bare number after “;” (e.g. “Genesis 5:1; 38”, “Ps 110:4; 11Q13”, “1 Sam 2:26; 3-day”) is a new chapter,
  // scroll siglum, or prose count — NOT a verse in the previous chapter. Trailing letters (“11Q13”, “4Q174”) or
  // unit nouns (“70 elders”, “538 BC”) are also excluded.
  const REF_CONTINUATION_RE =
    /^(\s*[;,]\s*)(?:(\d{1,3}):)?(\d{1,3})(?:(?:\s*([-–])\s*|—)(?:(\d{1,3}):)?(\d{1,3}))?(?![\d:A-Za-z])(?!,\d)/;
  // “v. 5” / “vv. 6–8” — a verse of the chapter being read (its own notes are written against its verses).
  // A colon right after is punctuation (“vv. 6–7: …”) unless a digit follows (“v. 3:16”).
  const LOCAL_VERSE_RE = /\b(vv?)\.\s?(\d{1,3})(?:(?:\s*[-–]\s*|—)(\d{1,3}))?(?!\d|:\d)/g;

  const NON_VERSE_FOLLOW_RE =
    /^(?:-[A-Za-z]|\s*(?:BC|AD|BCE|CE|elders|years?|days?|months?|tribes?|men|kings?|prophets?|nations?|Gentiles?)\b)/i;

  function isBookNumberPrefix(match, rest) {
    if (match[2]) return false;
    if (/^[1-4]$/.test(match[3]) && /^\s+[A-Za-z]/.test(rest)) return true;
    return NON_VERSE_FOLLOW_RE.test(rest);
  }

  /** Link a bare “v. N” to the open chapter. Labels next to it pick the numbering: KJV/Eng. ⇒ English, LXX/MT ⇒ LXX. */
  function resolveLocalVerseRef(vStart, vEnd, before, after) {
    const d = state.chapterData;
    if (!d || !d.book || !Array.isArray(d.verses) || !state.currentId) return null;
    // “v. 3 of Psalm 22” is about another passage — but “v. 9 in Ephesians 5:2” (a full chapter:verse) still means this chapter
    const away = /^\s+(?:of|in|from)\s+(.*)/i.exec(after);
    if (away && !/^(?:[1-4]\s*)?[A-Za-z][A-Za-z.]*(?:\s[A-Za-z][A-Za-z.]*)?\s+\d+:\d+/.test(away[1])) return null;
    const book = d.book;
    const ch = Number(d.chapter);
    const slug = book.toLowerCase().replace(/\s+/g, '_');
    const V = window.EmmausVersification;
    const prev = before.replace(/[\s`*(\[]+$/, '');
    const engLabel = /(?:KJV|Eng\.?|English)$/.test(prev) || /^[\s`*]*\(?\s*(?:KJV|Eng\b)/.test(after);
    const lxxLabel = /(?:^|[^A-Za-z])(?:LXX|MT|Brenton)$/.test(prev) || /^[\s`*]*\(?\s*(?:LXX|MT)\b/.test(after);
    let s = vStart;
    let e = Math.max(vStart, vEnd || vStart);
    if (V && V.hasBook(slug) && (engLabel || lxxLabel)) {
      const scheme = engLabel ? 'kjv' : 'lxx';
      const srcCh = scheme === 'lxx' ? V.codexToLxx(slug, ch, d.verses[0]?.verse || 1).c : ch;
      const a = V.toCodex(slug, srcCh, s, scheme);
      const b = V.toCodex(slug, srcCh, e, scheme);
      if (a.c !== ch) return null;
      s = a.v;
      e = b.c === ch ? Math.max(a.v, b.v) : a.v;
    }
    if (!d.verses.some((v) => v.verse === s)) return null;
    let engNote = '';
    if (V && V.hasBook(slug) && V.chapterShifted(slug, ch)) {
      const es = V.codexToKjv(slug, ch, s);
      const ee = V.codexToKjv(slug, ch, e);
      if (es.c !== ch || es.v !== s || ee.v !== e) {
        engNote = ` (Eng. ${es.c}:${es.v}${e > s ? (ee.c === es.c ? `–${ee.v}` : `–${ee.c}:${ee.v}`) : ''})`;
      }
    }
    return {
      chapterId: state.currentId,
      startVerse: s,
      endVerse: e,
      isST: BOOK_META_BY_NAME[book]?.testament === 'ST',
      label: `${book} ${ch}:${s}${e > s ? `–${e}` : ''}${engNote}`,
      note: ''
    };
  }

  /** Link every reference in one text part of the rendered HTML (tags already split off) */
  function linkifyTextPart(parts, i) {
    const part = parts[i];
    let beforeParts = null;
    let afterParts = null;
    const ctxBefore = (upto) => {
      if (beforeParts === null) beforeParts = textBeforePart(parts, i);
      return (beforeParts + decodeBasicEntities(part.slice(0, upto))).slice(-24);
    };
    const ctxAfter = (from) => {
      if (afterParts === null) afterParts = textAfterPart(parts, i);
      return (decodeBasicEntities(part.slice(from)) + afterParts).slice(0, 64);
    };

    // 1. Book references (+ their continuations)
    const spans = [];
    const re = new RegExp(INLINE_VERSE_REF_REGEX.source, 'gi');
    let m;
    while ((m = re.exec(part))) {
      const [fullMatch, bk, n1, n2, endChStr, n3] = m;
      const offset = m.index;
      // Plain-text surroundings (across <code>/<strong> tags) let the resolver honour “LXX …” and “[MT x:y]”
      const before = ctxBefore(offset);
      let pos = offset + fullMatch.length;
      const resolved = resolveInlineVerseMatch(bk, n1, n2, n3, {
        before,
        after: ctxAfter(pos),
        endChapter: endChStr || undefined
      });
      if (!resolved) continue;
      spans.push({ start: offset, end: pos, html: verseRefAnchor(resolved, fullMatch) });
      let chapter = endChStr ? parseInt(endChStr, 10) : n2 != null ? parseInt(n1, 10) : 1;
      let cm;
      while ((cm = REF_CONTINUATION_RE.exec(part.slice(pos)))) {
        const rest = part.slice(pos + cm[0].length);
        // Never treat a bare number after “;” (no chapter:verse) as a verse of the previous chapter
        if (cm[1].includes(';') && !cm[2]) break;
        if (isBookNumberPrefix(cm, rest)) break;
        const ch = cm[2] ? parseInt(cm[2], 10) : chapter;
        const r2 = resolveInlineVerseMatch(bk, String(ch), cm[3], cm[6], {
          before,
          after: ctxAfter(pos + cm[0].length),
          endChapter: cm[5] || undefined
        });
        if (!r2) break;
        spans.push({ start: pos + cm[1].length, end: pos + cm[0].length, html: verseRefAnchor(r2, cm[0].slice(cm[1].length)) });
        chapter = cm[5] ? parseInt(cm[5], 10) : ch;
        pos += cm[0].length;
      }
      re.lastIndex = pos;
    }

    // 2. Bare “v. N” references to the open chapter (outside the book references found above)
    const localRe = new RegExp(LOCAL_VERSE_RE.source, 'g');
    while ((m = localRe.exec(part))) {
      const offset = m.index;
      let pos = offset + m[0].length;
      if (spans.some((s) => offset < s.end && pos > s.start)) continue;
      const before = ctxBefore(offset);
      const resolved = resolveLocalVerseRef(parseInt(m[2], 10), m[3] ? parseInt(m[3], 10) : null, before, ctxAfter(pos));
      if (!resolved) continue;
      spans.push({ start: offset, end: pos, html: verseRefAnchor(resolved, m[0]) });
      let cm;
      while ((cm = REF_CONTINUATION_RE.exec(part.slice(pos)))) {
        if (cm[2] || cm[1].includes(';') || cm[5] || isBookNumberPrefix(cm, part.slice(pos + cm[0].length))) break;
        const r2 = resolveLocalVerseRef(parseInt(cm[3], 10), cm[6] ? parseInt(cm[6], 10) : null, before, ctxAfter(pos + cm[0].length));
        if (!r2) break;
        spans.push({ start: pos + cm[1].length, end: pos + cm[0].length, html: verseRefAnchor(r2, cm[0].slice(cm[1].length)) });
        pos += cm[0].length;
      }
      localRe.lastIndex = pos;
    }

    // 3. Dead Sea Scrolls sigla (outside verse references)
    const dssRe = new RegExp(DSS_SIGLUM_RE.source, 'g');
    while ((m = dssRe.exec(part))) {
      const offset = m.index;
      const pos = offset + m[0].length;
      if (spans.some((s) => offset < s.end && pos > s.start)) continue;
      const key = normalizeDssSiglumKey(m[1]);
      if (!key) continue;
      spans.push({
        start: offset,
        end: pos,
        html: `<button type="button" class="inline-dss-ref" data-dss-siglum="${escapeHtml(key)}" title="Dead Sea Scrolls Witness: ${escapeHtml(m[1])}">${m[0]}</button>`
      });
    }

    if (!spans.length) return part;
    spans.sort((a, b) => a.start - b.start);
    let out = '';
    let at = 0;
    for (const s of spans) {
      if (s.start < at) continue;
      out += part.slice(at, s.start) + s.html;
      at = s.end;
    }
    return out + part.slice(at);
  }

  /** `_word_` marks the author's stress on a word (it used to be written in capitals): italic, a touch larger */
  const STRESS_RE = /(^|[^\p{L}\p{N}])_([^_\n]+?)_(?![\p{L}\p{N}])/gu;

  function formatInlineMarkdown(str = '') {
    const mdHtml = escapeHtml(str)
      .replace(/`([^`]+)`/g, '<code>$1</code>')
      .split(/(<code>[\s\S]*?<\/code>)/)
      .map((part) => (part.startsWith('<code>') ? part : part.replace(STRESS_RE, '$1<em class="stress">$2</em>')))
      .join('')
      .replace(/\*\*((?:[^*\n]|\*(?!\*))+)\*\*/g, '<strong>$1</strong>')
      .replace(/\*([^*\n]+)\*/g, '<em>$1</em>');
    return linkifyVerseRefsInHtml(mdHtml);
  }

  function parseVerseReference(raw = '', opts = {}) {
    const clean = String(raw).replace(/\([^)]*\)/g, '').trim();

    // Special case: Psalm 151:v -> psalm_151_1
    const ps151 = clean.match(/^(?:ps(?:a|alm|alms)?\.?\s*151)(?::(\d+))?/i);
    if (ps151) {
      const verse = ps151[1] ? parseInt(ps151[1], 10) : 1;
      return {
        canonicalBook: 'Psalm 151',
        slug: 'psalm_151',
        chapter: 1,
        verse,
        codexVerse: verse,
        codexEndVerse: verse,
        extraRanges: [],
        chapterId: 'psalm_151_1',
        label: `Psalm 151:${verse}`,
        lookupKey: `Psalm 151:1:${verse}`,
        raw: String(raw).trim()
      };
    }

    // Special case: T. Levi 18:2 / Testament of Judah 24:1 -> testaments_of_the_twelve_patriarchs_<1..12>
    const tPat = clean.match(/^(?:t\.|test\.?|testament\s+of)\s+(reuben|simeon|levi|judah|issachar|zebulun|dan|naphtali|gad|asher|joseph|benjamin)\s+(\d+)(?::(\d+))?/i);
    if (tPat) {
      const chIdx = PATRIARCH_CHAPTER_MAP[tPat[1].toLowerCase()] || 1;
      const verse = tPat[3] ? parseInt(tPat[3], 10) : parseInt(tPat[2], 10) || 1;
      return {
        canonicalBook: 'Testaments of the Twelve Patriarchs',
        slug: 'testaments_of_the_twelve_patriarchs',
        chapter: chIdx,
        verse,
        codexVerse: verse,
        codexEndVerse: verse,
        extraRanges: [],
        chapterId: `testaments_of_the_twelve_patriarchs_${chIdx}`,
        label: `Testaments of the Twelve Patriarchs ${chIdx}:${verse}`,
        lookupKey: `Testaments of the Twelve Patriarchs ${chIdx}:${verse}`,
        raw: String(raw).trim()
      };
    }

    // “LXX Psalm 117:22” / “Brenton LXX Jer 35:3” → LXX numbering hint for the versification resolver
    const lxxPrefix = clean.match(/^(?:Brenton\s+)?(?:LXX|Brenton)\s+/);
    let body = lxxPrefix ? clean.slice(lxxPrefix[0].length) : clean;
    // Bare “ch:v” continuation chip (e.g. “21:7”, “8:3–4”) inherits the previous chip’s book name
    if (opts && opts.defaultBook && /^\d{1,3}:\d{1,3}/.test(body)) {
      body = `${opts.defaultBook} ${body}`;
    }
    const m = body.match(
      /^((?:[1-4]\s+)?[A-Za-z]+\.?(?:\s+[A-Za-z]+\.?){0,3})\s+(\d+)(?::(\d+))?(?:(?:\s*[-\u2013]\s*|\u2014)(?:(\d+):)?(\d+))?/
    );
    if (!m) return null;
    const rawBookToken = m[1].trim().replace(/\.$/, '');
    if (rawBookToken === 'MT') return null;
    const rawBook = rawBookToken.toLowerCase().replace(/\./g, '');
    const canonicalBook = BOOK_ALIASES[rawBook] || rawBookToken;
    const meta = BOOK_META_BY_NAME[canonicalBook];
    const isSingleCh = SINGLE_CHAPTER_BOOK_SET.has(canonicalBook);
    let chapter = parseInt(m[2], 10);
    let verse = m[3] ? parseInt(m[3], 10) : 1;
    let endChapter = m[4] ? parseInt(m[4], 10) : null;
    let endVerse = m[5] ? parseInt(m[5], 10) : verse;
    if (!m[3] && isSingleCh) {
      chapter = 1;
      verse = parseInt(m[2], 10);
      endChapter = null;
      endVerse = m[5] ? parseInt(m[5], 10) : verse;
    }
    if (!endChapter && endVerse < verse) endVerse = verse;
    if (endChapter && meta && endChapter > meta.chapters) endChapter = null;
    const slug = canonicalBook.toLowerCase().replace(/\s+/g, '_');
    const lookupKey = `${canonicalBook} ${chapter}:${verse}`;
    let label = endChapter
      ? `${canonicalBook} ${chapter}:${verse}\u2013${endChapter}:${endVerse}`
      : endVerse > verse
      ? `${canonicalBook} ${chapter}:${verse}\u2013${endVerse}`
      : `${canonicalBook} ${chapter}:${verse}`;
    // chapter / verse / endVerse stay as written; codex* fields are where the verse really lives in the codex
    let codexChapter = chapter;
    let codexVerse = verse;
    let codexEndVerse = endVerse;
    const extraRanges = [];
    let note = '';
    const isNonNt = Boolean(meta && meta.testament !== 'NT');
    if (isNonNt && m[3]) {
      const rawStr = String(raw);
      const refEnd = rawStr.indexOf(m[0]) >= 0 ? rawStr.indexOf(m[0]) + m[0].length : -1;
      const mapped = mapToCodexVerse(canonicalBook, chapter, verse, endVerse, {
        before: lxxPrefix ? lxxPrefix[0] : '',
        after: refEnd >= 0 ? rawStr.slice(refEnd, refEnd + 64) : '',
        endChapter: endChapter || undefined
      });
      if (mapped) {
        codexChapter = mapped.chapter;
        codexVerse = mapped.startVerse;
        codexEndVerse = mapped.endVerse;
        label = mapped.label;
        if (Array.isArray(mapped.extraChapters)) {
          for (const ec of mapped.extraChapters) {
            extraRanges.push({ chapterId: `${slug}_${ec.chapter}`, startVerse: ec.startVerse, endVerse: ec.endVerse });
          }
        }
        if (mapped.letteredLxx) {
          note = `Brenton prints this as LXX ${mapped.letteredLxx}, a lettered verse this codex chapter does not include yet; the closest codex verse is shown.`;
        } else if (mapped.notInLxx) {
          note = 'This verse has no exact counterpart in Brenton’s LXX; the closest codex verse is shown.';
        }
      }
    } else if (endChapter && endChapter > chapter) {
      extraRanges.push({ chapterId: `${slug}_${endChapter}`, startVerse: 1, endVerse });
      codexEndVerse = 999;
    }

    // Comma-separated verse continuations inside one chip (e.g. “Exodus 20:14, 17”, “Galatians 3:13, 24”)
    let tail = body.slice(m[0].length);
    const commaItems = [];
    const commaRe = /^\s*,\s*(\d{1,3})(?:(?:\s*[-\u2013]\s*|\u2014)(\d{1,3}))?(?![\d:A-Za-z])/;
    let cm;
    while (m[3] && (cm = commaRe.exec(tail))) {
      const cv1 = parseInt(cm[1], 10);
      const cv2 = cm[2] ? Math.max(cv1, parseInt(cm[2], 10)) : cv1;
      commaItems.push(cv2 > cv1 ? `${cv1}\u2013${cv2}` : String(cv1));
      if (isNonNt) {
        const cmapped = mapToCodexVerse(canonicalBook, chapter, cv1, cv2, {
          before: lxxPrefix ? lxxPrefix[0] : ''
        });
        if (cmapped) {
          extraRanges.push({
            chapterId: `${slug}_${cmapped.chapter}`,
            startVerse: cmapped.startVerse,
            endVerse: cmapped.endVerse
          });
          if (Array.isArray(cmapped.extraChapters)) {
            for (const ec of cmapped.extraChapters) {
              extraRanges.push({ chapterId: `${slug}_${ec.chapter}`, startVerse: ec.startVerse, endVerse: ec.endVerse });
            }
          }
        } else {
          extraRanges.push({ chapterId: `${slug}_${chapter}`, startVerse: cv1, endVerse: cv2 });
        }
      } else {
        extraRanges.push({ chapterId: `${slug}_${chapter}`, startVerse: cv1, endVerse: cv2 });
      }
      tail = tail.slice(cm[0].length);
    }
    if (commaItems.length) {
      // Append comma items cleanly to the popover title if not already shown
      const parenIdx = label.indexOf(' (');
      const suffix = `, ${commaItems.join(', ')}`;
      label = parenIdx >= 0 ? label.slice(0, parenIdx) + suffix + label.slice(parenIdx) : label + suffix;
    }

    const chapterId = `${slug}_${codexChapter}`;
    return {
      canonicalBook,
      slug,
      chapter,
      verse,
      endVerse,
      chapterId,
      codexVerse,
      codexEndVerse,
      extraRanges,
      label,
      note,
      lookupKey,
      raw: String(raw).trim()
    };
  }

  /** app.js hands over its state object (open chapter / chapter id) for bare “v. N” links */
  function setContext(fn) {
    getState = typeof fn === 'function' ? fn : () => ({});
  }

  const api = {
    BOOK_ALIASES,
    PATRIARCH_CHAPTER_MAP,
    CANON_66,
    SECOND_TEMPLE_23,
    ALL_BOOKS,
    BOOK_META_BY_NAME,
    SINGLE_CHAPTER_BOOK_SET,
    MT_LXX_DIVERGENCE_NOTES,
    getDivergenceNote,
    escapeHtml,
    formatInlineMarkdown,
    linkifyVerseRefsInHtml,
    parseVerseReference,
    englishVerseNumber,
    chapterUsesLxxVerseNumbers,
    mapToCodexVerse,
    resolveInlineVerseMatch,
    buildInlineVerseRefRegex,
    INLINE_VERSE_REF_REGEX,
    decodeBasicEntities,
    textBeforePart,
    textAfterPart,
    verseRefAnchor,
    REF_CONTINUATION_RE,
    LOCAL_VERSE_RE,
    isBookNumberPrefix,
    resolveLocalVerseRef,
    normalizeDssSiglumKey,
    linkifyTextPart,
    setContext
  };
  root.EmmausRefs = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
