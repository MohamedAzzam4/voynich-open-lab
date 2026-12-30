#!/usr/bin/env python3
"""Wave 21 lane A: what kind of generating process produces a saturated form
space, and how far does any candidate get on both of the branch's two standing
facts at once?

Wave 19 measured the first fact and wave 20 showed it is not a transcription
artefact: fitted on a text's even pages and generating its odd pages, the
branch's character model emits forms the text never uses for **0.17 to 0.33** of
its tokens in the manuscript's sections and **0.42 to 0.77** in all 28 real
corpora, with no overlap, and the generated type count is predicted by that share
at R-squared 0.825.  Wave 17 measured the second: next-glyph breadth at order
four is **1.53 to 1.88** bits in the manuscript's sections against **2.33 to
2.78** in every real corpus, and 0.82 to 0.88 at order one against 1.08 to 1.19.
Wave 20 showed the EVA merge convention moves both sides by the same amount, so
the character level measures the text.

This library does three things and imports everything else.

1. It measures both facts, and the branch's other standing measurements, on one
   object at a time, so a corpus, a section, a real text and a generated stream
   are scored by the same code (``battery``).
2. It decomposes the novel-form share into the part that comes from each word
   length, because the share is a token-level number and the form space is a
   length-indexed object (``novel_by_length``).
3. It carries eight candidate generating processes, each a corpus generator with
   a stated parameter count (``ARMS``), plus the sweeps that move each
   candidate's binding parameter (``sweeps``).

Imported, not re-implemented: the parse and the corpus from
`wave10/linebreak/code/w10lib.py`; the character model, the width hazard and the
sandhi table from `wave12/joint/code/w12lib.py`; the instrument, the page budgets
and the length control from `wave15/inventory/code/w15lib.py`; the breadth
measure from `wave16/repetition/code/w16lib.py`; the 28 real corpora, the
paginator and the page measure from `wave17/register/code/w17lib.py`; the
protocol from `wave19/residual/code/w19alib.py`; and the merge from
`wave20/transcription/code/w20alib.py`.  Nothing in those files is edited; the
one place this lane needs a bound the branch does not have (a hard word-length
cap on S2) it imposes by rejection on the generated stream, which is a mechanism
and not a patch.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))      # labs/instinct
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W15 = os.path.join(LAB, 'wave15', 'inventory', 'code')
W16 = os.path.join(LAB, 'wave16', 'repetition', 'code')
W17 = os.path.join(LAB, 'wave17', 'register', 'code')
W19 = os.path.join(LAB, 'wave19', 'residual', 'code')
W20 = os.path.join(LAB, 'wave20', 'transcription', 'code')
for _p in (W10, W11, W12, W15, W16, W17, W19, W20):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w11lib as W11                                                 # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w15lib as X                                                   # noqa: E402
import w16lib as R                                                   # noqa: E402
import w17lib as V                                                   # noqa: E402
import w19alib as A                                                  # noqa: E402
import w20alib as M20                                                # noqa: E402

N_B = V.N_B                  # 6,259 tokens, section B's size
PAGE = V.PAGE                # 329 tokens a page
NPAGES = 19                  # 6,259 / 329, B's pagination
LAM = V.LAM                  # wave 12's held-out Jelinek-Mercer weights
SECTIONS = V.SECTIONS        # B S H T C
REAL = V.REAL                # the 28 real corpora, wave 17's set
META = V.META
SEED = 15
REPS = 3                     # wave 19's replication count

# The eight candidate processes.  Each entry is a one-line statement of the
# mechanism and its parameter count, because the branch's rule is that a
# mechanism is a process with a parameter count that predicts something it was
# not fitted to.
ARMS = {
    's2_plain':     ('wave 12 S2 on B: three position vocabularies + width hazard', 4),
    's2_lenctrl':   ('S2 with B\'s own word-length distribution imposed', 1),
    's2_bound9':    ('S2 with words longer than 9 glyphs rejected and redrawn', 1),
    'lex_iid':      ('closed inventory, i.i.d. draws from B\'s unigram', 0),
    'lex_pos':      ('closed inventory with three position vocabularies', 1),
    'template':     ('slot-template grammar over B\'s glyph classes', 3),
    'syl_exhaust':  ('syllabary, at most 2 syllables a word, exhausted early', 2),
    'recombine':    ('seed forms + splice/mutate, reusing only used forms', 3),
}


# ---------------------------------------------------------------------------
# the manuscript and the corpora, at one size on one paginator
# ---------------------------------------------------------------------------

def manuscript(section='B', which='ZL'):
    c = L.corpus(which)
    rows, pages = R.section_rows(c, section)
    return [list(x) for x in rows], list(pages)


B_SRC, B_PAG = manuscript('B')


def real_object(tag):
    return A.pag(tag)


def pag_lines(lines, page=PAGE):
    return A.pag_of_lines(lines, page)


def even_odd(lines, page_of):
    return A.even_odd(lines, page_of)


def tokens(rows):
    return A.tokens(rows)


# ---------------------------------------------------------------------------
# the two facts, and the instrument checks around them
# ---------------------------------------------------------------------------

def xent(lines, page_of, order=4, lam=LAM):
    """Held-out cross-entropy of the branch's character model, in bits per glyph.

    Wave 16's breadth is the mean entropy of the *model's own* predictive
    distribution, which is a statement about how uncertain the fitted model is.
    This is the other side of the same coin and the branch had not measured it:
    minus the log probability the model assigns to the glyph the text actually
    wrote, on pages it was not trained on.  A narrow text is one a model predicts
    well, and that is a property of the text rather than of the smoothing.
    """
    tr, te, _ = even_odd(lines, page_of)
    wm = W12.WordModel(order, lam).train(W12.word_stream(tr))
    tot, n = 0.0, 0
    for w, c in Counter(tokens(te)).items():
        s = '^' * order + w + '$'
        for i in range(order, len(s)):
            p = wm.prob(s[i - order:i], s[i])
            tot -= c * math.log2(max(p, 1e-12))
            n += c
    return tot / n if n else None


def breadth_pair(lines, page_of, order=4, lam=None):
    if lam is None:
        return A.breadth_pair(lines, page_of, order)
    tr, te, _ = even_odd(lines, page_of)
    a = breadth(lines, order, lam)
    b = breadth(None, order, lam, train=tr, test=te)
    return dict(insample=a, heldout=b,
                gap=(b['breadth'] - a['breadth']) if a['breadth'] and b['breadth'] else None)


def breadth(lines, order=4, lam=None, train=None, test=None):
    """Wave 16's next-glyph breadth, with the weight vector exposed so the
    order-one form can be run normalised."""
    tr = lines if train is None else train
    te = lines if test is None else test
    wm = W12.WordModel(order, lam or LAM).train(W12.word_stream(tr))
    glyphs = Counter()
    for w, c in Counter(tokens(te)).items():
        for ch in w:
            glyphs[ch] += c
    n = sum(glyphs.values())
    h1 = -sum((v / n) * math.log2(v / n) for v in glyphs.values()) if n else None
    alpha = set()
    for o in range(wm.order + 1):
        for tab in wm.tab[o].values():
            alpha.update(tab)
    alpha.discard('^')
    alpha.discard('$')
    return dict(order=order, alphabet=len(alpha), h1=h1,
                breadth=R.grammar_breadth({'w_all': wm}, te))


def fit_char(train, lam=None):
    return X.fit_instrument(train) if lam is None else X.fit_instrument(train, lam)


def gen_from(M, test, test_pages, rng, length=None):
    """One S2 stream at the test pages' own token and page budgets."""
    budgets = X.budgets_from(test, test_pages)
    if length is None:
        return X.gen_s2(M, budgets, rng)
    return X.gen_len_controlled(M, budgets, rng, length)


def held_out(lines, page_of, reps=REPS, seed=SEED, length=None, keep=False):
    """Fact one, wave 19's protocol, with the generated stream kept so the novel
    share can be decomposed by word length."""
    tr, te, tp = even_odd(lines, page_of)
    if len(te) < 20 or len(set(tp)) < 2:
        return None
    M = fit_char(tr)
    vocab = set(tokens(lines))
    out = []
    for r in range(reps):
        rng = random.Random(seed + 101 * r)
        g, gp = gen_from(M, te, tp, rng, length)
        t = tokens(g)
        cnt = Counter(t)
        rec = dict(types=len(cnt), tokens=len(t),
                   novel=sum(1 for w in t if w not in vocab) / len(t))
        if keep:
            rec['rows'] = g
        out.append(rec)
    real = len(set(tokens(te)))
    d = dict(real_types=real, gen_types=statistics.mean(x['types'] for x in out),
             gen_sd=statistics.pstdev([x['types'] for x in out]) if len(out) > 1 else 0.0,
             novel=statistics.mean(x['novel'] for x in out), reps=out)
    d['ratio'] = d['gen_types'] / real if real else None
    return d


def novel_by_length(rows, vocab):
    """Where the novel-form share sits, by word length.

    The share is a token-level number and the form space is length-indexed: a
    grammar that branches three ways per glyph can reach 3**5 forms at five
    glyphs and 3**9 at nine, so the longest words a grammar will emit decide how
    much of its output can be form the text never used.  This splits the share
    into the contribution of each length, so a candidate can be checked on the
    profile and not only on the total.
    """
    tot, nov = Counter(), Counter()
    for w in tokens(rows):
        tot[len(w)] += 1
        if w not in vocab:
            nov[len(w)] += 1
    n = sum(tot.values())
    return dict(
        by_len={k: dict(tokens=tot[k], novel=nov[k], share=nov[k] / tot[k] if tot[k] else None,
                        contribution=nov[k] / n if n else None)
                for k in sorted(tot)},
        novel=sum(nov.values()) / n if n else None,
        long_share=sum(v for k, v in tot.items() if k >= 8) / n if n else None,
        long_novel_share=(sum(v for k, v in nov.items() if k >= 8) /
                          sum(v for k, v in tot.items() if k >= 8))
        if sum(v for k, v in tot.items() if k >= 8) else None)


# ---------------------------------------------------------------------------
# the shape of the form space
# ---------------------------------------------------------------------------

def support_stats(lines):
    """The form space a text actually realizes, and the three numbers that say
    how full it is: entropy against inventory, and the tail against the middle."""
    t = tokens(lines)
    cnt = Counter(t)
    n, T = len(t), len(cnt)
    nk = Counter(cnt.values())
    H = -sum((v / n) * math.log2(v / n) for v in cnt.values())
    top10 = sum(c for _, c in cnt.most_common(10)) / n
    top100 = sum(c for _, c in cnt.most_common(100)) / n
    return dict(tokens=n, types=T, mean_len=sum(len(w) for w in t) / n,
                H_word=H, log2_types=math.log2(T), deficit=math.log2(T) - H,
                hapax=nk.get(1, 0) / T, doubleton=nk.get(2, 0) / T,
                tripleton=nk.get(3, 0) / T,
                r21=nk.get(2, 0) / nk.get(1, 0) if nk.get(1, 0) else None,
                kink=(math.log(nk[2]) - 0.5 * (math.log(nk[1]) + math.log(nk[3])))
                if nk.get(1) and nk.get(2) and nk.get(3) else None,
                top10=top10, top100=top100,
                mid_share=sum(v for v in cnt.values() if 2 <= v <= 5) / n,
                mass_ge3=sum(v for v in cnt.values() if v >= 3) / n)


def heaps(lines, cuts=(250, 500, 1000, 2000, 4000, 6259)):
    """Type discovery: types seen against tokens read.  A bounded form space
    flattens here and an open one does not, so this is the measurement that
    separates saturation from a merely skewed frequency profile."""
    t = tokens(lines)
    seen, out = set(), {}
    want = set(cuts)
    for i, w in enumerate(t, 1):
        seen.add(w)
        if i in want:
            out[i] = len(seen)
    ks = sorted(out)
    beta = None
    if len(ks) >= 2:
        a, b = ks[-2], ks[-1]
        beta = (math.log(out[b]) - math.log(out[a])) / (math.log(b) - math.log(a))
    return dict(types=out, beta=beta,
                beta_full=(math.log(out[ks[-1]]) - math.log(out[ks[0]])) /
                (math.log(ks[-1]) - math.log(ks[0])) if len(ks) >= 2 else None)


def word_level(lines, page_of):
    """Wave 17's page measure, which is the one word-level number section B is
    known for, and the analytic restatement of it."""
    pages = V.F6.paginate(lines, max(1, int(round(sum(len(x) for x in lines) / PAGE))))
    pm = V.page_measure(pages, n=100, reps=200, seed=11)
    return dict(page_ttr100=statistics.mean(x['ttr'] for x in pm) if pm else None,
                page_ttr100_range=(min(x['ttr'] for x in pm), max(x['ttr'] for x in pm))
                if pm else None,
                page_top10=statistics.mean(x['top10'] for x in pm) if pm else None,
                analytic_ttr100=V.analytic_ttr(pages, n=100))


def line_layer(lines):
    """The measurements waves 10 to 14 established, on any corpus with lines."""
    s = W12.score_all(lines)
    return dict(lf_m=s['lf_m'], m_law=s['m'].get('p_final_given_m'),
                m_tokens=s['m'].get('m_tokens'), m_final=s['m'].get('m_final'),
                single_m=s['m'].get('single_m_rate'),
                li_gallows=s['li_gallows'], lf_gallows=s['lf_gallows'],
                len_pos_ratio=s['len_pos_ratio'],
                mi_in=s['mi_in_raw'], mi_cross=s['mi_cross_raw'],
                lift_in=s['lift_in'], lift_cross=s['lift_cross'],
                tok_mean=s['tok_mean'], tok_sd=s['tok_sd'],
                char_cv=s['char_cv'], cls=s['cls'], coverage=s['coverage'],
                lines=s['lines'], tokens=s['tokens'], types=s['types'],
                count=s['count'])


def battery(lines, page_of, reps=REPS, seed=SEED, length=None, want_line=True):
    """Every standing measurement the lane scores, on one object."""
    rec = dict(support=support_stats(lines), heaps=heaps(lines),
               word=word_level(lines, page_of))
    rec['breadth4'] = breadth_pair(lines, page_of, 4)
    rec['breadth1'] = breadth_pair(lines, page_of, 1)
    rec['xent4'] = xent(lines, page_of, 4)
    rec['xent1'] = xent(lines, page_of, 1)
    # the order-one estimator wave 17 used mixes only lambda_1 = 0.2 of the
    # probability mass, so its absolute value is not a conditional entropy.  The
    # same measure with a normalised order-one model is reported beside it, on
    # both sides, so the comparison can be checked rather than assumed.
    rec['breadth1_norm'] = breadth_pair(lines, page_of, 1, lam=[0.0, 1.0])
    rec['xent1_norm'] = xent(lines, page_of, 1, lam=[0.0, 1.0])
    h = held_out(lines, page_of, reps=reps, seed=seed, length=length, keep=True)
    if h is not None:
        rec['held'] = dict(real_types=h['real_types'], gen_types=h['gen_types'],
                           gen_sd=h['gen_sd'], ratio=h['ratio'], novel=h['novel'])
        rec['novel_len'] = novel_by_length(h['reps'][0]['rows'], set(tokens(lines)))
    if want_line:
        rec['line'] = line_layer(lines)
    return rec


def flatten(rec, prefix=''):
    """A flat dict for a CSV row, dropping the nested payloads."""
    out = {}

    def walk(d, pre):
        for k, v in d.items():
            if k in ('reps', 'rows', 'count'):
                continue
            if isinstance(v, dict):
                walk(v, pre + str(k) + '.')
            elif isinstance(v, (list, tuple)):
                continue
            else:
                out[pre + str(k)] = v
    walk(rec, prefix)
    return out


# ---------------------------------------------------------------------------
# candidate one: the branch's own generator, with and without a bound
# ---------------------------------------------------------------------------

def break_lines(words, hz, rng):
    """B's own fitted width hazard: break with probability hz(k) at position k.

    Every candidate that says nothing about lines borrows this, so the line
    layer is held fixed across candidates and a candidate is judged on its forms.
    It is stated as a judgement call in the report: the lane tests the form
    mechanism, and the line layer is the branch's, not the candidate's.
    """
    lines, cur = [], []
    for w in words:
        cur.append(w)
        if rng.random() < hz(len(cur)):
            lines.append(cur)
            cur = []
    if cur:
        lines.append(cur)
    return lines


def c_s2(rng, n=N_B, length=None, bound=None, M=None, seed=SEED):
    """wave 12's S2 fitted on section B, generating n tokens.

    `bound` is the hard word-length cap: a word longer than `bound` glyphs is
    rejected and redrawn, which is the only way to impose a bound the branch's
    own model does not have (w12lib.MAXW is 16).
    """
    if M is None:
        M = fit_char(B_SRC)
    if bound is None:
        return X.gen_s2(M, [(0, n)], rng, sandhi=True) if length is None \
            else X.gen_len_controlled(M, [(0, n)], rng, length)
    made, out = 0, []
    while made < n:
        g, gp = X.gen_s2(M, [(0, n)], rng, sandhi=True) if length is None \
            else X.gen_len_controlled(M, [(0, n)], rng, length)
        for Ln in g:
            keep = [w for w in Ln if len(w) <= bound]
            made += len(keep)
            if keep:
                out.append(keep)
            if made >= n:
                break
    return out, None


def c_lex_iid(rng, n=N_B, vocab=None, p=None, hz=None):
    """Candidate one: a closed finite form inventory drawn with replacement.

    No parameter beyond the inventory itself: the forms and their frequencies are
    section B's.  This is the ceiling a closed inventory can reach, not a model
    of anything, and it is here because the brief asks what a closed inventory
    does on its own.
    """
    if vocab is None:
        cnt = Counter(tokens(B_SRC))
        vocab = list(cnt)
        p = np.array([cnt[w] for w in vocab], float)
        p /= p.sum()
    idx = np.random.default_rng(seed_for(rng)).choice(len(vocab), size=n, p=p)
    words = [vocab[i] for i in idx]
    if hz is None:
        hz = X.fit_instrument(B_SRC)['hz']
    return break_lines(words, hz, rng), None


def c_lex_pos(rng, n=N_B, hz=None):
    """Candidate two: a closed inventory with the branch's line layer on top.

    Words are drawn from section B's own unigram *by position role*, which is
    wave 12's three-vocabulary structure, so the only thing this arm adds to
    `lex_iid` is the position conditioning the line layer needs.  One parameter
    (the role split), and it is the cheapest way to ask whether a closed
    inventory can carry waves 10 to 14.
    """
    if hz is None:
        hz = X.fit_instrument(B_SRC)['hz']
    roles = {}
    for r in ('fin', 'int', 'ini'):
        c = W12.word_stream(B_SRC, r)
        keys = list(c)
        p = np.array([c[w] for w in keys], float)
        roles[r] = (keys, p / p.sum())
    rngnp = np.random.default_rng(seed_for(rng))
    lines, cur = [], []
    made = 0
    while made < n:
        k = len(cur) + 1
        if rng.random() < hz(k):
            keys, p = roles['fin']
            cur.append(keys[int(rngnp.choice(len(keys), p=p))])
            lines.append(cur)
            cur = []
        else:
            keys, p = roles['ini'] if k == 1 else roles['int']
            cur.append(keys[int(rngnp.choice(len(keys), p=p))])
        made += 1
    if cur:
        lines.append(cur)
    return lines, None


def seed_for(rng):
    return rng.randrange(1 << 30)


# ---------------------------------------------------------------------------
# candidate three: a slot-template grammar over the branch's own glyph classes
# ---------------------------------------------------------------------------

# The fillers are section B's glyph classes, which the branch already carries
# (wave 8's line-final class, wave 9's reading of it, and the onset classes in
# w10lib.ONSETS).  They are a structural fact about the alphabet and not a list
# of forms, which is what lets a synthetic candidate be built without copying
# the manuscript's inventory.
CLASS_FILLERS = {
    'gallows': ['p', 't', 'k', 'f'],
    'digraph': ['ch', 'sh'],
    'qo': ['qo'],
    'onset': ['d', 's', 'y', 'r', 'l', 'n', 'm'],
    'vowel': ['a', 'o', 'e', 'i'],
    'final': ['m', 'n', 'r', 'l', 's', 'y'],
}


def template_grammar(k=5, fillers=4, seed=7, skew=1.0):
    """A slot grammar: a word is one template of k slots, each slot filled
    independently from `fillers` symbols drawn from B's glyph classes.

    Slot 0 is an onset, odd slots are vowels, even slots above zero are medial
    consonants, and the last slot is a final.  The reachable form space is
    exactly fillers ** k, which is what makes this the cleanest bounded-form-space
    candidate: the space is a product, the text can exhaust it, and nothing about
    the inventory is copied from the corpus.  `skew` sharpens every filler
    distribution, which is the only lever on the frequency profile, and it is the
    lever that decides whether a bounded space can also have a heavy head.
    """
    def fill(pool, want):
        take = list(pool[:want])
        if len(take) < want:
            take += [x for x in CLASS_FILLERS['onset'] if x not in take][:want - len(take)]
        w = np.array([1.0 / (j + 1) ** skew for j in range(len(take))], float)
        return (take, w / w.sum())
    slots = []
    for i in range(k):
        if i == k - 1 and k > 2:
            pool = CLASS_FILLERS['final']
        elif i % 2 == 1:
            pool = CLASS_FILLERS['vowel']
        elif i == 0:
            pool = CLASS_FILLERS['gallows'] + CLASS_FILLERS['digraph'] + CLASS_FILLERS['onset']
        else:
            pool = CLASS_FILLERS['onset']
        slots.append(fill(pool, fillers))
    return slots


def c_template(rng, n=N_B, k=5, fillers=4, skew=1.0, hz=None, seed=7):
    """Words from the template grammar, lines from B's hazard."""
    slots = template_grammar(k, fillers, seed=seed, skew=skew)
    rngnp = np.random.default_rng(seed_for(rng))
    words = []
    for _ in range(n):
        w = ''.join(str(s[0][int(rngnp.choice(len(s[0]), p=s[1]))]) for s in slots)
        words.append(w)
    if hz is None:
        hz = X.fit_instrument(B_SRC)['hz']
    return break_lines(words, hz, rng), None


# ---------------------------------------------------------------------------
# candidate four: a syllabary, exhausted early
# ---------------------------------------------------------------------------

def syllabary(lines=None, k=2):
    """Section B's own consonant-vowel syllables, and words of at most k of them.

    The syllabary is the set of attested CV pairs (a structural fact about the
    alphabet), the word is a concatenation of at most k of them, and the
    reachable space is |S| + |S|**2, which at |S| = 38 is 1,482 forms.  That is
    the brief's "syllable inventory exhausted early": every syllable is in use
    within the first few hundred tokens, after which the text can only recombine
    what it already has.
    """
    if lines is None:
        lines = B_SRC
    VOW = set('aeiou')
    inv = Counter()
    for w in tokens(lines):
        i = 0
        while i < len(w):
            if w[i] in VOW:
                inv[w[i]] += 1
                i += 1
            elif i + 1 < len(w) and w[i + 1] in VOW:
                inv[w[i:i + 2]] += 1
                i += 2
            else:
                inv[w[i]] += 1
                i += 1
    keys = list(inv)
    p = np.array([inv[x] for x in keys], float)
    return keys, p / p.sum(), k


def c_syl_exhaust(rng, n=N_B, k=2, uniform=False, hz=None):
    keys, p, k = syllabary(k=k)
    if uniform:
        p = np.ones(len(keys)) / len(keys)
    rngnp = np.random.default_rng(seed_for(rng))
    words = []
    for _ in range(n):
        m = 1 if rng.random() < 0.25 else k
        words.append(''.join(keys[int(rngnp.choice(len(keys), p=p))] for _ in range(m)))
    if hz is None:
        hz = X.fit_instrument(B_SRC)['hz']
    return break_lines(words, hz, rng), None


# ---------------------------------------------------------------------------
# candidate five: a copying process that only recombines forms already used
# ---------------------------------------------------------------------------

def c_recombine(rng, n=N_B, seed_size=40, theta=0.05, mutate=0.5, hz=None):
    """A copying process: forms enter the stream from a small seed, and every
    later form is either a copy of a form already used or a recombination of two
    used forms (a prefix of one spliced to a suffix of another), with a share
    `mutate` of the recombinations being one-glyph substitutions instead.

    The mechanism is that nothing new is invented: the space grows only by
    closure under splicing, so it saturates.  Three parameters (seed size, the
    recombination rate, the splice/mutate split).
    """
    keys, p, _ = syllabary(k=2)
    rngnp = np.random.default_rng(seed_for(rng))
    used = [''.join(keys[int(rngnp.choice(len(keys), p=p))]
                    for _ in range(1 + int(rngnp.integers(0, 2))))
            for _ in range(seed_size)]
    freq = Counter(used)
    words = []
    alpha = sorted(set(''.join(keys)))
    for _ in range(n):
        if rng.random() < theta:
            a = words[int(rngnp.integers(0, len(words)))] if words else used[0]
            b = words[int(rngnp.integers(0, len(words)))] if words else used[0]
            if rng.random() < mutate and len(a) > 1:
                j = int(rngnp.integers(0, len(a)))
                w = a[:j] + alpha[int(rngnp.integers(0, len(alpha)))] + a[j + 1:]
            else:
                cut_a = int(rngnp.integers(1, max(2, len(a))))
                cut_b = int(rngnp.integers(0, max(1, len(b))))
                w = (a[:cut_a] + b[cut_b:])[:12]
            w = w or a
        else:
            pop = list(freq)
            ww = np.array([freq[x] for x in pop], float)
            w = pop[int(rngnp.choice(len(pop), p=ww / ww.sum()))]
        words.append(w)
        freq[w] += 1
    if hz is None:
        hz = X.fit_instrument(B_SRC)['hz']
    return break_lines(words, hz, rng), None


# ---------------------------------------------------------------------------
# running an arm: generate at B's size on B's pagination, then score it
# ---------------------------------------------------------------------------

GENERATORS = {
    's2_plain': lambda rng, **kw: c_s2(rng, **{k: v for k, v in kw.items()
                                               if k in ('n', 'M')}),
    's2_lenctrl': lambda rng, **kw: c_s2(rng, length=X.length_dist(B_SRC),
                                         **{k: v for k, v in kw.items() if k in ('n', 'M')}),
    's2_bound9': lambda rng, **kw: c_s2(rng, bound=9, **{k: v for k, v in kw.items()
                                                         if k in ('n', 'M')}),
    'lex_iid': c_lex_iid,
    'lex_pos': c_lex_pos,
    'template': c_template,
    'syl_exhaust': c_syl_exhaust,
    'recombine': c_recombine,
}


def run_arm(name, n=N_B, seed=SEED, reps=1, want_line=True, **kw):
    """One candidate, `reps` seeds, at B's token count, scored by the battery."""
    out = []
    for r in range(reps):
        rng = random.Random(seed + 101 * r)
        lines, _ = GENERATORS[name](rng, n=n, **kw)
        lines = [Ln for Ln in lines if Ln]
        # B's pagination: 19 pages at 329 tokens, so the page measure is comparable
        lines, page_of = pag_lines(lines)
        rec = battery(lines, page_of, want_line=want_line)
        rec['arm'] = name
        rec['seed'] = seed + 101 * r
        rec['params'] = kw
        out.append(rec)
    return out


def summarise(runs, keys=None):
    """Mean and range over seeds for every scalar the battery returns."""
    flats = [flatten(r) for r in runs]
    out = {}
    for k in flats[0]:
        v = [f.get(k) for f in flats]
        v = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
        if not v:
            continue
        out[k] = dict(mean=statistics.mean(v), lo=min(v), hi=max(v), n=len(v))
    return out


# ---------------------------------------------------------------------------
# the sweeps: how far each candidate can be pushed
# ---------------------------------------------------------------------------

def sweeps():
    """Each candidate's binding parameter, and the grid to move it over."""
    return dict(
        template=[dict(k=5, fillers=f, skew=sk) for f in (3, 4, 5)
                  for sk in (0.0, 1.0, 2.0, 3.0)],
        s2_bound=[dict(bound=b) for b in (7, 8, 9, 10, 12)],
        syl=[dict(k=k) for k in (2, 3)],
        recombine=[dict(theta=t) for t in (0.01, 0.03, 0.08, 0.15)],
    )


def run_sweep(kind, spec, n=N_B, seed=SEED, reps=1):
    """One sweep point, run through the candidate it belongs to."""
    out = []
    for r in range(reps):
        rng = random.Random(seed + 101 * r)
        if kind == 'template':
            lines, _ = c_template(rng, n=n, k=spec['k'], fillers=spec['fillers'],
                                  skew=spec.get('skew', 1.0))
        elif kind == 's2_bound':
            lines, _ = c_s2(rng, n=n, bound=spec['bound'])
        elif kind == 'syl':
            lines, _ = c_syl_exhaust(rng, n=n, k=spec['k'])
        elif kind == 'recombine':
            lines, _ = c_recombine(rng, n=n, theta=spec['theta'])
        else:
            raise ValueError(kind)
        lines = [Ln for Ln in lines if Ln]
        lines, page_of = pag_lines(lines)
        rec = battery(lines, page_of, want_line=True)
        rec['spec'] = spec
        rec['seed'] = seed + 101 * r
        out.append(rec)
    return out


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def mean(v):
    v = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
    return statistics.mean(v) if v else None


def rng_of(v):
    v = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
    return (min(v), max(v)) if v else (None, None)


def ols(x, y):
    return A.ols(x, y)


def spearman(x, y):
    return A.spearman(x, y)


def r4(x):
    return A.r4(x)
