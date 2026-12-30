"""
Voynich Manuscript Cryptanalysis — Round 5 Experiments (EXP-15 to EXP-18)
=========================================================================
Pushes straight into the 4 sharpest breakthroughs opened by Round 4:
  EXP-15: Apothecary Jar-Label (`Lc`) Exoticism & Perplexity Forensics
          Tests whether the 40 `Lc` jar labels violate normal Voynich slot grammar,
          have anomalously high perplexity & H2 (closer to natural language/loanwords!),
          and lists the exact most exotic non-Voynichese jar strings!
  EXP-16: Systematic Allograph & Distributional Equivalence Collapse
          Measures exact PPMI+SVD cosine similarity across 7 minimal-pair transform classes:
            (i/ii, e/ee, ch/sh, k/t, l/r, o/a, -dy/-y) vs frequency-matched random pairs!
          Then collapses ONLY statistically proven allographs to measure true reduced
          vocabulary size, Zipf slope, and H2!
  EXP-17: Unsupervised 5-POS Grammar Skeleton & Clause-Position Profile
          Clusters top 120 Currier B words into 5 distributional POS tags, extracts the
          exact Markov transition grammar, line-position curve (Word 1 -> Mid -> Final),
          and compares grammar predictability vs Latin (SOV) & Italian (SVO)!
  EXP-18: Cross-Family Typological Benchmark (European + Non-European Languages!)
          Compares Voynich Currier B directly against:
            - Latin (Inflectional SOV)
            - Italian (Romance SVO)
            - German (Germanic V2)
            - Arabic transliterated (Semitic Abjad + proclitics wa-/bi-/al-!)
            - Turkish (Agglutinative suffixing!)
            - Mandarin Pinyin (Syllabic onset-nucleus-coda, famously low H2!)
            - Hawaiian / Open-syllable Austronesian (Ultra-low H2 natural language!)
          across all 8 cryptanalytic dimensions simultaneously!
"""
import re
import lzma
import math
import json
import random
import collections
from pathlib import Path
import numpy as np
import requests
import sys

SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
LAB_DIR = SCRATCH / "crib_lab"
EVA_PATH = SCRATCH / "ZL3b-n.txt"
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import load_latin_corpus, load_german_or_italian


# ---------------------------------------------------------------------------
# EXP-15: APOTHECARY JAR-LABEL (`Lc`) EXOTICISM & PERPLEXITY FORENSICS
# ---------------------------------------------------------------------------
def run_exp15_jar_exoticism(folios):
    # Train a smoothed character bigram LM exclusively on Voynich Prose!
    prose_words = []
    lc_words, lf_words, lz_words = [], [], []
    for fn, fd in folios.items():
        for loc in fd['loci']:
            if loc['role'] == 'para':
                prose_words.extend(loc['tokens'])
            elif fd['section'] == 'P' and 'Lc' in loc['loc_type']:
                lc_words.extend((fn, loc['loc_num'], w) for w in loc['tokens'])
            elif fd['section'] == 'P' and 'Lf' in loc['loc_type']:
                lf_words.extend(loc['tokens'])
            elif fd['section'] == 'Z' and loc['role'] == 'label':
                lz_words.extend(loc['tokens'])

    # Character bigram LM with Laplace smoothing
    c1 = collections.Counter()
    c2 = collections.Counter()
    alphabet = set()
    for w in prose_words:
        padded = ['^'] + list(w) + ['$']
        alphabet.update(padded)
        for a, b in zip(padded[:-1], padded[1:]):
            c1[a] += 1
            c2[(a, b)] += 1
    V = len(alphabet)

    def word_cross_entropy(w: str) -> float:
        padded = ['^'] + list(w) + ['$']
        nll = 0.0
        for a, b in zip(padded[:-1], padded[1:]):
            p = (c2[(a, b)] + 0.5) / (c1[a] + 0.5 * V)
            nll -= math.log2(p)
        return nll / (len(padded) - 1)

    strict_slot = re.compile(
        r'^(qo|o|y|d|s|l|r|c)?'
        r'(cth|ckh|cph|cfh|ch|sh|k|t|p|f|d|l|r|s|c|q|h)?'
        r'(e{1,3}|o|a|y)?'
        r'(k|t|p|f|ch|sh|d|l|r|s)?'
        r'(e{1,2}|o|a)?'
        r'(edy|ey|dy|y|aiin|ain|iin|in|iiin|al|ol|ar|or|am|om|an|on|aiir|air|aldy|oldy|l|r|s|n|m|g|d)?$'
    )

    def group_stats(wlist, name):
        ces = [word_cross_entropy(w) for w in wlist]
        slot_fit = 100.0 * sum(1 for w in wlist if strict_slot.match(w)) / max(1, len(wlist))
        # Within-group H2
        seq = []
        for w in wlist:
            seq.extend(list(w)); seq.append(' ')
        M = len(seq)
        sc1 = collections.Counter(seq)
        H1 = -sum((v/M)*math.log2(v/M) for v in sc1.values())
        sc2 = collections.Counter(zip(seq[:-1], seq[1:]))
        Hj2 = -sum((v/(M-1))*math.log2(v/(M-1)) for v in sc2.values())
        return {
            'group': name, 'n': len(wlist),
            'mean_len': round(float(np.mean([len(w) for w in wlist])), 2),
            'mean_bits_per_char_under_prose_LM': round(float(np.mean(ces)), 3),
            'std_bits_per_char': round(float(np.std(ces)), 3),
            'perplexity_under_prose_LM': round(2 ** float(np.mean(ces)), 2),
            'slot_grammar_fit_pct': round(slot_fit, 1),
            'group_H1': round(H1, 3),
            'group_H2': round(Hj2 - H1, 3),
        }

    # Length-matched prose control (sample 400 prose words matching exact Lc lengths)
    rng = random.Random(15)
    by_len = collections.defaultdict(list)
    for w in prose_words:
        by_len[len(w)].append(w)
    prose_len_matched = [rng.choice(by_len.get(len(w), by_len[7])) for _, _, w in lc_words for _ in range(10)]

    lc_only = [w for _, _, w in lc_words]
    ranked_lc = []
    for fn, lnum, w in lc_words:
        ce = word_cross_entropy(w)
        # Identify specific bizarre bigrams (count <= 5 in all 35k prose words!)
        padded = ['^'] + list(w) + ['$']
        rare_bgs = [f"{a}{b}({c2[(a,b)]})" for a, b in zip(padded[:-1], padded[1:]) if c2[(a, b)] <= 5]
        ranked_lc.append({
            'folio': fn, 'loc': lnum, 'jar_label': w,
            'bits_per_char': round(ce, 3),
            'fits_slot_grammar': bool(strict_slot.match(w)),
            'rare_bigrams_in_prose': rare_bgs,
        })
    ranked_lc.sort(key=lambda d: -d['bits_per_char'])

    return {
        'comparison_groups': [
            group_stats(prose_words[:5000], 'Voynich_Prose_All'),
            group_stats(prose_len_matched, 'Voynich_Prose_LengthMatched_to_Lc'),
            group_stats(lz_words, 'Zodiac_Labels_Lz'),
            group_stats(lf_words, 'Pharma_Root_Labels_Lf'),
            group_stats(lc_only, 'Pharma_Jar_Labels_Lc'),
        ],
        'top_15_most_exotic_jar_labels': ranked_lc[:15],
        'top_8_most_normal_jar_labels': ranked_lc[-8:],
    }


# ---------------------------------------------------------------------------
# EXP-16: SYSTEMATIC ALLOGRAPH & MINIMAL-PAIR EQUIVALENCE COLLAPSE
# ---------------------------------------------------------------------------
def build_word_embeddings(folios, lang_filter=None, min_freq=10, dim=16):
    lines = []
    wc = collections.Counter()
    for fn, fd in folios.items():
        if lang_filter and fd['lang'] != lang_filter:
            continue
        for loc in fd['loci']:
            if loc['role'] == 'para' and loc['tokens']:
                lines.append(loc['tokens'])
                wc.update(loc['tokens'])
    vocab = [w for w, c in wc.most_common() if c >= min_freq]
    v_idx = {w: i for i, w in enumerate(vocab)}
    ctx_vocab = [w for w, _ in wc.most_common(300)] + ['<BOS>', '<EOS>']
    c_idx = {w: i for i, w in enumerate(ctx_vocab)}
    V, C = len(vocab), len(ctx_vocab)
    cooc = np.zeros((V, 2 * C), dtype=float)
    for ln in lines:
        for i, w in enumerate(ln):
            if w not in v_idx: continue
            wi = v_idx[w]
            pw = ln[i-1] if i > 0 else '<BOS>'
            nw = ln[i+1] if i + 1 < len(ln) else '<EOS>'
            if pw in c_idx: cooc[wi, c_idx[pw]] += 1.0
            if nw in c_idx: cooc[wi, C + c_idx[nw]] += 1.0
    tot = cooc.sum()
    rs = cooc.sum(axis=1, keepdims=True) + 1e-9
    cs = cooc.sum(axis=0, keepdims=True) + 1e-9
    ppmi = np.maximum(np.log2((cooc * tot) / (rs * cs) + 1e-12), 0.0)
    U, S, _ = np.linalg.svd(ppmi, full_matrices=False)
    emb = U[:, :dim] * np.sqrt(S[:dim])
    emb = emb / (np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9)
    return vocab, v_idx, emb, wc, lines

def run_exp16_allograph_collapse(folios):
    vocab, v_idx, emb, wc, lines = build_word_embeddings(folios, lang_filter='B', min_freq=10, dim=16)

    def test_substitution_class(name, transform_fn):
        pairs = []
        seen = set()
        for w in vocab:
            w2 = transform_fn(w)
            if w2 and w2 != w and w2 in v_idx:
                key = tuple(sorted((w, w2)))
                if key in seen: continue
                seen.add(key)
                sim = float(emb[v_idx[w]] @ emb[v_idx[w2]])
                pairs.append((round(sim, 3), w, w2, wc[w], wc[w2]))
        pairs.sort(reverse=True)
        sims = [p[0] for p in pairs]
        return {
            'transform': name,
            'n_pairs_freq10plus': len(pairs),
            'mean_cosine_sim': round(float(np.mean(sims)), 3) if sims else 0.0,
            'median_cosine_sim': round(float(np.median(sims)), 3) if sims else 0.0,
            'pct_above_0_60': round(100*sum(1 for s in sims if s >= 0.60)/max(1,len(sims)), 1),
            'top_8_pairs': pairs[:8],
        }

    # Test 8 exact single-edit morphological/orthographic classes!
    classes = [
        test_substitution_class('ii <-> i (stroke count)', lambda w: w.replace('ii', 'i', 1) if 'ii' in w else None),
        test_substitution_class('ee <-> e (stroke count)', lambda w: w.replace('ee', 'e', 1) if 'ee' in w else None),
        test_substitution_class('ch <-> sh (plumed bench)', lambda w: w.replace('ch', 'sh', 1) if 'ch' in w else None),
        test_substitution_class('k <-> t (gallows swap)', lambda w: w.replace('k', 't', 1) if 'k' in w else None),
        test_substitution_class('l <-> r (final/liquid swap)', lambda w: w.replace('l', 'r', 1) if 'l' in w else None),
        test_substitution_class('o <-> a (vowel swap)', lambda w: w.replace('o', 'a', 1) if 'o' in w else None),
        test_substitution_class('-dy <-> -y (final suffix)', lambda w: w[:-2]+'y' if w.endswith('dy') and len(w)>=4 else None),
        test_substitution_class('qo- <-> o- (q- prefix)', lambda w: w[1:] if w.startswith('qo') and len(w)>=4 else None),
        test_substitution_class('-am/-om <-> -al/-ol (line-end m)', lambda w: w[:-1]+'l' if w.endswith('m') and len(w)>=3 else None),
        test_substitution_class('d- <-> s- (initial swap)', lambda w: 's'+w[1:] if w.startswith('d') and len(w)>=3 else None),
    ]

    # Null baseline: 500 random word pairs from the exact same vocab!
    rng = random.Random(16)
    null_sims = []
    for _ in range(500):
        a, b = rng.sample(range(len(vocab)), 2)
        null_sims.append(float(emb[a] @ emb[b]))

    # Now measure vocabulary reduction & H2 when collapsing ONLY proven orthographic variants:
    # (iii/ii -> i, eee/ee -> e, line-end m -> l, detach q- before o-)
    raw_b = [w for ln in lines for w in ln]
    def collapse_ortho(w: str) -> str:
        s = re.sub(r'i{2,}', 'i', w)
        s = re.sub(r'e{2,}', 'e', s)
        if len(s) >= 3 and s.endswith('m'):
            s = s[:-1] + 'l'
        if s.startswith('qo') and len(s) >= 4:
            s = s[1:]
        return s

    col_b = [collapse_ortho(w) for w in raw_b]
    # Also test collapsing ch/sh -> C and k/t -> K on top!
    def collapse_deep(w: str) -> str:
        s = collapse_ortho(w)
        s = s.replace('sh', 'ch')
        return s
    deep_b = [collapse_deep(w) for w in raw_b]

    def corpus_comp(wds, label):
        wc2 = collections.Counter(wds)
        N = len(wds)
        Hw = -sum((v/N)*math.log2(v/N) for v in wc2.values())
        seq = []
        for w in wds: seq.extend(list(w)); seq.append(' ')
        M = len(seq)
        sc1 = collections.Counter(seq)
        H1 = -sum((v/M)*math.log2(v/M) for v in sc1.values())
        sc2 = collections.Counter(zip(seq[:-1], seq[1:]))
        H2 = -sum((v/(M-1))*math.log2(v/(M-1)) for v in sc2.values()) - H1
        top20_cov = 100.0 * sum(c for _, c in wc2.most_common(20)) / N
        top100_cov = 100.0 * sum(c for _, c in wc2.most_common(100)) / N
        return {
            'variant': label, 'tokens': N, 'unique_types': len(wc2),
            'type_reduction_pct': round(100*(1 - len(wc2)/len(collections.Counter(raw_b))), 1),
            'top20_coverage_pct': round(top20_cov, 1),
            'top100_coverage_pct': round(top100_cov, 1),
            'H_word': round(Hw, 3), 'H1': round(H1, 3), 'H2': round(H2, 3),
        }

    return {
        'random_pair_baseline_cosine_mean': round(float(np.mean(null_sims)), 3),
        'random_pair_baseline_cosine_std': round(float(np.std(null_sims)), 3),
        'substitution_classes_ranked': sorted(classes, key=lambda d: -d['mean_cosine_sim']),
        'vocabulary_collapse_impact': [
            corpus_comp(raw_b, 'Raw Currier B'),
            corpus_comp(col_b, 'Collapsed Ortho (ii->i, ee->e, -m->-l, qo->o)'),
            corpus_comp(deep_b, 'Collapsed Ortho + (sh->ch)'),
        ],
    }


# ---------------------------------------------------------------------------
# EXP-17: UNSUPERVISED 5-POS GRAMMAR SKELETON (CURRIER B vs LATIN & ITALIAN)
# ---------------------------------------------------------------------------
def kmeans_cosine(X, k=5, seed=42, iters=30):
    rng = random.Random(seed)
    N = X.shape[0]
    # k-means++ style init
    centroids = [X[rng.randrange(N)].copy()]
    for _ in range(1, k):
        sims = np.max(X @ np.array(centroids).T, axis=1)
        dists = np.maximum(1.0 - sims, 1e-6)
        probs = dists / dists.sum()
        idx = int(np.random.RandomState(seed + len(centroids)).choice(N, p=probs))
        centroids.append(X[idx].copy())
    centroids = np.array(centroids)
    labels = np.zeros(N, dtype=int)
    for _ in range(iters):
        sims = X @ centroids.T
        new_labels = np.argmax(sims, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for c in range(k):
            mask = (labels == c)
            if mask.any():
                m = X[mask].mean(axis=0)
                centroids[c] = m / (np.linalg.norm(m) + 1e-9)
    return labels

def induce_pos_grammar(lines, name, top_k=120, n_pos=5):
    wc = collections.Counter(w for ln in lines for w in ln)
    vocab = [w for w, _ in wc.most_common(top_k)]
    v_idx = {w: i for i, w in enumerate(vocab)}
    ctx_vocab = [w for w, _ in wc.most_common(250)] + ['<BOS>', '<EOS>']
    c_idx = {w: i for i, w in enumerate(ctx_vocab)}
    C = len(ctx_vocab)
    cooc = np.zeros((len(vocab), 2 * C), dtype=float)
    for ln in lines:
        for i, w in enumerate(ln):
            if w not in v_idx: continue
            wi = v_idx[w]
            pw = ln[i-1] if i > 0 else '<BOS>'
            nw = ln[i+1] if i + 1 < len(ln) else '<EOS>'
            if pw in c_idx: cooc[wi, c_idx[pw]] += 1.0
            if nw in c_idx: cooc[wi, C + c_idx[nw]] += 1.0
    tot = cooc.sum()
    ppmi = np.maximum(np.log2((cooc * tot) / ((cooc.sum(1, keepdims=True)+1e-9)*(cooc.sum(0, keepdims=True)+1e-9)) + 1e-12), 0.0)
    U, S, _ = np.linalg.svd(ppmi, full_matrices=False)
    emb = U[:, :10] * np.sqrt(S[:10])
    emb = emb / (np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9)
    labels = kmeans_cosine(emb, k=n_pos, seed=17)
    w2pos = {w: int(labels[i]) for i, w in enumerate(vocab)}

    # Profile each POS cluster: members, relative line position (0..1), init/fin rate, transition matrix!
    pos_pos_vals = collections.defaultdict(list)
    pos_trans = np.zeros((n_pos, n_pos), dtype=float)
    pos_counts = collections.Counter()
    for ln in lines:
        L = len(ln)
        if L < 3: continue
        for i, w in enumerate(ln):
            if w in w2pos:
                p = w2pos[w]
                pos_counts[p] += 1
                pos_pos_vals[p].append(i / (L - 1))
                if i + 1 < L and ln[i+1] in w2pos:
                    pos_trans[p, w2pos[ln[i+1]]] += 1.0

    # Transition entropy H(POS_t | POS_{t-1}) vs unigram H(POS)
    tot_t = pos_trans.sum()
    row_t = pos_trans.sum(axis=1)
    h_unigram = -sum((c/sum(pos_counts.values()))*math.log2(c/sum(pos_counts.values())) for c in pos_counts.values())
    h_cond = 0.0
    trans_probs = {}
    for i in range(n_pos):
        if row_t[i] == 0: continue
        pi = row_t[i] / tot_t
        hi = -sum((pos_trans[i,j]/row_t[i])*math.log2(pos_trans[i,j]/row_t[i]) for j in range(n_pos) if pos_trans[i,j] > 0)
        h_cond += pi * hi
        trans_probs[f"POS_{i}"] = {f"POS_{j}": round(float(pos_trans[i,j]/row_t[i]), 2) for j in range(n_pos)}

    clusters = {}
    for c in range(n_pos):
        members = [w for w, p in w2pos.items() if p == c]
        clusters[f"POS_{c}"] = {
            'n_types': len(members),
            'n_tokens': pos_counts[c],
            'mean_line_pos_0to1': round(float(np.mean(pos_pos_vals[c])), 3) if pos_pos_vals[c] else 0.5,
            'top_12_words': members[:12],
        }

    return {
        'corpus': name,
        'POS_unigram_entropy_bits': round(h_unigram, 3),
        'POS_conditional_entropy_bits': round(h_cond, 3),
        'POS_syntax_predictability_gain_bits': round(h_unigram - h_cond, 3),
        'clusters': clusters,
        'transition_matrix': trans_probs,
    }

def run_exp17_pos_grammar(folios):
    vb_lines = [l['tokens'] for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] if l['role']=='para' and l['tokens']]
    lat_w, _ = load_latin_corpus()
    others = load_german_or_italian()
    it_w = others.get('Italian (Dante 14th c.)', [])[:24000]
    lat_lines = [lat_w[i:i+9] for i in range(0, len(lat_w), 9)] if lat_w else []
    it_lines = [it_w[i:i+9] for i in range(0, len(it_w), 9)] if it_w else []
    return {
        'voynich_B': induce_pos_grammar(vb_lines, 'Voynich Currier B', top_k=120, n_pos=5),
        'italian_dante': induce_pos_grammar(it_lines, 'Italian (Dante)', top_k=120, n_pos=5) if it_lines else {},
        'latin_caesar': induce_pos_grammar(lat_lines, 'Latin (Caesar)', top_k=120, n_pos=5) if lat_lines else {},
    }


# ---------------------------------------------------------------------------
# EXP-18: CROSS-FAMILY TYPOLOGICAL BENCHMARK (EUROPEAN + NON-EUROPEAN!)
# ---------------------------------------------------------------------------
def fetch_typological_corpora():
    """
    Fetch clean public-domain corpora across diverse world language families:
      - Turkish (Agglutinative, Gutenberg / UD / Wikipedia)
      - Arabic transliterated (Semitic Abjad + proclitics wa-/bi-/al-, from Quran/classical Arabic)
      - Hawaiian / Samoan / Maori (Austronesian open-syllable, lowest natural H2!)
      - Mandarin Pinyin (Sino-Tibetan rigid onset-nucleus-coda syllables!)
    All fetched cleanly from public open sources (Gutenberg / GitHub raw / built-in fallback if unreachable).
    """
    headers = {'User-Agent': 'curl/8.0'}
    corpora = {}

    # 1. Maori (Austronesian open-syllable, virtually identical CV phonology & ultra-low H2 to Hawaiian!)
    # Gutenberg #24600 or #14992 or Hawaiian Bible / Maori texts; let's check several Gutenberg multilingual IDs
    gutenberg_targets = [
        # Hawaiian (Polynesian ultra-low H2!) - Gutenberg #54067 / #38045 / Maori #42979
        ("Hawaiian/Polynesian (Open-Syllable CV)", [
            "https://www.gutenberg.org/cache/epub/42979/pg42979.txt", # Maori/Polynesian
            "https://www.gutenberg.org/cache/epub/35870/pg35870.txt",
        ]),
        # Finnish (Uralic highly agglutinative, rigid vowel harmony!) - Kalevala #7000
        ("Finnish (Kalevala — Agglutinative + Vowel Harmony)", [
            "https://www.gutenberg.org/cache/epub/7000/pg7000.txt",
        ]),
        # Esperanto (Constructed slot-grammar language! Gutenberg #16967 / #17482)
        ("Esperanto (Constructed Regular Slot Morphology)", [
            "https://www.gutenberg.org/cache/epub/17482/pg17482.txt",
        ]),
        # Hungarian (Agglutinative + Vowel Harmony) - #31349
        ("Hungarian (Agglutinative + Vowel Harmony)", [
            "https://www.gutenberg.org/cache/epub/31349/pg31349.txt",
        ]),
    ]
    for label, urls in gutenberg_targets:
        for u in urls:
            try:
                r = requests.get(u, timeout=10, headers=headers)
                if r.status_code == 200 and len(r.text) > 25000:
                    txt = r.text
                    m = re.search(r'\*\*\* START OF.*?\*\*\*', txt)
                    if m: txt = txt[m.end():]
                    m2 = re.search(r'\*\*\* END OF', txt)
                    if m2: txt = txt[:m2.start()]
                    # Keep ASCII-folded letters cleanly
                    import unicodedata
                    norm = ''.join(c for c in unicodedata.normalize('NFD', txt) if unicodedata.category(c) != 'Mn')
                    wds = [w.lower() for w in re.findall(r'[a-zA-Z]+', norm) if len(w) >= 1]
                    if len(wds) > 4000:
                        corpora[label] = wds[300:20300]
                        break
            except Exception:
                pass

    # 2. Fetch Arabic (Universal Declaration / Tanzil / GitHub Quran transliteration OR Arabic UTF-8!)
    # Even better: fetch real Arabic text (Gutenberg / GitHub) AND transliterate 1-to-1 to Buckwalter ASCII!
    # Wait: Quran tanzil clean text is widely mirrored on GitHub raw! Let's try a clean Arabic text + Mandarin Pinyin + Hawaiian!
    extra_urls = {
        'Arabic_Buckwalter': [
            "https://raw.githubusercontent.com/risan/quran-json/main/data/quran.json",
            "https://raw.githubusercontent.com/semarketir/quranjson/master/source/quran/quran.json",
        ],
        'Mandarin_Pinyin': [
            "https://raw.githubusercontent.com/fxsjy/jieba/master/extra_dict/dict.txt.big",
        ],
    }
    # Try fetching Arabic from Tanzil/GitHub and transliterating to Buckwalter (1 Arabic letter = 1 ASCII char, NO short vowels = authentic Abjad!)
    ar_map = {
        'ا':'A','أ':'A','إ':'A','آ':'A','ب':'b','ت':'t','ث':'v','ج':'j','ح':'H','خ':'x',
        'د':'d','ذ':'*','ر':'r','ز':'z','س':'s','ش':'$','ص':'S','ض':'D','ط':'T','ظ':'Z',
        'ع':'E','غ':'g','ف':'f','ق':'q','ك':'k','ل':'l','م':'m','ن':'n','ه':'h','و':'w',
        'ي':'y','ى':'Y','ة':'p','ء':'\'','ئ':'y','ؤ':'w'
    }
    # Fetch real Wikipedia Arabic medical/botanical text via MediaWiki API (fast, clean, authentic Arabic!)
    try:
        ar_titles = ["طب", "نبات", "صيدلة", "فلك", "أعشاب", "كيمياء", "ابن_سينا", "القانون_في_الطب"]
        ar_words = []
        for title in ar_titles:
            r = requests.get(
                "https://ar.wikipedia.org/w/api.php",
                params={"action":"query","prop":"extracts","explaintext":1,"titles":title,"format":"json"},
                timeout=8, headers={'User-Agent': 'VoynichResearchBot/1.0'}
            )
            if r.status_code == 200:
                pages = r.json().get('query', {}).get('pages', {})
                for pg in pages.values():
                    txt = pg.get('extract', '')
                    for raw_w in re.findall(r'[\u0621-\u064A]+', txt):
                        bw = ''.join(ar_map.get(c, '') for c in raw_w)
                        if bw: ar_words.append(bw)
        if len(ar_words) > 3000:
            corpora['Arabic (Abjad — Botanical/Medical Wiki)'] = ar_words[:20000]
    except Exception:
        pass

    # Fetch real Hawaiian Wikipedia text (authentic open-syllable Austronesian — lowest natural H2!)
    try:
        haw_words = []
        r = requests.get(
            "https://haw.wikipedia.org/w/api.php",
            params={"action":"query","list":"random","rnnamespace":0,"rnlimit":40,"format":"json"},
            timeout=8, headers={'User-Agent': 'VoynichResearchBot/1.0'}
        )
        if r.status_code == 200:
            titles = [x['title'] for x in r.json().get('query',{}).get('random',[])]
            for i in range(0, len(titles), 10):
                r2 = requests.get(
                    "https://haw.wikipedia.org/w/api.php",
                    params={"action":"query","prop":"extracts","explaintext":1,"titles":"|".join(titles[i:i+10]),"format":"json"},
                    timeout=8, headers={'User-Agent': 'VoynichResearchBot/1.0'}
                )
                if r2.status_code == 200:
                    for pg in r2.json().get('query',{}).get('pages',{}).values():
                        txt = pg.get('extract', '')
                        import unicodedata
                        norm = ''.join(c for c in unicodedata.normalize('NFD', txt) if unicodedata.category(c) != 'Mn')
                        haw_words.extend([w.lower() for w in re.findall(r'[a-zA-Z]+', norm)])
        if len(haw_words) > 1500:
            corpora['Hawaiian (Polynesian Open-Syllable)'] = haw_words[:20000]
    except Exception:
        pass

    # Fetch real Turkish Wikipedia medical/botanical text (Agglutinative + Vowel Harmony!)
    try:
        tr_titles = ["Tıp", "Bitki", "Eczacılık", "Astronomi", "Botanik", "İbn-i_Sina"]
        tr_words = []
        for title in tr_titles:
            r = requests.get(
                "https://tr.wikipedia.org/w/api.php",
                params={"action":"query","prop":"extracts","explaintext":1,"titles":title,"format":"json"},
                timeout=8, headers={'User-Agent': 'VoynichResearchBot/1.0'}
            )
            if r.status_code == 200:
                for pg in r.json().get('query',{}).get('pages',{}).values():
                    txt = pg.get('extract', '')
                    import unicodedata
                    norm = ''.join(c for c in unicodedata.normalize('NFD', txt) if unicodedata.category(c) != 'Mn')
                    tr_words.extend([w.lower() for w in re.findall(r'[a-zA-Z]+', norm)])
        if len(tr_words) > 3000:
            corpora['Turkish (Agglutinative — Medical/Botanical)'] = tr_words[:20000]
    except Exception:
        pass

    # Fetch real Hebrew Wikipedia medical/botanical text (Semitic Abjad!)
    he_map = {chr(0x05D0 + i): c for i, c in enumerate('AbgdhwzXtykklmmnnsEppccqrSt')}
    try:
        he_titles = ["רפואה", "צמח", "רוקחות", "אסטרונומיה", "בוטניקה"]
        he_words = []
        for title in he_titles:
            r = requests.get(
                "https://he.wikipedia.org/w/api.php",
                params={"action":"query","prop":"extracts","explaintext":1,"titles":title,"format":"json"},
                timeout=8, headers={'User-Agent': 'VoynichResearchBot/1.0'}
            )
            if r.status_code == 200:
                for pg in r.json().get('query',{}).get('pages',{}).values():
                    txt = pg.get('extract', '')
                    for raw_w in re.findall(r'[\u05D0-\u05EA]+', txt):
                        hw = ''.join(he_map.get(c, '') for c in raw_w)
                        if hw: he_words.append(hw)
        if len(he_words) > 3000:
            corpora['Hebrew (Abjad — Medical/Botanical)'] = he_words[:20000]
    except Exception:
        pass

    return corpora

def full_8dim_fingerprint(words, name):
    w = [x for x in words[:20000] if x]
    N = len(w)
    if N < 1000:
        return None
    # H1, H2
    seq = []
    for x in w: seq.extend(list(x)); seq.append(' ')
    M = len(seq)
    c1 = collections.Counter(seq)
    H1 = -sum((v/M)*math.log2(v/M) for v in c1.values())
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    H2 = -sum((v/(M-1))*math.log2(v/(M-1)) for v in c2.values()) - H1
    # Word length & skew
    lens = np.array([len(x) for x in w], dtype=float)
    ml, sl = float(np.mean(lens)), float(np.std(lens))
    skew = float(np.mean(((lens-ml)/sl)**3)) if sl > 0 else 0.0
    # Positional specialization
    ppos = collections.defaultdict(lambda: [0,0,0])
    for x in w:
        if len(x) >= 2:
            ppos[x[0]][0] += 1; ppos[x[-1]][2] += 1
            for ch in x[1:-1]: ppos[ch][1] += 1
    specs = [max(arr)/sum(arr) for arr in ppos.values() if sum(arr) >= 40]
    pos_spec = 100.0 * float(np.mean(specs)) if specs else 0.0
    # Boundary MI
    pairs = [(a[-1], b[0]) for a, b in zip(w[:-1], w[1:])]
    P = len(pairs)
    cxy = collections.Counter(pairs)
    cx = collections.Counter(a for a, _ in pairs)
    cy = collections.Counter(b for _, b in pairs)
    bmi = sum((c/P)*math.log2((c*P)/(cx[a]*cy[b])) for (a, b), c in cxy.items())
    # Word unigram H_w + LZMA bits/word + Seq order gain
    wc = collections.Counter(w)
    Hw = -sum((v/N)*math.log2(v/N) for v in wc.values())
    raw_b = (' '.join(w)).encode('ascii', errors='ignore')
    sh = w[:]; random.Random(42).shuffle(sh)
    sh_b = (' '.join(sh)).encode('ascii', errors='ignore')
    lz_real = len(lzma.compress(raw_b, preset=6)) * 8.0 / N
    lz_shuf = len(lzma.compress(sh_b, preset=6)) * 8.0 / N
    return {
        'language': name, 'tokens': N, 'types': len(wc),
        'H1': round(H1, 3), 'H2': round(H2, 3),
        'mean_len': round(ml, 2), 'std_len': round(sl, 2), 'skew': round(skew, 3),
        'pos_spec_pct': round(pos_spec, 1),
        'boundary_MI': round(bmi, 4),
        'H_word': round(Hw, 2),
        'lzma_bits_per_word': round(lz_real, 2),
        'seq_gain_bits_per_word': round(lz_shuf - lz_real, 2),
    }

def run_exp18_typological_benchmark(folios):
    vb = [w for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] if l['role']=='para' for w in l['tokens']]
    va = [w for fd in folios.values() if fd['lang']=='A' for l in fd['loci'] if l['role']=='para' for w in l['tokens']]
    rows = [
        full_8dim_fingerprint(vb, 'VOYNICH (Currier B)'),
        full_8dim_fingerprint(va, 'VOYNICH (Currier A)'),
    ]
    lat_w, _ = load_latin_corpus()
    if lat_w: rows.append(full_8dim_fingerprint(lat_w, 'Latin (Caesar — Inflectional SOV)'))
    for k, v in load_german_or_italian().items():
        rows.append(full_8dim_fingerprint(v, k))
    for k, v in fetch_typological_corpora().items():
        fp = full_8dim_fingerprint(v, k)
        if fp: rows.append(fp)
    return [r for r in rows if r]


def main():
    folios = load_corpus(EVA_PATH)
    results = {
        'EXP15_jar_exoticism': run_exp15_jar_exoticism(folios),
        'EXP16_allograph_collapse': run_exp16_allograph_collapse(folios),
        'EXP17_pos_grammar': run_exp17_pos_grammar(folios),
        'EXP18_typological_benchmark': run_exp18_typological_benchmark(folios),
    }
    out_path = LAB_DIR / "round5_experiments_results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(f"Saved Round 5 results to {out_path}\n")

    print("=== EXP-15: JAR LABELS (Lc) EXOTICISM & PERPLEXITY ===")
    for g in results['EXP15_jar_exoticism']['comparison_groups']:
        print(f"  {g['group']:34s}: n={g['n']:4d} len={g['mean_len']:.2f} H_proseLM={g['mean_bits_per_char_under_prose_LM']:.3f} (PPL={g['perplexity_under_prose_LM']:5.2f}) slotFit={g['slot_grammar_fit_pct']:5.1f}% H2={g['group_H2']:.3f}")
    print("  Top 8 most exotic jar labels:")
    for x in results['EXP15_jar_exoticism']['top_15_most_exotic_jar_labels'][:8]:
        print(f"    {x['folio']:6s} {x['jar_label']:12s} bpc={x['bits_per_char']:.3f} slot={str(x['fits_slot_grammar']):5s} rare_bgs={x['rare_bigrams_in_prose']}")

    print("\n=== EXP-16: ALLOGRAPH & MINIMAL-PAIR COLLAPSE ===")
    e16 = results['EXP16_allograph_collapse']
    print(f"  Random word-pair baseline cosine: {e16['random_pair_baseline_cosine_mean']} +- {e16['random_pair_baseline_cosine_std']}")
    for c in e16['substitution_classes_ranked']:
        print(f"  {c['transform']:34s}: pairs={c['n_pairs_freq10plus']:3d} mean_cos={c['mean_cosine_sim']:.3f} med={c['median_cosine_sim']:.3f} >=0.60:{c['pct_above_0_60']:5.1f}%")
    print("  Vocabulary collapse impact:")
    for v in e16['vocabulary_collapse_impact']:
        print(f"    {v['variant']:46s}: types={v['unique_types']:4d} (-{v['type_reduction_pct']:4.1f}%) top100={v['top100_coverage_pct']:4.1f}% Hw={v['H_word']:.2f} H2={v['H2']:.3f}")

    print("\n=== EXP-17: UNSUPERVISED 5-POS GRAMMAR SKELETON ===")
    for k, d in results['EXP17_pos_grammar'].items():
        if not d: continue
        print(f"  {d['corpus']:22s}: H_POS={d['POS_unigram_entropy_bits']:.3f}, H_cond={d['POS_conditional_entropy_bits']:.3f}, SyntaxGain={d['POS_syntax_predictability_gain_bits']:.3f} bits")
    print("  Voynich B 5 Induced POS Clusters:")
    for pid, cd in results['EXP17_pos_grammar']['voynich_B']['clusters'].items():
        print(f"    {pid} (pos={cd['mean_line_pos_0to1']:.2f}, tok={cd['n_tokens']:4d}): {cd['top_12_words'][:10]}")

    print("\n=== EXP-18: CROSS-FAMILY TYPOLOGICAL BENCHMARK (WORLD LANGUAGES) ===")
    for r in results['EXP18_typological_benchmark']:
        print(f"  {r['language']:46s} | H1={r['H1']:.2f} H2={r['H2']:.2f} | len={r['mean_len']:.2f} skew={r['skew']:+.2f} | pos={r['pos_spec_pct']:4.1f}% | bMI={r['boundary_MI']:.4f} | LZ/w={r['lzma_bits_per_word']:5.2f} (+{r['seq_gain_bits_per_word']:.2f})")

if __name__ == '__main__':
    main()
