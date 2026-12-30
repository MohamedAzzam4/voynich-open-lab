import re
import math
import json
import random
import collections
from pathlib import Path
import numpy as np

EVA_PATH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch\ZL3b-n.txt")
OUT_JSON = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch\cryptanalysis_results.json")

SECTION_NAMES = {
    'H': 'Herbal',
    'A': 'Astronomical',
    'Z': 'Zodiac',
    'B': 'Biological',
    'C': 'Cosmological',
    'P': 'Pharmaceutical',
    'S': 'Stars/Recipes',
    'T': 'Text-only',
}

def clean_ivtff_text(raw_text: str):
    """Clean a single IVTFF EVA 2.0 locus line into a list of clean word tokens."""
    # Remove inline comments <!...> and {...}
    s = re.sub(r'<!.*?>', '', raw_text)
    s = re.sub(r'\{.*?\}', '', s)
    # Remove paragraph/gap/drawing markers like <%>, <$>, <->, <~>
    s = re.sub(r'<[^>]*>', '.', s)
    # Resolve uncertain alternates [a:b] -> a
    s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
    # Remove @NNN; special character escapes
    s = re.sub(r'@\d+;', '', s)
    # Replace uncertain spaces ',' with '.' (standard EVA word break; we also check robustness)
    s = s.replace(',', '.')
    # Split on '.' or whitespace
    raw_tokens = re.split(r'[.\s]+', s.strip())
    tokens = []
    for tok in raw_tokens:
        # Remove remaining non-EVA punctuation (!, %, ?, -, =)
        t = re.sub(r'[^a-zA-Z*]', '', tok)
        if not t or '*' in t:
            continue
        tokens.append(t.lower())
    return tokens

def parse_zl3b(path: Path):
    text = path.read_text(encoding='utf-8')
    folios = {}
    current_folio = None
    for line in text.splitlines():
        if not line or line.startswith('#'):
            continue
        m_fol = re.match(r'^<([^>.]+)>\s*<!\s*([^>]+)>', line)
        if m_fol:
            fn = m_fol.group(1)
            meta = dict(re.findall(r'\$([A-Za-z])=([^\s>]+)', m_fol.group(2)))
            current_folio = fn
            folios[fn] = {
                'folio': fn,
                'meta': meta,
                'section': meta.get('I', '?'),
                'lang': meta.get('L', '?'),
                'hand': meta.get('H', '?'),
                'quire': meta.get('Q', '?'),
                'loci': [],
            }
            continue
        m_loc = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', line)
        if m_loc and current_folio:
            fn, loc_num, loc_type, raw_txt = m_loc.groups()
            is_para_start = ('<%>' in raw_txt) or loc_type.startswith('@P')
            is_para_end = ('<$>' in raw_txt) or loc_type.startswith('=P')
            is_label = ('L' in loc_type)
            is_para = ('P' in loc_type)
            is_ring = ('R' in loc_type or 'C' in loc_type)
            tokens = clean_ivtff_text(raw_txt)
            if tokens:
                folios[current_folio]['loci'].append({
                    'loc_num': loc_num,
                    'loc_type': loc_type,
                    'is_para': is_para,
                    'is_para_start': is_para_start,
                    'is_para_end': is_para_end,
                    'is_label': is_label,
                    'is_ring': is_ring,
                    'tokens': tokens,
                })
    return folios

def collapse_eva(word: str):
    """Collapse multi-character EVA glyphs (compound strokes/ligatures) into single abstract tokens."""
    # Order matters: longest ligatures first!
    # Standard EVA bench+gallows ligatures: cth, ckh, cph, cfh; benches: ch, sh; repeated strokes: iii, ii, eee, ee; qo?
    # We test TWO collapsing schemes:
    # Scheme 1 (Orthographic ligatures only: cth/ckh/cph/cfh, ch, sh, ee, ii)
    # Scheme 2 (Aggressive: also qo, iin, dy)
    out = []
    i = 0
    n = len(word)
    while i < n:
        if word[i:i+3] in ('cth', 'ckh', 'cph', 'cfh'):
            out.append(word[i:i+3].upper())
            i += 3
        elif word[i:i+2] in ('ch', 'sh', 'ee', 'ii'):
            out.append(word[i:i+2].upper())
            i += 2
        else:
            out.append(word[i])
            i += 1
    return out

def char_entropies(token_lists, include_space=True):
    """Compute H0, H1, H2 (conditional H(X_t|X_{t-1})), H3 (H(X_t|X_{t-2},X_{t-1})) on symbol sequences."""
    seq = []
    for syms in token_lists:
        seq.extend(syms)
        if include_space:
            seq.append(' ')
    N = len(seq)
    if N < 10:
        return {}
    c1 = collections.Counter(seq)
    V = len(c1)
    H0 = math.log2(V)
    H1 = -sum((v/N) * math.log2(v/N) for v in c1.values())
    
    # H2 = H(X_t | X_{t-1}) = H(X_{t-1}, X_t) - H(X_{t-1})
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    N2 = N - 1
    H_joint2 = -sum((v/N2) * math.log2(v/N2) for v in c2.values())
    H2 = H_joint2 - H1
    
    # H3 = H(X_t | X_{t-2}, X_{t-1}) = H(X_{t-2}, X_{t-1}, X_t) - H(X_{t-2}, X_{t-1})
    c3 = collections.Counter(zip(seq[:-2], seq[1:-1], seq[2:]))
    N3 = N - 2
    H_joint3 = -sum((v/N3) * math.log2(v/N3) for v in c3.values())
    H3 = H_joint3 - H_joint2
    
    # Within-word H2 (excluding spaces completely)
    w_c1 = collections.Counter()
    w_c2 = collections.Counter()
    for syms in token_lists:
        padded = ['^'] + list(syms) + ['$']
        for a in padded[:-1]:
            w_c1[a] += 1
        for a, b in zip(padded[:-1], padded[1:]):
            w_c2[(a, b)] += 1
    tot_w = sum(w_c2.values())
    # Exact conditional entropy H(B|A) = sum_a P(a) * H(B|A=a)
    h2_within = 0.0
    by_a = collections.defaultdict(list)
    for (a, b), cnt in w_c2.items():
        by_a[a].append(cnt)
    for a, cnts in by_a.items():
        pa = sum(cnts) / tot_w
        ha = -sum((c / sum(cnts)) * math.log2(c / sum(cnts)) for c in cnts)
        h2_within += pa * ha

    return {
        'alphabet_size': V,
        'total_symbols': N,
        'H0': round(H0, 4),
        'H1': round(H1, 4),
        'H2': round(H2, 4),
        'H3': round(H3, 4),
        'H2_within_word': round(h2_within, 4),
    }

def zipf_and_heaps(words):
    counts = collections.Counter(words)
    freqs = sorted(counts.values(), reverse=True)
    ranks = np.arange(1, len(freqs) + 1)
    # Fit Zipf on ranks 1..min(2000, len)
    k = min(2000, len(freqs))
    x = np.log10(ranks[:k])
    y = np.log10(freqs[:k])
    slope, intercept = np.polyfit(x, y, 1)
    y_pred = slope * x + intercept
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    
    # Heaps' law: sample 20 points along the corpus
    seen = set()
    ns, vs = [], []
    step = max(1, len(words) // 40)
    for idx, w in enumerate(words, 1):
        seen.add(w)
        if idx % step == 0 or idx == len(words):
            ns.append(idx)
            vs.append(len(seen))
    beta, _ = np.polyfit(np.log10(ns), np.log10(vs), 1)
    
    # Word length distribution
    lens = np.array([len(w) for w in words], dtype=float)
    mean_l = float(np.mean(lens))
    std_l = float(np.std(lens))
    skew = float(np.mean(((lens - mean_l) / std_l) ** 3)) if std_l > 0 else 0.0
    kurt = float(np.mean(((lens - mean_l) / std_l) ** 4) - 3.0) if std_l > 0 else 0.0
    
    # Word-level unigram entropy
    N = len(words)
    H_word = -sum((v/N) * math.log2(v/N) for v in counts.values())
    
    # Hapax legomena (words occurring once)
    hapax = sum(1 for v in counts.values() if v == 1)
    
    return {
        'tokens': N,
        'types': len(counts),
        'ttr': round(len(counts) / N, 4),
        'hapax_ratio_of_types': round(hapax / len(counts), 4),
        'hapax_ratio_of_tokens': round(hapax / N, 4),
        'zipf_alpha': round(-float(slope), 4),
        'zipf_r2': round(float(r2), 4),
        'heaps_beta': round(float(beta), 4),
        'word_len_mean': round(mean_l, 3),
        'word_len_std': round(std_l, 3),
        'word_len_skew': round(skew, 3),
        'word_len_kurtosis': round(kurt, 3),
        'word_entropy_bits': round(H_word, 3),
        'top_25_words': counts.most_common(25),
    }

def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0: return lb
    if lb == 0: return la
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr.append(min(curr[j-1] + 1, prev[j] + 1, prev[j-1] + cost))
        prev = curr
    return prev[-1]

def adjacent_similarity_test(folios):
    """Compare edit distance of real adjacent words vs shuffled within the same folio."""
    adj_dists = []
    exact_repeats = collections.Counter()
    near_repeats = []
    total_adj_pairs = 0
    
    shuf_dists = []
    rng = random.Random(42)
    
    for fn, fdata in folios.items():
        folio_words = []
        for loc in fdata['loci']:
            if not loc['is_para']:
                continue
            toks = loc['tokens']
            folio_words.extend(toks)
            for a, b in zip(toks[:-1], toks[1:]):
                total_adj_pairs += 1
                d = levenshtein(a, b) / max(len(a), len(b))
                adj_dists.append(d)
                if a == b and len(a) >= 2:
                    exact_repeats[(a, fn)] += 1
                elif d <= 0.34 and len(a) >= 4 and len(b) >= 4:
                    near_repeats.append((a, b, fn, round(d, 2)))
        # Shuffled pairs within same folio
        if len(folio_words) > 5:
            shuf = folio_words[:]
            rng.shuffle(shuf)
            for a, b in zip(shuf[:-1], shuf[1:]):
                shuf_dists.append(levenshtein(a, b) / max(len(a), len(b)))
                
    adj_arr = np.array(adj_dists)
    shuf_arr = np.array(shuf_dists)
    # Z-score of difference of means
    se = math.sqrt(np.var(adj_arr)/len(adj_arr) + np.var(shuf_arr)/len(shuf_arr))
    z = (np.mean(adj_arr) - np.mean(shuf_arr)) / se if se > 0 else 0.0
    
    exact_word_counts = collections.Counter()
    for (w, fn), c in exact_repeats.items():
        exact_word_counts[w] += c
        
    return {
        'total_adjacent_pairs': total_adj_pairs,
        'mean_adj_norm_edit_dist': round(float(np.mean(adj_arr)), 4),
        'mean_shuf_norm_edit_dist': round(float(np.mean(shuf_arr)), 4),
        'z_score': round(float(z), 2),
        'exact_repeat_pairs': sum(exact_repeats.values()),
        'exact_repeat_rate_pct': round(100.0 * sum(exact_repeats.values()) / total_adj_pairs, 3),
        'near_repeat_rate_pct': round(100.0 * sum(1 for d in adj_dists if d <= 0.35) / total_adj_pairs, 3),
        'shuf_near_repeat_rate_pct': round(100.0 * sum(1 for d in shuf_dists if d <= 0.35) / len(shuf_dists), 3),
        'top_exact_repeats': exact_word_counts.most_common(15),
        'sample_near_repeats': near_repeats[:20],
    }

def line_position_anomaly(folios):
    """Test whether line-initial, paragraph-initial, medial, and line-final words have radically different distributions."""
    GALLOWS = set('ptkf')
    buckets = {'para_init': [], 'line_init': [], 'medial': [], 'line_final': []}
    for fn, fdata in folios.items():
        for loc in fdata['loci']:
            if not loc['is_para']:
                continue
            toks = loc['tokens']
            if len(toks) < 3:
                continue
            if loc['is_para_start']:
                buckets['para_init'].append(toks[0])
            else:
                buckets['line_init'].append(toks[0])
            buckets['line_final'].append(toks[-1])
            buckets['medial'].extend(toks[1:-1])
            
    stats = {}
    for k, words in buckets.items():
        n = len(words)
        starts_gallows = sum(1 for w in words if w[0] in GALLOWS)
        has_gallows = sum(1 for w in words if any(c in GALLOWS for c in w))
        starts_qo = sum(1 for w in words if w.startswith('qo'))
        ends_m = sum(1 for w in words if w.endswith('m'))
        ends_g = sum(1 for w in words if w.endswith('g'))
        ends_y = sum(1 for w in words if w.endswith('y'))
        ends_n = sum(1 for w in words if w.endswith('n'))
        ends_dy = sum(1 for w in words if w.endswith('dy'))
        mean_len = sum(len(w) for w in words) / n
        stats[k] = {
            'count': n,
            'mean_len': round(mean_len, 3),
            'starts_gallows_pct': round(100.0 * starts_gallows / n, 2),
            'contains_gallows_pct': round(100.0 * has_gallows / n, 2),
            'starts_qo_pct': round(100.0 * starts_qo / n, 2),
            'ends_m_pct': round(100.0 * ends_m / n, 2),
            'ends_g_pct': round(100.0 * ends_g / n, 2),
            'ends_y_pct': round(100.0 * ends_y / n, 2),
            'ends_n_pct': round(100.0 * ends_n / n, 2),
            'ends_dy_pct': round(100.0 * ends_dy / n, 2),
            'top_5': collections.Counter(words).most_common(5),
        }
    return stats

def positional_slot_grammar(words):
    """Measure character positional specialization and slot-grammar coverage."""
    pos_counts = collections.defaultdict(lambda: [0, 0, 0, 0])  # [init, mid, final, single]
    for w in words:
        if len(w) == 1:
            pos_counts[w[0]][3] += 1
        else:
            pos_counts[w[0]][0] += 1
            pos_counts[w[-1]][2] += 1
            for c in w[1:-1]:
                pos_counts[c][1] += 1
    char_pos = {}
    for c, (ini, mid, fin, sgl) in sorted(pos_counts.items()):
        tot = ini + mid + fin + sgl
        if tot < 50:
            continue
        char_pos[c] = {
            'total': tot,
            'init_pct': round(100.0 * ini / tot, 1),
            'mid_pct': round(100.0 * mid / tot, 1),
            'final_pct': round(100.0 * fin / tot, 1),
        }
    # Test strict Voynich slot grammar regex (Crust-Mantle-Core / Stolfi-style)
    # Prefix: optional (qo|q|y|o|d|s|l|r|c)?
    # Core/Mantle: (cth|ckh|cph|cfh|ch|sh|k|t|p|f|d|l|r|s|c|o|a|e|y)?
    # Let's test a VERY compact, disciplined morphological template:
    # [Prefix] + [Gallows/Bench/Core] + [Mid-Vowel] + [Suffix]
    strict_pat = re.compile(
        r'^(qo|o|y|d|s|l|r|c)?'
        r'(cth|ckh|cph|cfh|ch|sh|k|t|p|f|d|l|r|s|c|q|h)?'
        r'(e{1,3}|o|a|y)?'
        r'(k|t|p|f|ch|sh|d|l|r|s)?'
        r'(e{1,2}|o|a)?'
        r'(edy|ey|dy|y|aiin|ain|iin|in|iiin|al|ol|ar|or|am|om|an|on|aiir|air|aldy|oldy|l|r|s|n|m|g|d)?$'
    )
    # Also test an even simpler 3-slot template:
    simple_3slot = re.compile(
        r'^(qo|o|y|d|s|l|r)?'
        r'(cth|ckh|cph|cfh|ch|sh|k|t|p|f|c|d|l|r|s|o|a|e)?'
        r'(e{1,3}|o|a|i{1,3})?'
        r'(dy|ey|y|aiin|ain|iin|in|al|ol|ar|or|am|om|an|on|l|r|s|n|m|g|d)?$'
    )
    strict_match = sum(1 for w in words if strict_pat.match(w))
    simple_match = sum(1 for w in words if simple_3slot.match(w))
    
    # Check 'q' followed by 'o'
    q_total = sum(w.count('q') for w in words)
    qo_init = sum(1 for w in words if w.startswith('qo'))
    q_followed_o = sum(len(re.findall(r'qo', w)) for w in words)
    
    # Check 'i' followed by 'i' or 'n' or 'r' or 'l' or 'm'
    i_next = collections.Counter()
    for w in words:
        for idx, ch in enumerate(w):
            if ch == 'i':
                nxt = w[idx+1] if idx+1 < len(w) else '$'
                i_next[nxt] += 1
                
    return {
        'char_positions': char_pos,
        'simple_3slot_coverage_pct': round(100.0 * simple_match / len(words), 2),
        'strict_slot_coverage_pct': round(100.0 * strict_match / len(words), 2),
        'q_total': q_total,
        'q_followed_by_o_pct': round(100.0 * q_followed_o / q_total, 2) if q_total else 0,
        'q_at_word_start_pct': round(100.0 * qo_init / q_total, 2) if q_total else 0,
        'i_next_char_top5': i_next.most_common(6),
    }

def semantic_topic_specificity(folios):
    """
    Montemurro & Zanette (2013) inspired Information-Theoretic Semantic Test:
    Does word occurrence carry high mutual information with folio/section identity
    compared to a shuffled null model?
    Plus top distinctive words per section (log-odds with Dirichlet prior)
    AND Cross-Section Label Crib Overlap!
    """
    # Collect folio -> words (para + label)
    folio_docs = []
    sec_words = collections.defaultdict(list)
    for fn, fdata in folios.items():
        wds = []
        for loc in fdata['loci']:
            wds.extend(loc['tokens'])
        if len(wds) >= 20:
            folio_docs.append((fn, fdata['section'], fdata['lang'], wds))
        sec_key = fdata['section']
        if sec_key == 'H':
            sec_key = f"H_{fdata['lang']}"  # Split Herbal A vs Herbal B!
        sec_words[sec_key].extend(wds)
        
    # Compute Mutual Information I(Word; Folio) for words appearing >= 5 times
    all_w = [w for _, _, _, wds in folio_docs for w in wds]
    wc = collections.Counter(all_w)
    vocab = {w for w, c in wc.items() if c >= 5}
    
    def compute_mi(docs):
        # P(w, d) over vocabulary words
        pair_cnt = collections.Counter()
        w_cnt = collections.Counter()
        d_cnt = collections.Counter()
        tot = 0
        for d_idx, wds in enumerate(docs):
            for w in wds:
                if w in vocab:
                    pair_cnt[(w, d_idx)] += 1
                    w_cnt[w] += 1
                    d_cnt[d_idx] += 1
                    tot += 1
        mi = 0.0
        for (w, d_idx), c in pair_cnt.items():
            p_wd = c / tot
            p_w = w_cnt[w] / tot
            p_d = d_cnt[d_idx] / tot
            mi += p_wd * math.log2(p_wd / (p_w * p_d))
        return mi
        
    real_docs = [wds for _, _, _, wds in folio_docs]
    real_mi = compute_mi(real_docs)
    
    # Shuffled null model (preserve exact doc lengths and exact global word counts)
    rng = random.Random(123)
    shuf_mis = []
    flat = [w for wds in real_docs for w in wds]
    lengths = [len(wds) for wds in real_docs]
    for _ in range(10):
        rng.shuffle(flat)
        s_docs = []
        pos = 0
        for L in lengths:
            s_docs.append(flat[pos:pos+L])
            pos += L
        shuf_mis.append(compute_mi(s_docs))
    null_mi = float(np.mean(shuf_mis))
    excess_mi = real_mi - null_mi
    
    # Also compute within-Currier-B ONLY (to prove topic specificity is NOT just Currier A vs B!)
    b_docs = [wds for _, _, lg, wds in folio_docs if lg == 'B']
    b_mi = compute_mi(b_docs)
    b_flat = [w for wds in b_docs for w in wds]
    b_lens = [len(wds) for wds in b_docs]
    b_nulls = []
    for _ in range(10):
        rng.shuffle(b_flat)
        sd, p = [], 0
        for L in b_lens:
            sd.append(b_flat[p:p+L]); p += L
        b_nulls.append(compute_mi(sd))
    b_null_mi = float(np.mean(b_nulls))
    
    # Distinctive keywords per section (Monroe et al. log-odds z-score)
    global_c = collections.Counter(all_w)
    global_n = len(all_w)
    sec_keywords = {}
    for sk, wds in sorted(sec_words.items()):
        if len(wds) < 300:
            continue
        sc = collections.Counter(wds)
        sn = len(wds)
        other_n = global_n - sn
        scores = []
        for w, c_in in sc.items():
            if c_in < 8 or len(w) < 2:
                continue
            c_out = global_c[w] - c_in
            # Smoothed log-odds
            a0 = 1.0
            p1 = (c_in + a0) / (sn + a0 * len(global_c))
            p2 = (c_out + a0) / (other_n + a0 * len(global_c))
            lo = math.log((p1 / (1 - p1)) / (p2 / (1 - p2)))
            var = 1.0 / (c_in + a0) + 1.0 / (c_out + a0)
            z = lo / math.sqrt(var)
            scores.append((round(z, 2), w, c_in, c_out))
        scores.sort(reverse=True)
        sec_keywords[sk] = scores[:10]
        
    # Cross-section LABEL CRIB TEST:
    # Extract isolated single/short labels in Pharmaceutical (P), Zodiac (Z), Biological (B)
    labels_by_sec = collections.defaultdict(collections.Counter)
    para_by_sec = collections.defaultdict(collections.Counter)
    for fn, fdata in folios.items():
        sec = fdata['section']
        for loc in fdata['loci']:
            if loc['is_label']:
                for w in loc['tokens']:
                    labels_by_sec[sec][w] += 1
            elif loc['is_para']:
                for w in loc['tokens']:
                    para_by_sec[sec][w] += 1
                    
    # Specifically test Pharmaceutical root/jar labels appearing in Herbal, Recipes, and Biological!
    pharma_labels = set(labels_by_sec['P'].keys())
    zodiac_labels = set(labels_by_sec['Z'].keys())
    bio_labels = set(labels_by_sec['B'].keys())
    
    # Filter to non-trivial content-like labels (len >= 4)
    p_lab4 = {w for w in pharma_labels if len(w) >= 4}
    z_lab4 = {w for w in zodiac_labels if len(w) >= 4}
    
    herbal_vocab = set(para_by_sec['H'].keys())
    recipe_vocab = set(para_by_sec['S'].keys())
    bio_vocab = set(para_by_sec['B'].keys())
    
    p_in_herbal = sorted(p_lab4 & herbal_vocab, key=lambda w: -(para_by_sec['H'][w] + labels_by_sec['P'][w]))
    p_in_recipes = sorted(p_lab4 & recipe_vocab, key=lambda w: -(para_by_sec['S'][w] + labels_by_sec['P'][w]))
    p_in_both_h_s = sorted(p_lab4 & herbal_vocab & recipe_vocab, key=lambda w: -(para_by_sec['H'][w] + para_by_sec['S'][w]))
    z_in_recipes = sorted(z_lab4 & recipe_vocab, key=lambda w: -(para_by_sec['S'][w] + labels_by_sec['Z'][w]))
    
    # Exclusive/rare pharma labels that appear ONLY in Herbal or Recipes (not high-frequency stop words)
    rare_p_links = []
    for w in p_lab4:
        if global_c[w] <= 25:
            in_h = para_by_sec['H'][w]
            in_s = para_by_sec['S'][w]
            in_b = para_by_sec['B'][w]
            if in_h > 0 or in_s > 0:
                rare_p_links.append((w, labels_by_sec['P'][w], in_h, in_s, in_b))
    rare_p_links.sort(key=lambda x: -(x[2] + x[3]))
    
    return {
        'mi_word_folio_real_bits': round(real_mi, 4),
        'mi_word_folio_null_bits': round(null_mi, 4),
        'mi_excess_signal_bits': round(excess_mi, 4),
        'mi_currierB_only_real_bits': round(b_mi, 4),
        'mi_currierB_only_null_bits': round(b_null_mi, 4),
        'mi_currierB_excess_bits': round(b_mi - b_null_mi, 4),
        'section_distinctive_keywords': sec_keywords,
        'label_counts': {k: sum(v.values()) for k, v in labels_by_sec.items()},
        'label_unique_types': {k: len(v) for k, v in labels_by_sec.items()},
        'pharma_labels_len4_count': len(p_lab4),
        'pharma_labels_in_herbal_count': len(p_in_herbal),
        'pharma_labels_in_recipes_count': len(p_in_recipes),
        'pharma_labels_in_both_herbal_and_recipes_count': len(p_in_both_h_s),
        'top_pharma_labels_shared_herbal_recipes': p_in_both_h_s[:20],
        'rare_pharma_label_cross_refs_word_P_H_S_B': rare_p_links[:20],
        'zodiac_labels_len4_count': len(z_lab4),
        'zodiac_labels_in_recipes_count': len(z_in_recipes),
        'top_zodiac_labels_in_recipes': z_in_recipes[:15],
    }

def currier_ab_unsupervised_check(folios):
    """Verify how cleanly Currier A and B separate via simple morphological markers (qo-, -edy, -ey, -ol, -aiin)."""
    a_words, b_words = [], []
    per_hand = collections.defaultdict(list)
    for fn, fdata in folios.items():
        wds = [w for loc in fdata['loci'] for w in loc['tokens']]
        if fdata['lang'] == 'A':
            a_words.extend(wds)
        elif fdata['lang'] == 'B':
            b_words.extend(wds)
        if fdata['hand'] in ('1', '2', '3', '4', '5'):
            per_hand[fdata['hand']].extend(wds)
            
    def profile(wds):
        n = len(wds)
        return {
            'tokens': n,
            'starts_qo_pct': round(100.0 * sum(1 for w in wds if w.startswith('qo')) / n, 2),
            'ends_edy_pct': round(100.0 * sum(1 for w in wds if w.endswith('edy')) / n, 2),
            'ends_dy_pct': round(100.0 * sum(1 for w in wds if w.endswith('dy')) / n, 2),
            'ends_ol_pct': round(100.0 * sum(1 for w in wds if w.endswith('ol')) / n, 2),
            'ends_aiin_pct': round(100.0 * sum(1 for w in wds if w.endswith('aiin')) / n, 2),
            'contains_ch_pct': round(100.0 * sum(1 for w in wds if 'ch' in w) / n, 2),
            'contains_sh_pct': round(100.0 * sum(1 for w in wds if 'sh' in w) / n, 2),
            'daiin_pct': round(100.0 * sum(1 for w in wds if w == 'daiin') / n, 2),
            'chedy_pct': round(100.0 * sum(1 for w in wds if w == 'chedy') / n, 2),
            'shedy_pct': round(100.0 * sum(1 for w in wds if w == 'shedy') / n, 2),
        }
        
    # Unsupervised accuracy of classifying Currier A vs B using ONLY `-edy` rate!
    correct, total = 0, 0
    for fn, fdata in folios.items():
        if fdata['lang'] not in ('A', 'B'):
            continue
        wds = [w for loc in fdata['loci'] for w in loc['tokens']]
        if len(wds) < 30:
            continue
        edy_rate = sum(1 for w in wds if w.endswith('edy')) / len(wds)
        pred = 'B' if edy_rate >= 0.03 else 'A'
        if pred == fdata['lang']:
            correct += 1
        total += 1
        
    return {
        'currier_A': profile(a_words),
        'currier_B': profile(b_words),
        'single_feature_edy_classifier_acc_pct': round(100.0 * correct / total, 2),
        'classified_folios': total,
        'hands_profile': {h: profile(wds) for h, wds in sorted(per_hand.items())},
    }

def main():
    folios = parse_zl3b(EVA_PATH)
    all_words = []
    a_words, b_words = [], []
    sec_counts = collections.Counter()
    sec_tokens = collections.Counter()
    
    for fn, fdata in folios.items():
        sec_counts[fdata['section']] += 1
        wds = [w for loc in fdata['loci'] for w in loc['tokens']]
        all_words.extend(wds)
        sec_tokens[fdata['section']] += len(wds)
        if fdata['lang'] == 'A':
            a_words.extend(wds)
        elif fdata['lang'] == 'B':
            b_words.extend(wds)

    results = {
        'inventory': {
            'total_folios': len(folios),
            'total_tokens': len(all_words),
            'currier_A_tokens': len(a_words),
            'currier_B_tokens': len(b_words),
            'folios_by_section': {SECTION_NAMES.get(k, k): v for k, v in sec_counts.items()},
            'tokens_by_section': {SECTION_NAMES.get(k, k): v for k, v in sec_tokens.items()},
        },
        'cross_verify_samples': {
            'f1r_line1': folios['f1r']['loci'][0]['tokens'] if 'f1r' in folios else [],
            'f4v_line1': folios['f4v']['loci'][0]['tokens'] if 'f4v' in folios else [],
            'f70v2_pisces_sample_labels': [l['tokens'] for l in folios.get('f70v2', {'loci':[]})['loci'] if l['is_label']][:8],
            'f104r_line1': folios['f104r']['loci'][0]['tokens'] if 'f104r' in folios else [],
        },
        'entropy_raw_eva_all': char_entropies([list(w) for w in all_words]),
        'entropy_collapsed_eva_all': char_entropies([collapse_eva(w) for w in all_words]),
        'entropy_raw_currier_A': char_entropies([list(w) for w in a_words]),
        'entropy_raw_currier_B': char_entropies([list(w) for w in b_words]),
        'entropy_collapsed_currier_B': char_entropies([collapse_eva(w) for w in b_words]),
        'zipf_heaps_all': zipf_and_heaps(all_words),
        'zipf_heaps_currier_A': zipf_and_heaps(a_words),
        'zipf_heaps_currier_B': zipf_and_heaps(b_words),
        'slot_grammar': positional_slot_grammar(all_words),
        'line_position_anomaly': line_position_anomaly(folios),
        'adjacent_similarity': adjacent_similarity_test(folios),
        'semantic_topic_test': semantic_topic_specificity(folios),
        'currier_ab_analysis': currier_ab_unsupervised_check(folios),
    }
    
    OUT_JSON.write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(json.dumps(results, indent=2))

if __name__ == '__main__':
    main()
