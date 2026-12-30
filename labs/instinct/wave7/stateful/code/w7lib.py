#!/usr/bin/env python3
"""Wave 7: stateful production models, scored against the whole law set at once.

The question this file serves: wave 4 established that every association between
the previous word's final glyph and the next word's qo- status is scoped to the
physical line, and wave 6 established that the manuscript repeats short phrases
far less than any real corpus tested.  Both point at a production state carried
by the act of writing.  Here that state is built, in five kinds, at two levels of
locality (full and partial), and each one is scored on the thirteen corpus-level
features and on every arrangement law the branch has confirmed.

Nothing here is a decipherment.  No model says what a word means.

Design notes that matter for reading the tables:

* The arrangement machinery is wave 4's, imported from wave 6's re-expression
  (`wave6/generator-failure/code/w6lib.py`), not re-implemented.  A state model
  is either (a) a post-hoc, length-preserving transformation of the emitted word
  stream, or (b) a word-choice policy inside the same loop.  Every transformation
  here preserves word length, so the line-fill law is untouched by construction
  and any change in it is a change in word choice, not in layout.
* The thirteen features and the bands are wave 5's instrument (`corpus_disc.py`),
  imported.  The verdict is reported on the instrument's own terms, and `growth`
  is additionally reported on the random-page-order basis wave 6 recommended.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict, deque

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
W6A = os.path.join(LAB, 'wave6', 'generator-failure', 'code')
W6B = os.path.join(LAB, 'wave6', 'fingerprint', 'code')
for p in (W4, W5D, W6A, W6B):
    if p not in sys.path:
        sys.path.insert(0, p)
import vparse                       # noqa: E402,F401
import vmetrics as VM               # noqa: E402
import wave4 as W                   # noqa: E402,F401
import run_experiments as RE        # noqa: E402
import corpus_disc as CD            # noqa: E402
import w6lib as L6                  # noqa: E402
import fingerprint as FP            # noqa: E402

GALLOWS = set('ptkf')
ENDINGS = ('am', 'om', 'ry', 'ly', 'ls', 'an')


# ---------------------------------------------------------------------------
# 1.  stateful transformations of a word stream (the cipher family)
# ---------------------------------------------------------------------------
# A state cipher here is a pure function (lexeme, key) -> surface.  It is
# applied to a corpus that already has a line structure, so the same code scores
# the real manuscript, a generated corpus, and a real language.  Three touches:
#   interior  - glyphs 2..n-1 are relabelled, first and last glyph preserved
#   onset     - only the first glyph is relabelled
#   all       - every glyph is relabelled
# Preserving the final glyph keeps the six line-final endings; preserving the
# first keeps the qo-/o- onset class that the sandhi is defined on.

def alphabet_of(lines):
    return sorted(set(''.join(w for L in lines for w in L)))


def state_perms(alpha, K, seed=0):
    """K relabellings of the alphabet; key 0 is the identity."""
    out = [None]
    rng = random.Random(seed)
    for _ in range(1, K):
        p = alpha[:]
        rng.shuffle(p)
        out.append(dict(zip(alpha, p)))
    return out


def enc_word(w, perm, touch):
    if perm is None or len(w) < 2:
        return w
    if touch == 'interior':
        if len(w) <= 2:
            return w
        return w[0] + ''.join(perm.get(c, c) for c in w[1:-1]) + w[-1]
    if touch == 'onset':
        return perm.get(w[0], w[0]) + w[1:]
    return ''.join(perm.get(c, c) for c in w)


def line_keys(pages, order, scope, K, block=1):
    """Per line, the key each of its slots gets."""
    keys = {}
    li = 0
    tok = 0
    for p in order:
        keys[p] = []
        for L in pages[p]:
            if scope == 'line':
                k = (li % K)
            elif scope == 'block':
                k = ((li // block) % K)
            elif scope == 'global':
                k = (tok % K)
            else:
                k = 0
            keys[p].append([k] * len(L))
            li += 1
            tok += len(L)
    return keys


def apply_state_cipher(pages, order, scope='line', K=8, touch='interior', seed=0,
                       block=1, frac=1.0):
    """Return a new corpus with every word relabelled by its slot's state key.

    `scope` is line (key = line index), block (key = line index // block),
    global (key = running token index, i.e. not line-scoped), or none.
    `scope='slot'` keys by position within the line, computed here.
    """
    lines = [w for p in order for L in pages[p] for w in L]
    alpha = alphabet_of(lines)
    perms = state_perms(alpha, K, seed)
    out = {}
    li = 0
    tok = 0
    rng = random.Random(seed + 90001)
    for p in order:
        out[p] = []
        for L in pages[p]:
            surf = []
            for s, w in enumerate(L):
                if frac < 1.0 and rng.random() >= frac:
                    surf.append(w)
                    tok += 1
                    continue
                if scope == 'slot':
                    k = s % K
                elif scope == 'line':
                    k = li % K
                elif scope == 'block':
                    k = (li // block) % K
                elif scope == 'global':
                    k = tok % K
                else:
                    k = 0
                surf.append(enc_word(w, perms[k], touch))
                tok += 1
            out[p].append(surf)
            li += 1
    return out


def transform_stats(pages, order, out, order_out=None):
    """How much type identity the transform destroyed."""
    a = Counter(w for p in order for L in pages[p] for w in L)
    b = Counter(w for p in (order_out or order) for L in out[p] for w in L)
    return dict(types_in=len(a), types_out=len(b),
                types_added=len(b) - len(a),
                types_added_pct=100 * (len(b) - len(a)) / len(a),
                tokens_in=sum(a.values()), tokens_out=sum(b.values()))


# ---------------------------------------------------------------------------
# 2.  laws
# ---------------------------------------------------------------------------

def laws(lines):
    """The full law set the brief names, on a line list."""
    qo, nqo, o, no = VM.sandhi(lines)
    cqo, cnqo, co, cno = VM.sandhi_crossline(lines)
    # wave 4's lift is P(qo- | prev ends -y) / P(qo-), not the qo/o ratio
    base_qo, nbase = 0, 0
    fwd_n, fwd_qo = 0, 0
    for L in lines:
        for i in range(1, len(L)):
            nbase += 1
            base_qo += L[i].startswith('qo')
            if L[i - 1].endswith('y'):
                fwd_n += 1
                fwd_qo += L[i].startswith('qo')
    cbase_qo, cnbase = 0, 0
    cfwd_n, cfwd_qo = 0, 0
    for a, b in zip(lines, lines[1:]):
        if not a or not b:
            continue
        cnbase += 1
        cbase_qo += b[0].startswith('qo')
        if a[-1].endswith('y'):
            cfwd_n += 1
            cfwd_qo += b[0].startswith('qo')
    d = dict(
        boundary_MI=VM.boundary_mi(lines),
        sandhi_qo=qo, sandhi_qo_n=nqo, sandhi_o=o, sandhi_o_n=no,
        sandhi_gap=100 * (qo - o) if (qo == qo and o == o) else float('nan'),
        sandhi_lift=(qo / o) if (o and o == o and qo == qo) else float('nan'),
        cross_qo=cqo, cross_qo_n=cnqo, cross_o=co, cross_o_n=cno,
        cross_gap=100 * (cqo - co) if (cqo == cqo and co == co) else float('nan'),
        cross_lift=(cqo / co) if (co and co == co and cqo == cqo) else float('nan'),
        lag1_repeat_pct=100 * VM.lag1(lines),
        line_fill=VM.linefill(lines),
        H1=VM.H1(''.join(w for L in lines for w in L)),
        H2=VM.H2_wordinternal([w for L in lines for w in L]),
        base_qo=(base_qo / nbase) if nbase else float('nan'),
        cross_base_qo=(cbase_qo / cnbase) if cnbase else float('nan'),
        fwd_qo=(fwd_qo / fwd_n) if fwd_n else float('nan'),
        cross_fwd_qo=(cfwd_qo / cfwd_n) if cfwd_n else float('nan'),
    )
    # wave 4's lift: P(qo- | previous ends -y) over the base rate P(qo-)
    d['sandhi_lift4'] = (d['fwd_qo'] / d['base_qo']) if d['base_qo'] else float('nan')
    d['cross_lift4'] = (d['cross_fwd_qo'] / d['cross_base_qo']) if d['cross_base_qo'] else float('nan')
    # comma behaviour: a comma is a stronger linguistic break than a line end
    d.update(comma_lift(lines))
    # six line-final endings
    er, base = VM.line_final_ending_rates(lines, ENDINGS)
    d['line_final_base'] = base
    d['line_final'] = {e: (er[e][0] if er[e][0] == er[e][0] else None) for e in ENDINGS}
    d['line_final_n'] = {e: er[e][1] for e in ENDINGS}
    # gallows at line starts
    st = tot = inn = intot = 0
    for L in lines:
        if not L:
            continue
        st += L[0][0] in GALLOWS
        tot += 1
        for w in L[1:]:
            inn += w[0] in GALLOWS
            intot += 1
    d['gallows_start'] = 100 * st / tot if tot else float('nan')
    d['gallows_interior'] = 100 * inn / intot if intot else float('nan')
    return d


def comma_lines(path, lang='B', typ=('P',)):
    """The manuscript re-parsed with the comma kept as its own token, so the
    comma-scoped sandhi of wave 4 can be measured.  Only the reference corpus
    needs this: no generator here emits punctuation."""
    import re
    FULLTAG = re.compile(r'^<([^>]*)>')
    ALT = re.compile(r'\[([^\]]*)\]')
    pages = {}
    order = []
    cur = None
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if line.startswith('<') and not line.startswith('<!'):
            tag = FULLTAG.match(line)
            if tag is None:
                continue
            head = tag.group(1).split(',')[0]
            if '.' not in head:
                cur = head
                pages[cur] = dict(lang=None, lines=[])
                order.append(cur)
                continue
        if line.startswith('#'):
            if cur:
                m = re.search(r'language\s+([AB])', line, re.I)
                if m and pages[cur]['lang'] is None:
                    pages[cur]['lang'] = m.group(1)
            continue
        if not line.startswith('<') or cur is None:
            continue
        tag = FULLTAG.match(line)
        if tag is None:
            continue
        parts = tag.group(1).split(',')
        locus = parts[1] if len(parts) > 1 else ''
        mm = re.match(r'^([@+=*&])([A-Za-z])', locus)
        t = mm.group(2) if mm else '?'
        body = line[tag.end():]
        body = body.replace('<->', ' ').replace('<~>', ' ')
        body = re.sub(r'<[^>]*>', '', body)
        body = ALT.sub(lambda m: m.group(1).split(':')[0], body)
        body = body.replace('{', '').replace('}', '').replace('.', ' ')
        body = re.sub(r'@\d+;?', '', body)
        for ch in '?!*':
            body = body.replace(ch, '')
        body = re.sub(r'\d', '', body)
        toks = []
        for chunk in body.split():
            for piece in re.split(r'([,;-])', chunk):
                piece = re.sub(r'[^a-z,]', '', piece)
                if piece and piece != ';' and piece != '-':
                    toks.append(piece)
        pages[cur]['lines'].append(dict(typ=t, words=toks))
    out = [L['words'] for p in order for L in pages[p]['lines']
           if pages[p]['lang'] == lang and L['typ'] in typ and L['words']]
    return out


def comma_lift(lines):
    """P(qo- | prev ends -y) and P(qo-) across a comma, for corpora that keep
    the comma as its own token.  The manuscript parse stores commas as the
    token ','; every other corpus has none, so the measurement is skipped."""
    qo = [0, 0]
    n = nfy = qfy = 0
    for L in lines:
        for i in range(1, len(L)):
            if L[i - 1] != ',' and L[i] == ',' and i + 1 < len(L):
                prev, cur = L[i - 1], L[i + 1]
                n += 1
                n += 0
                if prev.endswith('y'):
                    nfy += 1
                    qfy += cur.startswith('qo')
                if cur.startswith('qo'):
                    qo[1] += 1
                    qo[0] += prev.endswith('y')
    base = sum(1 for L in lines for i in range(1, len(L))
               if L[i - 1] != ',' and L[i] == ',' and i + 1 < len(L)
               and L[i + 1].startswith('qo')) / n if n else None
    fwd = qfy / nfy if nfy else None
    return dict(comma_qo=(qo[0] / qo[1] if qo[1] else None), comma_qo_n=qo[1],
                comma_pairs=n, comma_base_qo=base, comma_fwd_qo=fwd,
                comma_lift4=(fwd / base) if (fwd and base) else None)


LAW_KEYS = ['boundary_MI', 'sandhi_qo', 'sandhi_o', 'fwd_qo', 'base_qo',
            'sandhi_lift4', 'sandhi_gap', 'cross_qo', 'cross_o', 'cross_fwd_qo',
            'cross_base_qo', 'cross_lift4', 'cross_gap', 'comma_lift4',
            'lag1_repeat_pct', 'line_fill', 'H1', 'H2', 'gallows_start',
            'gallows_interior', 'line_final_base']


def law_row(d):
    r = {k: d.get(k) for k in LAW_KEYS}
    for e in ENDINGS:
        r['lf_' + e] = d['line_final'][e]
    return r


# ---------------------------------------------------------------------------
# 3.  the stateful generator
# ---------------------------------------------------------------------------
# This is wave 6's generation loop (`w6lib.ArrGen.gen_page`) copied with two
# hooks added, because the loop is where a line begins and ends and the base
# class exposes no hook there:
#   self._on_line_start()  at every line start
#   self._on_emit(j)       after every token is committed
# Plus a direct-pick branch for the free table walk ('lookup').  With every
# policy off it reproduces the wave-6 baseline numbers (see e01 validation).

class StateGen(L6.ArrGen):

    def __init__(self, train, seed=0, policy='inventory', reg_end='edy',
                 avoid_lambda=0.05, avoid_window=20, avoid_win_lambda=0.3,
                 table_seed=11, carry=0.0, cursor_carry=0.0, lf_free=False, **kw):
        self.lf_free = lf_free
        self.carry = carry
        self.cursor_carry = cursor_carry
        self.avoid_lambda = avoid_lambda
        self.avoid_window = avoid_window
        self.avoid_win_lambda = avoid_win_lambda
        self.table_seed = table_seed
        self.policy_name = policy
        base_pol = policy if policy in ('inventory', 'multiset', 'cycle', 'phrase',
                                        'table', 'topic') else 'inventory'
        kw['policy'] = base_pol
        super().__init__(train, seed=seed, reg_end=reg_end, **kw)
        # policy in the base class decides the multipliers; the named policy
        # here is what the hooks do.
        self._table = list(range(self.V))
        random.Random(table_seed).shuffle(self._table)
        self._line_used = Counter()
        self._win = deque()
        self._win_cnt = Counter()
        self._avoid = np.ones(self.V)
        self._line_no = 0
        self._cur_pos = 0
        self._qoff = 0.0
        self._qcur = 0

    # ---- hooks -----------------------------------------------------------
    def _on_line_start(self):
        self._line_used.clear()
        self._cur_pos = 0
        self._qcur = 0
        if self.policy_name in ('avoid_line', 'avoid_both'):
            self._avoid[:] = 1.0
        if self.policy_name in ('lookup', 'lookup_b'):
            if not (self.cursor_carry and self.rng.random() < self.cursor_carry):
                self._qoff = self.rng.random()
                self._cur_pos = 0
            else:
                self._qoff = getattr(self, '_qoff', self.rng.random())

    def _on_emit(self, j):
        self._line_used[j] += 1
        if self.policy_name in ('avoid_line', 'avoid_both'):
            self._avoid[j] = self.avoid_lambda ** self._line_used[j]
        if self.policy_name in ('avoid_win', 'avoid_both'):
            self._win.append(j)
            self._win_cnt[j] += 1
            self._avoid[j] = self.avoid_win_lambda ** self._win_cnt[j]
            while len(self._win) > self.avoid_window:
                o = self._win.popleft()
                self._win_cnt[o] -= 1
                if self._win_cnt[o] <= 0:
                    del self._win_cnt[o]
                    self._avoid[o] = 1.0
                else:
                    self._avoid[o] = self.avoid_win_lambda ** self._win_cnt[o]

    # ---- policy multiplier ----------------------------------------------
    def policy_mult(self, common, section, used_on_page):
        m = super().policy_mult(common, section, used_on_page)
        if self.policy_name in ('avoid_line', 'avoid_win', 'avoid_both'):
            return m * self._avoid
        return m

    # ---- deterministic quantile for the table-walk model -----------------
    def _draw_arr(self, wts):
        if self.policy_name != 'lookup_b':
            return L6.ArrGen._draw_arr(self, wts)
        c = np.cumsum(wts)
        t = c[-1]
        if t <= 0:
            return len(wts) - 1
        u = ((self._qoff + self._qcur) * 0.6180339887498949) % 1.0
        self._qcur += 1
        j = int(np.searchsorted(c, u * t))
        return min(j, len(wts) - 1)

    # ---- free table walk -------------------------------------------------
    def _lookup_pick(self, cur, R):
        n = self.V
        for _ in range(n):
            j = self._table[self._cur_pos % n]
            self._cur_pos += 1
            if self.lens[j] <= R + 3 and (not cur or self.vocab[j] != cur[-1]):
                return j
        return None

    # ---- the loop --------------------------------------------------------
    def gen_page(self, section, n_tokens):
        rng = self.rng
        states, CM = self._CM
        si = {st: i for i, st in enumerate(states)}
        page_margin = rng.gauss(self.width_mean, self.width_page_sd)

        def new_width():
            return min(95, max(6, rng.gauss(page_margin, self.width_line_sd)))

        common = self.page_common(section)
        self._topic = None
        used_on_page = np.zeros(self.V, dtype=bool)
        if self.policy == 'cycle':
            self._cycle_i = 0
        if self.policy == 'inventory':
            self._rare_used = set()
        phrase = []
        out_lines = []
        produced = 0
        Wd = int(round(new_width()))
        used = 0
        cur = []
        prev_state = '^'
        guard = 0
        self._on_line_start()

        def break_line():
            nonlocal cur, prev_state, used, Wd
            if cur:
                out_lines.append(cur)
            cur = []
            # the writing state survives the line break with probability `carry`
            # (wave 4: a full reset over-corrects - the observed cross-line
            # residual is ~13 per cent of the within-line association)
            if not (self.carry and self.rng.random() < self.carry):
                prev_state = '^'
            used = 0
            Wd = int(round(new_width()))
            self._on_line_start()

        while produced < n_tokens and guard < 60 * n_tokens + 5000:
            guard += 1
            R = Wd - used
            if R < 1:
                break_line()
                continue
            last = rng.random() < self._hazard(R)
            if phrase and not last and self.lens[self.idx[phrase[0]]] <= R + 3 and \
                    (self.policy != 'multiset' or self._remaining[self.idx[phrase[0]]] > 0):
                j = self.idx[phrase.pop(0)]
                w = self.vocab[j]
                self._consume(j, used_on_page)
                cur.append(w)
                produced += 1
                used += len(w) + 1
                prev_state = w[-1]
                self._on_emit(j)
                continue
            if self.policy_name == 'lookup' and not last:
                j = self._lookup_pick(cur, R)
                if j is None:
                    break_line()
                    continue
                w = self.vocab[j]
                self._consume(j, used_on_page)
                cur.append(w)
                produced += 1
                used += len(w) + 1
                prev_state = w[-1]
                self._on_emit(j)
                continue
            base = self.p_lf if last else self.p_ml
            wts = base * self.policy_mult(common, section, used_on_page)
            if self.policy == 'inventory' and not last and \
                    self.rare_avail.any() and rng.random() < self.p_rare:
                wts = np.where(self.rare_avail, wts, 0.0)
            if last:
                Lwant = self._draw_lastlen(R)
                mask = (self.lens == Lwant) if Lwant is not None else (self.lens <= R)
                if not self.lf_free:
                    wts = wts * CM[si[prev_state]][self.wg]
            else:
                mask = self.lens <= R + 3
            wts = np.where(mask, wts, 0.0)
            if (not last) and cur:
                wts[self.idx[cur[-1]]] = 0.0
            if wts.sum() <= 0:
                break_line()
                continue
            if (not last) and cur and prev_state != '^' and \
                    rng.random() < self.self_rep[self.idx[cur[-1]]]:
                j = self.idx[cur[-1]]
                if self.lens[j] <= R + 3:
                    w = cur[-1]
                    self._consume(j, used_on_page)
                    cur.append(w)
                    produced += 1
                    used += len(w) + 1
                    self._on_emit(j)
                    continue
            if last:
                j = self._draw_arr(wts)
            else:
                gsum = np.bincount(self.wg, weights=wts, minlength=self.G)
                gw = CM[si[prev_state]] * (gsum > 0)
                if gw.sum() <= 0:
                    break_line()
                    continue
                k = self._draw_arr(gw)
                gi = self.gwords[k]
                sub = wts[gi]
                if sub.sum() <= 0:
                    break_line()
                    continue
                j = gi[self._draw_arr(sub)]
            w = self.vocab[j]
            self._consume(j, used_on_page)
            cur.append(w)
            produced += 1
            used += len(w) + 1
            prev_state = w[-1]
            self._on_emit(j)
            if last:
                break_line()
        if cur:
            out_lines.append(cur)
        flat = [w for L in out_lines for w in L]
        if len(flat) > n_tokens:
            keep, n = [], 0
            for L in out_lines:
                if n + len(L) <= n_tokens:
                    keep.append(L)
                    n += len(L)
                else:
                    take = n_tokens - n
                    if take > 0:
                        keep.append(L[:take])
                    break
            out_lines = keep
        return out_lines

    def gen_corpus(self, layout):
        self._line_used.clear()
        self._win.clear()
        self._win_cnt.clear()
        self._avoid[:] = 1.0
        return super().gen_corpus(layout)


# ---------------------------------------------------------------------------
# 4.  nulls for the repetition window
# ---------------------------------------------------------------------------

def unigram_draw(pages, order, seed=11):
    """i.i.d. draw from the corpus's own unigram table, same line lengths."""
    rng = random.Random(seed)
    vocab, wts = [], []
    c = Counter(w for p in order for L in pages[p] for w in L)
    for w, n in c.items():
        vocab.append(w)
        wts.append(n)
    cum = np.cumsum(np.array(wts, float))
    out = {}
    for p in order:
        out[p] = []
        for L in pages[p]:
            row = []
            for _ in range(len(L)):
                row.append(vocab[int(np.searchsorted(cum, rng.random() * cum[-1]))])
            out[p].append(row)
    return out


def shuffle_within_lines(pages, order, seed=11):
    """Same counts, same line lengths, same words per line set - only the order
    inside each line is randomised.  The tightest degree-preserving null."""
    rng = random.Random(seed)
    out = {}
    for p in order:
        out[p] = []
        for L in pages[p]:
            row = L[:]
            rng.shuffle(row)
            out[p].append(row)
    return out


def shuffle_global(pages, order, seed=11):
    """Same counts, same line lengths, words redistributed across the corpus."""
    rng = random.Random(seed)
    toks = [w for p in order for L in pages[p] for w in L]
    rng.shuffle(toks)
    out = {}
    i = 0
    for p in order:
        out[p] = []
        for L in pages[p]:
            out[p].append(toks[i:i + len(L)])
            i += len(L)
    return out


def shuffle_pages(pages, order, seed=11):
    """Same pages, random page order - the growth basis wave 6 recommended."""
    rng = random.Random(seed)
    keys = order[:]
    rng.shuffle(keys)
    return {p: pages[p] for p in order}, keys


def rep3_of(pages, order):
    lines = [L for p in order for L in pages[p] if L]
    tri = VM.ngrams(lines, 3)
    rep = {k for k, v in tri.items() if v >= 2}
    starts = sum(1 for L in lines for i in range(len(L) - 2) if tuple(L[i:i + 3]) in rep)
    tot3 = sum(max(0, len(L) - 2) for L in lines)
    return dict(rep3=len(rep), rep3_token_share=(starts / tot3 if tot3 else None),
                distinct3_per_token=len(tri) / max(1, sum(len(L) for L in lines)))
