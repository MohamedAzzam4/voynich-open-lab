#!/usr/bin/env python3
"""Wave 10 lane A: the line break was chosen.  What chose it?

Wave 8 and 9 established that the line break in the Currier B prose corpus was
placed rather than filled: the last word of a line compensates 2.7 per cent of
the remaining space, the length-position correlation is inverted relative to all
23 real corpora the branch uses (1.66 against 0.04-1.07), and the line-final
class is a form rule (short, gallows-free, ch-free, -m/-y-final).  Nobody has
modelled the procedure that does this.

This library builds the four candidate procedures as generators, scores each on
the same five measurements, and runs the test that separates them: does the last
word of a line predict the first word of the next, once the forms of both are
held fixed?

The parse is wave 4's corrected IVTFF parse (vparse) extended to keep the
separator marks and the paragraph tags, because three of the four candidate
procedures need them.  In IVTFF 2.0 '.' is a word space, ',' a comma, '<->' a
drawing intrusion and '<~>' a gap, and vparse throws that distinction away by
replacing all of them with a space.  The extension changes no token: it
reproduces the branch's canonical corpus to the line (23,143 tokens, 4,823
types, class 803, coverage 0.5184) and the IT2a corpus to the type (771 class,
coverage 0.5174).

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import re
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for p in (W4, W5D):
    if p not in sys.path:
        sys.path.insert(0, p)
import vparse                       # noqa: E402
import corpus_disc as CD            # noqa: E402

ZL = os.path.join(ROOT, 'data', 'ZL3b-n.txt')
IT = os.path.join(ROOT, 'data', 'IT2a-n.txt')

GALLOWS = set('ptkf')
VOWELS = set('aeiou')
MERGE = {'cth': 'T', 'ckh': 'K', 'cph': 'P', 'cfh': 'F', 'ch': 'C', 'sh': 'S'}
MERGE_ORDER = sorted(MERGE, key=len, reverse=True)

CUT = 0.5
N_TOKENS = 23143

ONSETS = ['G', 'Q', 'C', 'S', 'o', 'a', 'd', 'x']


# ---------------------------------------------------------------------------
# parse with separator marks and paragraph tags
# ---------------------------------------------------------------------------

def _items(body):
    """Split a line body into ('w', word) and ('sep', kind) items.

    Order of operations follows vparse exactly so the token stream is identical:
    separator tags first, then other tags dropped, then [a:b] unwrapped to a
    (with any nested {..} removed, which vparse does next), then {} removed,
    then non-letters dropped.  '.' is a word space, ',' a comma, '<->' and
    '<~>' drawing gaps, '-' a space, and digits, '?', '*', "'" and '@nnn;'
    references are dropped without creating a boundary.
    """
    out = []
    cur = ''
    i, n = 0, len(body)
    while i < n:
        if body.startswith('<->', i) or body.startswith('<~>', i):
            if cur:
                out.append(('w', cur))
                cur = ''
            out.append(('sep', 'gap'))
            i += 3
            continue
        c = body[i]
        if c == '<':
            j = body.find('>', i)
            i = j + 1 if j >= 0 else i + 1
            continue
        if c in '{}':
            i += 1
            continue
        if c == '[':
            j = body.find(']', i)
            if j < 0:
                i += 1
                continue
            inner = body[i + 1:j].split(':')[0]
            cur += ''.join(ch for ch in inner if ch.isalpha() and ch.isascii())
            i = j + 1
            continue
        if c in '.,':
            if cur:
                out.append(('w', cur))
                cur = ''
            out.append(('sep', 'comma' if c == ',' else 'space'))
            i += 1
            continue
        if c == '-':
            if cur:
                out.append(('w', cur))
                cur = ''
            out.append(('sep', 'space'))
            i += 1
            continue
        if c.isalpha() and c.isascii():
            cur += c
            i += 1
            continue
        i += 1
    if cur:
        out.append(('w', cur))
    return out


def parse_marks(path):
    """Pages in transcription order, each line carrying its words, the
    separator that follows each word, its locus code and its paragraph tags."""
    pages, order = {}, []
    cur = None
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if line.startswith('<') and not line.startswith('<!'):
            tag = vparse.FULLTAG.match(line)
            if tag is None:
                continue
            t = tag.group(1)
            head = t.split(',')[0]
            if '.' not in head:
                cur = head
                pages[cur] = dict(page=cur, quire=None, illus=None, lang=None,
                                  hand=None, lines=[])
                order.append(cur)
                m = re.search(r'\$Q=([A-Za-z])', line)
                if m:
                    pages[cur]['quire'] = m.group(1)
                m = re.search(r'\$I=([A-Za-z])', line)
                if m:
                    pages[cur]['illus'] = m.group(1)
                continue
        if line.startswith('#'):
            if cur:
                m = re.search(r"language\s+([AB])", line, re.I)
                if m and pages[cur]['lang'] is None:
                    pages[cur]['lang'] = m.group(1)
                m = re.search(r"hand\s+(\w)", line, re.I)
                if m and pages[cur]['hand'] is None:
                    pages[cur]['hand'] = m.group(1)
            continue
        if not line.startswith('<') or cur is None:
            continue
        tag = vparse.FULLTAG.match(line)
        if tag is None:
            continue
        t = tag.group(1)
        parts = t.split(',')
        folio = parts[0]
        locus = parts[1] if len(parts) > 1 else ''
        mm = re.match(r'^([@+=*&])([A-Za-z])', locus)
        code, typ = (mm.group(1), mm.group(2)) if mm else ('', '?')
        body = line[tag.end():]
        words, marks = [], []
        for kind, val in _items(body):
            if kind == 'w':
                words.append(val)
                marks.append(None)
            elif words:
                if marks[-1] is None:
                    marks[-1] = val
                elif val == 'comma':
                    marks[-1] = 'comma'
        if marks:
            marks[-1] = None          # the line ends the word, not a separator
        pages[cur]['lines'].append(dict(
            folio=folio, locus=locus, code=code, typ=typ, words=words, marks=marks,
            endp=('<$>' in body), startp=('<%>' in body)))
    return pages, order


# ---------------------------------------------------------------------------
# the corpus
# ---------------------------------------------------------------------------

def corpus(which='ZL'):
    """Currier B prose, same page set and same token stream as the branch's
    canonical corpus, with separator marks and paragraph tags kept."""
    zpages, zorder = parse_marks(ZL)
    meta = {k: dict(lang=p['lang'], section=p['illus'], quire=p['quire'],
                    hand=p['hand']) for k, p in zpages.items()}
    if which == 'ZL':
        pages, order = zpages, zorder
    else:
        pages, order = parse_marks(IT)
    lines, marks, page_of, sec_of, hand_of, code_of = [], [], [], [], [], []
    endp_of, startp_of, kept = [], [], []
    for k in order:
        p = pages[k]
        m = meta.get(k, {})
        if m.get('lang') != 'B':
            continue
        for L in p['lines']:
            if L['typ'] != 'P' or not L['words']:
                continue
            lines.append(list(L['words']))
            marks.append(list(L['marks']))
            page_of.append(k)
            sec_of.append(m.get('section'))
            hand_of.append(m.get('hand'))
            code_of.append(L['code'])
            endp_of.append(L['endp'])
            startp_of.append(L['startp'])
        if any(L['typ'] == 'P' and L['words'] for L in p['lines']):
            kept.append(k)
    return dict(lines=lines, marks=marks, page_of=page_of, sec_of=sec_of,
                hand_of=hand_of, code_of=code_of, endp_of=endp_of,
                startp_of=startp_of, pages=kept)


# ---------------------------------------------------------------------------
# forms
# ---------------------------------------------------------------------------

def digraph(w):
    s = w
    for k in MERGE_ORDER:
        s = s.replace(k, MERGE[k])
    return s


def glen(w):
    """Glyph length with EVA digraphs merged (ch, sh, cth, ckh, cph, cfh)."""
    return len(digraph(w))


def onset(w):
    d = digraph(w)
    if not d:
        return 'x'
    if d[0] in 'ptkf':
        return 'G'
    if w.startswith('qo'):
        return 'Q'
    if d[0] == 'C':
        return 'C'
    if d[0] == 'S':
        return 'S'
    if d[0] in 'oad':
        return d[0]
    return 'x'


def lastg(w):
    return digraph(w)[-1] if w else '_'


def firstg(w):
    return digraph(w)[0] if w else '_'


def onset_of_glyph(g):
    return g


# ---------------------------------------------------------------------------
# corpus statistics
# ---------------------------------------------------------------------------

def type_tables(lines):
    n, k = Counter(), Counter()
    for L in lines:
        m = len(L)
        for i, w in enumerate(L):
            n[w] += 1
            if i == m - 1:
                k[w] += 1
    return n, k


def class_stat(lines, cut=CUT):
    """Wave 8's line-final class and wave 9's reading of it."""
    n, k = type_tables(lines)
    ntok = sum(n.values())
    nfin = sum(k.values())
    cls = [t for t in n if k[t] / n[t] >= cut]
    never = [t for t in n if k[t] == n[t]]
    return dict(lines=len(lines), tokens=ntok, types=len(n), line_final=nfin,
                baseline=nfin / ntok, cut=cut, cls=len(cls),
                cls_tokens=sum(n[t] for t in cls),
                coverage=sum(k[t] for t in cls) / nfin,
                never_interior=len(never))


def widths(lines):
    toks = [len(L) for L in lines]
    chars = [sum(len(w) for w in L) for L in lines]
    glyphs = [sum(glen(w) for w in L) for L in lines]
    return toks, chars, glyphs


def mean_len(L):
    return statistics.mean(len(w) for w in L) if L else 0.0


def corr(a, b):
    ma, mb = statistics.mean(a), statistics.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else 0.0


def length_position(lines):
    """P(line-final | bottom third of word length) over the same for the top
    third, wave 9's definition to the letter so the two reports compare.
    Above 1 means short words end lines; below 1 means long words do."""
    toks = [w for L in lines for w in L]
    if not toks:
        return dict(short=None, long=None, ratio=None)
    lens = sorted(len(w) for w in toks)
    lo = lens[len(lens) // 3]
    hi = lens[2 * len(lens) // 3]
    fin = [L[-1] for L in lines if L]
    intc = [w for L in lines for w in L[:-1]]
    def rate(pred):
        a = sum(1 for w in fin if pred(w))
        b = sum(1 for w in intc if pred(w))
        return (a / (a + b)) if (a + b) else None
    short = rate(lambda w: len(w) <= lo)
    long_ = rate(lambda w: len(w) >= hi)
    return dict(short=short, long=long_,
                ratio=(short / long_) if (short and long_) else None,
                cut_lo=lo, cut_hi=hi)


def ending_rates(lines):
    """P(line-final | final bigram) for the endings the branch tracks."""
    tot, fin = Counter(), Counter()
    for L in lines:
        m = len(L)
        for i, w in enumerate(L):
            if len(w) >= 2:
                tot[w[-2:]] += 1
                if i == m - 1:
                    fin[w[-2:]] += 1
    out = {}
    for e in ('am', 'ry', 'om', 'ly', 'an', 'ls', 'dy', 'ey', 'im', 'ky', 'al'):
        if tot[e]:
            out[e] = dict(n=tot[e], rate=fin[e] / tot[e])
    return out


# ---------------------------------------------------------------------------
# boundaries
# ---------------------------------------------------------------------------

def boundaries(c):
    """One row per inter-word boundary inside a page.

    `k` is the position of the left word in its line (1-based); `brk` is 1 when
    the line ends there.  The last boundary of a page is dropped because a page
    end is not a line break."""
    rows = []
    lines, marks, page_of = c['lines'], c['marks'], c['page_of']
    i = 0
    while i < len(lines):
        j = i
        while j + 1 < len(lines) and page_of[j + 1] == page_of[i]:
            j += 1
        toks, brk, sep, kpos, li = [], [], [], [], []
        for t in range(i, j + 1):
            L = lines[t]
            for u, w in enumerate(L):
                toks.append(w)
                li.append(t)
                kpos.append(u + 1)
                if t == j and u == len(L) - 1:
                    continue
                if u == len(L) - 1:
                    brk.append(1)
                    sep.append(None)          # the transcription censors it
                else:
                    brk.append(0)
                    sep.append(marks[t][u])
        for u in range(len(brk)):
            rows.append(dict(page=page_of[i], li=li[u], k=kpos[u], a=toks[u],
                             b=toks[u + 1], sep=sep[u], brk=brk[u]))
        i = j + 1
    return rows


def interior_pairs(c):
    """(a, b, sep) for pairs inside a line."""
    return [(c['lines'][li][i], c['lines'][li][i + 1], c['marks'][li][i])
            for li in range(len(c['lines']))
            for i in range(len(c['lines'][li]) - 1)]


def cross_pairs(c):
    """(a, b) for last word of a line and first word of the next, same page."""
    out = []
    for li in range(len(c['lines']) - 1):
        if c['page_of'][li] != c['page_of'][li + 1]:
            continue
        out.append((c['lines'][li][-1], c['lines'][li + 1][0]))
    return out


# ---------------------------------------------------------------------------
# mutual information with a permutation bias correction
# ---------------------------------------------------------------------------

def mi(pairs, f, g):
    joint, fa, gb = Counter(), Counter(), Counter()
    for a, b in pairs:
        x, y = f(a), g(b)
        joint[(x, y)] += 1
        fa[x] += 1
        gb[y] += 1
    n = len(pairs)
    if n == 0:
        return 0.0
    out = 0.0
    for (x, y), cc in joint.items():
        p = cc / n
        out += p * math.log2(p / ((fa[x] / n) * (gb[y] / n)))
    return out


def mi_adj(pairs, f, g, reps=200, seed=7):
    """MI with the finite-sample bias removed by a permutation null."""
    obs = mi(pairs, f, g)
    rng = random.Random(seed)
    A = [f(a) for a, b in pairs]
    B = [g(b) for a, b in pairs]
    null = []
    for _ in range(reps):
        rng.shuffle(B)
        joint, fa, gb = Counter(), Counter(A), Counter(B)
        for x, y in zip(A, B):
            joint[(x, y)] += 1
        n = len(A)
        s = 0.0
        for (x, y), cc in joint.items():
            p = cc / n
            s += p * math.log2(p / ((fa[x] / n) * (gb[y] / n)))
        null.append(s)
    m = statistics.mean(null)
    sd = statistics.pstdev(null) or 1e-9
    return dict(mi=obs, null=m, adj=obs - m, sd=sd, z=(obs - m) / sd, n=len(pairs))


def cmi(pairs, strata, f, g, reps=200, seed=7):
    """Conditional MI of f(a), g(b) given a stratum key.  Within each stratum
    the same permutation null is used, so the bias correction is per stratum."""
    groups = defaultdict(list)
    for a, b in pairs:
        groups[strata(a, b)].append((a, b))
    obs = 0.0
    null = 0.0
    for key, ps in groups.items():
        obs += mi(ps, f, g) * len(ps)
        rng = random.Random(seed)
        A = [f(a) for a, b in ps]
        B = [g(b) for a, b in ps]
        acc = []
        for _ in range(reps):
            rng.shuffle(B)
            joint, fa, gb = Counter(), Counter(A), Counter(B)
            for x, y in zip(A, B):
                joint[(x, y)] += 1
            n = len(A)
            s = 0.0
            for (x, y), cc in joint.items():
                p = cc / n
                s += p * math.log2(p / ((fa[x] / n) * (gb[y] / n)))
            acc.append(s)
        null += statistics.mean(acc) * len(ps)
    n = len(pairs)
    return dict(mi=obs / n, null=null / n, adj=(obs - null) / n, n=n,
                strata=len(groups))


# ---------------------------------------------------------------------------
# logistic hazard with a position offset
# ---------------------------------------------------------------------------

def _sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))


def fit_logit(X, y, offset, l2=1.0, iters=40):
    """Newton-Raphson for P(y=1) = sigmoid(offset + X beta), ridge on beta."""
    n, p = X.shape
    beta = np.zeros(p)
    for _ in range(iters):
        z = offset + X @ beta
        mu = _sigmoid(z)
        W = mu * (1 - mu)
        g = X.T @ (y - mu) - l2 * beta
        H = -((X * W[:, None]).T @ X) - l2 * np.eye(p)
        try:
            step = np.linalg.solve(H, -g)
        except np.linalg.LinAlgError:
            break
        # step halving on the penalised log-likelihood
        def nll(b):
            mu = _sigmoid(offset + X @ b)
            eps = 1e-12
            return -(y @ np.log(mu + eps) + (1 - y) @ np.log(1 - mu + eps)) + \
                0.5 * l2 * b @ b
        cur = nll(beta)
        t = 1.0
        for _ in range(20):
            cand = beta + t * step
            if nll(cand) <= cur:
                beta = cand
                break
            t /= 2
        if np.max(np.abs(t * step)) < 1e-9:
            break
    return beta


def logloss(y, p):
    eps = 1e-12
    p = np.clip(p, eps, 1 - eps)
    return float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean())


# ---------------------------------------------------------------------------
# generators: four candidate procedures, plus the typesetter baseline
# ---------------------------------------------------------------------------

def gen_fill(tokens, cap):
    """A typesetter: fill to a character capacity, break when the next word
    would overflow.  The word that just fits ends the line."""
    out, cur, used = [], [], 0
    for w in tokens:
        add = len(w) + (1 if cur else 0)
        if cur and used + add > cap:
            out.append(cur)
            cur, used = [w], len(w)
        else:
            cur.append(w)
            used += add
    if cur:
        out.append(cur)
    return out


def gen_count(tokens, k):
    """A fixed number of words per line."""
    return [tokens[i:i + k] for i in range(0, len(tokens), k)]


def gen_clause(tokens, marks, cap, window):
    """Break at the last clause mark (comma) inside the last `window` words
    before the character capacity overflows; if there is none, break at the
    last word that fits.  This is the procedure of a writer who can see the
    source's punctuation."""
    out, cur, used, pos = [], [], 0, 0
    i = 0
    n = len(tokens)
    while i < n:
        cur.append(tokens[i])
        used += len(tokens[i]) + (1 if len(cur) > 1 else 0)
        last = (i == n - 1)
        over = used > cap
        if last or over or i == n - 1:
            if last:
                out.append(cur)
                break
            # look back for a comma within the window
            cut = None
            for j in range(len(cur) - 1, max(-1, len(cur) - 1 - window), -1):
                if marks[i - (len(cur) - 1 - j)] == 'comma':
                    cut = j
                    break
            if cut is not None and cut >= 1:
                out.append(cur[:cut + 1])
                rest = cur[cut + 1:]
                cur = rest
                used = sum(len(w) for w in cur) + max(0, len(cur) - 1)
            else:
                out.append(cur[:-1] if len(cur) > 1 else cur)
                rest = cur[-1:] if len(cur) > 1 else []
                cur = rest
                used = sum(len(w) for w in cur) + max(0, len(cur) - 1)
        i += 1
    if cur:
        out.append(cur)
    return [L for L in out if L]


def gen_form_threshold(tokens, kmin, rule):
    """Break at the first position at or after kmin where the form rule fires;
    otherwise keep going.  A pure form procedure with no space budget."""
    out, cur = [], []
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == len(tokens) - 1:
            out.append(cur)
            break
        nxt = tokens[i + 1]
        if len(cur) >= kmin and rule(w, nxt):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def gen_hazard(tokens, hz, rng):
    """Sequential hazard: at each boundary, break with the model's probability.
    `hz(k, a, b)` returns p for position k (1-based) with words a, b."""
    out, cur = [], []
    n = len(tokens)
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == n - 1:
            out.append(cur)
            break
        p = hz(len(cur), w, tokens[i + 1])
        if rng.random() < p:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def gen_deadline(tokens, score, kmin, kmax, theta):
    """A whole-line procedure: write to a minimum length, then break at the
    first position where the boundary score clears a threshold, and never go
    past a maximum.  This is what a writer does who knows roughly how long the
    line should be and waits for a good place to stop."""
    out, cur = [], []
    n = len(tokens)
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == n - 1:
            out.append(cur)
            break
        k = len(cur)
        if k < kmin:
            continue
        if k >= kmax or score(k, w, tokens[i + 1]) > theta:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def gen_mwindow(tokens, kmin, kmax, target, test=None):
    """Whole-line procedure: the line ends at the first form-favourable word in
    a window after a minimum length; if the window holds none, it ends at the
    target length.  `test` defaults to 'ends in -m'."""
    test = test or (lambda w: w.endswith('m'))
    out, i, n = [], 0, len(tokens)
    while i < n:
        if n - i <= kmin:
            out.append(tokens[i:])
            break
        cut = None
        for j in range(i + kmin, min(i + kmax, n - 1) + 1):
            if test(tokens[j]):
                cut = j + 1
                break
        if cut is None:
            cut = min(n, i + target)
        out.append(tokens[i:cut])
        i = cut
    return [L2 for L2 in out if L2]


def gen_weak_joint(tokens, lo, hi, count):
    """Break at the weakest lexical joint in a window: once the line has
    reached `lo` words, break at the position up to `hi` where the word pair
    straddling the boundary is least attested in the corpus.  This is the
    procedure of a writer who follows the text's own phrase structure."""
    out, i, n = [], 0, len(tokens)
    while i < n:
        if n - i <= hi:
            out.append(tokens[i:])
            break
        best, bestscore = None, None
        for k in range(lo, min(hi, n - i - 1) + 1):
            s = count.get((tokens[i + k - 1], tokens[i + k]), 0)
            if bestscore is None or s < bestscore:
                bestscore, best = s, k
        out.append(tokens[i:i + best])
        i += best
    return [L for L in out if L]


# ---------------------------------------------------------------------------
# scoring a corpus on the five measurements
# ---------------------------------------------------------------------------

def score(lines):
    """The five measurements the brief asks every procedure to be scored on."""
    cs = class_stat(lines)
    lp = length_position(lines)
    er = ending_rates(lines)
    toks, chars, glyphs = widths(lines)
    n_lf = sum(1 for L in lines)
    firsts = [L[0] for L in lines if L]
    lasts = [L[-1] for L in lines if L]
    return dict(
        lines=cs['lines'], tokens=cs['tokens'], types=cs['types'],
        baseline=cs['baseline'],
        # 1. break-point distribution
        tok_mean=statistics.mean(toks) if toks else 0,
        tok_sd=statistics.pstdev(toks) if len(toks) > 1 else 0,
        tok_cv=(statistics.pstdev(toks) / statistics.mean(toks)) if toks else 0,
        char_mean=statistics.mean(chars) if chars else 0,
        char_sd=statistics.pstdev(chars) if len(chars) > 1 else 0,
        char_cv=(statistics.pstdev(chars) / statistics.mean(chars)) if chars else 0,
        # 2. form profile of line-final words
        lf_m=sum(1 for w in lasts if w.endswith('m')) / max(1, len(lasts)),
        lf_y=sum(1 for w in lasts if w.endswith('y')) / max(1, len(lasts)),
        lf_gallows=sum(1 for w in lasts if onset(w) == 'G') / max(1, len(lasts)),
        lf_ch=sum(1 for w in lasts if onset(w) == 'C') / max(1, len(lasts)),
        lf_glen=statistics.mean(glen(w) for w in lasts) if lasts else 0,
        li_gallows=sum(1 for w in firsts if onset(w) == 'G') / max(1, len(firsts)),
        li_ch=sum(1 for w in firsts if onset(w) == 'C') / max(1, len(firsts)),
        # 3. the six-ending law
        end_am=er.get('am', {}).get('rate'), end_ry=er.get('ry', {}).get('rate'),
        end_om=er.get('om', {}).get('rate'), end_ly=er.get('ly', {}).get('rate'),
        end_an=er.get('an', {}).get('rate'), end_ls=er.get('ls', {}).get('rate'),
        end_dy=er.get('dy', {}).get('rate'),
        # 4. the class and the length-position ratio
        cls=cs['cls'], coverage=cs['coverage'],
        len_pos_short=lp['short'], len_pos_long=lp['long'], len_pos_ratio=lp['ratio'],
        # 5. cross-line association
        **mi_block(lines),
    )


def mi_block(lines):
    inp = [(L[i], L[i + 1]) for L in lines for i in range(len(L) - 1)]
    xp = [(L[-1], lines[i + 1][0]) for i, L in enumerate(lines[:-1])]
    ri = mi_adj(inp, lastg, firstg, reps=60)
    rx = mi_adj(xp, lastg, firstg, reps=60) if len(xp) > 10 else dict(adj=None)
    def lift(pairs):
        base = sum(1 for a, b in pairs if b.startswith('qo')) / max(1, len(pairs))
        num = sum(1 for a, b in pairs if a.endswith('y') and b.startswith('qo'))
        den = sum(1 for a, b in pairs if a.endswith('y'))
        return (num / den) / base if den and base else None
    return dict(mi_in=ri['adj'], mi_cross=rx['adj'],
                mi_in_raw=ri['mi'], mi_cross_raw=rx['mi'],
                lift_in=lift(inp), lift_cross=lift(xp))


# ---------------------------------------------------------------------------
# real corpora, for the width comparison
# ---------------------------------------------------------------------------

SRC_W6 = os.path.join(LAB, 'wave6', 'fingerprint', 'data', 'sources')
SRC_W7 = os.path.join(LAB, 'wave7', 'genre', 'data', 'sources')
REAL_W6 = ['latin_conf', 'italian', 'german_effi', 'german_prozess', 'spanish',
           'english_pp', 'arabic', 'hebrew']
REAL_W7 = ['english_herbal', 'english_index', 'english_law', 'english_med',
           'english_recipes', 'english_recipes2', 'english_tech', 'german_pharm',
           'german_recipes', 'italian_recipes', 'latin_agri', 'latin_arch',
           'latin_law', 'latin_nat', 'latin_recipes']


def all_real():
    return REAL_W6 + REAL_W7


def load_real(tag, n=N_TOKENS):
    path = os.path.join(SRC_W6 if tag in REAL_W6 else SRC_W7, tag + '.txt')
    L = [ln.split() for ln in open(path, encoding='utf-8') if ln.strip()]
    tot = sum(len(x) for x in L)
    off = max(0, (tot - n) // 2)
    acc, start = 0, 0
    for i, x in enumerate(L):
        if acc >= off:
            start = i
            break
        acc += len(x)
    out, acc2 = [], 0
    for x in L[start:]:
        if acc2 + len(x) <= n:
            out.append(list(x))
            acc2 += len(x)
        else:
            k = n - acc2
            if k > 0:
                out.append(list(x[:k]))
            break
        if acc2 >= n:
            break
    return out
