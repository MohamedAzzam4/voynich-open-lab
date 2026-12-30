"""Both pre-registered AUC protocols, plus the null generators they are read against.

Protocol A  — reconstruction of the Instinct verifier (15 page features, 5-fold by
               quire, L2 logistic on standardized features, seed band 3/5/11/13/17).
Protocol B  — verbatim port of the antigravity lab's held-out-quire classifier
               (`extract_page_18_features`, `held_out_quire_auc`) from
               origin/gemini-neon:labs/antigravity/scripts/run_round11_experiments.py,
               commit 6dae2c3. Reported for cols 0-14 and 0-17.

Null generators (N0-N2, N4) live here too, so every AUC in the report comes from the
same code path.
"""
from __future__ import annotations

import collections
import math
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import metrics, stats                     # noqa: E402

SEED_BAND = [3, 5, 11, 13, 17]                     # frozen in PRE_REGISTRATION.md


# --------------------------------------------------------------- protocol A
def feats_a(page):
    """15 page features, order fixed by PRE_REGISTRATION.md section 2."""
    words = [w for ln in page for w in ln]
    n = len(words)
    if n < 10:
        return [0.0] * 15
    h1, h2 = metrics.h1_h2(words, boundary=True)
    lens = [len(w) for w in words]
    counts = collections.Counter(words)
    T = len(counts)
    pairs = [(a, b) for ln in page for a, b in zip(ln, ln[1:])]
    npairs = max(1, len(pairs))
    seq = " ".join(words)
    bigrams = set(zip(seq[:-1], seq[1:]))
    return [
        h2,
        h1,
        metrics.ioc_chars(words),
        float(np.mean(lens)),
        float(np.std(lens)),
        metrics.entropy(lens),
        metrics.mpd_char(set(words)),
        sum(1 for v in counts.values() if v == 1) / T,
        sum(v for _, v in counts.most_common(10)) / n,
        metrics.boundary_mi(pairs),
        100.0 * sum(1 for a, b in pairs if a == b) / npairs,
        metrics.line_fill_corr([page]),
        len(bigrams) / len(seq) if seq else 0.0,
        100.0 * sum(1 for w in words if w.startswith("q")) / n,
        100.0 * sum(1 for w in words if w.endswith("y")) / n,
    ]


A_NAMES = ["H2", "H1", "IoC", "len_mean", "len_sd", "len_ent", "MPD", "hapax",
           "top10", "BMI", "adj_rep", "linefill", "bigram_inv", "q_init", "y_final"]
A6 = [0, 3, 5, 6, 10, 11]


# --------------------------------------------------------------- protocol B
def _b_ioc(words):
    chars = [c for w in words for c in w]
    N = len(chars)
    if N < 2:
        return 0.0
    c = collections.Counter(chars)
    return sum(v * (v - 1) for v in c.values()) / (N * (N - 1))


def _b_mpd(words):
    types = list(set(words))
    if len(types) < 2:
        return 0.0
    by_mask = collections.defaultdict(int)
    for w in types:
        L = len(w)
        for i in range(L):
            by_mask[(L, i, w[:i] + "*" + w[i + 1:])] += 1
    hits = 0
    for w in types:
        L = len(w)
        for i in range(L):
            if by_mask[(L, i, w[:i] + "*" + w[i + 1:])] >= 2:
                hits += 1
                break
    return hits / len(types)


def _b_h1_h2(words):
    seq = []
    for w in words:
        seq.extend(list(w))
        seq.append(" ")
    M = len(seq)
    if M < 5:
        return 0.0, 0.0
    c1 = collections.Counter(seq)
    H1 = -sum((v / M) * math.log2(v / M) for v in c1.values())
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    M2 = M - 1
    Hj2 = -sum((v / M2) * math.log2(v / M2) for v in c2.values())
    return H1, Hj2 - H1


FEAT_NAMES_18 = ["H1", "H2", "ttr", "len_mean", "len_sd", "len_ent", "mpd", "hapax",
                 "top10", "bigram_inv", "y_dens", "q_init", "glyph_var", "adj_rep",
                 "freq_spread", "pbmi", "pyqo", "plf"]


def feats_b(pg_lines):
    """Verbatim port of antigravity extract_page_18_features."""
    lines = [ln for ln in pg_lines if ln]
    words = [w for ln in lines for w in ln]
    N = len(words)
    if N < 10:
        return np.zeros(18, dtype=float)
    H1, H2 = _b_h1_h2(words)
    wc = collections.Counter(words)
    T = len(wc)
    ttr = T / N
    lens = np.array([len(w) for w in words], dtype=float)
    len_mean, len_sd = float(np.mean(lens)), float(np.std(lens))
    lc = collections.Counter(lens)
    len_ent = -sum((v / N) * math.log2(v / N) for v in lc.values())
    mpd = _b_mpd(words)
    hapax = sum(1 for v in wc.values() if v == 1) / max(1, T)
    top10 = sum(v for _, v in wc.most_common(10)) / N

    seq = []
    for w in words:
        seq.extend(list(w))
        seq.append(" ")
    bigram_inv = len(set(zip(seq[:-1], seq[1:])))
    chars = [c for w in words for c in w]
    y_dens = sum(1 for c in chars if c == "y") / max(1, len(chars))
    q_init = sum(1 for w in words if w.startswith("q")) / N
    glyph_var = len(set(chars))

    pairs = [(a, b) for ln in lines for a, b in zip(ln[:-1], ln[1:]) if a and b]
    P = max(1, len(pairs))
    adj_rep = sum(1 for a, b in pairs if a == b and len(a) >= 2) / P
    freq_spread = float(np.std(list(wc.values()))) / max(1.0, float(np.mean(list(wc.values()))))

    cxy = collections.Counter((a[-1], b[0]) for a, b in pairs)
    cx = collections.Counter(a[-1] for a, _ in pairs)
    cy = collections.Counter(b[0] for _, b in pairs)
    pbmi = sum((c / P) * math.log2((c * P) / (cx[a] * cy[b])) for (a, b), c in cxy.items())

    qy = sum(1 for a, b in pairs if b.startswith("qo") and a.endswith("y"))
    qn = sum(1 for a, b in pairs if b.startswith("qo"))
    oy = sum(1 for a, b in pairs if b.startswith("o") and a.endswith("y"))
    on = sum(1 for a, b in pairs if b.startswith("o"))
    pyqo = (qy / max(1, qn) - oy / max(1, on)) if (qn >= 2 and on >= 2) else 0.0

    uw, ll = [], []
    for ln in lines:
        if len(ln) >= 4:
            uw.append(sum(len(w) + 1 for w in ln[:-1]))
            ll.append(len(ln[-1]))
    plf = float(np.corrcoef(uw, ll)[0, 1]) if len(uw) >= 4 and np.std(uw) > 0 and np.std(ll) > 0 else 0.0

    return np.array([H1, H2, ttr, len_mean, len_sd, len_ent, mpd, hapax, top10,
                     bigram_inv, y_dens, q_init, glyph_var, adj_rep, freq_spread,
                     pbmi, pyqo, plf], dtype=float)


def _b_fit_logreg(X_tr, y_tr, reg=2.0, steps=400, lr=0.2):
    mu = X_tr.mean(axis=0)
    sd = X_tr.std(axis=0)
    sd[sd < 1e-8] = 1.0
    Z = (X_tr - mu) / sd
    n, d = Z.shape
    w = np.zeros(d)
    b = 0.0
    for _ in range(steps):
        p = 1.0 / (1.0 + np.exp(-np.clip(Z @ w + b, -30, 30)))
        err = p - y_tr
        w -= lr * ((Z.T @ err) / n + (reg / n) * w)
        b -= lr * float(np.mean(err))
    return mu, sd, w, b


def protocol_b(real_pages, fake_pages):
    """Verbatim port of antigravity held_out_quire_auc."""
    n = min(len(real_pages), len(fake_pages))
    X_real = np.vstack([feats_b(pg) for pg in real_pages[:n]])
    X_fake = np.vstack([feats_b(pg) for pg in fake_pages[:n]])
    quires = [stats_quire(i) for i in range(n)]
    uniq_q = sorted(set(quires))
    q_to_fold = {q: i % 5 for i, q in enumerate(uniq_q)}
    folds = np.array([q_to_fold[q] for q in quires])

    def eval_subset(cols):
        all_y, all_s = [], []
        for f in range(5):
            te = folds == f
            tr = ~te
            if not np.any(te) or not np.any(tr):
                continue
            X_tr = np.vstack([X_real[tr][:, cols], X_fake[tr][:, cols]])
            y_tr = np.concatenate([np.ones(int(np.sum(tr))), np.zeros(int(np.sum(tr)))])
            X_te = np.vstack([X_real[te][:, cols], X_fake[te][:, cols]])
            y_te = np.concatenate([np.ones(int(np.sum(te))), np.zeros(int(np.sum(te)))])
            mu, sd, w, b = _b_fit_logreg(X_tr, y_tr)
            all_s.extend((((X_te - mu) / sd) @ w + b).tolist())
            all_y.extend(y_te.tolist())
        return stats.auc([s for s, y in zip(all_s, all_y) if y == 1],
                         [s for s, y in zip(all_s, all_y) if y == 0])

    return {"auc15": eval_subset(list(range(15))), "auc18": eval_subset(list(range(18)))}


def stats_quire(i):
    """Quire index of the i-th page in the pinned page order (folio number // 8)."""
    return _QUIRES[i]


_QUIRES = []


def set_quires(folios):
    global _QUIRES
    import re
    _QUIRES = [int(re.match(r"f(\d+)", f).group(1)) // 8 if re.match(r"f(\d+)", f) else -1
               for f in folios]


# ------------------------------------------------------------- protocol A run
def protocol_a(real_pages, fake_pages, seeds=None, subset=A6):
    seeds = seeds or SEED_BAND
    X_real = np.array([feats_a(pg) for pg in real_pages])
    X_fake = np.array([feats_a(pg) for pg in fake_pages])
    X = np.vstack([X_real, X_fake])
    y = np.array([1] * len(X_real) + [0] * len(X_fake))
    groups = [stats_quire(i) for i in range(len(real_pages))] * 2
    full, sub = [], []
    for s in seeds:
        r = stats.held_out_group_auc(X, y, groups, folds=5, seed=s)
        full.append(r["auc"])
        r6 = stats.held_out_group_auc(X[:, subset], y, groups, folds=5, seed=s)
        sub.append(r6["auc"])
    return {
        "auc15_mean": float(np.mean(full)), "auc15_sd": float(np.std(full, ddof=1)),
        "auc6_mean": float(np.mean(sub)), "auc6_sd": float(np.std(sub, ddof=1)),
        "seeds": list(seeds),
    }


def single_feature_auc(real_pages, fake_pages, names):
    X_real = np.array([feats_a(pg) for pg in real_pages])
    X_fake = np.array([feats_a(pg) for pg in fake_pages])
    out = {}
    for i, nm in enumerate(names):
        a = stats.auc(X_real[:, i], X_fake[:, i])
        out[nm] = float(max(a, 1.0 - a))
    return out


# --------------------------------------------------------------- alignment
def align(pages, counts, seed=0):
    """Give each generated page exactly the real page's token count.

    Words are resampled with replacement from the page's own generated words and the
    result is re-laid into the page's own line lengths, so the classifier sees pages
    of identical size on both sides.
    """
    rng = np.random.default_rng(seed)
    out = []
    for page, n in zip(pages, counts):
        flat = [w for ln in page for w in ln]
        if not flat:
            out.append([[] for _ in page])
            continue
        if len(flat) != n:
            idx = rng.choice(len(flat), size=n, replace=True)
            flat = [flat[i] for i in idx]
        lens = [len(ln) for ln in page]
        if sum(lens) != n:                      # rescale line lengths to the new count
            lens = [max(1, int(round(l * n / sum(lens)))) for l in lens]
            while sum(lens) > n:
                lens[lens.index(max(lens))] -= 1
            while sum(lens) < n:
                lens[lens.index(min(lens))] += 1
        lines, k = [], 0
        for L in lens:
            lines.append(flat[k:k + L])
            k += L
        out.append(lines)
    return out


# ------------------------------------------------------------------- nulls
def null_split_half(pages, seed=0):
    """N0: two random halves of the same page."""
    rng = np.random.default_rng(seed)
    a, b = [], []
    for page in pages:
        flat = [w for ln in page for w in ln]
        idx = rng.permutation(len(flat))
        h = len(flat) // 2
        first = [flat[i] for i in idx[:h]]
        second = [flat[i] for i in idx[h:]]
        a.append(_relay(page, first))
        b.append(_relay(page, second))
    return a, b


def _relay(page, flat):
    lines, k = [], 0
    for ln in page:
        lines.append(flat[k:k + len(ln)])
        k += len(ln)
    if k < len(flat):
        lines[-1].extend(flat[k:])
    return lines


def null_page_oracle(pages, seed=0):
    """N1: i.i.d. from each page's own empirical word distribution, same count."""
    rng = np.random.default_rng(seed)
    out = []
    for page in pages:
        flat = [w for ln in page for w in ln]
        c = collections.Counter(flat)
        vocab = list(c)
        p = np.array([c[w] for w in vocab], dtype=float)
        p /= p.sum()
        draw = list(rng.choice(vocab, size=len(flat), replace=True, p=p))
        out.append(_relay(page, draw))
    return out


def null_global_iid(pages, seed=0):
    """N2: i.i.d. from the manuscript's global word frequencies, same page sizes."""
    rng = np.random.default_rng(seed)
    flat_all = [w for page in pages for ln in page for w in ln]
    c = collections.Counter(flat_all)
    vocab = list(c)
    p = np.array([c[w] for w in vocab], dtype=float)
    p /= p.sum()
    out = []
    for page in pages:
        n = sum(len(ln) for ln in page)
        draw = list(rng.choice(vocab, size=n, replace=True, p=p))
        out.append(_relay(page, draw))
    return out
