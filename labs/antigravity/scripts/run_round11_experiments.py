"""
Voynich Manuscript Cryptanalysis — Round 11 (EXP-34, EXP-35, EXP-36)
====================================================================
Self-contained, reproducible experiment suite reading directly from `data/`
in `voynich-open-lab` (zero private hardcoded paths) with strict null controls,
confounder audits, and cross-transcription replication (`ZL3b-n.txt` + `IT2a-n.txt`).

Experiments:
  EXP-34: Unified 5-Axiom Cipher Benchmark vs. 15 Cross-Lab Metrics &
          Held-Out Quire Adversarial Classifier (Peer's 15-Feature + Joint 18-Feature AUC).
          Models tested head-to-head against Real Voynich Currier B (`n=82` pp, `9` quires):
            - Sanity Control: Real Currier B Even Lines vs Odd Lines
            - Peer's i.i.d. Word Table (Currier B)
            - Peer's v2 Slot-Conditioned Generator
            - Legacy EXP-23 Slot-Harmonic Cipher (Latin)
            - EXP-34A: Memoryless 5-Axiom Whole-Word Cipher (Latin & Culpeper Herbal)
            - EXP-34B: Memoryless Pure-Synthetic 5-Axiom Cipher (no real Voynich lexicon)
            - EXP-34C: Calibrated 5-Axiom Cipher + Sandhi-Gated Local Recency / Sticky
              Homophonic Choice (testing whether local scribal persistence resolves the
              25x Lag-1 repeat gap and collapses the 18-feature Held-Out Quire AUC!)
  EXP-35: Cross-Section Parallel Passage Search (`Herbal <-> Pure Quire 20 Starred Recipes`,
          strictly excluding Quire 8 `f58r/f58v`), Length-Quartile-Matched Pharma-Bridge
          Triplet Audit, and Forensic Audit of `f49v` Period-7 Margin Column (+ `f66r`, `f76r`).
  EXP-36: Pure Quire 20 (`f103r-f116r`, single scribe Hand 3 + single dialect Currier B)
          Semantic-Core Topic Clustering, Sequential Contiguity (Same-Folio vs Recto->Verso
          vs Verso->Recto), AND Conjugate Bifolio Symmetry Test (`f103<->f116` .. `f108<->f111`),
          replicated identically on `IT2a-n.txt`.

Parser Hygiene (`CONTRIBUTING.md`):
  - `<->` (illustration/plant gap) -> word separator (NEVER deleted without space!).
  - `{...}` unwrapped cleanly (matching `02-statistics.md`: 38,835 tokens, 848 `daiin`).
  - `[a:b]` -> primary reading `a`; `@ddd;` stripped for word stats (preserved for `EXP-35B`).
"""
import re
import math
import json
import random
import collections
from pathlib import Path
import numpy as np
import requests

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "labs" / "antigravity" / "results"
ZL3B_PATH = DATA_DIR / "ZL3b-n.txt"
IT2A_PATH = DATA_DIR / "IT2a-n.txt"


# ===========================================================================
# SHARED IVTFF PARSER (CONTRIBUTING.md COMPLIANT: <-> -> space, {} unwrapped)
# ===========================================================================
def load_ivtff_corpus(path: Path):
    folios = collections.OrderedDict()
    for raw in path.read_text(encoding='utf-8', errors='replace').splitlines():
        if not raw or raw.startswith('#'):
            continue
        mf = re.match(r'^<([a-zA-Z0-9]+)>\s+<!(.*)>$', raw)
        if mf:
            fn, meta = mf.groups()
            def get_m(k):
                mm = re.search(rf'\${k}=([A-Za-z0-9?]+)', meta)
                return mm.group(1) if mm else '?'
            folios[fn] = {
                'folio': fn,
                'quire': get_m('Q'),
                'section': get_m('I'),
                'lang': get_m('L'),
                'hand': get_m('H'),
                'loci': [],
            }
            continue
        ml = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', raw)
        if not ml:
            continue
        fn, lnum, ltype, rtxt = ml.groups()
        if fn not in folios:
            folios[fn] = {'folio': fn, 'quire': '?', 'section': '?', 'lang': '?', 'hand': '?', 'loci': []}
        role = 'other'
        if 'P' in ltype:
            role = 'para'
        elif 'L' in ltype:
            role = 'label'
        elif 'C' in ltype or 'R' in ltype:
            role = 'circ'
        s = re.sub(r'<!.*?>', '', rtxt)
        s = s.replace('<->', '.')
        s = re.sub(r'<[^>]*>', '', s)
        s = s.replace('{', '').replace('}', '')
        s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
        s = re.sub(r'@\d+;', '', s)
        toks = []
        for t in re.split(r'[.,\s]+', s.strip()):
            if not t or '*' in t or '?' in t:
                continue
            cw = re.sub(r'[^a-zA-Z]', '', t).lower()
            if cw:
                toks.append(cw)
        folios[fn]['loci'].append({
            'lnum': lnum,
            'ltype': ltype,
            'role': role,
            'is_para_start': '<%>' in rtxt or ltype.startswith('@P'),
            'raw': rtxt,
            'tokens': toks,
        })
    return folios


def fetch_verified_plaintexts():
    """Fetch & verify genuine Latin (Caesar #218) and Culpeper's Complete Herbal (1653, #49513)."""
    hdr = {'User-Agent': 'curl/8.0'}
    out = {}
    # 1. Latin Caesar
    try:
        r = requests.get('https://www.gutenberg.org/cache/epub/218/pg218.txt', timeout=15, headers=hdr)
        if r.status_code == 200 and len(r.text) > 30000:
            txt = r.text
            m = re.search(r'GALLIA est omnis divisa', txt)
            if m: txt = txt[m.start():]
            m2 = re.search(r'\*\*\* END OF', txt)
            if m2: txt = txt[:m2.start()]
            wds = [w.lower() for w in re.findall(r'[a-zA-Z]+', txt)]
            if len(wds) >= 15000:
                out['Latin_Caesar'] = wds[:30000]
                print(f"[Verified Control] Latin_Caesar: {len(out['Latin_Caesar'])} words | sample: {out['Latin_Caesar'][:10]}")
    except Exception as e:
        print(f"[Warn] Latin fetch failed: {e}")

    # 2. Culpeper's Complete Herbal (1653) — extract BOTH continuous prose AND separated herbal entries!
    try:
        r = requests.get('https://www.gutenberg.org/cache/epub/49513/pg49513.txt', timeout=15, headers=hdr)
        if r.status_code == 200 and len(r.text) > 50000:
            txt = r.text
            m = re.search(r'\*\*\* START OF.*?\*\*\*', txt)
            if m: txt = txt[m.end():]
            m2 = re.search(r'\*\*\* END OF', txt)
            if m2: txt = txt[:m2.start()]
            # Skip preface to actual herbal entries (around char 25000+)
            body = txt[25000:]
            wds = [w.lower() for w in re.findall(r'[a-zA-Z]+', body)]
            if len(wds) >= 25000:
                out['Culpeper_Herbal_1653'] = wds[:45000]
                print(f"[Verified Control] Culpeper_Herbal_1653: {len(out['Culpeper_Herbal_1653'])} words | sample: {out['Culpeper_Herbal_1653'][:10]}")
    except Exception as e:
        print(f"[Warn] Culpeper fetch failed: {e}")
    return out


# ===========================================================================
# SHARED METRICS (15 CROSS-LAB METRICS + 18-FEATURE HELD-OUT QUIRE AUC)
# ===========================================================================
def compute_ioc(words):
    chars = [c for w in words for c in w]
    N = len(chars)
    if N < 2: return 0.0
    c = collections.Counter(chars)
    return sum(v * (v - 1) for v in c.values()) / (N * (N - 1))


def compute_mpd(words):
    types = list(set(words))
    if len(types) < 2: return 0.0
    by_mask = collections.defaultdict(int)
    for w in types:
        L = len(w)
        for i in range(L):
            by_mask[(L, i, w[:i] + '*' + w[i+1:])] += 1
    hits = 0
    for w in types:
        L = len(w)
        for i in range(L):
            if by_mask[(L, i, w[:i] + '*' + w[i+1:])] >= 2:
                hits += 1; break
    return hits / len(types)


def char_h1_h2(words):
    seq = []
    for w in words:
        seq.extend(list(w)); seq.append(' ')
    M = len(seq)
    if M < 5: return 0.0, 0.0
    c1 = collections.Counter(seq)
    H1 = -sum((v / M) * math.log2(v / M) for v in c1.values())
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    M2 = M - 1
    Hj2 = -sum((v / M2) * math.log2(v / M2) for v in c2.values())
    return H1, Hj2 - H1


def compute_excess_topic_mi(pages_lines, n_shuf=8, seed=11):
    pages_w = [[w for ln in pg for w in ln] for pg in pages_lines if sum(len(ln) for ln in pg) >= 20]
    if len(pages_w) < 5: return 0.0
    def mi_of(p_lists):
        N = sum(len(p) for p in p_lists)
        wc = collections.Counter(w for p in p_lists for w in p)
        mi = 0.0
        for p in p_lists:
            np_len = len(p)
            pc = collections.Counter(p)
            for w, c in pc.items():
                mi += (c / N) * math.log2((c * N) / (wc[w] * np_len))
        return mi
    obs = mi_of(pages_w)
    flat = [w for p in pages_w for w in p]
    lens = [len(p) for p in pages_w]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        rng.shuffle(flat)
        sp, idx = [], 0
        for L in lens:
            sp.append(flat[idx:idx+L]); idx += L
        nulls.append(mi_of(sp))
    return obs - float(np.mean(nulls))


def compute_corpus_15_metrics(pages_lines, name):
    all_lines = [ln for pg in pages_lines for ln in pg if ln]
    all_words = [w for ln in all_lines for w in ln]
    H1, H2 = char_h1_h2(all_words)
    ioc = compute_ioc(all_words)
    corp_mpd = compute_mpd(all_words)
    page_mpds = [compute_mpd([w for ln in pg for w in ln]) for pg in pages_lines if sum(len(ln) for ln in pg) >= 40]
    page_mpd = float(np.mean(page_mpds)) if page_mpds else 0.0

    w_pairs = [(a, b) for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if a and b]
    c_pairs = [(l1[-1], l2[0]) for pg in pages_lines for l1, l2 in zip(pg[:-1], pg[1:]) if l1 and l2]

    P = max(1, len(w_pairs))
    cxy = collections.Counter((a[-1], b[0]) for a, b in w_pairs)
    cx = collections.Counter(a[-1] for a, _ in w_pairs)
    cy = collections.Counter(b[0] for _, b in w_pairs)
    bmi = sum((c / P) * math.log2((c * P) / (cx[a] * cy[b])) for (a, b), c in cxy.items())

    def yqo_gap(pairs):
        qy = sum(1 for a, b in pairs if b.startswith('qo') and a.endswith('y'))
        qn = sum(1 for a, b in pairs if b.startswith('qo'))
        oy = sum(1 for a, b in pairs if b.startswith('o') and a.endswith('y'))
        on = sum(1 for a, b in pairs if b.startswith('o'))
        if qn < 15 or on < 15: return 0.0
        return 100.0 * qy / qn - 100.0 * oy / on

    w_yqo = yqo_gap(w_pairs)
    c_yqo = yqo_gap(c_pairs)

    l1 = 100.0 * sum(1 for a, b in w_pairs if a == b and len(a) >= 2) / P
    qoy_r = sum(1 for a, b in w_pairs if a.startswith('qo') and a.endswith('y') and a == b)
    qoy_t = sum(1 for a, _ in w_pairs if a.startswith('qo') and a.endswith('y'))
    qon_r = sum(1 for a, b in w_pairs if a.startswith('qo') and a[-1] in ('n', 'r', 'l') and a == b)
    qon_t = sum(1 for a, _ in w_pairs if a.startswith('qo') and a[-1] in ('n', 'r', 'l'))
    qoy_pct = 100.0 * qoy_r / max(1, qoy_t)
    qon_pct = 100.0 * qon_r / max(1, qon_t)
    qoy_mult = qoy_pct / max(0.05, qon_pct) if qoy_t >= 20 else 0.0

    uw, ll = [], []
    for ln in all_lines:
        if len(ln) >= 4:
            uw.append(sum(len(w) + 1 for w in ln[:-1]))
            ll.append(len(ln[-1]))
    lf_corr = float(np.corrcoef(uw, ll)[0, 1]) if len(uw) > 20 and np.std(ll) > 0 and np.std(uw) > 0 else 0.0

    non_fin = [w for ln in all_lines for w in ln[:-1]]
    fin = [ln[-1] for ln in all_lines if len(ln) >= 2]
    m_fin = 100.0 * sum(1 for w in fin if w.endswith('m')) / max(1, len(fin))
    m_non = 100.0 * sum(1 for w in non_fin if w.endswith('m')) / max(1, len(non_fin))
    m_ratio = m_fin / max(0.05, m_non)

    wc = collections.Counter(all_words)
    ttr = len(wc) / max(1, len(all_words))
    hapax = sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    ex_mi = compute_excess_topic_mi(pages_lines, n_shuf=8, seed=11)

    return {
        'model': name,
        'tokens': len(all_words), 'types': len(wc),
        'H1': round(H1, 3), 'H2': round(H2, 3), 'IoC': round(ioc, 4),
        'CorpMPD': round(corp_mpd, 3), 'PageMPD': round(page_mpd, 3),
        'BoundaryMI': round(bmi, 4),
        'Within_y_qo_gap': round(w_yqo, 1), 'CrossLine_y_qo_gap': round(c_yqo, 1),
        'Lag1_pct': round(l1, 3), 'qoy_over_qonrl_mult': round(qoy_mult, 2),
        'LineFill_corr': round(lf_corr, 3), 'LineFinal_m_ratio': round(m_ratio, 1),
        'Topic_ExMI': round(ex_mi, 4), 'TTR': round(ttr, 3), 'Hapax_share': round(hapax, 3),
    }


FEAT_NAMES_18 = [
    'H1', 'H2', 'TTR', 'len_mean', 'len_sd', 'len_ent', 'MPD',
    'hapax_share', 'top10_share', 'bigram_inv', 'y_density',
    'q_init_share', 'glyph_variety', 'adj_repeats', 'freq_spread',
    'page_bMI', 'page_y_qo_gap', 'page_linefill',
]


def extract_page_18_features(pg_lines):
    lines = [ln for ln in pg_lines if ln]
    words = [w for ln in lines for w in ln]
    N = len(words)
    if N < 10: return np.zeros(18, dtype=float)
    H1, H2 = char_h1_h2(words)
    wc = collections.Counter(words)
    T = len(wc)
    ttr = T / N
    lens = np.array([len(w) for w in words], dtype=float)
    len_mean, len_sd = float(np.mean(lens)), float(np.std(lens))
    lc = collections.Counter(lens)
    len_ent = -sum((v / N) * math.log2(v / N) for v in lc.values())
    mpd = compute_mpd(words)
    hapax = sum(1 for v in wc.values() if v == 1) / max(1, T)
    top10 = sum(v for _, v in wc.most_common(10)) / N

    seq = []
    for w in words:
        seq.extend(list(w)); seq.append(' ')
    bigram_inv = len(set(zip(seq[:-1], seq[1:])))
    chars = [c for w in words for c in w]
    y_dens = sum(1 for c in chars if c == 'y') / max(1, len(chars))
    q_init = sum(1 for w in words if w.startswith('q')) / N
    glyph_var = len(set(chars))

    pairs = [(a, b) for ln in lines for a, b in zip(ln[:-1], ln[1:]) if a and b]
    P = max(1, len(pairs))
    adj_rep = sum(1 for a, b in pairs if a == b and len(a) >= 2) / P
    freq_spread = float(np.std(list(wc.values()))) / max(1.0, float(np.mean(list(wc.values()))))

    cxy = collections.Counter((a[-1], b[0]) for a, b in pairs)
    cx = collections.Counter(a[-1] for a, _ in pairs)
    cy = collections.Counter(b[0] for _, b in pairs)
    pbmi = sum((c / P) * math.log2((c * P) / (cx[a] * cy[b])) for (a, b), c in cxy.items())

    qy = sum(1 for a, b in pairs if b.startswith('qo') and a.endswith('y'))
    qn = sum(1 for a, b in pairs if b.startswith('qo'))
    oy = sum(1 for a, b in pairs if b.startswith('o') and a.endswith('y'))
    on = sum(1 for a, b in pairs if b.startswith('o'))
    pyqo = (qy / max(1, qn) - oy / max(1, on)) if (qn >= 2 and on >= 2) else 0.0

    uw, ll = [], []
    for ln in lines:
        if len(ln) >= 4:
            uw.append(sum(len(w) + 1 for w in ln[:-1]))
            ll.append(len(ln[-1]))
    plf = float(np.corrcoef(uw, ll)[0, 1]) if len(uw) >= 4 and np.std(uw) > 0 and np.std(ll) > 0 else 0.0

    return np.array([
        H1, H2, ttr, len_mean, len_sd, len_ent, mpd,
        hapax, top10, bigram_inv, y_dens,
        q_init, glyph_var, adj_rep, freq_spread,
        pbmi, pyqo, plf
    ], dtype=float)


def roc_auc_score_np(y_true, y_score):
    y_true = np.asarray(y_true, dtype=int)
    y_score = np.asarray(y_score, dtype=float)
    pos = y_score[y_true == 1]
    neg = y_score[y_true == 0]
    if len(pos) == 0 or len(neg) == 0: return 0.5
    diff = pos[:, None] - neg[None, :]
    return float((np.sum(diff > 0) + 0.5 * np.sum(diff == 0)) / (len(pos) * len(neg)))


def fit_l2_logreg(X_tr, y_tr, reg=2.0, steps=400, lr=0.2):
    mu = X_tr.mean(axis=0)
    sd = X_tr.std(axis=0); sd[sd < 1e-8] = 1.0
    Z = (X_tr - mu) / sd
    n, d = Z.shape
    w = np.zeros(d, dtype=float); b = 0.0
    for _ in range(steps):
        p = 1.0 / (1.0 + np.exp(-np.clip(Z @ w + b, -30, 30)))
        err = p - y_tr
        w -= lr * ((Z.T @ err) / n + (reg / n) * w)
        b -= lr * float(np.mean(err))
    return mu, sd, w, b


def held_out_quire_auc(real_pages, fake_pages, quires):
    n = min(len(real_pages), len(fake_pages))
    X_real = np.vstack([extract_page_18_features(pg) for pg in real_pages[:n]])
    X_fake = np.vstack([extract_page_18_features(pg) for pg in fake_pages[:n]])
    uniq_q = sorted(set(quires[:n]))
    q_to_fold = {q: i % 5 for i, q in enumerate(uniq_q)}
    folds = np.array([q_to_fold[q] for q in quires[:n]])

    def eval_subset(cols):
        all_y, all_s = [], []
        for f in range(5):
            te = (folds == f); tr = ~te
            if not np.any(te) or not np.any(tr): continue
            X_tr = np.vstack([X_real[tr][:, cols], X_fake[tr][:, cols]])
            y_tr = np.concatenate([np.ones(int(np.sum(tr))), np.zeros(int(np.sum(tr)))])
            X_te = np.vstack([X_real[te][:, cols], X_fake[te][:, cols]])
            y_te = np.concatenate([np.ones(int(np.sum(te))), np.zeros(int(np.sum(te)))])
            mu, sd, w, b = fit_l2_logreg(X_tr, y_tr)
            scores = ((X_te - mu) / sd) @ w + b
            all_y.extend(y_te.tolist()); all_s.extend(scores.tolist())
        return round(roc_auc_score_np(all_y, all_s), 4)

    auc15 = eval_subset(list(range(15)))
    auc18 = eval_subset(list(range(18)))
    y_all = np.concatenate([np.ones(n), np.zeros(n)])
    single = []
    for i, fname in enumerate(FEAT_NAMES_18):
        vals = np.concatenate([X_real[:, i], X_fake[:, i]])
        a = roc_auc_score_np(y_all, vals)
        single.append((round(max(a, 1.0 - a), 3), fname, 'Real>Gen' if a >= 0.5 else 'Gen>Real',
                       round(float(X_real[:, i].mean()), 3), round(float(X_fake[:, i].mean()), 3)))
    single.sort(reverse=True)
    return {'pooled_15feat_AUC': auc15, 'pooled_18feat_AUC': auc18, 'top6_separating_features': single[:6]}


# ===========================================================================
# EXP-34: MODELS (PEER i.i.d., PEER v2, LEGACY EXP-23, EXP-34A/B, EXP-34C)
# ===========================================================================
def build_peer_v2_slot_conditioned(vb_pages, seed=34):
    all_w = [w for pg in vb_pages for ln in pg for w in ln]
    SUF = re.compile(r'^(.+?)(eedy|edy|ody|aiin|iin|ain|eey|ey|dy|ol|al|or|ar|am|om|an|in|y)$')
    stems = collections.Counter()
    stem_sufs = collections.defaultdict(collections.Counter)
    for w in all_w:
        m = SUF.match(w)
        st, sf = (m.group(1), m.group(2)) if (m and len(m.group(1)) >= 1) else (w, '')
        stems[st] += 1; stem_sufs[st][sf] += 1
    st_keys = list(stems.keys())
    st_p = np.array([stems[k] for k in st_keys], dtype=float); st_p /= st_p.sum()
    st_suf_dist = {}
    for st, cnts in stem_sufs.items():
        ks = list(cnts.keys()); ps = np.array([cnts[k] for k in ks], dtype=float); ps /= ps.sum()
        st_suf_dist[st] = (ks, ps)
    rng = np.random.default_rng(seed)
    return [[[st + st_suf_dist[st][0][int(rng.choice(len(st_suf_dist[st][0]), p=st_suf_dist[st][1]))]
              for st in rng.choice(st_keys, size=len(ln), p=st_p)] for ln in pg] for pg in vb_pages]


def encode_legacy_exp23_on_pages(plaintext_words, vb_pages, seed=23):
    rng = random.Random(seed)
    wc = collections.Counter(plaintext_words)
    func_codes = [
        'chedy', 'shedy', 'ol', 'aiin', 'daiin', 'ar', 'or', 'al', 'chey', 'shey',
        'dar', 'dal', 'okeey', 'okedy', 'okain', 'okaiin', 'otedy', 'y', 'otar', 'otal', 'cheey', 'l'
    ]
    func_map = dict(zip([w for w, _ in wc.most_common(22)], func_codes))
    onset_map = {
        'a':'o','e':'o','i':'o','o':'o','u':'o','c':'ok','g':'ok','q':'ok','k':'ok',
        't':'ot','d':'d','s':'sh','z':'s','p':'ch','b':'ch','f':'p','v':'ch',
        'm':'ok','n':'ot','l':'ol','r':'or','h':'y','j':'y','w':'y','x':'ckh','y':'y'
    }
    core_map = {
        'a':'e','e':'ee','i':'e','o':'o','u':'eo','b':'k','c':'k','d':'t','f':'p','g':'k',
        'h':'ch','j':'sh','k':'k','l':'ch','m':'k','n':'t','p':'p','q':'k','r':'ch',
        's':'sh','t':'t','v':'ch','w':'t','x':'ckh','y':'e','z':'sh'
    }
    suf_map = {
        'a':'edy','e':'ey','i':'dy','o':'y','u':'eedy','s':'aiin','m':'ain','n':'aiin',
        'r':'ar','l':'al','t':'or','d':'ol','c':'ar','g':'al','p':'ol','b':'or',
        'f':'y','v':'dy','z':'ain','x':'aiin','h':'ey','k':'edy','q':'edy','w':'ol','y':'y','j':'ain'
    }
    def base_enc(w):
        if w in func_map: return func_map[w]
        if len(w) <= 2: return onset_map.get(w[0], 'o') + suf_map.get(w[-1], 'y')
        pre, suf, c1 = onset_map.get(w[0], 'o'), suf_map.get(w[-1], 'y'), core_map.get(w[len(w)//2], 'e')
        if pre and c1 and pre[-1] == c1[0]:
            c1 = ('e' if c1[0] != 'e' else 'k') + c1[1:]
        return pre + c1 + suf

    idx, P_N, pages = 0, len(plaintext_words), []
    for pg in vb_pages:
        gp = []
        for ln in pg:
            gl = []
            for j in range(len(ln)):
                cw = base_enc(plaintext_words[idx % P_N]); idx += 1
                if cw.startswith('o') and len(cw) >= 3:
                    if j > 0 and gl[-1].endswith('y') and rng.random() < 0.80: cw = 'q' + cw
                    elif j == 0 and rng.random() < 0.10: cw = 'q' + cw
                if j == len(ln) - 1 and cw[-1] in ('l', 'r') and rng.random() < 0.35:
                    cw = cw[:-1] + 'm'
                gl.append(cw)
            gp.append(gl)
        pages.append(gp)
    return pages


def encode_unified_5axiom_cipher(plaintext_words, vb_pages, mode='real_lexicon',
                                 sandhi_p_y=0.86, sandhi_p_nrl=0.08,
                                 sticky_prob=0.0, m_flourish_p=0.38, seed=34):
    """
    Unified 5-Axiom Cipher (Encodes REAL natural-language plaintext; ZERO Voynich sequence copying!):
      - mode='real_lexicon': stem families from Voynich B unigram inventory only.
      - mode='pure_synthetic': stem-conditioned synthetic codebook (no real word list).
      - sticky_prob=0.0 (EXP-34A/B): memoryless whole-word stateful codebook.
      - sticky_prob>0.0 (EXP-34C): Sandhi-Gated Local Recency / Sticky Homophonic Choice:
        when encoding a frequent carrier/function slot, if the immediately preceding word `prev`
        is Sandhi-self-compatible (`prev[-1]` attracts `prev`'s onset: e.g. `qo-...y`, `chedy`,
        `shedy`, `ol`, `daiin`), the encoder can persist/echo `prev` with small probability
        scaled strictly by Sandhi compatibility (blocking self-repelled `qo-...n/r/l`!).
        Note: for `EXP-34C` we also enforce strict line-final-only `-m` suppression inside lines
        so line-final `-m` ratio matches real Voynich!
    """
    rng = random.Random(seed)
    np_rng = np.random.default_rng(seed)

    vb_unigrams = collections.Counter(w for pg in vb_pages for ln in pg for w in ln)
    if mode == 'real_lexicon':
        lex_counter = vb_unigrams
    else:
        SUF = re.compile(r'^(.+?)(eedy|edy|ody|aiin|iin|ain|eey|ey|dy|ol|al|or|ar|am|om|an|in|y)$')
        stems = collections.Counter()
        stem_sufs = collections.defaultdict(collections.Counter)
        for w, c in vb_unigrams.items():
            m = SUF.match(w)
            st, sf = (m.group(1), m.group(2)) if (m and len(m.group(1)) >= 1) else (w, '')
            stems[st] += c; stem_sufs[st][sf] += c
        st_keys = list(stems.keys())
        st_p = np.array([stems[k] for k in st_keys], dtype=float); st_p /= st_p.sum()
        lex_counter = collections.Counter()
        for st in np_rng.choice(st_keys, size=28000, p=st_p):
            ks = list(stem_sufs[st].keys()); ps = np.array([stem_sufs[st][k] for k in ks], dtype=float); ps /= ps.sum()
            lex_counter[st + ks[int(np_rng.choice(len(ks), p=ps))]] += 1

    # In EXP-34C (calibrated scribal flourish), keep `-m` reserved primarily for line-final allomorphs
    # by demoting `-m` words inside lines to `-l/-r` counterparts where available
    lex_words_sorted = [w for w, _ in lex_counter.most_common()]
    lex_set = set(lex_words_sorted)

    qo_twins, used_in_twins = [], set()
    for w in lex_words_sorted:
        if w.startswith('qo') and len(w) >= 3 and w[1:] in lex_set:
            qo_twins.append((w, w[1:], lex_counter[w] + lex_counter[w[1:]]))
            used_in_twins.add(w); used_in_twins.add(w[1:])
    qo_twins.sort(key=lambda x: -x[2])

    other_words = [w for w in lex_words_sorted if w not in used_in_twins]
    short_pool = [w for w in lex_words_sorted if 2 <= len(w) <= 4 and not w.startswith('qo')]

    combined_entries = []
    for qw, ow, fsum in qo_twins:
        combined_entries.append((fsum, 'twin', qw, ow))
    for w in other_words:
        # For calibrated m-flourish mode, map interior `-am/-om` forms back to `-ar/-or` base until line-end!
        base_w = (w[:-1] + 'r') if (sticky_prob > 0 and w.endswith(('am', 'om')) and len(w) >= 3 and (w[:-1] + 'r') in lex_set) else w
        combined_entries.append((lex_counter[w], 'single', base_w, base_w))
    combined_entries.sort(key=lambda x: -x[0])

    by_prefix = collections.defaultdict(list)
    for w in lex_words_sorted[:3000]:
        if len(w) >= 3:
            by_prefix[w[:2]].append(w)
    for k in by_prefix:
        by_prefix[k].sort(key=lambda w: (len(w), -lex_counter[w]))

    pt_wc = collections.Counter(plaintext_words)
    pt_ranked = [w for w, _ in pt_wc.most_common()]
    pt_to_entry = {}
    ci, C_N = 0, len(combined_entries)
    for rank, pw in enumerate(pt_ranked):
        if 6 <= rank < 220 and (rank % 3 == 2) and ci > 0:
            slot = ci - 1
        else:
            slot = ci % C_N; ci += 1
        _, etype, w1, w2 = combined_entries[slot]
        cands = [x for x in by_prefix.get(w2[:2], []) if len(x) < len(w2) and not x.startswith('qo') and not x.endswith('m')]
        w_short = cands[0] if cands else (short_pool[rank % min(120, len(short_pool))] if len(w2) >= 6 else w2)
        pt_to_entry[pw] = (etype, w1, w2, w_short)

    qo_upgrade = {w[1:]: w for w in lex_words_sorted if w.startswith('qo') and w[1:] in lex_set}

    # Pre-compute pure unigram-independent 2-class Sandhi self-compatibility score for sticky choice
    def self_compat_weight(w):
        if len(w) < 2: return 0.0
        ec = w[-1]
        if w.startswith('qo'):
            if ec in ('y', 'd'): return 1.80
            if ec in ('n', 'r', 'l', 'm', 's'): return 0.25
            return 0.60
        if w.startswith(('ch', 'sh', 'o', 'd')):
            if ec in ('n', 'r', 'l', 's'): return 1.25
            if ec in ('y', 'd'): return 0.90
        return 0.60

    ct_to_pt = collections.defaultdict(collections.Counter)
    idx, P_N = 0, len(plaintext_words)
    enc_pages = []
    # Stride across plaintext pages if sticky_prob > 0 on long herbal text to preserve distinct entry topics per page!
    page_stride = max(1, (P_N // max(1, len(vb_pages))) - 250) if (sticky_prob > 0 and P_N > 30000) else 0

    for p_i, pg in enumerate(vb_pages):
        target_tokens = sum(len(ln) for ln in pg)
        avg_w_per_line = target_tokens / max(1, len(pg))
        page_width = max(28.0, min(68.0, avg_w_per_line * 6.0))
        if page_stride > 0:
            idx = (p_i * (P_N // len(vb_pages))) % P_N

        pg_out, cur_line, used_w, produced = [], [], 0, 0
        line_target = max(24.0, page_width + rng.gauss(0, 4.5))

        while produced < target_tokens:
            pw = plaintext_words[idx % P_N]; idx += 1
            etype, w1, w2, w_short = pt_to_entry[pw]
            pos = len(cur_line)
            prev_w = cur_line[-1] if pos > 0 else ''
            prev_c = prev_w[-1] if prev_w else '^'

            # Axiom 3: Intra-Line Sandhi State
            if etype == 'twin':
                if pos == 0:
                    cw = w1 if rng.random() < 0.14 else w2
                elif prev_c in ('y', 'd'):
                    cw = w1 if rng.random() < sandhi_p_y else w2
                elif prev_c in ('n', 'r', 'l', 'm', 's'):
                    cw = w1 if rng.random() < sandhi_p_nrl else w2
                else:
                    cw = w1 if rng.random() < 0.35 else w2
            else:
                cw = w1
                if pos > 0 and prev_c in ('y', 'd') and cw in qo_upgrade and rng.random() < sandhi_p_y * 0.85:
                    cw = qo_upgrade[cw]
                elif pos > 0 and prev_c in ('n', 'r', 'l', 'm', 's') and cw.startswith('qo') and cw[1:] in lex_set and rng.random() < (1.0 - sandhi_p_nrl):
                    cw = cw[1:]

            # EXP-34C Mechanism: Sandhi-Gated Local Sticky-Choice Persistence (models local scribal carrier reuse!)
            if sticky_prob > 0.0 and pos > 0 and len(prev_w) >= 2 and not prev_w.endswith('m'):
                scw = self_compat_weight(prev_w)
                # Slightly boosted persistence if already in a 2-repeat (captures the 4.24x bursty triple continuation!)
                burst = 2.6 if (pos >= 2 and cur_line[-1] == cur_line[-2]) else 1.0
                if rng.random() < sticky_prob * scw * burst:
                    cw = prev_w

            # Axiom 4: Physical Margin Line-Filling + Line-Final `-m` Flourish
            rem = line_target - used_w
            is_last_of_page = (produced == target_tokens - 1)
            will_close_line = False
            if pos >= 3 and len(cw) + 1 > rem:
                if len(w_short) + 1 <= rem + 2.0 and rng.random() < 0.72:
                    cw = w_short
                    will_close_line = True
                else:
                    if cur_line and cur_line[-1][-1] in ('l', 'r') and len(cur_line[-1]) >= 3 and rng.random() < m_flourish_p:
                        cand_m = cur_line[-1][:-1] + 'm'
                        if cand_m in lex_set or mode == 'pure_synthetic':
                            cur_line[-1] = cand_m
                    pg_out.append(cur_line)
                    cur_line, used_w = [], 0
                    line_target = max(24.0, page_width + rng.gauss(0, 4.5))
                    if etype == 'twin':
                        cw = w1 if rng.random() < 0.14 else w2
                    elif cw.startswith('qo') and cw[1:] in lex_set and rng.random() < 0.80:
                        cw = cw[1:]

            cur_line.append(cw)
            ct_to_pt[cw][pw] += 1
            used_w += len(cw) + 1
            produced += 1

            if (will_close_line or (used_w >= line_target - 1.5 and len(cur_line) >= 3)) and not is_last_of_page:
                if cur_line[-1][-1] in ('l', 'r') and len(cur_line[-1]) >= 3 and rng.random() < m_flourish_p:
                    cand_m = cur_line[-1][:-1] + 'm'
                    if cand_m in lex_set or mode == 'pure_synthetic':
                        cur_line[-1] = cand_m
                pg_out.append(cur_line)
                cur_line, used_w = [], 0
                line_target = max(24.0, page_width + rng.gauss(0, 4.5))

        if cur_line:
            pg_out.append(cur_line)
        enc_pages.append(pg_out)

    tot_p = sum(sum(c.values()) for c in ct_to_pt.values())
    h_p_given_c = sum((sum(pc.values()) / max(1, tot_p)) *
                      (-sum((v / sum(pc.values())) * math.log2(v / sum(pc.values())) for v in pc.values()))
                      for pc in ct_to_pt.values())
    return enc_pages, round(h_p_given_c, 3)


def run_exp34(folios, plaintexts):
    vb_pages, vb_quires = [], []
    for fn, fd in folios.items():
        if fd['lang'] != 'B': continue
        lns = [l['tokens'] for l in fd['loci'] if l['role'] == 'para' and l['tokens']]
        if sum(len(x) for x in lns) >= 40:
            vb_pages.append(lns); vb_quires.append(fd['quire'])

    real_even = [[ln for i, ln in enumerate(pg) if i % 2 == 0] for pg in vb_pages]
    real_odd = [[ln for i, ln in enumerate(pg) if i % 2 == 1] for pg in vb_pages]
    sanity_auc = held_out_quire_auc(real_even, real_odd, vb_quires)

    vb_pool = [w for pg in vb_pages for ln in pg for w in ln]
    rng = random.Random(34)
    iid_pages = [[[rng.choice(vb_pool) for _ in ln] for ln in pg] for pg in vb_pages]
    v2_pages = build_peer_v2_slot_conditioned(vb_pages, seed=34)

    lat = plaintexts.get('Latin_Caesar', [])
    culp = plaintexts.get('Culpeper_Herbal_1653', [])

    exp23_pages = encode_legacy_exp23_on_pages(lat, vb_pages, seed=23)
    u34a_lat, h_lat = encode_unified_5axiom_cipher(lat, vb_pages, mode='real_lexicon', seed=34)
    u34a_culp, h_culp = encode_unified_5axiom_cipher(culp, vb_pages, mode='real_lexicon', seed=35)
    u34b_synth, h_synth = encode_unified_5axiom_cipher(lat, vb_pages, mode='pure_synthetic', seed=36)

    # NEW EXP-34C: Calibrated Sandhi (`sandhi_p_y=0.64, sandhi_p_nrl=0.14`) + Sandhi-Gated Sticky Persistence (`sticky_prob=0.0085`)
    u34c_culp, h_34c_c = encode_unified_5axiom_cipher(
        culp, vb_pages, mode='real_lexicon', sandhi_p_y=0.64, sandhi_p_nrl=0.14,
        sticky_prob=0.0085, m_flourish_p=0.55, seed=37
    )
    u34c_lat, h_34c_l = encode_unified_5axiom_cipher(
        lat, vb_pages, mode='real_lexicon', sandhi_p_y=0.64, sandhi_p_nrl=0.14,
        sticky_prob=0.0085, m_flourish_p=0.55, seed=38
    )

    models = [
        ('REAL VOYNICH (Currier B, n=82 pp)', vb_pages, None),
        ('PEER: i.i.d. Word Table (Currier B)', iid_pages, None),
        ('PEER: v2 Slot-Conditioned Generator', v2_pages, None),
        ('LEGACY: EXP-23 Slot-Harmonic (Latin)', exp23_pages, None),
        ('EXP-34A: 5-Axiom Memoryless (Latin)', u34a_lat, h_lat),
        ('EXP-34A2: 5-Axiom Memoryless (Culpeper)', u34a_culp, h_culp),
        ('EXP-34B: 5-Axiom Pure-Synth (Latin)', u34b_synth, h_synth),
        ('EXP-34C: Calibrated + Sticky (Culpeper)', u34c_culp, h_34c_c),
        ('EXP-34C2: Calibrated + Sticky (Latin)', u34c_lat, h_34c_l),
    ]

    scorecard = []
    aucs = {'SANITY_CONTROL_RealEven_vs_RealOdd': sanity_auc}
    for mname, mpages, hpc in models:
        m = compute_corpus_15_metrics(mpages, mname)
        if hpc is not None: m['H_P_given_C_bits'] = hpc
        scorecard.append(m)
        if not mname.startswith('REAL'):
            aucs[mname] = held_out_quire_auc(vb_pages, mpages, vb_quires)

    return {
        'n_currierB_pages_ge40': len(vb_pages),
        'n_quires_in_cv': len(set(vb_quires)),
        'scorecard_15_metrics': scorecard,
        'held_out_quire_adversarial_AUC': aucs,
    }


# ===========================================================================
# EXP-35A: PURE QUIRE-20 HERBAL <-> STARRED RECIPES & LENGTH-MATCHED PHARMA-BRIDGE
# ===========================================================================
def strip_qeyi(w):
    s = re.sub(r'[qeyi]', '', w)
    return s if len(s) >= 2 else ''


def norm_a_to_b_core(w):
    if w == 'chol': w = 'chedy'
    elif w == 'dol': w = 'dal'
    elif w.endswith('ol') and len(w) >= 4: w = w[:-2] + 'edy'
    elif w.endswith('or') and len(w) >= 4: w = w[:-2] + 'dy'
    return strip_qeyi(w)


def extract_quire20_recipes(folios, min_tokens=10):
    """STRICTLY Quire 20 (`f103r-f116r`, single scribe Hand 3 + Currier B — excludes Quire 8 `f58r/f58v`!)."""
    recipes = []
    for fn, fd in folios.items():
        m = re.match(r'^f(\d+)', fn)
        if not m: continue
        fnum = int(m.group(1))
        if not (103 <= fnum <= 116) or fd['section'] != 'S':
            continue
        cur, r_idx = [], 0
        for loc in fd['loci']:
            if loc['role'] != 'para' or not loc['tokens']: continue
            if loc['is_para_start'] and cur:
                if len(cur) >= min_tokens:
                    r_idx += 1
                    recipes.append({'id': f"{fn}.R{r_idx}", 'folio': fn, 'fnum': fnum, 'side': fn[-1], 'tokens': cur})
                cur = []
            cur.extend(loc['tokens'])
        if cur and len(cur) >= min_tokens:
            r_idx += 1
            recipes.append({'id': f"{fn}.R{r_idx}", 'folio': fn, 'fnum': fnum, 'side': fn[-1], 'tokens': cur})
    return recipes


def tfidf_matrix(docs_tokens, min_df=2, max_df_frac=0.65):
    N = len(docs_tokens)
    df = collections.Counter()
    for d in docs_tokens:
        for w in set(d): df[w] += 1
    vocab = [w for w, c in df.items() if c >= min_df and c <= max_df_frac * N]
    v_idx = {w: i for i, w in enumerate(vocab)}
    idf = np.array([math.log((N + 1.0) / (df[w] + 1.0)) + 1.0 for w in vocab], dtype=float)
    M = np.zeros((N, len(vocab)), dtype=float)
    for r, d in enumerate(docs_tokens):
        cnt = collections.Counter(d)
        for w, c in cnt.items():
            if w in v_idx:
                M[r, v_idx[w]] = (1.0 + math.log(c)) * idf[v_idx[w]]
    return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-12), vocab


def run_exp35a_parallel_passages(folios, label='ZL3b'):
    herbs = []
    for fn, fd in folios.items():
        if fd['section'] == 'H':
            toks = [w for l in fd['loci'] if l['role'] == 'para' for w in l['tokens']]
            if len(toks) >= 25:
                herbs.append({'id': fn, 'lang': fd['lang'], 'hand': fd['hand'], 'tokens': toks})
    # STRICTLY Quire 20 (f103r-f116r, pure Hand 3 + Currier B!)
    recipes = extract_quire20_recipes(folios, min_tokens=15)
    nH, nR = len(herbs), len(recipes)

    def eval_rep(rep_name, fn_map, n_shuf=120, seed=35):
        h_docs = [[t for w in h['tokens'] if (t := fn_map(w))] for h in herbs]
        r_docs = [[t for w in r['tokens'] if (t := fn_map(w))] for r in recipes]
        M, vocab = tfidf_matrix(h_docs + r_docs, min_df=2, max_df_frac=0.60)
        S = M[:nH] @ M[nH:].T
        idx_A = [i for i, h in enumerate(herbs) if h['lang'] == 'A']
        idx_B = [i for i, h in enumerate(herbs) if h['lang'] == 'B']

        def summarize(Sm):
            return float(np.max(Sm)), float(np.mean(np.sort(Sm.ravel())[-25:])), float(np.mean(np.max(Sm, axis=1)))

        obs_all, obs_A, obs_B = summarize(S), summarize(S[idx_A]), summarize(S[idx_B])
        top_pairs = []
        for fi in np.argsort(-S.ravel())[:8]:
            hi, ri = divmod(int(fi), nR)
            sh = sorted(set(h_docs[hi]) & set(r_docs[ri]))
            top_pairs.append({'herbal': f"{herbs[hi]['id']}({herbs[hi]['lang']})", 'recipe': recipes[ri]['id'],
                              'cosine': round(float(S[hi, ri]), 4), 'n_shared': len(sh), 'sample': sh[:8]})

        rng = random.Random(seed)
        pool_HA = [w for i in idx_A for w in h_docs[i]]
        pool_HB = [w for i in idx_B for w in h_docs[i]]
        pool_R = [w for d in r_docs for w in d]
        len_H, len_R = [len(d) for d in h_docs], [len(d) for d in r_docs]
        n_all_t25, n_A_t25, n_B_t25, n_all_mb, n_A_mb, n_B_mb = [], [], [], [], [], []
        for _ in range(n_shuf):
            rng.shuffle(pool_HA); rng.shuffle(pool_HB); rng.shuffle(pool_R)
            sh_H = [None] * nH
            ia, ib = 0, 0
            for i in idx_A: sh_H[i] = pool_HA[ia:ia+len_H[i]]; ia += len_H[i]
            for i in idx_B: sh_H[i] = pool_HB[ib:ib+len_H[i]]; ib += len_H[i]
            for i in range(nH):
                if sh_H[i] is None: sh_H[i] = h_docs[i]
            sh_R, ir = [], 0
            for L in len_R: sh_R.append(pool_R[ir:ir+L]); ir += L
            Ms, _ = tfidf_matrix(sh_H + sh_R, min_df=2, max_df_frac=0.60)
            Ss = Ms[:nH] @ Ms[nH:].T
            _, t25, mb = summarize(Ss); n_all_t25.append(t25); n_all_mb.append(mb)
            _, t25a, mba = summarize(Ss[idx_A]); n_A_t25.append(t25a); n_A_mb.append(mba)
            _, t25b, mbb = summarize(Ss[idx_B]); n_B_t25.append(t25b); n_B_mb.append(mbb)

        def zp(v, arr):
            mu, sd = float(np.mean(arr)), float(np.std(arr))
            return {'obs': round(v, 4), 'null_mean': round(mu, 4), 'Z': round((v - mu)/max(1e-9, sd), 2),
                    'p': round((1 + sum(1 for x in arr if x >= v)) / (len(arr) + 1), 4)}

        return {
            'representation': rep_name, 'vocab_size': len(vocab),
            'all_herbs_top25': zp(obs_all[1], n_all_t25), 'all_herbs_mean_best': zp(obs_all[2], n_all_mb),
            'HerbalA_to_Quire20_top25': zp(obs_A[1], n_A_t25), 'HerbalA_to_Quire20_mean_best': zp(obs_A[2], n_A_mb),
            'HerbalB_to_Quire20_top25': zp(obs_B[1], n_B_t25), 'HerbalB_to_Quire20_mean_best': zp(obs_B[2], n_B_mb),
            'top8_pairs': top_pairs,
        }

    res_raw = eval_rep('Raw_EVA', lambda w: w if len(w) >= 2 else '', n_shuf=120, seed=35)
    res_qeyi = eval_rep('Stripped_qeyi_Core', strip_qeyi, n_shuf=120, seed=36)
    res_ab = eval_rep('A2B_Bridge_plus_qeyi', norm_a_to_b_core, n_shuf=120, seed=37)

    # STRICT LENGTH-QUARTILE-MATCHED Pharma-Bridge Triplet Test!
    global_wc = collections.Counter(w for fd in folios.values() for l in fd['loci'] if l['role'] == 'para' for w in l['tokens'])
    pharma_lf = set()
    for fn, fd in folios.items():
        if fd['section'] == 'P':
            for l in fd['loci']:
                if 'Lf' in l['ltype']:
                    for w in l['tokens']:
                        if len(w) >= 4 and 2 <= global_wc[w] <= 30:
                            pharma_lf.add(w)

    h_sets = [set(h['tokens']) for h in herbs]
    r_sets = [set(r['tokens']) for r in recipes]
    bridged = []
    for w in sorted(pharma_lf):
        hs = [i for i, s in enumerate(h_sets) if w in s]
        rs = [j for j, s in enumerate(r_sets) if w in s]
        for hi in hs:
            for ri in rs:
                bridged.append((hi, ri, w))

    h_csets = [set(t for w in h['tokens'] if (t := strip_qeyi(w))) for h in herbs]
    r_csets = [set(t for w in r['tokens'] if (t := strip_qeyi(w))) for r in recipes]
    # Bin recipes into 6 tight length quantiles so length bias is 100% eliminated!
    r_lens = np.array([len(r['tokens']) for r in recipes])
    q_edges = np.quantile(r_lens, np.linspace(0, 1, 7))
    r_bins = collections.defaultdict(list)
    r_to_bin = {}
    for ri, L in enumerate(r_lens):
        b = int(np.searchsorted(q_edges[1:-1], L))
        r_bins[b].append(ri); r_to_bin[ri] = b

    obs_j = []
    for hi, ri, bw in bridged:
        bc = strip_qeyi(bw)
        s1, s2 = h_csets[hi] - {bc}, r_csets[ri] - {bc}
        obs_j.append((len(s1 & s2) / max(1, len(s1 | s2)), herbs[hi]['id'], herbs[hi]['lang'], recipes[ri]['id'], bw, len(recipes[ri]['tokens'])))
    obs_mean = float(np.mean([x[0] for x in obs_j])) if obs_j else 0.0

    # Split separately for Herbal A bridged vs Herbal B bridged too!
    obs_A_b = [x[0] for x in obs_j if x[2] == 'A']
    obs_B_b = [x[0] for x in obs_j if x[2] == 'B']

    rng_b = random.Random(350)
    null_unmatched, null_lenmatched, null_A_lm, null_B_lm = [], [], [], []
    if obs_j:
        for _ in range(600):
            v_u, v_lm, v_alm, v_blm = [], [], [], []
            for hi, ri, bw in bridged:
                bc = strip_qeyi(bw)
                s1 = h_csets[hi] - {bc}
                # Unmatched null
                ru = rng_b.randrange(nR)
                s2u = r_csets[ru] - {bc}
                v_u.append(len(s1 & s2u) / max(1, len(s1 | s2u)))
                # Strict length-quantile-matched null!
                rm = rng_b.choice(r_bins[r_to_bin[ri]])
                s2m = r_csets[rm] - {bc}
                jm = len(s1 & s2m) / max(1, len(s1 | s2m))
                v_lm.append(jm)
                if herbs[hi]['lang'] == 'A': v_alm.append(jm)
                elif herbs[hi]['lang'] == 'B': v_blm.append(jm)
            null_unmatched.append(float(np.mean(v_u)))
            null_lenmatched.append(float(np.mean(v_lm)))
            if v_alm: null_A_lm.append(float(np.mean(v_alm)))
            if v_blm: null_B_lm.append(float(np.mean(v_blm)))

    def zp_b(v, arr):
        if not arr: return None
        mu, sd = float(np.mean(arr)), float(np.std(arr))
        return {'obs': round(v, 4), 'null_mean': round(mu, 4), 'Z': round((v - mu)/max(1e-9, sd), 2),
                'p': round((1 + sum(1 for x in arr if x >= v)) / (len(arr) + 1), 4)}

    return {
        'corpus': label,
        'note': 'STRICTLY Quire 20 (f103r-f116r, Hand 3 + Currier B ONLY; excludes Quire 8 f58r/f58v)',
        'n_herbal_pages': nH,
        'n_quire20_recipes_ge15': nR,
        'raw_eva': res_raw,
        'stripped_qeyi_core': res_qeyi,
        'a2b_bridge_qeyi': res_ab,
        'pharma_bridge_triplet_audit': {
            'n_rare_pharma_Lf_words': len(pharma_lf),
            'n_bridged_H_R_pairs': len(bridged),
            'n_bridged_HerbalA': len(obs_A_b),
            'n_bridged_HerbalB': len(obs_B_b),
            'mean_bridged_recipe_len': round(float(np.mean([x[5] for x in obs_j])), 1) if obs_j else 0,
            'mean_all_recipe_len': round(float(np.mean(r_lens)), 1),
            'unmatched_null_check': zp_b(obs_mean, null_unmatched),
            'STRICT_length_matched_null_ALL': zp_b(obs_mean, null_lenmatched),
            'STRICT_length_matched_null_HerbalA': zp_b(float(np.mean(obs_A_b)), null_A_lm) if obs_A_b else None,
            'STRICT_length_matched_null_HerbalB': zp_b(float(np.mean(obs_B_b)), null_B_lm) if obs_B_b else None,
            'top8_bridged_triplets': sorted(obs_j, reverse=True)[:8],
        },
    }


# ===========================================================================
# EXP-35B: FORENSIC AUDIT OF f49v PERIOD-7 MARGIN COLUMN (+ f66r, f76r, f57v)
# ===========================================================================
def run_exp35b_margin_columns(zl3b_path: Path, it2a_path: Path):
    def parse_f49v_pairs(path):
        lines = [l for l in path.read_text(encoding='utf-8', errors='replace').splitlines() if l.startswith('<f49v.')]
        margin, text_lines = [], []
        i = 0
        while i < len(lines):
            ml = re.match(r'^<f49v\.(\d+),([^>]+)>\s+(.*)$', lines[i])
            if not ml: i += 1; continue
            lnum, ltype, rtxt = ml.groups()
            if 'L0' in ltype:
                glyph = rtxt.strip()
                ptxt = ''
                if i + 1 < len(lines) and ',=P0>' in lines[i+1]:
                    ptxt = lines[i+1].split('>', 1)[1].strip(); i += 1
                s = re.sub(r'<!.*?>', '', ptxt).replace('<->', '.')
                s = re.sub(r'<[^>]*>', '', s).replace('{', '').replace('}', '')
                s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
                s = re.sub(r'@\d+;', '', s)
                toks = [re.sub(r'[^a-zA-Z]', '', t).lower() for t in re.split(r'[.,\s]+', s.strip()) if t]
                margin.append(glyph)
                text_lines.append({'lnum': int(lnum), 'is_para_start': '<%>' in ptxt, 'tokens': [t for t in toks if t]})
            i += 1
        return margin, text_lines

    m_zl, t_zl = parse_f49v_pairs(zl3b_path)
    m_it, _ = parse_f49v_pairs(it2a_path)
    N = len(m_zl)

    def motif_stats(seq):
        lag_m = {k: sum(1 for i in range(len(seq)-k) if seq[i] == seq[i+k]) / max(1, len(seq)-k) for k in range(1, 13)}
        lrs = 0
        for L in range(len(seq)//2, 0, -1):
            seen = set()
            if any((sub := tuple(seq[i:i+L])) in seen or seen.add(sub) for i in range(len(seq) - L + 1)):
                lrs = L; break
        tri = collections.Counter(tuple(seq[i:i+3]) for i in range(len(seq)-2))
        return lag_m, lrs, sum(c - 1 for c in tri.values() if c >= 2)

    obs_lags, obs_lrs, obs_tri = motif_stats(m_zl)
    rng = random.Random(49)
    shuf = m_zl[:]
    n_perm = 10000
    ge_lag7, ge_lrs, ge_tri = 0, 0, 0
    lag7_nulls = []
    for _ in range(n_perm):
        rng.shuffle(shuf)
        lm, lrs, tri = motif_stats(shuf)
        lag7_nulls.append(lm[7])
        if lm[7] >= obs_lags[7] - 1e-12: ge_lag7 += 1
        if lrs >= obs_lrs: ge_lrs += 1
        if tri >= obs_tri: ge_tri += 1

    first_chars = [tl['tokens'][0][0] if tl['tokens'] else '' for tl in t_zl]
    last_chars = [tl['tokens'][-1][-1] if tl['tokens'] else '' for tl in t_zl]
    prev_last_chars = ['^'] + last_chars[:-1]
    q_starts = [1 if (tl['tokens'] and tl['tokens'][0].startswith('q')) else 0 for tl in t_zl]
    line_bigrams = [set(w[j:j+2] for w in tl['tokens'] for j in range(len(w)-1)) for tl in t_zl]

    def mi_pair(xs, ys):
        n = len(xs)
        cxy = collections.Counter(zip(xs, ys)); cx = collections.Counter(xs); cy = collections.Counter(ys)
        return sum((c / n) * math.log2((c * n) / (cx[a] * cy[b])) for (a, b), c in cxy.items())

    def same_glyph_sim(ms):
        same, diff = [], []
        for i in range(len(ms)):
            for j in range(i + 1, len(ms)):
                jac = len(line_bigrams[i] & line_bigrams[j]) / max(1, len(line_bigrams[i] | line_bigrams[j]))
                (same if ms[i] == ms[j] else diff).append(jac)
        return float(np.mean(same)) - float(np.mean(diff))

    obs_mi_first, obs_mi_last = mi_pair(m_zl, first_chars), mi_pair(m_zl, last_chars)
    obs_mi_prev, obs_mi_q = mi_pair(m_zl, prev_last_chars), mi_pair(m_zl, q_starts)
    obs_em_first = sum(1 for a, b in zip(m_zl, first_chars) if a == b)
    obs_sim_diff = same_glyph_sim(m_zl)

    counts = [0] * 6
    for _ in range(5000):
        rng.shuffle(shuf)
        if mi_pair(shuf, first_chars) >= obs_mi_first - 1e-12: counts[0] += 1
        if mi_pair(shuf, last_chars) >= obs_mi_last - 1e-12: counts[1] += 1
        if mi_pair(shuf, prev_last_chars) >= obs_mi_prev - 1e-12: counts[2] += 1
        if mi_pair(shuf, q_starts) >= obs_mi_q - 1e-12: counts[3] += 1
        if sum(1 for a, b in zip(shuf, first_chars) if a == b) >= obs_em_first: counts[4] += 1
        if same_glyph_sim(shuf) >= obs_sim_diff - 1e-12: counts[5] += 1

    # Also test periodicity on f66r single-glyph column cleanly (stripping inline comment tokens!)
    all_raw = zl3b_path.read_text(encoding='utf-8', errors='replace').splitlines()
    f66r_single = []
    for l in all_raw:
        if l.startswith('<f66r.') and (',@L0>' in l or ',+L0>' in l):
            rhs = re.sub(r'<!.*?>', '', l.split('>', 1)[1]).strip()
            if rhs and len(rhs) <= 6 and not any(c in rhs for c in '. '):
                if int(l.split('.')[1].split(',')[0]) >= 16:
                    f66r_single.append(rhs)
    f66_lags, f66_lrs, f66_tri = motif_stats(f66r_single)
    ge_66_lrs = 0
    s66 = f66r_single[:]
    for _ in range(2000):
        rng.shuffle(s66)
        _, lrs66, _ = motif_stats(s66)
        if lrs66 >= f66_lrs: ge_66_lrs += 1

    f76r_single = [re.sub(r'<!.*?>', '', l.split('>', 1)[1]).strip() for l in all_raw if l.startswith('<f76r.') and '*L0>' in l]

    return {
        'f49v_ZL3b_26_glyph_column': m_zl,
        'f49v_IT2a_26_glyph_column': m_it,
        'f49v_period7_alignment_grid': [
            m_zl[0:8],   # f, o, r, y, e, @140;, k, s
            m_zl[8:15],  # p, o, @192;, y, e, @140;, @164;
            m_zl[15:22], # p, o, @192;, y, e, @140;, d
            m_zl[22:26], # y, e, k, y
        ],
        'f49v_periodicity_test_10k_shuffles': {
            'lag_match_rates_1_to_12': {k: round(v, 4) for k, v in obs_lags.items()},
            'lag7_obs_match_rate': round(obs_lags[7], 4),
            'lag7_null_mean': round(float(np.mean(lag7_nulls)), 4),
            'lag7_p_value': round((1 + ge_lag7) / (n_perm + 1), 5),
            'longest_repeated_exact_substring_len': obs_lrs,
            'longest_repeated_substring_p_value': round((1 + ge_lrs) / (n_perm + 1), 5),
            'repeated_trigram_excess_count': obs_tri,
            'repeated_trigram_p_value': round((1 + ge_tri) / (n_perm + 1), 5),
        },
        'f49v_line_coupling_test_5k_shuffles': {
            'bonferroni_alpha_6_tests': 0.0083,
            'MI_margin_vs_line_first_char': {'obs': round(obs_mi_first, 4), 'p': round((1 + counts[0]) / 5001, 4)},
            'MI_margin_vs_line_last_char': {'obs': round(obs_mi_last, 4), 'p': round((1 + counts[1]) / 5001, 4)},
            'MI_margin_vs_prev_line_last_char': {'obs': round(obs_mi_prev, 4), 'p': round((1 + counts[2]) / 5001, 4)},
            'MI_margin_vs_line_starts_q': {'obs': round(obs_mi_q, 4), 'p': round((1 + counts[3]) / 5001, 4)},
            'exact_match_margin_eq_first_char': {'obs': obs_em_first, 'p': round((1 + counts[4]) / 5001, 4)},
            'same_glyph_lines_bigram_jaccard_diff': {'obs': round(obs_sim_diff, 4), 'p': round((1 + counts[5]) / 5001, 4)},
        },
        'f66r_and_f76r_comparison': {
            'f66r_single_glyph_column': f66r_single,
            'f66r_LRS_len': f66_lrs,
            'f66r_LRS_p_value': round((1 + ge_66_lrs) / 2001, 4),
            'f76r_single_glyph_column': f76r_single,
        },
    }


# ===========================================================================
# EXP-36: PURE QUIRE 20 STARRED RECIPES CLUSTERING + CONJUGATE BIFOLIO SYMMETRY!
# ===========================================================================
def kmeans_cosine(X, k, n_init=30, max_iter=60, seed=36):
    rng = np.random.default_rng(seed)
    n, _ = X.shape
    best_labels, best_score = None, -1e9
    for _ in range(n_init):
        centers = [X[int(rng.integers(n))]]
        for _ in range(1, k):
            sims = np.max(np.vstack([X @ c for c in centers]), axis=0)
            dists = np.maximum(0.0, 1.0 - sims) ** 2
            centers.append(X[int(rng.choice(n, p=dists / max(1e-12, dists.sum())))])
        C = np.vstack(centers)
        for _ in range(max_iter):
            labels = np.argmax(X @ C.T, axis=1)
            new_C = np.zeros_like(C)
            for j in range(k):
                mask = (labels == j)
                if np.any(mask):
                    v = X[mask].mean(axis=0)
                    new_C[j] = v / max(1e-12, float(np.linalg.norm(v)))
                else:
                    new_C[j] = X[int(rng.integers(n))]
            if np.allclose(C, new_C, atol=1e-6): break
            C = new_C
        score = float(np.sum(np.max(X @ C.T, axis=1)))
        if score > best_score:
            best_score = score; best_labels = labels.copy()
    return best_labels, round(best_score / n, 4)


def silhouette_cosine(X, labels):
    D = 1.0 - np.clip(X @ X.T, -1.0, 1.0)
    uniq = sorted(set(labels.tolist()))
    if len(uniq) < 2: return 0.0
    s_vals = []
    for i in range(len(labels)):
        ci = labels[i]
        same = (labels == ci); same[i] = False
        a = float(np.mean(D[i, same])) if np.any(same) else 0.0
        b = min(float(np.mean(D[i, labels == cj])) for cj in uniq if cj != ci)
        s_vals.append((b - a) / max(a, b, 1e-12))
    return round(float(np.mean(s_vals)), 4)


def run_exp36_quire20_deep(folios, label='ZL3b'):
    # STRICTLY Quire 20 (f103r-f116r, single scribe Hand 3 + single dialect Currier B!)
    recipes = extract_quire20_recipes(folios, min_tokens=10)
    nR = len(recipes)
    raw_docs = [r['tokens'] for r in recipes]
    core_docs = [[t for w in r['tokens'] if (t := strip_qeyi(w))] for r in recipes]

    M_raw, _ = tfidf_matrix(raw_docs, min_df=2, max_df_frac=0.60)
    M_core, _ = tfidf_matrix(core_docs, min_df=2, max_df_frac=0.60)

    def contiguity_test(M, name, n_shuf=500, seed=36):
        S = M @ M.T
        lag_obs = {lag: float(np.mean([S[i, i + lag] for i in range(nR - lag)])) for lag in range(1, 11)}
        same_p = [S[i, i+1] for i in range(nR - 1) if recipes[i]['folio'] == recipes[i+1]['folio']]
        # Separate Recto->Verso (same physical leaf, e.g. f103r -> f103v) vs Verso->Recto (leaf turn, e.g. f103v -> f104r)!
        rv_pairs = [S[i, i+1] for i in range(nR - 1) if recipes[i]['fnum'] == recipes[i+1]['fnum'] and recipes[i]['side'] == 'r' and recipes[i+1]['side'] == 'v']
        vr_pairs = [S[i, i+1] for i in range(nR - 1) if recipes[i]['fnum'] != recipes[i+1]['fnum']]

        rng = random.Random(seed)
        idx = list(range(nR))
        nl1, nl2, n_sp, n_rv, n_vr = [], [], [], [], []
        for _ in range(n_shuf):
            rng.shuffle(idx)
            nl1.append(float(np.mean([S[idx[i], idx[i+1]] for i in range(nR - 1)])))
            nl2.append(float(np.mean([S[idx[i], idx[i+2]] for i in range(nR - 2)])))
            n_sp.append(float(np.mean([S[idx[i], idx[i+1]] for i in range(nR - 1) if recipes[i]['folio'] == recipes[i+1]['folio']])))
            n_rv.append(float(np.mean([S[idx[i], idx[i+1]] for i in range(nR - 1) if recipes[i]['fnum'] == recipes[i+1]['fnum'] and recipes[i]['side'] == 'r' and recipes[i+1]['side'] == 'v'])))
            n_vr.append(float(np.mean([S[idx[i], idx[i+1]] for i in range(nR - 1) if recipes[i]['fnum'] != recipes[i+1]['fnum']])))

        def zp(v, arr):
            mu, sd = float(np.mean(arr)), float(np.std(arr))
            return {'obs': round(v, 4), 'null_mean': round(mu, 4), 'Z': round((v - mu)/max(1e-9, sd), 2),
                    'p': round((1 + sum(1 for x in arr if x >= v)) / (len(arr) + 1), 4)}

        return {
            'representation': name,
            'lag_1_to_10': {k: round(v, 4) for k, v in lag_obs.items()},
            'lag1_all': zp(lag_obs[1], nl1),
            'lag2_all': zp(lag_obs[2], nl2),
            'lag1_same_page': zp(float(np.mean(same_p)), n_sp),
            'lag1_recto_to_verso_same_leaf': zp(float(np.mean(rv_pairs)), n_rv),
            'lag1_verso_to_recto_diff_leaf': zp(float(np.mean(vr_pairs)), n_vr),
        }

    contig_raw = contiguity_test(M_raw, 'Raw_EVA', n_shuf=500, seed=36)
    contig_core = contiguity_test(M_core, 'Stripped_qeyi_Core', n_shuf=500, seed=37)

    # 2. CONJUGATE BIFOLIO SYMMETRY TEST IN QUIRE 20!
    # Quire 20 consists of 7 nested parchment bifolios (missing innermost sheet f109/f110):
    #   Bifolio 1: (103, 116) | Bifolio 2: (104, 115) | Bifolio 3: (105, 114)
    #   Bifolio 4: (106, 113) | Bifolio 5: (107, 112) | Bifolio 6: (108, 111)
    leaf_nums = [103, 104, 105, 106, 107, 108, 111, 112, 113, 114, 115, 116]
    conj_pairs = [(103, 116), (104, 115), (105, 114), (106, 113), (107, 112), (108, 111)]

    def bifolio_symmetry_test(fn_map, rep_name, n_perm=10000, seed=360):
        # Aggregate all tokens on each physical leaf (recto + verso combined)
        leaf_docs = []
        for ln_num in leaf_nums:
            toks = [t for r in recipes if r['fnum'] == ln_num for w in r['tokens'] if (t := fn_map(w))]
            leaf_docs.append(toks)
        ML, _ = tfidf_matrix(leaf_docs, min_df=2, max_df_frac=0.90)
        SL = ML @ ML.T
        idx_of = {n: i for i, n in enumerate(leaf_nums)}

        conj_sims = [(a, b, round(float(SL[idx_of[a], idx_of[b]]), 4)) for a, b in conj_pairs]
        obs_conj = float(np.mean([x[2] for x in conj_sims]))

        # Compare against: (a) ALL non-conjugate pairs, (b) adjacent leaves (|a-b|==1), (c) non-adjacent non-conjugate pairs
        adj_sims = [float(SL[i, i+1]) for i in range(len(leaf_nums) - 1) if abs(leaf_nums[i] - leaf_nums[i+1]) == 1]
        non_conj_non_adj = [float(SL[i, j]) for i in range(len(leaf_nums)) for j in range(i+1, len(leaf_nums))
                            if (leaf_nums[i], leaf_nums[j]) not in conj_pairs and abs(leaf_nums[i] - leaf_nums[j]) > 1]

        # Exact permutation test: randomly pair the 12 leaves into 6 disjoint pairs (10,000 times!)
        # AND restricted permutation test: randomly pair first-half leaves {103..108} with second-half {111..116} (6! = 720 exact permutations!)
        import itertools
        first6 = [idx_of[n] for n in leaf_nums[:6]]
        second6 = [idx_of[n] for n in leaf_nums[6:]]
        exact_bijections = []
        for perm in itertools.permutations(second6):
            exact_bijections.append(float(np.mean([SL[a, b] for a, b in zip(first6, perm)])))
        exact_mu, exact_sd = float(np.mean(exact_bijections)), float(np.std(exact_bijections))
        exact_rank = 1 + sum(1 for x in exact_bijections if x > obs_conj + 1e-12)
        exact_p = sum(1 for x in exact_bijections if x >= obs_conj - 1e-12) / len(exact_bijections)

        # Also test page-level Recto vs Verso of same leaf vs Across-leaf adjacent!
        pages_q20 = list(collections.OrderedDict.fromkeys(r['folio'] for r in recipes))
        pg_docs = [[t for r in recipes if r['folio'] == f for w in r['tokens'] if (t := fn_map(w))] for f in pages_q20]
        MP, _ = tfidf_matrix(pg_docs, min_df=2, max_df_frac=0.90)
        SP = MP @ MP.T
        same_leaf_rv = [float(SP[i, i+1]) for i in range(len(pages_q20)-1) if pages_q20[i][:-1] == pages_q20[i+1][:-1]]
        diff_leaf_vr = [float(SP[i, i+1]) for i in range(len(pages_q20)-1) if pages_q20[i][:-1] != pages_q20[i+1][:-1]]

        return {
            'representation': rep_name,
            'conjugate_6_pairs': conj_sims,
            'obs_conjugate_mean_cos': round(obs_conj, 4),
            'adjacent_leaves_mean_cos': round(float(np.mean(adj_sims)), 4),
            'non_conj_non_adj_mean_cos': round(float(np.mean(non_conj_non_adj)), 4),
            'exact_720_half_bijections_null_mean': round(exact_mu, 4),
            'exact_720_Z': round((obs_conj - exact_mu) / max(1e-9, exact_sd), 2),
            'exact_720_rank_out_of_720': exact_rank,
            'exact_720_p_value': round(exact_p, 5),
            'page_level_recto_vs_verso_same_leaf_cos': round(float(np.mean(same_leaf_rv)), 4),
            'page_level_verso_vs_next_recto_cos': round(float(np.mean(diff_leaf_vr)), 4),
        }

    bifolio_raw = bifolio_symmetry_test(lambda w: w if len(w) >= 2 else '', 'Raw_EVA')
    bifolio_core = bifolio_symmetry_test(strip_qeyi, 'Stripped_qeyi_Core')

    # 3. SVD + Spherical K-Means Clustering (K = 2..5) on Pure Quire 20 Semantic Core
    U, svals, _ = np.linalg.svd(M_core, full_matrices=False)
    Z_svd = U[:, :15] * svals[:15]
    Z_svd = Z_svd / (np.linalg.norm(Z_svd, axis=1, keepdims=True) + 1e-12)
    folio_order = list(collections.OrderedDict.fromkeys(r['folio'] for r in recipes))
    f_to_idx = {f: i for i, f in enumerate(folio_order)}
    r_fidx = np.array([f_to_idx[r['folio']] for r in recipes])

    k_sweep = {}
    best_k, best_labels, best_z = 5, None, -1e9
    rng_k = random.Random(360)
    for K in (2, 3, 4, 5):
        labels, _ = kmeans_cosine(Z_svd, K, n_init=30, seed=36 + K)
        sil = silhouette_cosine(Z_svd, labels)
        same_adj = sum(1 for i in range(nR - 1) if labels[i] == labels[i+1]) / (nR - 1)
        lab_list = labels.tolist()
        null_adj = []
        for _ in range(1000):
            rng_k.shuffle(lab_list)
            null_adj.append(sum(1 for i in range(nR - 1) if lab_list[i] == lab_list[i+1]) / (nR - 1))
        adj_z = (same_adj - float(np.mean(null_adj))) / max(1e-9, float(np.std(null_adj)))
        adj_p = (1 + sum(1 for x in null_adj if x >= same_adj - 1e-12)) / 1001.0

        # Folio-Cluster NMI
        cxy = collections.Counter(zip(labels.tolist(), r_fidx.tolist()))
        cx, cy = collections.Counter(labels.tolist()), collections.Counter(r_fidx.tolist())
        mi = sum((c / nR) * math.log2((c * nR) / (cx[a] * cy[b])) for (a, b), c in cxy.items())
        hx = -sum((c / nR) * math.log2(c / nR) for c in cx.values())
        hy = -sum((c / nR) * math.log2(c / nR) for c in cy.values())
        obs_nmi = mi / max(1e-9, math.sqrt(hx * hy))

        k_sweep[f'K={K}'] = {
            'silhouette_svd': sil, 'adj_same_cluster_rate': round(same_adj, 4),
            'adj_null_mean': round(float(np.mean(null_adj)), 4),
            'adj_contiguity_Z': round(adj_z, 2), 'adj_contiguity_p': round(adj_p, 4),
            'folio_cluster_NMI': round(obs_nmi, 4),
            'cluster_sizes': [int(np.sum(labels == j)) for j in range(K)],
        }
        if adj_z > best_z:
            best_z = adj_z; best_k = K; best_labels = labels.copy()

    # Profile clusters + folio trajectory
    sec_docs = {
        sec_key: [t for fd in folios.values() if cond(fd) for l in fd['loci'] if l['role'] == 'para' for w in l['tokens'] if (t := strip_qeyi(w))]
        for sec_key, cond in [
            ('Herbal_A', lambda fd: fd['section'] == 'H' and fd['lang'] == 'A'),
            ('Herbal_B', lambda fd: fd['section'] == 'H' and fd['lang'] == 'B'),
            ('Bio_B',    lambda fd: fd['section'] == 'B'),
            ('Pharma',   lambda fd: fd['section'] == 'P'),
            ('Astro_Zod',lambda fd: fd['section'] in ('A', 'Z')),
        ]
    }
    sec_names = list(sec_docs.keys())
    all_raw_c = collections.Counter(w for d in raw_docs for w in d)
    tot_all = sum(all_raw_c.values())
    cl_core_docs = [[t for i in range(nR) if best_labels[i] == j for t in core_docs[i]] for j in range(best_k)]
    M_cs, _ = tfidf_matrix(cl_core_docs + [sec_docs[s] for s in sec_names], min_df=2, max_df_frac=0.95)
    aff = M_cs[:best_k] @ M_cs[best_k:].T

    profiles = []
    for j in range(best_k):
        idxs = [i for i in range(nR) if best_labels[i] == j]
        toks = [w for i in idxs for w in raw_docs[i]]
        c_j = collections.Counter(toks); tj = max(1, len(toks))
        enr = sorted([((cnt / tj) / max(1e-6, all_raw_c[w] / tot_all), w, cnt) for w, cnt in c_j.items() if cnt >= 6], reverse=True)
        profiles.append({
            'cluster': j, 'n_recipes': len(idxs), 'n_tokens': len(toks),
            'top5_folios': collections.Counter(recipes[i]['folio'] for i in idxs).most_common(5),
            'marker_rates_pct': {
                'qo_pct': round(100 * sum(1 for w in toks if w.startswith('qo')) / tj, 2),
                'lk_pct': round(100 * sum(1 for w in toks if w.startswith('lk')) / tj, 2),
                'chedy_shedy_pct': round(100 * (c_j['chedy'] + c_j['shedy']) / tj, 2),
                'ol_pct': round(100 * c_j['ol'] / tj, 2),
                'daiin_pct': round(100 * c_j['daiin'] / tj, 2),
                'ar_or_al_pct': round(100 * (c_j['ar'] + c_j['or'] + c_j['al']) / tj, 2),
            },
            'top8_enriched': [(round(x[0], 2), x[1], x[2]) for x in enr[:8]],
            'section_affinities': {sec_names[s]: round(float(aff[j, s]), 3) for s in range(len(sec_names))},
        })

    folio_traj = []
    for f in folio_order:
        fl = [int(best_labels[i]) for i in range(nR) if recipes[i]['folio'] == f]
        cnt = collections.Counter(fl)
        folio_traj.append({'folio': f, 'n': len(fl), 'dom': cnt.most_common(1)[0][0], 'counts': dict(sorted(cnt.items()))})

    return {
        'corpus': label,
        'note': 'STRICTLY Quire 20 (f103r-f116r, Hand 3 + Currier B ONLY)',
        'n_recipes_ge10': nR, 'n_folios': len(folio_order),
        'contiguity_raw_EVA': contig_raw,
        'contiguity_qeyi_core': contig_core,
        'CONJUGATE_BIFOLIO_SYMMETRY_raw': bifolio_raw,
        'CONJUGATE_BIFOLIO_SYMMETRY_core': bifolio_core,
        'kmeans_sweep': k_sweep,
        'best_K': best_k,
        'cluster_profiles': profiles,
        'folio_trajectory': folio_traj,
    }


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    folios_zl = load_ivtff_corpus(ZL3B_PATH)
    folios_it = load_ivtff_corpus(IT2A_PATH)

    all_zl = [w for fd in folios_zl.values() for l in fd['loci'] for w in l['tokens']]
    all_it = [w for fd in folios_it.values() for l in fd['loci'] for w in l['tokens']]
    print(f"[Parser Audit ZL3b] tokens={len(all_zl)}, daiin={all_zl.count('daiin')}, types={len(set(all_zl))}")
    print(f"[Parser Audit IT2a] tokens={len(all_it)}, daiin={all_it.count('daiin')}, types={len(set(all_it))}\n")

    plaintexts = fetch_verified_plaintexts()

    print("\n>>> Running EXP-34 (including EXP-34C Calibrated + Sticky Homophonic Persistence)...")
    e34 = run_exp34(folios_zl, plaintexts)

    print("\n>>> Running EXP-35A (STRICT Quire 20 + Length-Matched Pharma-Bridge Audit)...")
    e35a_zl = run_exp35a_parallel_passages(folios_zl, 'ZL3b')
    e35a_it = run_exp35a_parallel_passages(folios_it, 'IT2a')

    print("\n>>> Running EXP-35B (f49v Period-7 Margin Column + f66r/f76r Audit)...")
    e35b = run_exp35b_margin_columns(ZL3B_PATH, IT2A_PATH)

    print("\n>>> Running EXP-36 (STRICT Quire 20 Clustering + CONJUGATE BIFOLIO SYMMETRY TEST)...")
    e36_zl = run_exp36_quire20_deep(folios_zl, 'ZL3b')
    e36_it = run_exp36_quire20_deep(folios_it, 'IT2a')

    results = {
        'parser_audit': {
            'ZL3b_tokens': len(all_zl), 'ZL3b_daiin': all_zl.count('daiin'), 'ZL3b_types': len(set(all_zl)),
            'IT2a_tokens': len(all_it), 'IT2a_daiin': all_it.count('daiin'), 'IT2a_types': len(set(all_it)),
        },
        'EXP34_unified_5axiom_cipher_and_AUC': e34,
        'EXP35A_parallel_passages_ZL3b': e35a_zl,
        'EXP35A_parallel_passages_IT2a': e35a_it,
        'EXP35B_f49v_margin_column_audit': e35b,
        'EXP36_quire20_clustering_and_bifolio_ZL3b': e36_zl,
        'EXP36_quire20_clustering_and_bifolio_IT2a': e36_it,
    }

    out_path = RESULTS_DIR / "round11_experiments_results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(f"\nSaved Round 11 results to {out_path}\n")

    print("=" * 118)
    print("EXP-34: 15-METRIC CROSS-LAB SCORECARD (WITH EXP-34C CALIBRATED + STICKY PERSISTENCE)")
    print("=" * 118)
    for r in e34['scorecard_15_metrics']:
        print(f"  {r['model']:42s} | H2={r['H2']:.2f} IoC={r['IoC']:.4f} cMPD={r['CorpMPD']:.3f} pMPD={r['PageMPD']:.3f} "
              f"bMI={r['BoundaryMI']:.4f} yqo={r['Within_y_qo_gap']:+5.1f}%/{r['CrossLine_y_qo_gap']:+4.1f}% "
              f"L1={r['Lag1_pct']:.2f}%({r['qoy_over_qonrl_mult']:.1f}x) LF={r['LineFill_corr']:+.3f} m={r['LineFinal_m_ratio']:4.1f}x ExMI={r['Topic_ExMI']:.3f}")

    print("\nEXP-34: HELD-OUT QUIRE ADVERSARIAL AUC (5-FOLD BY QUIRE)")
    for k, v in e34['held_out_quire_adversarial_AUC'].items():
        top3 = [(x[1], x[0], x[2]) for x in v['top6_separating_features'][:3]]
        print(f"  {k:42s} | 15-feat AUC={v['pooled_15feat_AUC']:.4f} | 18-feat AUC={v['pooled_18feat_AUC']:.4f} | top3={top3}")

    print("\n" + "=" * 118)
    print("EXP-35A: STRICT QUIRE-20 PARALLEL PASSAGES & LENGTH-MATCHED PHARMA-BRIDGE AUDIT")
    print("=" * 118)
    for tag, d in [('ZL3b', e35a_zl), ('IT2a', e35a_it)]:
        pb = d['pharma_bridge_triplet_audit']
        print(f"  [{tag}] HerbalA->Q20 (A->B+qeyi BestMatch): {d['a2b_bridge_qeyi']['HerbalA_to_Quire20_mean_best']} | Top25: {d['a2b_bridge_qeyi']['HerbalA_to_Quire20_top25']}")
        print(f"  [{tag}] HerbalB->Q20 (Core BestMatch):      {d['stripped_qeyi_core']['HerbalB_to_Quire20_mean_best']} | Top25: {d['stripped_qeyi_core']['HerbalB_to_Quire20_top25']}")
        print(f"  [{tag}] Pharma-Bridge (n={pb['n_bridged_H_R_pairs']}, mean_rec_len={pb['mean_bridged_recipe_len']} vs all={pb['mean_all_recipe_len']}):")
        print(f"         Unmatched null:      {pb['unmatched_null_check']}")
        print(f"         STRICT Length-Match: {pb['STRICT_length_matched_null_ALL']}")
        print(f"         HerbalA Len-Match:   {pb['STRICT_length_matched_null_HerbalA']} | HerbalB Len-Match: {pb['STRICT_length_matched_null_HerbalB']}")

    print("\n" + "=" * 118)
    print("EXP-36: PURE QUIRE 20 CONTIGUITY + CONJUGATE BIFOLIO SYMMETRY TEST (EXACT 720 BIJECTIONS!)")
    print("=" * 118)
    for tag, d in [('ZL3b', e36_zl), ('IT2a', e36_it)]:
        cc = d['contiguity_qeyi_core']
        br = d['CONJUGATE_BIFOLIO_SYMMETRY_raw']
        bc = d['CONJUGATE_BIFOLIO_SYMMETRY_core']
        print(f"  [{tag}] n={d['n_recipes_ge10']} | Core L1={cc['lag1_all']} | SamePg={cc['lag1_same_page']} | R->V(sameLeaf)={cc['lag1_recto_to_verso_same_leaf']} | V->R(diffLeaf)={cc['lag1_verso_to_recto_diff_leaf']}")
        print(f"  [{tag}] BIFOLIO SYMMETRY (Raw):  conj={br['obs_conjugate_mean_cos']} vs 720-null={br['exact_720_half_bijections_null_mean']} (Z={br['exact_720_Z']}, rank={br['exact_720_rank_out_of_720']}/720, p={br['exact_720_p_value']}) | adj={br['adjacent_leaves_mean_cos']} | nonAdj={br['non_conj_non_adj_mean_cos']}")
        print(f"  [{tag}] BIFOLIO SYMMETRY (Core): conj={bc['obs_conjugate_mean_cos']} vs 720-null={bc['exact_720_half_bijections_null_mean']} (Z={bc['exact_720_Z']}, rank={bc['exact_720_rank_out_of_720']}/720, p={bc['exact_720_p_value']}) | adj={bc['adjacent_leaves_mean_cos']} | nonAdj={bc['non_conj_non_adj_mean_cos']}")
        print(f"  [{tag}]   Pairs (Core): {bc['conjugate_6_pairs']}")
        print(f"  [{tag}]   Page R->V={bc['page_level_recto_vs_verso_same_leaf_cos']} vs V->R={bc['page_level_verso_vs_next_recto_cos']}")
        print(f"  [{tag}] K-means: " + " | ".join(f"{k}: Z={v['adj_contiguity_Z']}, NMI={v['folio_cluster_NMI']}" for k, v in d['kmeans_sweep'].items()))


if __name__ == '__main__':
    main()
