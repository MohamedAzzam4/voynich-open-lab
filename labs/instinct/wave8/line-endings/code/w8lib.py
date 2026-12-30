#!/usr/bin/env python3
"""Wave 8 lane A: the six line-final endings, characterised and explained.

The failure on the record: wave 7's arrangement machinery gives -am 0.47 and -om
0.15 against the real 0.80 and 0.87 on the quantity P(line-final | the token ends
with this ending).  This file does three things.

1. Measures the law properly: per ending, split into the line-final share and the
   interior share, so the failure can be attributed to one side or the other; on
   both transcriptions; by Currier section and by hand; against every other
   2-glyph ending, so the choice of six can be judged; and against three
   controls that ask whether the effect belongs to the line or to a linguistic
   boundary that happens to fall near it (comma, paragraph end, position).

2. Measures the boundary association separately for interior pairs and for the
   pair that ends a line, with a permutation null for the bias of a mutual
   information estimate, because "the last word is not conditioned on the
   previous word" is the premise wave 7's fix rests on and it had not been
   tested.

3. Builds five concrete line-construction procedures on the same arrangement
   machinery and scores each on the six endings, line filling, boundary MI, the
   sandhi profile and the thirteen corpus features.

Nothing here is a decipherment.  No model says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
W6A = os.path.join(LAB, 'wave6', 'generator-failure', 'code')
W7 = os.path.join(LAB, 'wave7', 'stateful', 'code')
for p in (W4, W5D, W6A, W7):
    if p not in sys.path:
        sys.path.insert(0, p)
import vparse                       # noqa: E402
import vmetrics as VM               # noqa: E402
import wave4 as W                   # noqa: E402,F401
import corpus_disc as CD            # noqa: E402
import w6lib as L6                  # noqa: E402
import w7lib as S7                  # noqa: E402

ENDINGS = ('am', 'om', 'ry', 'ly', 'ls', 'an')


# ---------------------------------------------------------------------------
# 1.  measurement: the endings, split by position
# ---------------------------------------------------------------------------

def ending_decomp(lines):
    """Per ending: total, line-final, interior, and the two shares.

    `rate` is the branch's quantity P(line-final | token ends with e).
    `lf_share` is P(token ends with e | token is line-final), the pool side.
    `in_share` is P(token ends with e | token is not line-final), the leak side.
    The contrast lf_share/in_share is what a positional mechanism has to
    produce; the branch's `rate` mixes the two sides and cannot say which one a
    model got wrong.
    """
    ntok = nfin = 0
    tot, fin, intc = Counter(), Counter(), Counter()
    for ws in lines:
        n = len(ws)
        for i, w in enumerate(ws):
            ntok += 1
            for e in ENDINGS:
                if w.endswith(e):
                    tot[e] += 1
                    if i == n - 1:
                        fin[e] += 1
                    else:
                        intc[e] += 1
            if i == n - 1:
                nfin += 1
    nint = ntok - nfin
    out = dict(lines=len(lines), tokens=ntok, line_final=nfin,
               baseline=nfin / ntok if ntok else float('nan'), per={})
    for e in ENDINGS:
        out['per'][e] = dict(
            total=tot[e], final=fin[e], interior=intc[e],
            rate=(fin[e] / tot[e]) if tot[e] else None,
            lf_share=(fin[e] / nfin) if nfin else None,
            in_share=(intc[e] / nint) if nint else None,
            contrast=((fin[e] / nfin) / (intc[e] / nint))
            if (nfin and nint and intc[e]) else None)
    return out


def bigram_rank(lines, minn=20):
    """Every 2-glyph ending with at least `minn` tokens, by P(line-final|ending)."""
    fin = Counter(w[-2:] for ws in lines for w in ws[-1:])
    intc = Counter(w[-2:] for ws in lines for w in ws[:-1])
    rows = []
    for e in set(fin) | set(intc):
        t = fin.get(e, 0) + intc.get(e, 0)
        if t >= minn:
            rows.append(dict(ending=e, n=t, final=fin.get(e, 0),
                             interior=intc.get(e, 0), rate=fin.get(e, 0) / t))
    rows.sort(key=lambda r: -r['rate'])
    return rows


def final_glyph_profile(lines):
    fin = Counter(w[-1] for ws in lines for w in ws[-1:])
    intc = Counter(w[-1] for ws in lines for w in ws[:-1])
    nf = sum(fin.values())
    ni = sum(intc.values())
    out = {}
    for g in set(fin) | set(intc):
        out[g] = dict(final=fin.get(g, 0), interior=intc.get(g, 0),
                      lf_share=fin.get(g, 0) / nf, in_share=intc.get(g, 0) / ni,
                      rate=fin.get(g, 0) / (fin.get(g, 0) + intc.get(g, 0)))
    return out


def positional_profile(lines, k=5):
    """P(ends with e) by distance from the line end and from the line start."""
    byd = defaultdict(lambda: [Counter(), 0])
    byf = defaultdict(lambda: [Counter(), 0])
    for ws in lines:
        n = len(ws)
        for i, w in enumerate(ws):
            d = n - 1 - i
            if d < k:
                byd[d][1] += 1
                for e in ENDINGS:
                    if w.endswith(e):
                        byd[d][0][e] += 1
            if i < k:
                byf[i][1] += 1
                for e in ENDINGS:
                    if w.endswith(e):
                        byf[i][0][e] += 1
    return dict(from_end={d: dict(n=v[1], p={e: v[0][e] / v[1] for e in ENDINGS})
                          for d, v in sorted(byd.items())},
                from_start={i: dict(n=v[1], p={e: v[0][e] / v[1] for e in ENDINGS})
                            for i, v in sorted(byf.items())})


def stem_test(lines):
    """Share of line-final words whose stem is an existing type, and how often
    that stem is used interiorly.  A productive 'add a final glyph to fill the
    line' rule needs this high.  The control is the same test on every word."""
    vocab = Counter(w for ws in lines for w in ws)
    intv = Counter(w for ws in lines for w in ws[:-1])
    allw = [w for ws in lines for w in ws]
    out = {}
    for e in ENDINGS:
        ws = [w for w in allw if w.endswith(e)]
        rec = {}
        for c in (1, 2):
            have = [w for w in ws if len(w) > c and w[:-c] in vocab]
            rec['cut%d' % c] = dict(
                n=len(ws), with_stem=len(have),
                share=(len(have) / len(ws)) if ws else None,
                stem_interior_tokens=sum(intv.get(w[:-c], 0) for w in have))
        out[e] = rec
    ctrl = {}
    for c in (1, 2):
        h = sum(1 for w in allw if len(w) > c and w[:-c] in vocab)
        ctrl['cut%d' % c] = dict(n=len(allw), with_stem=h, share=h / len(allw))
    out['_all_words_control'] = ctrl
    return out


# ---------------------------------------------------------------------------
# 2.  boundary association, interior pairs vs the pair that ends a line
# ---------------------------------------------------------------------------

def _mi(pairs):
    n = len(pairs)
    if not n:
        return float('nan')
    cx = Counter(a for a, _ in pairs)
    cy = Counter(b for _, b in pairs)
    cxy = Counter(pairs)
    return sum((c / n) * math.log2((c / n) / ((cx[a] / n) * (cy[b] / n)))
               for (a, b), c in cxy.items())


def mi_decomp(lines, nshuffle=200, seed=7):
    """I(last glyph; first glyph) separately for interior pairs and for the pair
    whose second word is the last word of its line.

    A mutual information estimate is biased upward by (R-1)(C-1)/(2N ln2) and the
    final-pair sample is seven times smaller, so the raw comparison is unfair to
    the interior.  The bias here is measured by permutation: shuffle the second
    glyphs across the pairs, keep the marginals and N, and take the mean.
    `excess` is observed MI minus that mean.
    """
    pi, pf = [], []
    for ws in lines:
        m = [VM.mrg(w) for w in ws]
        for i in range(len(m) - 1):
            if not m[i] or not m[i + 1]:
                continue
            (pf if i + 1 == len(m) - 1 else pi).append((m[i][-1], m[i + 1][0]))
    rng = random.Random(seed)
    out = {}
    for tag, P in (('interior', pi), ('final', pf)):
        obs = _mi(P)
        firsts = [a for a, _ in P]
        seconds = [b for _, b in P]
        vals = []
        for _ in range(nshuffle):
            rng.shuffle(seconds)
            vals.append(_mi(list(zip(firsts, seconds))))
        mu = statistics.mean(vals)
        sd = statistics.pstdev(vals)
        out[tag] = dict(mi=obs, n=len(P), perm_mean=mu, perm_sd=sd,
                        excess=obs - mu, excess_z=((obs - mu) / sd) if sd else None)
    out['final_minus_interior_excess'] = out['final']['excess'] - out['interior']['excess']
    return out


def sandhi_decomp(lines):
    """The branch's sandhi, computed on interior pairs and on final pairs."""
    def sub(pairs):
        qo = [0, 0]
        o = [0, 0]
        for a, b in pairs:
            if b.startswith('qo'):
                qo[1] += 1
                qo[0] += a.endswith('y')
            elif b.startswith('o'):
                o[1] += 1
                o[0] += a.endswith('y')
        return dict(qo=(qo[0] / qo[1]) if qo[1] else None, qo_n=qo[1],
                    o=(o[0] / o[1]) if o[1] else None, o_n=o[1])
    pi, pf = [], []
    for ws in lines:
        for i in range(1, len(ws)):
            (pf if i == len(ws) - 1 else pi).append((ws[i - 1], ws[i]))
    return dict(interior=sub(pi), final=sub(pf))


def fill_slope(lines):
    """Regression of the last word's length on the width already used, plus the
    ratio of the total-width sd to the rest-width sd.  A line planned to a width
    has a small total-width sd relative to its rest-width sd; a line written left
    to right and stopped when it runs out has the two nearly equal."""
    rest, last, tot = [], [], []
    for ws in lines:
        if len(ws) < 2:
            continue
        r = sum(len(w) for w in ws[:-1]) + len(ws) - 2
        rest.append(r)
        last.append(len(ws[-1]))
        tot.append(r + len(ws[-1]) + 1)
    n = len(rest)
    if n < 3:
        return {}
    mu = sum(rest) / n
    ml = sum(last) / n
    cov = sum((a - mu) * (b - ml) for a, b in zip(rest, last))
    vu = sum((a - mu) ** 2 for a in rest)
    sdt = statistics.pstdev(tot)
    sdr = statistics.pstdev(rest)
    return dict(n=n, slope=(cov / vu) if vu else None, r=VM.linefill(lines),
                sd_total=sdt, sd_rest=sdr, sd_ratio=(sdt / sdr) if sdr else None)


# ---------------------------------------------------------------------------
# 3.  line-construction procedures
# ---------------------------------------------------------------------------
# Each procedure is a different physical account of how the last word of a line
# gets there.  They share wave 4's arrangement machinery (imported from wave 7's
# subclass, which imports wave 6's), so a difference between two rows is the
# procedure and nothing else.
#
#   base      wave 7's baseline: p_lf x boundary x length mask
#   preplan   the line is planned right to left: the last word is drawn first,
#             from p_lf at the length the last-word table gives for this width,
#             with no boundary term, and the interior is composed to fill the gap
#   abbrev    the last word is a stem from the ordinary pool plus a final segment
#             drawn from the measured line-final segment stock, sized to the space
#   pool_len  the last word is drawn from the line-final pool by exact length,
#             with no boundary term
#   stock     the last word keeps the boundary term and the length mask, but the
#             position class is a property of the TYPE: a type the corpus uses
#             mostly line-finally never appears interiorly, and the rare band
#             operates at line ends as well

class ProcGen(S7.StateGen):

    def __init__(self, train, seed=0, proc='base', lf_cut=0.5, rare_last=True,
                 lf_free=False, no_lenmask=False, **kw):
        self.proc = proc
        self.lf_cut = lf_cut
        self.rare_last = rare_last
        super().__init__(train, seed=seed, policy='inventory', **kw)
        # after the base class: it owns its own lf_free flag for wave 7's ablation
        self.lf_free = lf_free
        self.no_lenmask = no_lenmask
        cnt, fin = Counter(), Counter()
        for k in sorted(train):
            for L in train[k]['lines']:
                for i, w in enumerate(L):
                    cnt[w] += 1
                    if i == len(L) - 1:
                        fin[w] += 1
        self.tfin = np.array([fin.get(w, 0) / cnt[w] for w in self.vocab])
        self.lf_only = self.tfin >= self.lf_cut
        self.n_lf_only = int(self.lf_only.sum())
        seg = Counter()
        for k in sorted(train):
            for L in train[k]['lines']:
                seg[L[-1][-2:]] += 1
        self.segs = sorted(seg)
        sp = np.array([seg[s] for s in self.segs], dtype=float)
        self.seg_p = sp / sp.sum()
        nlf = sum(fin.values())
        self.p_rare_last = (sum(fin[w] for w in self.vocab
                                if self.cnt[w] <= self.rare_max) / nlf) if nlf else 0.0
        # the measured joint of the last slot: P(word | line-final, previous
        # final glyph, remaining space).  The machinery factorises this into
        # p_lf x CM x length mask; this table is the thing being factorised.
        jc = defaultdict(Counter)
        for k in sorted(train):
            for L in train[k]['lines']:
                if not L:
                    continue
                wdt = sum(len(w) for w in L) + len(L) - 1
                used = 0
                for i, w in enumerate(L):
                    if i == len(L) - 1:
                        prev = L[i - 1][-1] if i else '^'
                        jc[(prev, min(wdt - used, 10))][w] += 1
                    used += len(w) + 1
        self.joint = jc

    # ---- last-slot draws -------------------------------------------------
    def draw_preplan(self, W):
        Lwant = self._draw_lastlen(W)
        mask = (self.lens == Lwant) if Lwant is not None else (self.lens <= W)
        wts = np.where(mask, self.p_lf, 0.0)
        if wts.sum() <= 0:
            return None
        return self._draw_arr(wts)

    def draw_last(self, R, prev, common, section, used_on_page, si, CM):
        if self.proc == 'joint':
            c = self.joint.get((prev, min(R, 10)))
            if not c:
                c = self.joint.get((prev, 5)) or Counter()
            a = 20.0
            n = sum(c.values())
            wts = np.array([(c.get(w, 0) + a * self.p_lf[i]) / (n + a)
                            for i, w in enumerate(self.vocab)])
            if wts.sum() <= 0:
                return None
            return self._draw_arr(wts)
        if self.proc == 'pool_len':
            wts = self.p_lf.copy()
            m = (self.lens == R)
            if not m.any():
                m = (self.lens <= R)
            wts = np.where(m, wts, 0.0)
            if wts.sum() <= 0:
                return None
            return self._draw_arr(wts)
        if self.proc == 'abbrev':
            k = int(np.searchsorted(np.cumsum(self.seg_p),
                                    self.rng.random() * self.seg_p.sum()))
            seg = self.segs[min(k, len(self.segs) - 1)]
            want = R - len(seg)
            wts = self.p_ml * self.policy_mult(common, section, used_on_page)
            m = (self.lens == want) if want >= 1 else (self.lens <= R)
            wts = np.where(m, wts, 0.0)
            if wts.sum() <= 0:
                return None
            key = self.vocab[self._draw_arr(wts)] + seg
            if key in self.idx:
                return self.idx[key]
            return self.idx[seg] if seg in self.idx else None
        if self.proc == 'fix':
            # the last slot: p_lf x boundary x length mask, with the rare band
            # left available (a rare type is not consumed by the interior draw)
            Lwant = self._draw_lastlen(R)
            if self.no_lenmask or Lwant is None:
                mask = (self.lens <= R)
            else:
                mask = (self.lens == Lwant)
            wts = self.p_lf * common
            wts = wts * CM[si[prev]][self.wg]
            wts = np.where(mask, wts, 0.0)
            if wts.sum() <= 0:
                return None
            return self._draw_arr(wts)
        # base and stock
        Lwant = self._draw_lastlen(R)
        if self.no_lenmask or Lwant is None:
            mask = (self.lens <= R)
        else:
            mask = (self.lens == Lwant)
        wts = self.p_lf * self.policy_mult(common, section, used_on_page)
        if not self.lf_free:
            wts = wts * CM[si[prev]][self.wg]
        if self.proc in ('stock', 'stockclass') and self.rare_last and \
                self.rng.random() < self.p_rare_last:
            rm = self.rare_mask & self.lf_only & self.rare_avail & mask
            if rm.any():
                return self._draw_arr(np.where(rm, 1.0, 0.0))
        wts = np.where(mask, wts, 0.0)
        if wts.sum() <= 0:
            return None
        return self._draw_arr(wts)

    # ---- the loop --------------------------------------------------------
    def gen_page(self, section, n_tokens):
        rng = self.rng
        states, CM = self._CM
        si = {st: i for i, st in enumerate(states)}
        page_margin = rng.gauss(self.width_mean, self.width_page_sd)

        def new_width():
            return min(95, max(6, rng.gauss(page_margin, self.width_line_sd)))

        common = self.page_common(section)
        used_on_page = np.zeros(self.V, dtype=bool)
        self._rare_used = set()
        out_lines = []
        produced = 0
        cur = []
        prev_state = '^'
        used = 0
        Wd = 0
        pending = None
        guard = 0

        def start_line():
            nonlocal cur, used, Wd, pending
            Wd = int(round(new_width()))
            used = 0
            pending = None
            if self.proc == 'preplan':
                j = self.draw_preplan(Wd)
                if j is not None:
                    pending = j
                    Wd = max(1, Wd - (len(self.vocab[j]) + 1))
            self._on_line_start()

        def end_line():
            nonlocal cur, prev_state, used, produced, pending
            if pending is not None:
                w = self.vocab[pending]
                self._consume(pending, used_on_page)
                cur.append(w)
                produced += 1
                self._on_emit(pending)
                pending = None
            if cur:
                out_lines.append(cur)
            cur = []
            if not (self.carry and rng.random() < self.carry):
                prev_state = '^'
            start_line()

        start_line()
        while produced < n_tokens and guard < 60 * n_tokens + 5000:
            guard += 1
            R = Wd - used
            if R < 1:
                end_line()
                continue
            last = False if self.proc == 'preplan' else (rng.random() < self._hazard(R))
            if last:
                j = self.draw_last(R, prev_state, common, section, used_on_page, si, CM)
                if j is None:
                    end_line()
                    continue
            else:
                wts = self.p_ml * self.policy_mult(common, section, used_on_page)
                if self.proc == 'stockclass':
                    wts = np.where(self.lf_only, 0.0, wts)
                if self.rare_avail.any() and rng.random() < self.p_rare:
                    pool = self.rare_avail & ~self.lf_only \
                        if self.proc == 'stock' else self.rare_avail
                    if not pool.any():
                        pool = self.rare_avail
                    wts = np.where(pool, wts, 0.0)
                if self.proc == 'preplan' and R <= 6:
                    m = (self.lens == R)
                    mask = m if m.any() else (self.lens <= R)
                else:
                    mask = self.lens <= R + 3
                wts = np.where(mask, wts, 0.0)
                if cur:
                    wts[self.idx[cur[-1]]] = 0.0
                if wts.sum() <= 0:
                    end_line()
                    continue
                if cur and prev_state != '^' and \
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
                gsum = np.bincount(self.wg, weights=wts, minlength=self.G)
                if self.proc == 'fix':
                    # marginalise over groups instead of masking them: a group
                    # that carries little weight must get little of the draw
                    gw = CM[si[prev_state]] * gsum
                else:
                    gw = CM[si[prev_state]] * (gsum > 0)
                if gw.sum() <= 0:
                    end_line()
                    continue
                gi = self.gwords[self._draw_arr(gw)]
                sub = wts[gi]
                if sub.sum() <= 0:
                    end_line()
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
                end_line()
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


def recut(pages, order, widths_by_page):
    """The copyist: the source's line breaks are inherited, the words are not.
    The generated stream is cut at the source's own line widths."""
    out = {}
    for p in order:
        toks = [w for L in pages[p] for w in L]
        ws = widths_by_page.get(p) or [60]
        rows = []
        i = 0
        for wdt in ws:
            if i >= len(toks):
                break
            row, used = [], 0
            while i < len(toks) and used + len(toks[i]) <= wdt:
                row.append(toks[i])
                used += len(toks[i]) + 1
                i += 1
            if row:
                rows.append(row)
            elif i < len(toks):
                rows.append([toks[i]])
                i += 1
        if i < len(toks):
            rows.append(toks[i:])
        out[p] = rows
    return out


def widths_of(pages, order):
    out = {}
    for p in order:
        out[p] = [sum(len(w) for w in L) + len(L) - 1 for L in pages[p] if L]
    return out


def comma_lines_meta(path, meta, lang='B', typ=('P',)):
    """The manuscript parsed with the comma kept as its own token, with the
    Currier language taken from ZL3b's own header block, so the same code can
    read IT2a (which carries no comment lines).  Body cleaning is wave 7's."""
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
                pages[cur] = []
                order.append(cur)
                continue
        if line.startswith('#') or not line.startswith('<') or cur is None:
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
                if piece and piece not in (';', '-'):
                    toks.append(piece)
        if toks:
            pages[cur].append(dict(typ=t, words=toks))
    out = []
    for p in order:
        if meta.get(p, {}).get('lang') != lang:
            continue
        for L in pages[p]:
            if L['typ'] in typ:
                out.append(L['words'])
    return out


# ---------------------------------------------------------------------------
# 4.  laws, for the scorecard
# ---------------------------------------------------------------------------

def laws(lines, nshuffle=60):
    d = S7.laws(lines)
    d['mi'] = mi_decomp(lines, nshuffle=nshuffle)
    d['sandhi_split'] = sandhi_decomp(lines)
    d['endings'] = ending_decomp(lines)
    d['fill'] = fill_slope(lines)
    return d
