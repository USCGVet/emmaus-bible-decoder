#!/usr/bin/env python3
"""
Build the English(KJV) <-> Codex <-> LXX(Brenton) verse map used by inline verse-reference hovers.

Why: the codex chapter files mix numbering systems. Psalms, Malachi and Jeremiah follow English (KJV)
chapter/verse numbers, while e.g. Micah 5, Isaiah 9, Hosea 11-14, Joel, Genesis 32, Numbers 16-17,
Daniel 3 follow Brenton's LXX numbers. A prose reference such as "Micah 5:2" (English numbering) must
therefore open codex micah_5 verse 1 (LXX 5:1), not verse 2.

How:
  1. Every codex OT verse is matched (by exact text, else fuzzy) to a verse of Brenton's English LXX
     with its standard LXX numbering (eBible.org eng-Brenton, public domain).
  2. Each codex chapter's numbering is converted to KJV numbering by testing three hypotheses
     (Copenhagen Alliance LXX->English mapping / Brenton number / codex number) against the public-domain
     KJV text, then a windowed one-to-one matching fixes local re-orderings (e.g. Mal 4:4-6, Num 10:34-36).
  3. The result is written into versification.js (DATA block) for the browser and the audit tool.

Sources are downloaded once into tools/versification_src/ (gitignored).

Usage:  python tools/build_versification.py
"""
import collections
import io
import json
import math
import os
import re
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'tools', 'versification_src')
OUT_JS = os.path.join(ROOT, 'versification.js')

SOURCES = {
    'eng-Brenton_vpl.txt': ('https://ebible.org/Scriptures/eng-Brenton_vpl.zip', 'eng-Brenton_vpl.txt'),
    'eng-kjv_vpl.txt': ('https://ebible.org/Scriptures/eng-kjv_vpl.zip', 'eng-kjv_vpl.txt'),
    'cph_eng.json': ('https://raw.githubusercontent.com/Copenhagen-Alliance/versification-specification/master/versification-mappings/standard-mappings/eng.json', None),
    'cph_lxx.json': ('https://raw.githubusercontent.com/Copenhagen-Alliance/versification-specification/master/versification-mappings/standard-mappings/lxx.json', None),
}

# codex book, slug, KJV(eBible) code, Brenton(eBible) code, Copenhagen eng code, Copenhagen lxx code
BOOKS = [
    ('Genesis', 'genesis', 'GEN', 'GEN', 'GEN', 'GEN'),
    ('Exodus', 'exodus', 'EXO', 'EXO', 'EXO', 'EXO'),
    ('Leviticus', 'leviticus', 'LEV', 'LEV', 'LEV', 'LEV'),
    ('Numbers', 'numbers', 'NUM', 'NUM', 'NUM', 'NUM'),
    ('Deuteronomy', 'deuteronomy', 'DEU', 'DEU', 'DEU', 'DEU'),
    ('Joshua', 'joshua', 'JOS', 'JOS', 'JOS', 'JOS'),
    ('Judges', 'judges', 'JDG', 'JDG', 'JDG', 'JDG'),
    ('Ruth', 'ruth', 'RUT', 'RUT', 'RUT', 'RUT'),
    ('1 Samuel', '1_samuel', '1SA', '1SA', '1SA', '1SA'),
    ('2 Samuel', '2_samuel', '2SA', '2SA', '2SA', '2SA'),
    ('1 Kings', '1_kings', '1KI', '1KI', '1KI', '1KI'),
    ('2 Kings', '2_kings', '2KI', '2KI', '2KI', '2KI'),
    ('1 Chronicles', '1_chronicles', '1CH', '1CH', '1CH', '1CH'),
    ('2 Chronicles', '2_chronicles', '2CH', '2CH', '2CH', '2CH'),
    ('Ezra', 'ezra', 'EZR', 'EZR', 'EZR', 'EZR'),
    ('Nehemiah', 'nehemiah', 'NEH', 'NEH', 'NEH', 'NEH'),
    ('Esther', 'esther', 'EST', 'ESG', 'EST', 'ESG'),
    ('Job', 'job', 'JOB', 'JOB', 'JOB', 'JOB'),
    ('Psalm', 'psalm', 'PSA', 'PSA', 'PSA', 'PSA'),
    ('Proverbs', 'proverbs', 'PRO', 'PRO', 'PRO', 'PRO'),
    ('Ecclesiastes', 'ecclesiastes', 'ECC', 'ECC', 'ECC', 'ECC'),
    ('Song of Solomon', 'song_of_solomon', 'SOL', 'SOL', 'SNG', 'SNG'),
    ('Isaiah', 'isaiah', 'ISA', 'ISA', 'ISA', 'ISA'),
    ('Jeremiah', 'jeremiah', 'JER', 'JER', 'JER', 'JER'),
    ('Lamentations', 'lamentations', 'LAM', 'LAM', 'LAM', 'LAM'),
    ('Ezekiel', 'ezekiel', 'EZE', 'EZE', 'EZK', 'EZK'),
    ('Daniel', 'daniel', 'DAN', 'DNG', 'DAN', 'DAG'),
    ('Hosea', 'hosea', 'HOS', 'HOS', 'HOS', 'HOS'),
    ('Joel', 'joel', 'JOE', 'JOE', 'JOL', 'JOL'),
    ('Amos', 'amos', 'AMO', 'AMO', 'AMO', 'AMO'),
    ('Obadiah', 'obadiah', 'OBA', 'OBA', 'OBA', 'OBA'),
    ('Jonah', 'jonah', 'JON', 'JON', 'JON', 'JON'),
    ('Micah', 'micah', 'MIC', 'MIC', 'MIC', 'MIC'),
    ('Nahum', 'nahum', 'NAH', 'NAH', 'NAM', 'NAM'),
    ('Habakkuk', 'habakkuk', 'HAB', 'HAB', 'HAB', 'HAB'),
    ('Zephaniah', 'zephaniah', 'ZEP', 'ZEP', 'ZEP', 'ZEP'),
    ('Haggai', 'haggai', 'HAG', 'HAG', 'HAG', 'HAG'),
    ('Zechariah', 'zechariah', 'ZEC', 'ZEC', 'ZEC', 'ZEC'),
    ('Malachi', 'malachi', 'MAL', 'MAL', 'MAL', 'MAL'),
    # Second Temple / deuterocanonical books with both a KJV-Apocrypha and a Brenton text
    ('Tobit', 'tobit', 'TOB', 'TOB', 'TOB', 'TOB'),
    ('Judith', 'judith', 'JDT', 'JDT', 'JDT', 'JDT'),
    ('Wisdom of Solomon', 'wisdom_of_solomon', 'WIS', 'WIS', 'WIS', 'WIS'),
    ('Sirach', 'sirach', 'SIR', 'SIR', 'SIR', 'SIR'),
    ('Baruch', 'baruch', 'BAR', 'BAR', 'BAR', 'BAR'),
    ('1 Esdras', '1_esdras', '1ES', '1ES', '1ES', '1ES'),
    ('Prayer of Manasseh', 'prayer_of_manasseh', 'PRM', 'PRM', 'MAN', 'MAN'),
    ('1 Maccabees', '1_maccabees', '1MA', '1MA', '1MA', '1MA'),
    ('2 Maccabees', '2_maccabees', '2MA', '2MA', '2MA', '2MA'),
    ('Susanna', 'susanna', 'SUS', 'SUS', 'SUS', 'SUS'),
    ('Bel and the Dragon', 'bel_and_the_dragon', 'BEL', 'BEL', 'BEL', 'BEL'),
]

BONUS = 0.2          # preference for the chapter's chosen numbering hypothesis in the one-to-one matching
FUZZY_MIN = 0.45     # minimum similarity for a fuzzy codex->Brenton text match
# narrative books where the LXX moves passages far from their English position (Exod 35-40, 3 Kgdms 4-7 ...)
FAR_SEARCH_BOOKS = {'exodus', 'numbers', 'joshua', '1_samuel', '2_samuel', '1_kings', '2_kings',
                    '1_chronicles', '2_chronicles', 'nehemiah'}
# hand-verified English -> codex relocations the automatic matcher misses: (slug, ch, v) -> (codex ch, codex v)
MANUAL_KJV = {
    # Exodus 37-38: the ark, mercy seat, altar and silver sockets sit in different LXX chapters
    ('exodus', 37, 1): (38, 1), ('exodus', 37, 3): (38, 3), ('exodus', 37, 5): (38, 4), ('exodus', 37, 6): (38, 5),
    ('exodus', 38, 1): (38, 22), ('exodus', 38, 3): (38, 23),
    ('exodus', 38, 8): (38, 26),  # the laver from the women's mirrors
    ('exodus', 38, 27): (39, 4),
    # 3 Kingdoms 7: Solomon's own palace (Eng. 7:1-12) follows the temple furnishings as LXX 7:38-50
    ('1_kings', 7, 1): (7, 38), ('1_kings', 7, 2): (7, 39), ('1_kings', 7, 6): (7, 43), ('1_kings', 7, 9): (7, 46),
    ('1_kings', 7, 12): (7, 49), ('1_kings', 7, 15): (7, 3), ('1_kings', 7, 16): (7, 4),
    # Proverbs 30:1-14 sits after 24:22 in the LXX (Brenton 24:22f-t, carried inside codex Prov 24:22)
    **{('proverbs', 30, v): (24, 22) for v in range(1, 15)},
    # Merged / relocated verses that live in Brenton LXX (not omitted)
    ('esther', 1, 1): (1, 1),        # KJV 1:1 sits at the end of codex Esther 1:1 after Addition A
    ('job', 41, 1): (40, 25),        # KJV Job 41:1-2 ("draw out Leviathan with a hook") = Brenton 40:25
    ('proverbs', 16, 4): (16, 9),    # KJV Prov 16:4 ("wicked for the day of evil") = Brenton 16:9
    ('isaiah', 64, 1): (63, 19),     # KJV Isa 64:1 ("Oh that thou wouldest rend the heavens") = end of Brenton 63:19
}


# ----------------------------------------------------------------------------- sources
def ensure_sources():
    os.makedirs(SRC, exist_ok=True)
    for name, (url, member) in SOURCES.items():
        dest = os.path.join(SRC, name)
        if os.path.exists(dest):
            continue
        print(f'  downloading {url}')
        req = urllib.request.Request(url, headers={'User-Agent': 'emmaus-versification-builder'})
        data = urllib.request.urlopen(req, timeout=120).read()
        if member:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                data = z.read(member)
        with open(dest, 'wb') as f:
            f.write(data)


VPL_RE = re.compile(r'^(\S+) (\d+):(\d+)([a-z]*) (.*)$')


def load_vpl(path):
    out = collections.defaultdict(dict)
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            m = VPL_RE.match(line.rstrip('\n'))
            if m:
                code, c, v, suf, txt = m.groups()
                out[code][(int(c), int(v), suf)] = txt.strip()
    return out


LETTERED_RE = re.compile(r'\s*⟦((?:\d{1,3}:)?\d{1,3}[a-z])⟧\s*')


def load_codex(with_segments=False):
    """{slug: {(ch, v): base text}}. Brenton’s lettered verses appended inline as “⟦24a⟧ text” are split off
    (they are matched separately); with_segments=True also returns {slug: [((ch, v), id, text), ...]}."""
    out, segs = {}, {}
    for _, slug, *_ in BOOKS:
        verses, seglist, ch = {}, [], 1
        while True:
            p = os.path.join(ROOT, 'chapters', f'{slug}_{ch}.json')
            if not os.path.exists(p):
                break
            with open(p, encoding='utf-8') as f:
                d = json.load(f)
            for v in d.get('verses', []):
                parts = LETTERED_RE.split(v.get('text', '') or '')
                verses[(ch, int(v['verse']))] = parts[0]
                for i in range(1, len(parts) - 1, 2):
                    seglist.append(((ch, int(v['verse'])), parts[i], parts[i + 1]))
            ch += 1
        out[slug] = verses
        segs[slug] = seglist
    return (out, segs) if with_segments else out


def load_cph(path):
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    ref_re = re.compile(r'^(\S+) (\d+):(\d+)(?:-(\d+))?$')
    mp = {}
    for k, v in d['mappedVerses'].items():
        mk, mv = ref_re.match(k), ref_re.match(v)
        if not mk or not mv:
            continue
        kb, kc, ks, ke = mk.group(1), int(mk.group(2)), int(mk.group(3)), int(mk.group(4) or mk.group(3))
        vb, vc, vs, ve = mv.group(1), int(mv.group(2)), int(mv.group(3)), int(mv.group(4) or mv.group(3))
        if ke - ks != ve - vs:
            continue
        for i in range(ke - ks + 1):
            mp[(kb, kc, ks + i)] = (vb, vc, vs + i)
    return mp


# ----------------------------------------------------------------------------- text similarity
NORM_RE = re.compile(r'[^a-z0-9 ]+')
STOP = set('''the and of to a in that he shall unto i his is for be ye they it with not them all thou thee thy my me was which
him her she we us our you your their there this these those from by as at on or but are were have hath had has do did will
said say saith when then so upon an if no nor what who whom whose also even out up into one before after o let am art been
being shalt wilt hast dost doth'''.split())


def norm(s):
    s = s.lower().replace('æ', 'ae').replace('’', "'")
    s = re.sub(r'\[|\]', '', s)
    return ' '.join(NORM_RE.sub(' ', s).split())


def toks(s):
    return [w[:4] for w in norm(s).split() if w not in STOP and len(w) >= 3]


class Sim:
    def __init__(self, docs):
        df, n = collections.Counter(), 0
        for d in docs:
            n += 1
            df.update(set(toks(d)))
        self.idf = {w: math.log((n + 1) / (c + 1)) + 1 for w, c in df.items()}
        self.cache = {}

    def vec(self, s):
        v = self.cache.get(s)
        if v is None:
            tf = collections.Counter(toks(s))
            v = {w: c * self.idf.get(w, 3.0) for w, c in tf.items()}
            nrm = math.sqrt(sum(x * x for x in v.values())) or 1.0
            v = {w: x / nrm for w, x in v.items()}
            self.cache[s] = v
        return v

    def __call__(self, a, b):
        va, vb = self.vec(a), self.vec(b)
        if len(va) > len(vb):
            va, vb = vb, va
        return sum(x * vb.get(w, 0.0) for w, x in va.items())


def omitted(t):
    n = norm(t)
    return not n or 'omitted in the septuagint' in n or 'not at this point in the septuagint' in n


# ----------------------------------------------------------------------------- build
def main():
    print('EMMAUS versification builder')
    ensure_sources()
    bren = load_vpl(os.path.join(SRC, 'eng-Brenton_vpl.txt'))
    kjv = load_vpl(os.path.join(SRC, 'eng-kjv_vpl.txt'))
    lxx2org = load_cph(os.path.join(SRC, 'cph_lxx.json'))
    eng2org = load_cph(os.path.join(SRC, 'cph_eng.json'))
    org2eng = {}
    for k, v in eng2org.items():
        org2eng.setdefault(v, k)
    codex, codex_segs = load_codex(with_segments=True)
    sim = Sim([t for b in bren.values() for t in b.values()]
              + [t for b in kjv.values() for t in b.values()]
              + [t for b in codex.values() for t in b.values()])

    def compose(lcode, ecode, c, v):
        """Brenton/LXX ref -> English ref via the Copenhagen 'org' versification."""
        org = lxx2org.get((lcode, c, v), (ecode, c, v))
        if org in org2eng:
            e = org2eng[org]
        else:
            e = org
            if e in eng2org:
                return None
        if e[0] != ecode or e[2] == 0:
            return None
        return (e[1], e[2])

    data = {'books': {}, 'kjv': {}, 'lxx': {}, 'codexLxx': {}, 'codexKjv': {}, 'kjvNone': {}, 'kjvLettered': {}, 'kjvLetteredIn': {}}
    totals = collections.Counter()

    for book, slug, kcode, bcode, ecode, lcode in BOOKS:
        C = codex[slug]
        bv = {k: t for k, t in bren.get(bcode, {}).items()}
        K = {(c, v): t for (c, v, s), t in kjv.get(kcode, {}).items() if not s}

        # ---- 1. codex verse -> Brenton (LXX-numbered) verse by text
        by_norm = collections.defaultdict(list)
        for key, t in bv.items():
            by_norm[norm(t)].append(key)
        lxx_of = {}
        ambiguous = {}
        for (c, v), t in sorted(C.items()):
            n = norm(t)
            if n in by_norm:
                cands = sorted(by_norm[n], key=lambda k: (k[0] != c, abs(k[1] - v)))
                lxx_of[(c, v)] = cands[0]
                if len(cands) > 1:
                    ambiguous[(c, v)] = cands
                totals['exact'] += 1
            elif not omitted(t):
                best, bs = None, 0.0
                for key, btxt in bv.items():
                    if abs(key[0] - c) > 12 and slug != 'jeremiah':
                        continue
                    s = sim(t, btxt)
                    if s > bs:
                        best, bs = key, s
                if best and bs >= FUZZY_MIN:
                    lxx_of[(c, v)] = best
                    totals['fuzzy'] += 1
                else:
                    totals['unmatched'] += 1
            else:
                totals['omitted'] += 1
        # duplicate texts (formulae, repeated verses): pick the copy nearest the neighbouring matches
        border = sorted(bv.keys())
        bidx = {k: i for i, k in enumerate(border)}
        corder = sorted(C)
        anchors = [(i, bidx[lxx_of[cv]]) for i, cv in enumerate(corder) if cv in lxx_of and cv not in ambiguous]
        for i, cv in enumerate(corder):
            if cv not in ambiguous or not anchors:
                continue
            near = sorted(anchors, key=lambda a: abs(a[0] - i))[:2]
            exp = [a[1] + (i - a[0]) for a in near]
            lxx_of[cv] = min(ambiguous[cv], key=lambda kk: min(abs(bidx[kk] - e) for e in exp))

        # ---- 2a. per-chapter numbering hypothesis -> base KJV equivalent of each codex verse
        maxv = collections.defaultdict(int)
        for (c, v) in K:
            maxv[c] = max(maxv[c], v)

        def neigh(ref, r=3):
            c, v = ref
            out = {(c, v + d) for d in range(-r, r + 1) if (c, v + d) in K}
            if v <= r and (c - 1) in maxv:
                out |= {(c - 1, vv) for vv in range(maxv[c - 1] - r, maxv[c - 1] + 1) if (c - 1, vv) in K}
            if v >= maxv.get(c, 0) - r:
                out |= {(c + 1, vv) for vv in range(1, r + 2) if (c + 1, vv) in K}
            return out

        base = {}
        by_ch = collections.defaultdict(list)
        for (c, v) in C:
            by_ch[c].append(v)
        order = ['comp', 'bren', 'codex']
        for c, vs in by_ch.items():
            hyps = {h: {} for h in order}
            for v in vs:
                if omitted(C[(c, v)]):
                    continue
                lx = lxx_of.get((c, v))
                if lx and not lx[2]:
                    comp = compose(lcode, ecode, lx[0], lx[1])
                    if comp in K:
                        hyps['comp'][v] = comp
                    if (lx[0], lx[1]) in K:
                        hyps['bren'][v] = (lx[0], lx[1])
                if (c, v) in K:
                    hyps['codex'][v] = (c, v)
            tot = {h: sum(sim(C[(c, v)], K[k]) for v, k in m.items()) for h, m in hyps.items()}
            bh = max(order, key=lambda h: (round(tot[h], 3), -order.index(h)))
            for v in vs:
                if omitted(C[(c, v)]):
                    continue
                b = hyps[bh].get(v)
                if b is None:
                    for h in order:
                        if v in hyps[h] and sim(C[(c, v)], K[hyps[h][v]]) >= 0.25:
                            b = hyps[h][v]
                            break
                base[(c, v)] = b

        # ---- 2b. windowed greedy one-to-one matching (fixes local re-orderings / split differences)
        pairs = []
        for cv in C:
            if omitted(C[cv]):
                continue
            b = base.get(cv)
            cands = neigh(b) if b else (neigh(cv) if cv[0] in maxv else set())
            if b:
                cands.add(b)
            sb = sim(C[cv], K[b]) if b else 0.0
            for k in cands:
                s = sim(C[cv], K[k])
                if k == b or s >= 0.35 or (s >= 0.25 and sb < 0.1):
                    pairs.append((s + (BONUS if k == b else 0.0), s, cv, k))
        pairs.sort(key=lambda x: (-x[0], x[2] != x[3]))
        c_used, k_used = {}, {}
        for _, s, cv, k in pairs:
            if cv in c_used or k in k_used:
                continue
            c_used[cv] = k
            k_used[k] = cv
        # far search: the LXX moves whole passages (Exod 35-40, 3 Kingdoms, Prov 24-31 ...). English verses still
        # unmatched or only weakly matched look across nearby chapters for a clearly better, unique counterpart.
        def shared_words(a, b):
            return len(set(toks(a)) & set(toks(b)))

        # Only narrative books where the LXX relocates passages; in poetry recurring wording misleads the search.
        far_rounds = 4 if slug in FAR_SEARCH_BOOKS else 0
        for _ in range(far_rounds):
            ksim = {k: sim(C[cv], K[k]) for k, cv in k_used.items()}
            csim = {cv: ksim[k] for k, cv in k_used.items() if c_used.get(cv) == k}
            moved = 0
            for k in sorted(K):
                if k in C and omitted(C[k]):
                    continue  # the codex keeps an honest “[Omitted in the Septuagint]” placeholder here
                cur = ksim.get(k, 0.0)
                if cur >= 0.15:
                    continue
                scored = sorted(((sim(C[cv], K[k]), cv) for cv in C
                                 if abs(cv[0] - k[0]) <= 6 and not omitted(C[cv])), reverse=True)
                if not scored:
                    continue
                best_s, best_cv = scored[0]
                second = scored[1][0] if len(scored) > 1 else 0.0
                if best_s < 0.35 or best_s - second < 0.08 or best_s < cur + 0.2:
                    continue
                if shared_words(C[best_cv], K[k]) < 2:
                    continue  # one shared word stem is not evidence (e.g. “beseech” / “Beseleel”)
                if best_s <= csim.get(best_cv, 0.0) + 0.05:
                    continue  # that codex verse already matches its own English verse as well or better
                old_k = c_used.get(best_cv)
                if old_k is not None and k_used.get(old_k) == best_cv and ksim.get(old_k, 0.0) < 0.25:
                    del k_used[old_k]  # a weak previous claim gives way; a decent one keeps sharing the verse
                    ksim.pop(old_k, None)
                prev_cv = k_used.get(k)
                if prev_cv is not None and c_used.get(prev_cv) == k:
                    del c_used[prev_cv]
                    csim.pop(prev_cv, None)
                k_used[k] = best_cv
                c_used[best_cv] = k
                ksim[k] = csim[best_cv] = best_s
                moved += 1
                totals['far_moves'] += 1
            if not moved:
                break
        for (mslug, mc, mv), target in MANUAL_KJV.items():
            if mslug == slug and target in C:
                k_used[(mc, mv)] = target
        # leftovers: English verse merged into a neighbouring LXX verse
        merged = set()
        for k in sorted(K):
            if k in k_used:
                continue
            cands = {k_used[(k[0], k[1] + d)] for d in (-1, 1, -2, 2) if (k[0], k[1] + d) in k_used}
            best = max(cands, key=lambda cv: sim(C[cv], K[k]), default=None)
            if best is not None and sim(C[best], K[k]) >= 0.2:
                k_used[k] = best
                merged.add(k)
        # Brenton prints some passages as lettered verses (Tob 4:7a-l, 3 Kgdms 12:24a-z ...). The codex carries them
        # inline (“⟦7h⟧ text”) inside the verse they follow; an English verse matching one maps to that codex verse.
        lettered = [(key, t) for key, t in bv.items() if key[2]]
        lett_by_norm = {norm(t): key for key, t in lettered}
        seg_loc = {}
        for cv, _sid, stext in codex_segs.get(slug, []):
            key = lett_by_norm.get(norm(stext))
            if key:
                seg_loc[key] = cv
        lettered_in, lettered_out = [], []
        # A codex verse holding nothing but a lettered verse (moved into its English slot, e.g. Lam 3:22 = LXX
        # 3:21a) belongs to the English verse that text matches, even if the matcher paired that verse elsewhere.
        for cv, sid, stext in codex_segs.get(slug, []):
            if C.get(cv, 'x').strip():
                continue
            best_k = max((k for k in K if abs(k[0] - cv[0]) <= 1), key=lambda k: sim(stext, K[k]), default=None)
            key = lett_by_norm.get(norm(stext))
            if best_k is not None and key and sim(stext, K[best_k]) >= 0.4:
                k_used[best_k] = cv
                lettered_in.append([best_k[0], best_k[1], f'{key[0]}:{key[1]}{key[2]}'])

        # English verses with no LXX counterpart: point at the nearest mapped verse, flag as not in LXX
        none = set()
        kord = sorted(K)
        for i, k in enumerate(kord):
            if k in k_used:
                continue
            best, bs = None, 0.0
            for key, t in lettered:
                if abs(key[0] - k[0]) <= 3:
                    s = sim(t, K[k])
                    if s > bs:
                        best, bs = key, s
            if best and bs >= 0.4:
                ref = f'{best[0]}:{best[1]}{best[2]}'
                if best in seg_loc:
                    k_used[k] = seg_loc[best]
                    lettered_in.append([k[0], k[1], ref])
                    continue
                lettered_out.append([k[0], k[1], ref])
            none.add(k)
            if k in C and omitted(C[k]):  # codex keeps an “[Omitted in the Septuagint]” placeholder here
                k_used[k] = k
                continue
            tgt = None
            for d in range(1, 12):
                for j in (i - d, i + d):
                    if 0 <= j < len(kord) and kord[j] in k_used and kord[j] not in none and kord[j][0] == k[0]:
                        tgt = k_used[kord[j]]
                        break
                if tgt:
                    break
            if tgt is None and k in C:
                tgt = k
            if tgt:
                k_used[k] = tgt

        # ---- 3. runtime tables (run-length encoded)
        kjv_entries = {k: cv for k, cv in k_used.items() if cv != k}
        lxx_entries = {}
        by_lxx = collections.defaultdict(list)
        for cv, lx in lxx_of.items():
            if not lx[2]:
                by_lxx[(lx[0], lx[1])].append(cv)
        for (c, v, suf) in sorted(bv):
            if suf or (c, v) not in by_lxx:
                continue
            cands = by_lxx[(c, v)]
            tgt = (c, v) if (c, v) in cands else sorted(cands, key=lambda x: (x[0] != c, abs(x[1] - v)))[0]
            if tgt != (c, v):
                lxx_entries[(c, v)] = tgt
        codex_lxx = {cv: (lx[0], lx[1]) for cv, lx in lxx_of.items() if not lx[2] and (lx[0], lx[1]) != cv}
        codex_kjv = {}
        for k in sorted(K):
            cv = k_used.get(k)
            if cv and k not in none and cv not in codex_kjv:
                codex_kjv[cv] = k
        codex_kjv = {cv: k for cv, k in codex_kjv.items() if k != cv}

        def runs(mapping):
            out, cur = [], None
            for (c, v), (c2, v2) in sorted(mapping.items()):
                if cur and cur[0] == c and cur[2] == v - 1 and cur[3] == c2 and cur[4] + (v - cur[1]) == v2:
                    cur[2] = v
                else:
                    cur = [c, v, v, c2, v2]
                    out.append(cur)
            return out

        def set_runs(keys):
            out, cur = [], None
            for (c, v) in sorted(keys):
                if cur and cur[0] == c and cur[2] == v - 1:
                    cur[2] = v
                else:
                    cur = [c, v, v]
                    out.append(cur)
            return out

        kmax = [maxv[c] for c in range(1, max(maxv) + 1)] if maxv else []
        lmaxd = collections.defaultdict(int)
        for (c, v, s) in bv:
            if not s:
                lmaxd[c] = max(lmaxd[c], v)
        lmax = [lmaxd[c] for c in range(1, max(lmaxd) + 1)] if lmaxd else []
        gaps = [(c, v) for c in lmaxd for v in range(1, lmaxd[c] + 1) if (c, v, '') not in bv]
        data['books'][slug] = {'k': kmax, 'l': lmax}
        if gaps:
            data['books'][slug]['g'] = set_runs(gaps)  # verse numbers Brenton skips (LXX lacks them)
        for key, mp in (('kjv', kjv_entries), ('lxx', lxx_entries), ('codexLxx', codex_lxx), ('codexKjv', codex_kjv)):
            r = runs(mp)
            if r:
                data[key][slug] = r
        if none:
            data['kjvNone'][slug] = set_runs(none)
        if lettered_out:  # lettered verses Brenton has but the codex file still lacks
            data['kjvLettered'][slug] = lettered_out
            totals['kjv_lettered'] += len(lettered_out)
        if lettered_in:   # English verse = a lettered verse now carried inside a codex verse
            data['kjvLetteredIn'][slug] = lettered_in
            totals['kjv_lettered_in'] += len(lettered_in)
        totals['kjv_remapped'] += len(kjv_entries)
        totals['kjv_merged'] += len(merged)
        totals['kjv_not_in_lxx'] += len(none)
        totals['lxx_remapped'] += len(lxx_entries)

    payload = json.dumps(data, separators=(',', ':'))
    with open(OUT_JS, encoding='utf-8') as f:
        js = f.read()
    start, end = '/*@@VERSIFICATION_DATA_START@@*/', '/*@@VERSIFICATION_DATA_END@@*/'
    i, j = js.index(start) + len(start), js.index(end)
    js = js[:i] + payload + js[j:]
    with open(OUT_JS, 'w', encoding='utf-8', newline='\n') as f:
        f.write(js)
    print('  codex->Brenton text matches:', dict((k, totals[k]) for k in ('exact', 'fuzzy', 'unmatched', 'omitted')))
    print('  English refs remapped:', totals['kjv_remapped'], '| merged into neighbour:', totals['kjv_merged'],
          '| no LXX counterpart:', totals['kjv_not_in_lxx'], '(of which Brenton lettered verses missing from codex:',
          str(totals['kjv_lettered']) + ')', '| English verses found in merged lettered verses:', totals['kjv_lettered_in'])
    print('  LXX refs remapped:', totals['lxx_remapped'], '| far re-orderings found:', totals['far_moves'])
    print(f'  wrote {os.path.relpath(OUT_JS, ROOT)} ({len(payload) // 1024} KB data)')


if __name__ == '__main__':
    sys.exit(main())
