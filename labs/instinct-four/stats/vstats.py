#!/usr/bin/env python3
"""Statistics library for the Voynich battery. Pure stdlib.

All estimators take a token sequence (list of symbols: characters, glyphs or words)
and return plain floats so results can be dumped to JSON/CSV.
"""
import math, random, collections

# ---------------------------------------------------------------- entropy
def H(counter):
    n = sum(counter.values())
    if n == 0:
        return 0.0
    return -sum((c / n) * math.log2(c / n) for c in counter.values() if c)

def kgram(seq, k):
    return collections.Counter(tuple(seq[i:i + k]) for i in range(len(seq) - k + 1))

def cond_entropy_plugin(seq, order):
    """Plug-in estimate of H(X_k | X_0..X_{k-1}). Biased low; use with heldout()."""
    hk = H(kgram(seq, order + 1))
    hk1 = H(kgram(seq, order))
    return hk - hk1

def heldout_bits(seq, order, alpha=0.25, folds=5):
    """Cross-validated bits/symbol of an order-`order` Markov model with add-alpha
    smoothing. Contiguous folds: train on the other folds, score this one.
    Comparable across corpora regardless of alphabet size."""
    n = len(seq)
    if n <= (order + 1) * folds * 2:
        return float('nan')
    V = len(set(seq))
    bounds = [round(i * n / folds) for i in range(folds + 1)]
    total_bits, total_n = 0.0, 0
    for f in range(folds):
        lo, hi = bounds[f], bounds[f + 1]
        train = seq[:lo] + seq[hi:]
        test = seq[lo:hi]
        # counts from training data
        ctx = collections.Counter()
        pair = collections.Counter()
        for i in range(len(train) - order):
            c = tuple(train[i:i + order])
            ctx[c] += 1
            pair[(c, train[i + order])] += 1
        for i in range(order, len(test)):
            c = tuple(test[i - order:i])
            x = test[i]
            p = (pair.get((c, x), 0) + alpha) / (ctx.get(c, 0) + alpha * V)
            total_bits += -math.log2(p)
            total_n += 1
    return total_bits / total_n

# ---------------------------------------------------------------- words
def word_stats(tokens):
    n = len(tokens)
    c = collections.Counter(tokens)
    types = len(c)
    hapax_types = sum(1 for v in c.values() if v == 1)
    hapax_tokens = sum(v for v in c.values() if v == 1)
    lengths = [len(t) for t in tokens]
    mu = sum(lengths) / n
    sd = (sum((x - mu) ** 2 for x in lengths) / n) ** 0.5
    return dict(tokens=n, types=types, ttr=types / n,
                hapax_types=hapax_types, hapax_type_share=hapax_types / types,
                hapax_token_share=hapax_tokens / n,
                len_mean=mu, len_sd=sd,
                len_hist={k: v / n for k, v in sorted(collections.Counter(lengths).items())},
                top20=c.most_common(20),
                top1_share=c.most_common(1)[0][1] / n)

def zipf_fit(tokens, kmax=1000):
    c = collections.Counter(tokens)
    freqs = sorted(c.values(), reverse=True)[:kmax]
    xs = [math.log10(i + 1) for i in range(len(freqs))]
    ys = [math.log10(f) for f in freqs]
    m = len(xs)
    mx, my = sum(xs) / m, sum(ys) / m
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0:
        return dict(slope=float('nan'), intercept=0.0, r2=float('nan'), k=len(freqs))
    slope = sxy / sxx
    inter = my - slope * mx
    ss_res = sum((y - (inter + slope * x)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    return dict(slope=slope, intercept=inter, r2=1 - ss_res / ss_tot, k=len(freqs))

def heaps_fit(tokens, points=40):
    """Heaps' law: types ~ K * tokens^beta. Fit beta by log-log regression on prefixes."""
    xs, ys, seen, n = [], [], set(), 0
    step = max(1, len(tokens) // points)
    for i, t in enumerate(tokens):
        seen.add(t)
        if (i + 1) % step == 0:
            xs.append(math.log10(i + 1)); ys.append(math.log10(len(seen)))
    m = len(xs)
    mx, my = sum(xs) / m, sum(ys) / m
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    beta = sxy / sxx
    return dict(beta=beta, K=10 ** (my - beta * mx))

def repeat_at_distance(seq, dmax=30):
    n = len(seq)
    return {d: sum(1 for i in range(n - d) if seq[i] == seq[i + d]) / (n - d)
            for d in range(1, min(dmax, n - 1) + 1)}

def ngram_repetition(seq, n):
    c = collections.Counter(tuple(seq[i:i + n]) for i in range(len(seq) - n + 1))
    total = sum(c.values())
    rep = [v for v in c.values() if v > 1]
    return dict(n=n, types=len(c), repeated_types=len(rep),
                repeated_type_share=len(rep) / len(c),
                covered_share=sum(rep) / total,
                top=c.most_common(5))

def jsd(p_tokens, q_tokens, kmax=None):
    """Jensen-Shannon divergence (bits) between two symbol distributions."""
    cp, cq = collections.Counter(p_tokens), collections.Counter(q_tokens)
    if kmax:
        cp = collections.Counter(dict(cp.most_common(kmax)))
        cq = collections.Counter(dict(cq.most_common(kmax)))
    keys = set(cp) | set(cq)
    np_, nq = sum(cp.values()), sum(cq.values())
    d = 0.0
    for k in keys:
        p = cp.get(k, 0) / np_
        q = cq.get(k, 0) / nq
        m = (p + q) / 2
        if p: d += 0.5 * p * math.log2(p / m)
        if q: d += 0.5 * q * math.log2(q / m)
    return d

def sample(tokens, n, seed):
    rng = random.Random(seed)
    if len(tokens) <= n:
        return list(tokens)
    # contiguous window: keeps text structure intact (random token draws would
    # destroy the sequence structure the entropy measures depend on)
    start = rng.randrange(0, len(tokens) - n)
    return tokens[start:start + n]

def mean_sd(xs):
    m = sum(xs) / len(xs)
    return m, (sum((x - m) ** 2 for x in xs) / len(xs)) ** 0.5

# ---------------------------------------------------------------- null models
def shuffle(seq, seed):
    out = list(seq); random.Random(seed).shuffle(out); return out

def markov_sample(seq, order, seed, n=None):
    """Generate a sequence from the empirical order-`order` model of `seq`."""
    rng = random.Random(seed)
    n = n or len(seq)
    table = collections.defaultdict(list)
    for i in range(len(seq) - order):
        table[tuple(seq[i:i + order])].append(seq[i + order])
    keys = list(table)
    out = list(rng.choice(keys))
    while len(out) < n:
        c = tuple(out[-order:])
        nxt = table.get(c)
        out.append(rng.choice(nxt) if nxt else rng.choice(seq))
    return out[:n]

# ---------------------------------------------------------------- multi-order heldout
def heldout_multi(seq, orders=(0, 1, 2, 3), alpha=0.25, folds=3):
    """One pass per fold; returns {order: bits/symbol}. Counts are built with
    C-level zip/Counter, scoring is a Python loop."""
    n = len(seq)
    V = len(set(seq))
    bounds = [round(i * n / folds) for i in range(folds + 1)]
    bits = {o: 0.0 for o in orders}
    counts = {o: 0 for o in orders}
    for f in range(folds):
        lo, hi = bounds[f], bounds[f + 1]
        train = seq[:lo] + seq[hi:]
        test = seq[lo:hi]
        for o in orders:
            if o == 0:
                ctx_total = len(train)
                pair = collections.Counter(train)
            else:
                m = len(train) - o
                ctx = collections.Counter(zip(*[train[j:m + j] for j in range(o)]))
                pair = collections.Counter(zip(*[train[j:m + j] for j in range(o + 1)]))
            for i in range(o, len(test)):
                c = tuple(test[i - o:i]) if o else ()
                p = (pair.get(c + (test[i],) if o else test[i], 0) + alpha) / \
                    ((ctx[c] if o else ctx_total) + alpha * V)
                bits[o] += -math.log2(p)
                counts[o] += 1
    return {o: bits[o] / counts[o] for o in orders}

def jsd_rest(p_tokens, q_tokens, kmax=1000):
    """JSD with a REST bucket so truncating the vocabulary does not lose mass."""
    cp, cq = collections.Counter(p_tokens), collections.Counter(q_tokens)
    keep = set(x for x, _ in cp.most_common(kmax)) | set(x for x, _ in cq.most_common(kmax))
    np_, nq = sum(cp.values()), sum(cq.values())
    dp, dq = collections.Counter(), collections.Counter()
    for k, v in cp.items():
        dp[k if k in keep else 'REST'] += v
    for k, v in cq.items():
        dq[k if k in keep else 'REST'] += v
    d = 0.0
    for k in set(dp) | set(dq):
        p, q = dp.get(k, 0) / np_, dq.get(k, 0) / nq
        m = (p + q) / 2
        if p: d += 0.5 * p * math.log2(p / m)
        if q: d += 0.5 * q * math.log2(q / m)
    return d
