/*
 * EMMAUS wording matcher — find, inside a verse's text, the words a nearby study-note quote is about.
 *
 *   EmmausWordingMatch.findCluster(verseText, quotes)
 *     -> null | { start, end, quoteIndex, score }
 *
 *   start/end   character offsets into verseText (end exclusive) of the span to highlight
 *   quoteIndex  index into `quotes` of the quote that produced the match
 *   score       match strength, ~0.7–8 (anything returned already passed the confidence gate; higher = stronger,
 *               comparable across the verses / quotes of one hover — pick the highest)
 *
 *   EmmausWordingMatch.detectScript(str) -> 'greek' | 'latin' | 'other'   (majority of letters)
 *
 * English (Brenton / KJV / Charles) and Greek (LXX / NT) are supported; a quote whose script differs from
 * the verse's never matches. Matching is a word-level local alignment (Smith–Waterman style) over
 * normalised/stemmed tokens: content words carry the score (rarer words more), function words and
 * divine names act as order / tie-break glue, and a match is returned only when it is clearly the
 * wording quoted (≥ 2 distinct content words, most of the quote, compact span). Dependency-free, ES2017.
 */
(function (root) {
  'use strict';

  // ───────────────────────────── character classes / tokenizer ─────────────────────────────
  var MARKS = '\\u0300-\\u036F';
  var LAT = 'A-Za-z\\u00C0-\\u00D6\\u00D8-\\u00F6\\u00F8-\\u024F' + MARKS;
  var GRK =
    '\\u0370-\\u0373\\u0376\\u0377\\u037B-\\u037D\\u037F\\u0386\\u0388-\\u038A\\u038C\\u038E-\\u03A1\\u03A3-\\u03FF' +
    '\\u1F00-\\u1FBC\\u1FBE\\u1FC2-\\u1FCC\\u1FD0-\\u1FDB\\u1FE0-\\u1FEC\\u1FF2-\\u1FFC' + MARKS;
  var TOKEN_RE = new RegExp('([' + LAT + ']+(?:[\'\\u2019\\u02BC][' + LAT + ']+)*)|([' + GRK + ']+)', 'g');
  var MARKER_RE = /\u27E6[^\u27E7]*\u27E7/g; // ⟦7a⟧, ⟦115:4a⟧
  var COMBINING_RE = /[\u0300-\u036F]/g;
  var APOS_RE = /['\u2019\u02BC]/g;

  function stripMarks(s) {
    return s.normalize('NFD').replace(COMBINING_RE, '');
  }

  /** 'greek' | 'latin' | 'other' by majority of letters */
  function detectScript(str) {
    var s = String(str || '');
    var lat = 0;
    var grk = 0;
    var oth = 0;
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i);
      if ((c >= 65 && c <= 90) || (c >= 97 && c <= 122) || (c >= 0xc0 && c <= 0x24f && c !== 0xd7 && c !== 0xf7)) lat++;
      else if ((c >= 0x370 && c <= 0x3ff) || (c >= 0x1f00 && c <= 0x1fff)) grk++;
      else if (c >= 0x590 && c <= 0x6ff) oth++; // Hebrew / Arabic
    }
    if (!lat && !grk && !oth) return 'other';
    if (grk > lat && grk >= oth) return 'greek';
    if (lat >= grk && lat >= oth) return 'latin';
    return 'other';
  }

  // ───────────────────────────── English normalisation ─────────────────────────────
  function words(s) {
    return s.split(' ');
  }
  function setOf(list) {
    var o = Object.create(null);
    for (var i = 0; i < list.length; i++) if (list[i]) o[list[i]] = true;
    return o;
  }
  function mapOf(pairs) {
    // "to:a b c; to2:d e"  ->  { a: to, b: to, c: to, d: to2, e: to2 }
    var o = Object.create(null);
    pairs.split(';').forEach(function (grp) {
      var p = grp.split(':');
      if (p.length !== 2) return;
      var to = p[0].trim();
      words(p[1].trim()).forEach(function (w) {
        if (w) o[w] = to;
      });
    });
    return o;
  }

  /** whole-word equivalences (archaic ⇄ modern, irregular forms, spelling variants, name forms) */
  var EN_ALIAS = mapOf(
    'you:thee thou ye yourself yourselves thyself; your:thy thine yours; to:unto; on:upon onto; in:into;' +
      'be:is am are was were been being art wast wert; have:hath has had having hast hadst;' +
      'do:does did doth dost didst doeth doest done; shall:shalt; will:wilt; can:canst; may:mayest; might:mightest;' +
      'would:wouldest; should:shouldest; could:couldest; must:must; say:saith said says sayest sayeth;' +
      'speak:spake spoke spoken speaketh; go:went gone goeth goest goes going; come:came cometh comest coming comes;' +
      'give:gave given; take:took taken; eat:ate eaten; bring:brought; think:thought; seek:sought; teach:taught;' +
      'see:saw seen; know:knew known; begin:began begun; write:wrote written; rise:rose risen; arise:arose arisen;' +
      'fall:fell fallen; forsake:forsook forsaken; slay:slew slain; smite:smote smitten; draw:drew drawn;' +
      'sit:sat; stand:stood; lead:led; flee:fled; bear:bore borne bare born; choose:chose chosen; build:built;' +
      'send:sent; keep:kept; sleep:slept; weep:wept; hear:heard; make:made; tell:told; sell:sold; find:found;' +
      'bind:bound; hold:held; meet:met; feed:fed; hide:hid hidden; ride:rode ridden; drive:drove driven;' +
      'strive:strove striven; get:gat got gotten; beget:begat begotten; swear:sware swore sworn; lay:laid;' +
      'pay:paid; dwell:dwelt; shine:shone; fight:fought; buy:bought; catch:caught; win:won; lose:lost; feel:felt;' +
      'grow:grew grown; throw:threw thrown; fly:flew flown; blow:blew blown; break:brake broke broken;' +
      'shake:shook shaken; wake:woke awoke; tear:tore torn; wear:wore worn; forget:forgot forgotten;' +
      'forgive:forgave forgiven; understand:understood; overcome:overcame; become:became; abide:abode;' +
      'stick:stuck; strike:struck stricken; hang:hung hanged; lie:lain; show:shew shewed shewn shewing sheweth;' +
      'man:men; woman:women; child:children; brother:brethren; foot:feet; tooth:teeth; ox:oxen; goose:geese;' +
      'mouse:mice; wife:wives; life:lives; knife:knives; leaf:leaves; thief:thieves; half:halves; calf:calves;' +
      'loaf:loaves; sheaf:sheaves; wolf:wolves; self:selves; die:dies died dying dieth; lie:lies lied lying lieth;' +
      'yes:yea; no:nay; behold:lo; whoever:whoso whosoever; whatever:whatsoever; among:amongst; while:whilst;' +
      'toward:towards; zion:sion; judah:juda; bethlehem:bethleem; ephrathah:ephratha ephrata ephrath;' +
      'isaiah:esaias; elijah:elias; elisha:eliseus elisaeus; noah:noe; hosea:osee; jonah:jonas; shem:sem;' +
      'canaan:chanaan; sodom:sodoma; gomorrah:gomorrha; abraham:abraam; sarah:sara; pharaoh:pharao;' +
      'joshua:josue; jeremiah:jeremias jeremy; zechariah:zacharias; hezekiah:ezekias; josiah:josias;' +
      'jerusalem:hierusalem; israelite:israelites; gentile:gentiles; moses:moyses;' +
      'god:yhwh jehovah yahweh elohim adonai lord jesus christ messiah almighty'
  );
  // NB: the divine names above all collapse to "god" (kind 'd'): they glue a match together (YHWH ~ the Lord,
  // JESUS ~ the Lord) but never count as content words on their own.

  var EN_FUNCTION = setOf(
    words(
      'a an the and or nor but if then than so as at by for from in of off on out over to under up with within without ' +
        'about above after against along among around before behind below beneath beside besides between beyond down ' +
        'during except near since through throughout till until upon unto i me my mine myself we us our ours ourselves ' +
        'you your yours he him his himself she her hers herself it its itself they them their theirs themselves this ' +
        'that these those who whom whose which what whatever whoever be have do shall will would should can could may ' +
        'might must not no yes also even now there here where when whence whither wherefore therefore thereof therein ' +
        'thereby thereto thus very too again ever never all any some every each both either neither none such own same ' +
        'other another much many more most o oh behold let because though although while lest how why yet only ' +
        'like s st etc cf v vv ie eg lit viz'
    )
  );

  // Content stems by how often they occur in the site's Brenton/KJV/Charles verses (document frequency over
  // ~41.8k verses): very frequent words still count, but far less than rare ones.
  var EN_TIER1 = setOf(
    words(
      'say man com go son day one mak king tak israel giv thing see peopl hous hand child bring land father ' +
      'speak know word earth city hear great nam plac send brother forth heart tim call pass year away ' +
      'accord servant sin way good heaven priest work'
    )
  ); // ≥ 1000 verses
  var EN_TIER2 = setOf(
    words(
      'jerusalem bear set dwell holy david put two nation bless evil eat offer water mos turn destroy fall ' +
      'law find lif spirit keep stand first die soul judah fear liv command hundr eye fir deliver high ' +
      'egypt woman fac answer wif slay jacob daughter depart cast whol return writ glory voic lov begin ' +
      'together death tell head becom thre thousand judgment lay enemy seven receiv build seek left peac ' +
      'ris look mountain sea gather mercy power mouth angel midst old enter sacrific righteousness sword ' +
      'prophet caus smit flesh blood cry righteous understand mother burnt sit kingdom rest seed altar end ' +
      'world sav gold round commandment pray prais mighty night covenant drink ston number show hearken ' +
      'judg walk jew trib dead open light part concern right twenty princ aris well foot'
    )
  ); // 400–999 verses
  var EN_TIER3 = setOf(
    words(
      'war rejoic chief month fruit hold abraham four wisdom iniquity silver multitud sheep break joseph ' +
      'toward strong remember wrath fill draw aaron fiv tabernacl host country young reign sid tre gat wis ' +
      'truth serv ask believ beast strength saul fle bread body field witness templ troubl second far full ' +
      'win generation lead family nothing choos sight follow lie long back perish wilderness burn prepar ' +
      'babylon solomon mind honor hid desir lift levit appoint wall charg remov third gift ear sinner ' +
      'pharaoh morn sun elder help garment utterly mount suffer god inheritanc abl door hop littl fight ' +
      'carry worship appear ordinanc think destruction cover ungodly book ten faith meet isaac river order ' +
      'zion wrought exalt discipl counsel sleep teach weep declar gentil reason meat remain friend ' +
      'philistin hat joy rais poor six feast curs tongu thirty vessel swear mean neighbor thron trust ' +
      'darkness calf cloth sound ground commit portion battl devor twelv cattl ark sak prayer forsak bury ' +
      'master forty oil pour presenc anger captain seventh jonathan border cloud bind stranger cut spoil ' +
      'lamb camp jordan account juda congregation wick wherein ruler establish thenc new labor certain ' +
      'sanctuary sabbath rul unclean ram benjamin surely knowledg manner kill joshua pleas touch sign rich ' +
      'wind alon possession measur affliction wait inherit fail reproach grac minister multiply last vision ' +
      'mourn escap money fifty divid fourth abid endur husband bow captivity nigh cannot'
    )
  ); // 180–399 verses

  var EST_KEEP = setOf(
    words(
      'forest priest harvest honest manifest interest conquest request earnest modest tempest arrest invest suggest ' +
        'digest protest contest behest attest detest molest infest divest wrest crest midst amidst'
    )
  );
  var ING_KEEP = setOf(
    words('spring string during evening nothing something anything everything sling swing sting cling fling wring bring thing king ring sing wing')
  );
  var SUFFIX_MIN = 3;

  function undouble(w) {
    var n = w.length;
    if (n >= 4 && w[n - 1] === w[n - 2] && 'bdfgkmnprtv'.indexOf(w[n - 1]) >= 0) return w.slice(0, -1);
    return w;
  }
  function dropE(w) {
    return w.length >= 4 && w[w.length - 1] === 'e' ? w.slice(0, -1) : w;
  }

  /** stem an already-lowercased, alias-resolved English word */
  function stemEn(w) {
    if (w.length <= 3) return w;
    var s = w;
    if (/ies$/.test(s) && s.length >= 5) return s.slice(0, -3) + 'y';
    if (/ied$/.test(s) && s.length >= 5) return s.slice(0, -3) + 'y';
    if (/ie(th|st)$/.test(s) && s.length >= 6 && !EST_KEEP[s]) return s.slice(0, -4) + 'y';
    // plurals / 3rd person -s first, so "blessings" and "blessing" meet
    if (/sses$/.test(s)) s = s.slice(0, -2);
    else if (/(ches|shes|xes|zes)$/.test(s) && s.length >= 6) s = s.slice(0, -2);
    else if (/s$/.test(s) && !/(ss|us|is)$/.test(s)) s = s.slice(0, -1);
    if (/eth$/.test(s) && s.length - 3 >= 2) return dropE(undouble(s.slice(0, -3)));
    if (/est$/.test(s) && s.length - 3 >= SUFFIX_MIN && !EST_KEEP[s]) return dropE(undouble(s.slice(0, -3)));
    if (/ing$/.test(s) && s.length - 3 >= SUFFIX_MIN && !ING_KEEP[s]) return dropE(undouble(s.slice(0, -3)));
    if (/eed$/.test(s)) return s;
    if (/ed$/.test(s) && s.length - 2 >= SUFFIX_MIN) return dropE(undouble(s.slice(0, -2)));
    return dropE(s);
  }

  /** synonyms that differ between Brenton/KJV and modern wording, applied to stems (so inflections follow) */
  var EN_STEM_ALIAS = (function () {
    var words2 = mapOf(
      'share:communicate; bronze:brass; spirit:ghost; love:charity; lampstand:candlestick; hades:sheol; truly:verily;' +
        'perhaps:peradventure; grain:corn; listen:hearken; eternal:everlasting'
    );
    var o = Object.create(null);
    for (var from in words2) o[stemEn(from)] = stemEn(words2[from]);
    return o;
  })();

  var enCache = Object.create(null);
  /** English token -> { n: normalised stem, k: 'c' content | 'f' function | 'd' divine } */
  function normEn(raw) {
    var hit = enCache[raw];
    if (hit) return hit;
    var w = stripMarks(raw).toLowerCase().replace(/['\u2019\u02BC]s$/, '').replace(APOS_RE, '');
    if (w.length > 5) w = w.replace(/([a-z]{3})our/, '$1or'); // honour -> honor, saviour -> savior
    var a = EN_ALIAS[w];
    var base = a || w;
    var out;
    if (a === 'god' || w === 'god') out = { n: 'god', k: 'd', exact: w, nm: w === 'jesus' || w === 'christ' };
    else if (EN_FUNCTION[base]) out = { n: base, k: 'f' };
    else {
      var st = stemEn(base);
      st = EN_STEM_ALIAS[st] || st;
      if (EN_FUNCTION[st]) out = { n: st, k: 'f' };
      else out = { n: st, k: 'c' };
    }
    enCache[raw] = out;
    return out;
  }

  // ───────────────────────────── Greek normalisation ─────────────────────────────
  var GR_ELIDED = mapOf(
    'απο:απ αφ; επι:επ εφ; κατα:κατ καθ; μετα:μετ μεθ; δια:δι; αλλα:αλλ; υπο:υπ υφ; παρα:παρ; αντι:αντ ανθ;' +
      'ουδε:ουδ; μηδε:μηδ; τε:τ; δε:δ; γε:γ'
  );
  var GR_FUNCTION = setOf(
    words(
      'ο η το του τησ τω τη τον την των τοισ ταισ τασ τουσ οι αι τα και δε γαρ εν εισ εσ εκ εξ επι προσ οτι ' +
      'ου ουκ ουχ μη αυτοσ αυτου αυτω αυτον αυτων αυτοισ αυτουσ αυτη αυτησ αυτην αυτο αυτοι αυταισ αυτασ ' +
      'αυται αυτα σου μου σε με μοι σοι εγω συ ημεισ ημων ημιν ημασ υμεισ υμων υμιν υμασ απο ωσ ινα ουν ' +
      'αλλα μετα κατα δια υπο παρα περι υπερ αντι αν εαν ει τισ τι τινα τινεσ οσ ησ ον ην ων οισ αισ ουσ ασ ' +
      'α ω οτε οταν ουτοσ ουτοι τουτο τουτου τουτω ταυτα ταυτην ταυτησ εκεινοσ εκεινου εκεινη εκεινο γε μεν ' +
      'τε ουδε μηδε ουτε μητε καθωσ ωσπερ ωστε εστιν εστι ειναι ειμι εσμεν εστε εισιν ησαν ηστε εσται ' +
      'εσονται εσομαι εση εσεσθε ιδου ουτωσ ουχι πασ παντεσ παντα πασα πασαν παντοσ παντι παντων πασι πασιν ' +
      'πασησ πασαι πασασ παν εμοι εμου εμε σεαυτον εαυτον εαυτου εαυτω εαυτουσ εαυτων ημετεροσ υμετεροσ ' +
      'εμοσ σοσ εωσ νυν ετι εκει εκειθεν τοτε οσα οσοι οσον οσασ οσουσ ταδε διοτι οπωσ δη προ πλην ουτω συν ' +
      'πωσ παλιν ουδεν ουδεισ μηδεν μηδεισ τουτον τουτων τουτοισ τουτουσ ταυτη ταυταισ ταυτασ ενωπιον ' +
      'εναντιον εναντι απεναντι οπισω ιδε αμην ναι ενεκεν ενεκα εμπροσθεν επανω υποκατω χωρισ ανευ αχρι ' +
      'αχρισ μεχρι ηδη ουκετι μηκετι ουπω καγω καμοι ημην ησθα εστω εστωσαν εσομεθα ουσα οντεσ οντων ουσαν ' +
      'οντα οντοσ οιοσ ποιοσ πολλα πολλοι πολυ μαλλον μονον ετεροσ αλλοσ αλλων αλλουσ'
    )
  );
  var GR_DIVINE = setOf(
    words(
      'θεοσ θεου θεω θεον θεε θεοι θεων θεοισ θεουσ κυριοσ κυριου κυριω κυριον κυριε κυριοι κυριων κυριοισ κυριουσ ' +
        'ιησουσ ιησου ιησοι ιησουν χριστοσ χριστου χριστω χριστον χριστε'
    )
  );
  // Greek word beginnings (5 letters, or 3 past a prepositional prefix) by document frequency over ~36k LXX + NT verses (inflected forms share them)
  var GR_TIER1 = setOf(
    words(
      'βασιλ ισραη ημερα ειπε ανθρω ειπεν ιουδα ποιησ εποιη γησ αδελφ προσωπο ονομα λεγει υιοι δικαι γην ' +
      'καρδι εγενε δαυιδ λεγων αμαρτ υιοσ ιερου ουραν γυναι γη απεστ μεγαλ μωυση υιων δυναμ πορευ θυσια ' +
      'χειρα'
    )
  ); // ≥ 700 verses
  var GR_TIER2 = setOf(
    words(
      'πνευμ αιγυπ οικου οφθαλ οικον πατερ ελαλη ακουσ λαοσ κατοι πολεμ δυο προφητ θυγατ λαον ευλογ θανατ ' +
      'πονηρ ηκουσ στομα λαου ανηρ λεγον εδωκε πολει κεφαλ επορε ανδρα αργυρ αρχον ανδρε θαλασ αγγελ μαρτυ ' +
      'πατρο ιακωβ εξηλθ κληρο αιωνα ειρην εκειν ειπον ελαβε πολεω τεσσα πρωτο σφοδρ εκαστ υιουσ υιον ψυχη ' +
      'υιοισ πιστε δουλο πολιν χειρι σωτηρ οικω λογον λογου πατρι ααρων χιλια εγενη επτα υιου εθνη διαθηκ ' +
      'χειρο επιστρ εισηλθ σκηνη πρεσβ παρεμ εργα δευτε λαλησ σαουλ υδωρ πατηρ εκατο εικοσ ιερει ποιει ' +
      'αποθαν γυνη αγαθο ενετε προβατ ιερευ σημερ λογοσ ετη'
    )
  ); // 300–699 verses
  var GR_TIER3 = setOf(
    words(
      'καθαρ ρημα ψυχην αποστρ οικοδ εξελε ιματι μεσω ανεβη εισελθ εντολ οικια παιδε αληθε οδον δυνατ εχθρο ' +
      'σαλωμ σπερμ βαβυλ σοφια παιδι παιδα χρυσι λευιτ συναγω απεκρ ειπαν κατεσ εβδομ ολοκα εδωκα ανεστ ' +
      'εθνων τοπον αγαπη μαθητ κυκλω επατα αβραα καιρο ευφρα φωνη φωνησ φαραω αλλοφ ρηματ παντο εκαλε κριμα ' +
      'εξελθ ιωσηφ παση αποκρι τριακ πληθο τροπο απεθα πυρ επεστ πεποι πεντε ερημο ρομφα ελεοσ λαω αιμα ' +
      'οικοσ λεγω ειδον αιωνι αποστε αδικι ανομι αγιον γεγρα εκκλη ερημω εβασι ποταμ αναστη ηλθον ακαθα ' +
      'δωσω φυλασ πλησι καιρω ιωναθ φυλαξ ημερω εστησ ηλθεν σκευη βιβλι αιματ τρεισ ταπει γενομ γλωσσ ωκοδο ' +
      'φοβου προσευχ ιορδα τεκνα οροσ φυλησ γενεα κιβωτ απωλε νομον αριθμ δοξαν ενιαυ ενα διατου γραμμ μια ' +
      'μαχαι λεγου αιωνο δωσει εγκατ δυνασ εσχατ στρατ κοσμο δεκα κατελ μοσχο σιων εγενο επιθυμ αρχιε εγενν ' +
      'κατεβ εισι ωσει αγιασ εθνεσ κακα σημει σαββα αναστα ετοιμ πεντη λογοι αναμεσ καρπο ζωησ σεαυτ κρισι ' +
      'γενεσ ισχυρ εκπορ οδω ειπα βουλη θρονο ευρεθ εργον αιχμα βενια εφραι εαυτο φωνην τελοσ ανατολ αμπελ ' +
      'αναγγε εξουσ ποιου ανδρο μνησθ εξω αγιων πυρι δωδεκ απηλθ ποτε νεανι χαριν ιερεω εχοντ γινωσ δουνα ' +
      'φυλακ αγια νομου αλλοτ συντρι θαυμα υπαρχ ηλθε αλληλ ηλιου απαντ γεγον μωαβ ευφρο χειρω ονειδ εισακο ' +
      'οργη διδασ δουλε πολλη παρελ ελαβο εισελε εχθρω ασεβε δοξησ εκαθι πολισ ερεισ εκδικ γενητ λειτο ' +
      'ακουε τετρα βασαν'
    )
  ); // 150–299 verses
  var GR_PREPS = words('προσ κατα παρα μετα αντι περι υπερ επι απο υπο δια συν συμ συγ εισ ανα προ εκ εξ εν εμ');

  function prepLen(w) {
    var best = 0;
    for (var i = 0; i < GR_PREPS.length; i++) {
      var pr = GR_PREPS[i];
      if (pr.length > best && w.length > pr.length + 2 && w.indexOf(pr) === 0) best = pr.length;
    }
    return best;
  }

  var grCache = Object.create(null);
  function normGr(raw) {
    var hit = grCache[raw];
    if (hit) return hit;
    var w = stripMarks(raw).toLowerCase().replace(/[ςϲ]/g, 'σ').replace(/ϐ/g, 'β').replace(/ϑ/g, 'θ');
    w = GR_ELIDED[w] || w;
    var out;
    if (GR_FUNCTION[w]) out = { n: w, k: 'f' };
    else {
      var x = w.slice(0, 3);
      out = GR_DIVINE[w] ? { n: 'θεοσ', k: 'd', exact: x, nm: x === 'ιησ' || x === 'χρι' } : { n: w, k: 'c', p: prepLen(w) };
    }
    grCache[raw] = out;
    return out;
  }

  // ───────────────────────────── tokens ─────────────────────────────
  /**
   * Tokenize text keeping offsets into the original string. Words inside ⟦…⟧ markers are skipped.
   * Each token: { s, e (offsets), sc ('latin'|'greek'), n (normalised form), k ('c' content | 'f' function |
   * 'd' divine name), x (exact divine name), p (Greek prepositional-prefix length), w (weight), caps, g (word group) }
   */
  function tokenize(text) {
    var toks = [];
    var marks = [];
    var m;
    MARKER_RE.lastIndex = 0;
    while ((m = MARKER_RE.exec(text))) marks.push([m.index, m.index + m[0].length]);
    TOKEN_RE.lastIndex = 0;
    var mi = 0;
    while ((m = TOKEN_RE.exec(text))) {
      var s = m.index;
      var e = s + m[0].length;
      while (mi < marks.length && marks[mi][1] <= s) mi++;
      if (mi < marks.length && marks[mi][0] < e && marks[mi][1] > s) continue;
      var t;
      if (m[1]) {
        t = normEn(m[1]);
        var letters = m[1].replace(/[^A-Za-z]/g, '');
        toks.push({
          s: s,
          e: e,
          sc: 'latin',
          n: t.n,
          k: t.k,
          x: t.exact,
          nm: !!t.nm,
          w: weightEn(t),
          caps: letters.length >= 2 && letters === letters.toUpperCase()
        });
      } else {
        t = normGr(m[2]);
        toks.push({ s: s, e: e, sc: 'greek', n: t.n, k: t.k, x: t.exact, nm: !!t.nm, p: t.p || 0, w: weightGr(t), caps: false });
      }
    }
    // words joined by a hyphen ("ear-rings", "sin-offering") form one group: they count as one word
    for (var k = 0, g = 0; k < toks.length; k++) {
      if (k && !/^[-\u2010\u2011]$/.test(text.slice(toks[k - 1].e, toks[k].s))) g++;
      toks[k].g = g;
    }
    return toks;
  }

  function weightEn(t) {
    if (t.k !== 'c') return 0;
    if (EN_TIER1[t.n]) return 0.35;
    if (EN_TIER2[t.n]) return 0.55;
    if (EN_TIER3[t.n]) return 0.75;
    return t.n.length <= 3 ? 0.8 : 1;
  }
  function weightGr(t) {
    if (t.k !== 'c') return 0;
    var kl = Math.max(5, (t.p || 0) + 3);
    var k = t.n.length >= kl ? t.n.slice(0, kl) : t.n;
    if (GR_TIER1[k]) return 0.35;
    if (GR_TIER2[k]) return 0.55;
    if (GR_TIER3[k]) return 0.75;
    return t.n.length <= 3 ? 0.7 : 1;
  }

  /** similarity of a quote token and a verse token: 0 (different) .. 1 (same word) */
  function sim(q, v) {
    if (q.k !== v.k) return 0;
    if (q.n === v.n) return 1;
    // fuzzy (prefix) matches only for a quote word that has no exact counterpart in the verse
    if (q.k !== 'c' || q.exact) return 0;
    if (q.sc === 'greek') {
      // inflected forms: shared beginning of >= 5 letters (4 when the shorter word has 5 and differs only at its
      // end: λόγος/λόγου), and 3 letters past a prepositional prefix (προσευχή vs προσέχω)
      var a = q.n;
      var b = v.n;
      var m = Math.min(a.length, b.length);
      if (m < 5) return 0;
      var need = Math.max((q.p > v.p ? q.p : v.p) + 3, Math.min(5, m - 1));
      var L = 0;
      while (L < m && a.charCodeAt(L) === b.charCodeAt(L)) L++;
      return L >= need ? 0.9 : 0;
    }
    // English: shared long prefix (e.g. "righteous"/"righteousness", "everlasting"/"everlastingly")
    var x = q.n;
    var y = v.n;
    if (x.length >= 6 && y.length >= 6 && x.slice(0, 6) === y.slice(0, 6)) return 0.8;
    return 0;
  }

  // ───────────────────────────── alignment ─────────────────────────────
  var GAP_V = { c: 0.4, f: 0.12, d: 0.2 }; // skipping a verse token inside the span
  var GAP_Q = { c: 0.3, f: 0.06, d: 0.1 }; // skipping a quote token
  var GLUE = { f: 0.18, d: 0.25 };

  function pairScore(q, v, s) {
    if (q.k === 'c') {
      var w = Math.min(q.w, v.w) * s;
      return w + (q.caps ? 0.15 : 0);
    }
    if (q.k === 'd') return q.x && v.x && q.x === v.x ? 0.35 : GLUE.d;
    return GLUE.f;
  }

  /**
   * Local alignment (Smith–Waterman) of quote tokens Q against verse tokens V: matched pairs score by word
   * weight, skipped words cost a little, so the best path favours the quote's word order and matching function
   * words ("call on the name of the Lord" beats "called his name"). Returns the matched pairs [[qi, vi], …] or null.
   */
  function align(Q, V) {
    var m = Q.length;
    var n = V.length;
    var W = n + 1;
    var H = new Float64Array((m + 1) * W);
    var B = new Uint8Array((m + 1) * W); // 1 diag-match, 2 up (skip q), 3 left (skip v)
    var best = 0;
    var bi = 0;
    var bj = 0;
    for (var i = 1; i <= m; i++) {
      var q = Q[i - 1];
      for (var j = 1; j <= n; j++) {
        var v = V[j - 1];
        var h = 0;
        var b = 0;
        var s = sim(q, v);
        if (s > 0) {
          var d = H[(i - 1) * W + j - 1] + pairScore(q, v, s);
          // a path may only start on a content word
          if (q.k === 'c' || H[(i - 1) * W + j - 1] > 0) {
            h = d;
            b = 1;
          }
        }
        var up = H[(i - 1) * W + j] - GAP_Q[q.k];
        if (up > h) {
          h = up;
          b = 2;
        }
        var left = H[i * W + j - 1] - GAP_V[v.k];
        if (left > h) {
          h = left;
          b = 3;
        }
        if (h <= 0) {
          h = 0;
          b = 0;
        }
        H[i * W + j] = h;
        B[i * W + j] = b;
        if (h > best && b === 1 && q.k !== 'f') {
          best = h;
          bi = i;
          bj = j;
        }
      }
    }
    if (!best) return null;
    var path = [];
    var ci = bi;
    var cj = bj;
    while (ci > 0 && cj > 0) {
      var bb = B[ci * W + cj];
      if (!bb) break;
      if (bb === 1) {
        path.push([ci - 1, cj - 1]);
        ci--;
        cj--;
      } else if (bb === 2) ci--;
      else cj--;
    }
    path.reverse();
    return path;
  }

  // ───────────────────────────── confidence ─────────────────────────────
  /** measure an alignment: distinct content words, their weight, share of the quote, compactness of the span */
  function evaluate(Q, V, path) {
    // The alignment starts and ends on content words; widen it over directly adjacent words that also match
    // (function words, pronouns, divine names: "«the Lord of hosts»", "«Τοῦ Κυρίου ἡ γῆ»", "«Ἐμοὶ ἐκδίκησις»").
    // Unmatched words are never added, so a span still begins and ends on matched words.
    var qi = path[0][0] - 1;
    var vi = path[0][1] - 1;
    while (qi >= 0 && vi >= 0 && sim(Q[qi], V[vi]) > 0) path.unshift([qi--, vi--]);
    qi = path[path.length - 1][0] + 1;
    vi = path[path.length - 1][1] + 1;
    while (qi < Q.length && vi < V.length && sim(Q[qi], V[vi]) > 0) path.push([qi++, vi++]);
    // …but a matched word that only leads into the next one is not left dangling at the end ("worthy of his",
    // "four corners of the", "εἰς τὸν", "after two days he"), and a span does not open on a bare "and" / "of" / "καί"
    while (path.length > 1 && DANGLING_END[V[path[path.length - 1][1]].n]) path.pop();
    // nor end on a conjunction plus function words ("… upon you, and ye")
    for (var e = path.length - 1; e > 0 && V[path[e][1]].k === 'f'; e--) {
      if (CONJ[V[path[e][1]].n]) {
        path.length = e;
        break;
      }
    }
    while (path.length > 1 && DANGLING_START[V[path[0][1]].n]) path.shift();

    var seenQ = Object.create(null);
    var qTotal = 0; // weight of the quote's distinct content words
    for (var i = 0; i < Q.length; i++) {
      if (Q[i].k !== 'c' || seenQ[Q[i].n]) continue;
      seenQ[Q[i].n] = true;
      qTotal += Q[i].w;
    }
    var got = Object.create(null);
    var gotG = Object.create(null);
    var W = 0; // matched content weight
    var D = 0; // distinct content words matched (a hyphenated compound counts once)
    var caps = 0;
    var glue = 0;
    for (var p = 0; p < path.length; p++) {
      var qt = Q[path[p][0]];
      var vt = V[path[p][1]];
      if (qt.k === 'c') {
        if (!got[qt.n]) {
          got[qt.n] = true;
          if (!gotG[vt.g]) D++;
          gotG[vt.g] = true;
          W += Math.min(qt.w, vt.w) * sim(qt, vt);
          if (qt.caps) caps++;
        }
      } else if (qt.nm && vt.nm && qt.x === vt.x) {
        // a personal name matched literally ("Jesus" = "Jesus" — in Haggai/Zechariah, Joshua the high priest)
        // counts as a (common) content word rather than glue
        if (!got['@' + qt.x]) {
          got['@' + qt.x] = true;
          if (!gotG[vt.g]) D++;
          gotG[vt.g] = true;
          W += NAME_W;
          qTotal += NAME_W;
          if (qt.caps) caps++;
        }
      } else glue++;
    }
    var v0 = path[0][1];
    var v1 = path[path.length - 1][1];
    return {
      start: V[v0].s,
      end: V[v1].e,
      D: D,
      W: W,
      qTotal: qTotal,
      cover: qTotal ? W / qTotal : 0, // share of the quote's content found
      compact: path.length / (v1 - v0 + 1), // share of the highlighted verse words that are matched
      caps: caps,
      glue: glue
    };
  }

  // proclitic function words (normalised forms): articles, prepositions, conjunctions, possessive determiners,
  // auxiliaries — they lean on the following word, so a highlight never ends on one
  var DANGLING_END = setOf(
    words(
      'a an the of in to on at by for from with and or nor but as than that which who whose whom your his her its our ' +
        'their my o he she they we i be have do shall will would should can could may might must let ' +
        'ο η το του τησ τω τη τον την των τοισ ταισ τασ τουσ οι αι τα εν εισ εσ εκ εξ επι προσ απο δια μετα κατα υπο ' +
        'παρα περι υπερ αντι συν προ και δε γαρ οτι ινα ωσ ει εαν αλλα ου ουκ ουχ μη ουδε μηδε'
    )
  );
  var CONJ = setOf(words('and or nor but και'));
  var DANGLING_START = setOf(words('and or nor but of και'));
  var NAME_W = 0.35; // weight of a literally matched personal name (Jesus, Christ, Ἰησοῦς, Χριστός)
  var WHOLE_VERSE = 0.8; // a span covering >= 80% of the verse's words is not worth highlighting -> null

  // Confidence thresholds, tuned by hand-checking matches across the site's notes (precision first)
  var CFG = {
    minW: 0.65, // matched content weight floor (two very common words = 0.7)
    minCompact: 0.45, // >= 45% of the highlighted words must be matched ...
    looseCompact: 0.33, // ... or >= 33% when >= 85% of the quote is found with real weight (>= looseW)
    looseW: 1.2,
    glueW: 0.15, // bonus per matched function word / divine name inside the span (up to glueMax)
    glueMax: 4,
    capsW: 0.2, // bonus per matched ALL-CAPS quote word (up to 3)
    base: 1.05, // strength needed for a quote of ~2 content words ...
    slope: 0.07, // ... plus this per extra unit of quote content weight (long quotes must match more)
    wholeT: 0.85, // strength needed when >= 85% of the quote is found in a fairly tight run (compact >= 0.6)
    wholeTightT: 0.7 // ... and when that run has no unmatched verse word ("Son of man", "υἱὸς ἀνθρώπου")
  };

  /** strength of an evaluated alignment, or 0 when not confident */
  function confident(r) {
    var P = CFG;
    if (r.D < 2 || r.W < P.minW - 1e-9) return 0;
    // a loose span (many unmatched verse words inside) is only accepted for an almost fully matched quote
    if (r.compact < P.minCompact && !(r.compact >= P.looseCompact && r.cover >= 0.85 && r.W >= P.looseW)) return 0;
    var strength = r.W + P.glueW * Math.min(r.glue, P.glueMax) + P.capsW * Math.min(r.caps, 3);
    // longer quotes give chance matches more room, so they must match more
    var need = P.base + P.slope * Math.max(0, r.qTotal - 2);
    // the whole quote found in a tight run is trusted even when its words are common ("Son of man")
    if (r.cover >= 0.85 && r.compact >= 0.999) need = Math.min(need, P.wholeTightT);
    else if (r.cover >= 0.85 && r.compact >= 0.6) need = Math.min(need, P.wholeT);
    return strength >= need - 1e-9 ? strength : 0;
  }

  function findCluster(verseText, quotes) {
    if (!verseText || !quotes || !quotes.length) return null;
    var text = String(verseText);
    var V = tokenize(text);
    if (!V.length) return null;
    var nl = 0;
    var ng = 0;
    for (var i = 0; i < V.length; i++) {
      if (V[i].sc === 'greek') ng++;
      else nl++;
    }
    var vScript = ng > nl ? 'greek' : 'latin';
    V = V.filter(function (t) {
      return t.sc === vScript;
    });
    var vForms = Object.create(null);
    for (var j = 0; j < V.length; j++) vForms[V[j].n] = true;
    var best = null;
    for (var qi = 0; qi < quotes.length; qi++) {
      var qs = quotes[qi];
      if (!qs) continue;
      var sc = detectScript(qs);
      if (sc !== vScript) continue;
      var Q = tokenize(String(qs)).filter(function (t) {
        return t.sc === vScript;
      });
      if (Q.length < 2) continue;
      for (var k = 0; k < Q.length; k++) Q[k].exact = !!vForms[Q[k].n];
      var path = align(Q, V);
      if (!path) continue;
      var r = evaluate(Q, V, path);
      if (!r) continue;
      var score = confident(r);
      if (score && (!best || score > best.score)) best = { start: r.start, end: r.end, quoteIndex: qi, score: score };
    }
    if (!best) return null;
    // a quote of (nearly) the whole verse: highlighting it all adds nothing
    var inSpan = 0;
    for (var t = 0; t < V.length; t++) if (V[t].s >= best.start && V[t].e <= best.end) inSpan++;
    if (inSpan >= WHOLE_VERSE * V.length) return null;
    best.score = Math.round(best.score * 100) / 100;
    expandBrackets(text, best);
    return best;
  }

  /**
   * Keep Brenton's supplied-word brackets balanced at the span edges: a span that starts inside "[may affect]" or
   * ends inside "[were]" is widened to the bracket (never by more than a few words), so the highlight never shows
   * a lone "]" or "[".
   */
  function expandBrackets(text, r) {
    var depth = 0;
    var firstClose = -1;
    for (var i = r.start; i < r.end; i++) {
      var ch = text[i];
      if (ch === '[') depth++;
      else if (ch === ']') {
        if (depth) depth--;
        else if (firstClose < 0) firstClose = i;
      }
    }
    if (firstClose >= 0) {
      var open = text.lastIndexOf('[', r.start);
      var closeBefore = text.lastIndexOf(']', r.start - 1);
      if (open >= 0 && open > closeBefore && r.start - open <= 40) r.start = open;
    }
    if (depth > 0) {
      var close = text.indexOf(']', r.end);
      var openAfter = text.indexOf('[', r.end);
      if (close >= 0 && (openAfter < 0 || close < openAfter) && close - r.end <= 40) r.end = close + 1;
    }
  }

  var api = { findCluster: findCluster, detectScript: detectScript };
  root.EmmausWordingMatch = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
