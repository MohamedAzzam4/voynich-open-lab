"""
Voynich Manuscript Cryptanalysis — Round 4 Experiments (EXP-11 to EXP-14)
=========================================================================
Executes all 4 Round-3 Handoff Priorities with rigorous null controls:
  EXP-11A: Word-Boundary Re-Segmentation (merging intra-line `...y + qo...` and `...y + lk...`)
           Testing impact on Word-Length Skewness, H2, Boundary MI, and compound-repeat excess vs null!
  EXP-11B: Maximum-Likelihood 2-Word Compound Splitting of the 40 Apothecary Jar Labels (`Lc`)
           with Length-Matched Control Words to verify whether `Lc` are unspaced 2-word compounds!
  EXP-12:  Scribe-by-Scribe Isolation of `-y -> qo-` & Line-Break Collapse (Hands 1, 2, 3, 4, 5
           plus Hand 2 Bio vs Herbal, Hand 3 Recipes vs Herbal) -> Language Law vs Scribal Habit!
  EXP-13:  Unsupervised Distributional Syntax (PPMI + SVD Word Clusters & Universal Function-Word
           Detector comparing Voynich Currier B directly against Latin & 14th-c. Italian!)
  EXP-14:  Structural Forensics of `f76r` Left-Margin Single-Glyph Column, `f66r` Margin Key,
           and `f17r` Top-Margin European Line (from ZL3b metadata + exact line-matching tests!)
"""
import re
import math
import json
import random
import collections
from pathlib import Path
import numpy as np
import sys

SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
LAB_DIR = SCRATCH / "crib_lab"
EVA_PATH = SCRATCH / "ZL3b-n.txt"
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import load_latin_corpus, load_german_or_italian


def basic_word_stats(words):
    words = [w for w in words if w]
    N = len(words)
    lens = np.array([len(w) for w in words], dtype=float)
    ml, sl = float(np.mean(lens)), float(np.std(lens))
    skew = float(np.mean(((lens - ml) / sl) ** 3)) if sl > 0 else 0.0
    # Char H1, H2
    seq = []
    for w in words:
        seq.extend(list(w)); seq.append(' ')
    M = len(seq)
    c1 = collections.Counter(seq)
    H1 = -sum((v/M)*math.log2(v/M) for v in c1.values())
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    Hj2 = -sum((v/(M-1))*math.log2(v/(M-1)) for v in c2.values())
    H2 = Hj2 - H1
    # Boundary MI I(last; first)
    pairs = [(a[-1], b[0]) for a, b in zip(words[:-1], words[1:])]
    P = len(pairs)
    cxy = collections.Counter(pairs)
    cx = collections.Counter(x for x, _ in pairs)
    cy = collections.Counter(y for _, y in pairs)
    bmi = sum((c/P)*math.log2((c*P)/(cx[x]*cy[y])) for (x, y), c in cxy.items())
    # Word unigram entropy & TTR
    wc = collections.Counter(words)
    Hw = -sum((v/N)*math.log2(v/N) for v in wc.values())
    return {
        'tokens': N, 'types': len(wc), 'ttr': round(len(wc)/N, 4),
        'mean_len': round(ml, 3), 'std_len': round(sl, 3), 'skew': round(skew, 3),
        'H1': round(H1, 4), 'H2': round(H2, 4),
        'boundary_MI_bits': round(bmi, 4), 'H_word': round(Hw, 3),
    }


# ---------------------------------------------------------------------------
# EXP-11: RE-SEGMENTATION (`...y + qo...` MERGE & `Lc` JAR COMPOUND SPLITTER)
# ---------------------------------------------------------------------------
def run_exp11_resegmentation(folios):
    # --- 11A: Merge intra-line `...y + qo...` (and `...y + lk...`) in Currier B ---
    raw_b = []
    merged_yqo = []
    merged_yqolk = []
    merged_pairs_yqo = collections.Counter()
    # Also collect all intra-line bigrams in Currier B for PMI / repeat-rate null test!
    all_b_bigrams = []
    for fn, fd in folios.items():
        if fd['lang'] != 'B': continue
        for loc in fd['loci']:
            if loc['role'] != 'para': continue
            toks = loc['tokens']
            raw_b.extend(toks)
            for a, b in zip(toks[:-1], toks[1:]):
                all_b_bigrams.append((a, b))
            # Merge pass 1: ...y + qo...
            i = 0
            while i < len(toks):
                if i + 1 < len(toks) and toks[i].endswith('y') and toks[i+1].startswith('qo'):
                    comb = toks[i] + toks[i+1]
                    merged_yqo.append(comb)
                    merged_pairs_yqo[(toks[i], toks[i+1])] += 1
                    i += 2
                else:
                    merged_yqo.append(toks[i])
                    i += 1
            # Merge pass 2: ...y + (qo... OR lk...)
            i = 0
            while i < len(toks):
                if i + 1 < len(toks) and toks[i].endswith('y') and (toks[i+1].startswith('qo') or toks[i+1].startswith('lk')):
                    merged_yqolk.append(toks[i] + toks[i+1])
                    i += 2
                else:
                    merged_yqolk.append(toks[i])
                    i += 1

    # Test: Do merged `(Xy, qoZ)` pairs repeat MORE than expected under independence (given individual frequencies)?
    n_yqo_tot = sum(merged_pairs_yqo.values())
    yqo_types = len(merged_pairs_yqo)
    yqo_rep_rate = 100.0 * sum(v for v in merged_pairs_yqo.values() if v >= 2) / max(1, n_yqo_tot)
    # Null control: independently pair the exact same left-words and right-words (shuffled 100 times)!
    lefts = [a for (a, b), c in merged_pairs_yqo.items() for _ in range(c)]
    rights = [b for (a, b), c in merged_pairs_yqo.items() for _ in range(c)]
    rng = random.Random(11)
    null_types, null_rep = [], []
    for _ in range(100):
        r_sh = rights[:]
        rng.shuffle(r_sh)
        cc = collections.Counter(zip(lefts, r_sh))
        null_types.append(len(cc))
        null_rep.append(100.0 * sum(v for v in cc.values() if v >= 2) / max(1, n_yqo_tot))

    # --- 11B: Viterbi 2-Word Compound Splitter on the 40 Apothecary Jar Labels (`Lc`) ---
    # Build vocabulary STRICTLY from non-Lc tokens (Prose + Lf + Herbal + Recipes) so ZERO data leakage!
    vocab_all = collections.Counter()
    vocab_herbal = collections.Counter()
    vocab_recipes = collections.Counter()
    lc_labels = []
    prose_long_control = []  # Control: ordinary prose words of length 6-10 (same length dist as Lc!)
    for fn, fd in folios.items():
        for loc in fd['loci']:
            if fd['section'] == 'P' and 'Lc' in loc['loc_type']:
                for w in loc['tokens']:
                    lc_labels.append((fn, loc['loc_num'], w))
                continue
            for w in loc['tokens']:
                vocab_all[w] += 1
                if fd['section'] == 'H': vocab_herbal[w] += 1
                elif fd['section'] == 'S': vocab_recipes[w] += 1
                if loc['role'] == 'para' and 6 <= len(w) <= 10:
                    prose_long_control.append(w)

    total_v = sum(vocab_all.values())

    def best_2split(w: str):
        """Find best split w = w1 + w2 (len(w1)>=2, len(w2)>=2) maximizing log P(w1) + log P(w2)."""
        best = None
        for cut in range(2, len(w) - 1):
            w1, w2 = w[:cut], w[cut:]
            c1, c2 = vocab_all[w1], vocab_all[w2]
            if c1 >= 2 and c2 >= 2:
                score = math.log((c1 / total_v) * (c2 / total_v))
                if best is None or score > best[0]:
                    best = (round(score, 2), w1, w2, c1, c2,
                            vocab_herbal[w1] + vocab_herbal[w2],
                            vocab_recipes[w1] + vocab_recipes[w2])
        return best

    lc_splits = []
    lc_clean_split_cnt = 0
    lc_both_in_hs = 0
    for fn, lnum, w in lc_labels:
        sp = best_2split(w)
        if sp:
            lc_clean_split_cnt += 1
            if (vocab_herbal[sp[1]] + vocab_recipes[sp[1]] > 0) and (vocab_herbal[sp[2]] + vocab_recipes[sp[2]] > 0):
                lc_both_in_hs += 1
        lc_splits.append({
            'folio': fn, 'loc': lnum, 'jar_label': w, 'len': len(w),
            'exact_in_corpus': vocab_all[w],
            'best_split': f"{sp[1]} + {sp[2]}" if sp else None,
            'part_counts': (sp[3], sp[4]) if sp else None,
            'herbal_sum': sp[5] if sp else 0,
            'recipe_sum': sp[6] if sp else 0,
            'log_prob': sp[0] if sp else None,
        })

    # RIGOROUS CONTROL: Sample 400 unique long prose words matched to EXACT length distribution of Lc!
    # Exclude each word from vocab_all? No, best_2split only checks proper substrings (len >= 2, < len(w))!
    by_len = collections.defaultdict(list)
    for w in set(prose_long_control):
        by_len[len(w)].append(w)
    ctrl_splits = 0
    ctrl_total = 0
    ctrl_exact_in_vocab_gt1 = 0
    rng2 = random.Random(40)
    for _ in range(10):
        for _, _, w in lc_labels:
            L = len(w)
            pool = by_len.get(L, by_len[7])
            cw = rng2.choice(pool)
            ctrl_total += 1
            if best_2split(cw) is not None:
                ctrl_splits += 1

    # Also test: How many Lc jar labels are HAPAXES (0 occurrences outside Lc) vs ordinary prose?
    lc_unseen_exact = sum(1 for x in lc_splits if x['exact_in_corpus'] == 0)

    return {
        'EXP11A_resegmentation_currierB': {
            'raw_currierB': basic_word_stats(raw_b),
            'merged_y_plus_qo': basic_word_stats(merged_yqo),
            'merged_y_plus_qo_or_lk': basic_word_stats(merged_yqolk),
            'n_y_qo_merges': n_yqo_tot,
            'y_qo_unique_types': yqo_types,
            'y_qo_null_indep_types_mean': round(float(np.mean(null_types)), 1),
            'y_qo_repeat_token_pct': round(yqo_rep_rate, 2),
            'y_qo_null_repeat_token_pct': round(float(np.mean(null_rep)), 2),
            'top_15_merged_y_qo_compounds': [(f"{a}+{b}", c) for (a, b), c in merged_pairs_yqo.most_common(15)],
        },
        'EXP11B_jar_compound_splitter': {
            'total_jar_labels_Lc': len(lc_labels),
            'unseen_verbatim_outside_Lc_pct': round(100*lc_unseen_exact/len(lc_labels), 1),
            'cleanly_split_into_2_known_words_cnt': lc_clean_split_cnt,
            'cleanly_split_into_2_known_words_pct': round(100*lc_clean_split_cnt/len(lc_labels), 1),
            'both_parts_in_Herbal_or_Recipes_pct': round(100*lc_both_in_hs/len(lc_labels), 1),
            'length_matched_prose_control_split_pct': round(100*ctrl_splits/max(1,ctrl_total), 1),
            'all_40_jar_decompositions': lc_splits,
        }
    }


# ---------------------------------------------------------------------------
# EXP-12: SCRIBE-BY-SCRIBE ISOLATION OF `-y -> qo-` & BOUNDARY MI
# ---------------------------------------------------------------------------
def run_exp12_scribe_isolation(folios):
    # Slices: Hand 1 (A), Hand 2 (All, Bio, Herbal_B), Hand 3 (All, Recipes, Herbal_B), Hand 4, Hand 5
    slices = collections.defaultdict(list)
    for fn, fd in folios.items():
        h = fd['hand']
        sec = fd['section']
        if h in ('1', '2', '3', '4', '5'):
            slices[f"Hand_{h}_ALL"].append((fn, fd))
            if h == '2' and sec in ('B', 'H'):
                slices[f"Hand_2_{sec}"].append((fn, fd))
            if h == '3' and sec in ('S', 'H'):
                slices[f"Hand_3_{sec}"].append((fn, fd))

    out = {}
    for sname, flist in sorted(slices.items()):
        w_qo, w_o = collections.Counter(), collections.Counter()
        c_qo, c_o = collections.Counter(), collections.Counter()
        line_fin_m, line_fin_tot = 0, 0
        med_m, med_tot = 0, 0
        all_pairs = []
        tot_toks = 0
        for fn, fd in flist:
            prev_last = None
            for loc in fd['loci']:
                if loc['role'] != 'para':
                    prev_last = None
                    continue
                toks = loc['tokens']
                tot_toks += len(toks)
                if len(toks) >= 3:
                    line_fin_tot += 1
                    if toks[-1].endswith('m'): line_fin_m += 1
                    for mw in toks[1:-1]:
                        med_tot += 1
                        if mw.endswith('m'): med_m += 1
                if prev_last and not loc['is_para_start']:
                    if toks[0].startswith('qo'): c_qo[prev_last[-1]] += 1
                    elif toks[0].startswith('o'): c_o[prev_last[-1]] += 1
                for a, b in zip(toks[:-1], toks[1:]):
                    all_pairs.append((a[-1], b[0]))
                    if b.startswith('qo'): w_qo[a[-1]] += 1
                    elif b.startswith('o'): w_o[a[-1]] += 1
                prev_last = toks[-1]

        # Compute boundary MI
        P = len(all_pairs)
        bmi = 0.0
        if P > 50:
            cxy = collections.Counter(all_pairs)
            cx = collections.Counter(x for x, _ in all_pairs)
            cy = collections.Counter(y for _, y in all_pairs)
            bmi = sum((c/P)*math.log2((c*P)/(cx[x]*cy[y])) for (x, y), c in cxy.items())

        def yrate(c):
            t = sum(c.values())
            return round(100*c['y']/max(1,t), 1), t

        wy_qo, wn_qo = yrate(w_qo)
        wy_o, wn_o = yrate(w_o)
        cy_qo, cn_qo = yrate(c_qo)
        cy_o, cn_o = yrate(c_o)

        out[sname] = {
            'folios': len(flist), 'prose_tokens': tot_toks,
            'within_y_before_qo_pct': wy_qo, 'within_qo_n': wn_qo,
            'within_y_before_o_pct': wy_o, 'within_o_n': wn_o,
            'within_gap_pct': round(wy_qo - wy_o, 1),
            'cross_y_before_qo_pct': cy_qo, 'cross_qo_n': cn_qo,
            'cross_y_before_o_pct': cy_o, 'cross_o_n': cn_o,
            'cross_gap_pct': round(cy_qo - cy_o, 1),
            'boundary_MI_bits': round(bmi, 4),
            'line_final_m_pct': round(100*line_fin_m/max(1,line_fin_tot), 1),
            'medial_m_pct': round(100*med_m/max(1,med_tot), 2),
        }
    return out


# ---------------------------------------------------------------------------
# EXP-13: UNSUPERVISED DISTRIBUTIONAL SYNTAX & FUNCTION-WORD DETECTOR
# ---------------------------------------------------------------------------
def build_syntactic_profile(doc_list, top_k=60):
    """
    Given a list of documents (each a list of lines, each a list of words), compute:
      1. PPMI + SVD distributional embeddings & tightest syntactic clusters for top_k words
      2. Universal Function-Word Role Fingerprint for top_k words:
         - doc_dispersion (% of docs containing word -> LOW IDF = function word!)
         - line_final_ratio (rate at end of line / overall rate -> prepositions/articles << 1.0!)
         - right_entropy_bits (high = can precede many words like preposition/article!)
         - left_entropy_bits
         - self_repeat_rate (% adjacent w w)
    """
    all_words = [w for doc in doc_list for line in doc for w in line]
    N = len(all_words)
    wc = collections.Counter(all_words)
    top_words = [w for w, _ in wc.most_common(top_k)]
    top_set = set(top_words)
    idx_map = {w: i for i, w in enumerate(top_words)}

    # Context vocabulary: top 250 words + <BOS>/<EOS>
    ctx_vocab = [w for w, _ in wc.most_common(250)] + ['<BOS>', '<EOS>']
    ctx_map = {w: i for i, w in enumerate(ctx_vocab)}
    C = len(ctx_vocab)
    # 2*C context features: [L1 (0..C-1), R1 (C..2C-1)]
    cooc = np.zeros((top_k, 2 * C), dtype=float)

    left_c = collections.defaultdict(collections.Counter)
    right_c = collections.defaultdict(collections.Counter)
    line_init_c = collections.Counter()
    line_fin_c = collections.Counter()
    self_rep_c = collections.Counter()
    total_lines = 0
    doc_df = collections.Counter()

    for doc in doc_list:
        seen_doc = set()
        for line in doc:
            if len(line) < 2: continue
            total_lines += 1
            seen_doc.update(line)
            if line[0] in top_set: line_init_c[line[0]] += 1
            if line[-1] in top_set: line_fin_c[line[-1]] += 1
            for i, w in enumerate(line):
                if w not in top_set: continue
                pw = line[i-1] if i > 0 else '<BOS>'
                nw = line[i+1] if i + 1 < len(line) else '<EOS>'
                left_c[w][pw] += 1
                right_c[w][nw] += 1
                if nw == w: self_rep_c[w] += 1
                wi = idx_map[w]
                if pw in ctx_map: cooc[wi, ctx_map[pw]] += 1.0
                if nw in ctx_map: cooc[wi, C + ctx_map[nw]] += 1.0
        for w in seen_doc:
            if w in top_set: doc_df[w] += 1

    # PPMI matrix -> truncated SVD (12 dims) -> Cosine similarity nearest neighbors!
    tot_co = cooc.sum()
    row_sum = cooc.sum(axis=1, keepdims=True) + 1e-9
    col_sum = cooc.sum(axis=0, keepdims=True) + 1e-9
    pmi = np.log2((cooc * tot_co) / (row_sum * col_sum) + 1e-12)
    ppmi = np.maximum(pmi, 0.0)
    U, S, _ = np.linalg.svd(ppmi, full_matrices=False)
    emb = U[:, :12] * np.sqrt(S[:12])
    norms = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9
    emb_norm = emb / norms
    sim = emb_norm @ emb_norm.T

    def entropy(counter):
        t = sum(counter.values())
        if t == 0: return 0.0
        return -sum((v/t)*math.log2(v/t) for v in counter.values())

    base_fin_rate = total_lines / max(1, N)
    base_init_rate = total_lines / max(1, N)

    roles = []
    for i, w in enumerate(top_words):
        cnt = wc[w]
        fin_ratio = (line_fin_c[w] / cnt) / max(1e-6, base_fin_rate)
        init_ratio = (line_init_c[w] / cnt) / max(1e-6, base_init_rate)
        hl = entropy(left_c[w])
        hr = entropy(right_c[w])
        disp = 100.0 * doc_df[w] / max(1, len(doc_list))
        # Top 4 distributionally nearest syntactic twins!
        nns = sorted([(round(float(sim[i, j]), 3), top_words[j]) for j in range(top_k) if j != i], reverse=True)[:4]
        roles.append({
            'word': w, 'count': cnt, 'len': len(w),
            'doc_dispersion_pct': round(disp, 1),
            'line_init_ratio': round(init_ratio, 2),
            'line_final_ratio': round(fin_ratio, 2),
            'H_left': round(hl, 2), 'H_right': round(hr, 2),
            'H_right_minus_left': round(hr - hl, 2),
            'self_rep_pct': round(100*self_rep_c[w]/cnt, 2),
            'top4_syntactic_twins': [f"{tw}({sc})" for sc, tw in nns],
        })

    # Simple greedy/k-means-free clustering: extract tightest syntactic cliques (sim >= 0.65)
    edges = []
    for i in range(top_k):
        for j in range(i+1, top_k):
            if sim[i, j] >= 0.65:
                edges.append((round(float(sim[i, j]), 3), top_words[i], top_words[j]))
    edges.sort(reverse=True)

    # Identify top Preposition/Article-like candidates:
    # High dispersion (>55%), short (len<=4), low line_final_ratio (<0.85), high H_right!
    func_candidates = [r for r in roles if r['doc_dispersion_pct'] >= 50 and r['line_final_ratio'] <= 0.90]
    func_candidates.sort(key=lambda r: (r['line_final_ratio'], -r['doc_dispersion_pct']))

    return {
        'n_docs': len(doc_list), 'n_tokens': N,
        'top_35_word_roles': roles[:35],
        'top_25_tightest_syntactic_pairs': edges[:25],
        'top_12_preposition_article_like_candidates': func_candidates[:12],
    }

def run_exp13_distributional_syntax(folios):
    # Voynich Currier B (grouped by folio as docs, lines as lines)
    vb_docs = []
    for fn, fd in folios.items():
        if fd['lang'] != 'B': continue
        lines = [l['tokens'] for l in fd['loci'] if l['role'] == 'para' and l['tokens']]
        if lines: vb_docs.append(lines)

    # Voynich Starred Recipes ONLY (`S`)
    vs_docs = []
    for fn, fd in folios.items():
        if fd['section'] != 'S': continue
        lines = [l['tokens'] for l in fd['loci'] if l['role'] == 'para' and l['tokens']]
        if lines: vs_docs.append(lines)

    # Control: Genuine Italian (Dante) chunked into 80-doc × 8-word lines (matching Voynich B doc/line size!)
    others = load_german_or_italian()
    it_w = others.get('Italian (Dante 14th c.)', [])[:24000]
    it_docs = []
    if it_w:
        chunk = 300
        for d in range(0, len(it_w), chunk):
            dw = it_w[d:d+chunk]
            lines = [dw[i:i+9] for i in range(0, len(dw), 9)]
            it_docs.append(lines)

    # Control: Genuine Latin (Caesar)
    lat_w, _ = load_latin_corpus()
    lat_docs = []
    if lat_w:
        chunk = 300
        for d in range(0, len(lat_w), chunk):
            dw = lat_w[d:d+chunk]
            lines = [dw[i:i+9] for i in range(0, len(dw), 9)]
            lat_docs.append(lines)

    return {
        'voynich_currierB': build_syntactic_profile(vb_docs, top_k=60),
        'voynich_recipes_S': build_syntactic_profile(vs_docs, top_k=45),
        'control_italian_dante': build_syntactic_profile(it_docs, top_k=40) if it_docs else {},
        'control_latin_caesar': build_syntactic_profile(lat_docs, top_k=40) if lat_docs else {},
    }


# ---------------------------------------------------------------------------
# EXP-14: FORENSICS OF f76r MARGIN COLUMN, f66r MARGIN KEY, AND f17r TOP LINE
# ---------------------------------------------------------------------------
def run_exp14_margin_forensics(folios):
    raw_lines = EVA_PATH.read_text(encoding='utf-8').splitlines()
    # Extract exact ZL3b comments & loci for f17r, f66r, f76r!
    def grab_folio_raw(target_fn):
        capturing = False
        comments = []
        loci = []
        for ln in raw_lines:
            if re.match(rf'^<{target_fn}>\s', ln):
                capturing = True
                comments.append(ln)
                continue
            if capturing:
                if re.match(r'^<f\d+', ln) and not ln.startswith(f'<{target_fn}.'):
                    break
                if ln.startswith('#'):
                    comments.append(ln)
                elif ln.startswith(f'<{target_fn}.'):
                    loci.append(ln)
        return comments, loci

    c17, l17 = grab_folio_raw('f17r')
    c66, l66 = grab_folio_raw('f66r')
    c76, l76 = grab_folio_raw('f76r')

    # Quantitative test on f76r: match each left-margin glyph (if tagged separately in ZL3b!) against its line!
    f76_margin_glyphs = []
    f76_para_lines = []
    for loc in folios.get('f76r', {'loci': []})['loci']:
        if loc['role'] == 'label' or 'L' in loc['loc_type']:
            f76_margin_glyphs.append((loc['loc_num'], loc['loc_type'], loc['tokens']))
        elif loc['role'] == 'para':
            f76_para_lines.append((loc['loc_num'], loc['tokens']))

    # Check correspondence between f76r margin glyphs and line-initial / line-final / anywhere-in-line!
    f76_match_first_char = 0
    f76_match_last_char = 0
    f76_pairs = []
    # Also check f66r margin glyphs!
    f66_margin_glyphs = []
    f66_para_lines = []
    for loc in folios.get('f66r', {'loci': []})['loci']:
        if 'L' in loc['loc_type']:
            f66_margin_glyphs.append((loc['loc_num'], loc['loc_type'], loc['tokens']))
        elif loc['role'] == 'para':
            f66_para_lines.append((loc['loc_num'], loc['tokens']))

    # Pair margin glyphs with para lines by order if counts are close
    for idx in range(min(len(f76_margin_glyphs), len(f76_para_lines))):
        mg = ''.join(f76_margin_glyphs[idx][2])
        pl = f76_para_lines[idx][1]
        if mg and pl:
            if pl[0].startswith(mg[0]): f76_match_first_char += 1
            if pl[-1].endswith(mg[-1]): f76_match_last_char += 1
            f76_pairs.append((mg, pl[0], pl[-1]))

    return {
        'f17r_zl3b_comments': c17,
        'f66r_zl3b_comments': c66,
        'f66r_margin_glyphs': f66_margin_glyphs,
        'f66r_n_para_lines': len(f66_para_lines),
        'f76r_zl3b_comments': c76,
        'f76r_margin_glyphs': f76_margin_glyphs,
        'f76r_n_para_lines': len(f76_para_lines),
        'f76r_ordered_match_first_char': f76_match_first_char,
        'f76r_ordered_match_last_char': f76_match_last_char,
        'f76r_sample_aligned_pairs': f76_pairs[:15],
    }


def main():
    folios = load_corpus(EVA_PATH)
    res = {
        'EXP11_resegmentation': run_exp11_resegmentation(folios),
        'EXP12_scribe_isolation': run_exp12_scribe_isolation(folios),
        'EXP13_distributional_syntax': run_exp13_distributional_syntax(folios),
        'EXP14_margin_forensics': run_exp14_margin_forensics(folios),
    }
    out_path = LAB_DIR / "round4_experiments_results.json"
    out_path.write_text(json.dumps(res, indent=2), encoding='utf-8')
    print(f"Saved Round 4 results to {out_path}\n")

    print("=== EXP-11A: RE-SEGMENTATION (MERGE ...y + qo...) ===")
    e11a = res['EXP11_resegmentation']['EXP11A_resegmentation_currierB']
    for k in ('raw_currierB', 'merged_y_plus_qo', 'merged_y_plus_qo_or_lk'):
        d = e11a[k]
        print(f"  {k:24s}: len={d['mean_len']:.2f}+-{d['std_len']:.2f}, skew={d['skew']:+.3f}, H2={d['H2']:.4f}, bMI={d['boundary_MI_bits']:.4f}, Hw={d['H_word']:.2f}")
    print(f"  y+qo merges={e11a['n_y_qo_merges']}: unique types={e11a['y_qo_unique_types']} (indep null={e11a['y_qo_null_indep_types_mean']}), rep%={e11a['y_qo_repeat_token_pct']}% (null={e11a['y_qo_null_repeat_token_pct']}%)")
    print(f"  Top 8 merged: {e11a['top_15_merged_y_qo_compounds'][:8]}")

    print("\n=== EXP-11B: JAR COMPOUND SPLITTER (40 Lc LABELS) ===")
    e11b = res['EXP11_resegmentation']['EXP11B_jar_compound_splitter']
    print(f"  Unseen verbatim outside Lc: {e11b['unseen_verbatim_outside_Lc_pct']}%")
    print(f"  Cleanly split into 2 known words: {e11b['cleanly_split_into_2_known_words_cnt']}/40 ({e11b['cleanly_split_into_2_known_words_pct']}%) vs length-matched prose control: {e11b['length_matched_prose_control_split_pct']}%!")
    print(f"  Both parts in Herbal/Recipes: {e11b['both_parts_in_Herbal_or_Recipes_pct']}%")
    for x in e11b['all_40_jar_decompositions']:
        if x['best_split']:
            print(f"    {x['folio']:6s} {x['jar_label']:12s} -> {x['best_split']:16s} counts={x['part_counts']} H={x['herbal_sum']} S={x['recipe_sum']}")

    print("\n=== EXP-12: SCRIBE-BY-SCRIBE ISOLATION ===")
    for sname, d in res['EXP12_scribe_isolation'].items():
        print(f"  {sname:12s} (n={d['prose_tokens']:5d}): within -y->qo={d['within_y_before_qo_pct']:4.1f}% vs o={d['within_y_before_o_pct']:4.1f}% (gap={d['within_gap_pct']:+5.1f}%) | cross gap={d['cross_gap_pct']:+5.1f}% (n={d['cross_qo_n']}) | bMI={d['boundary_MI_bits']:.4f} | fin-m={d['line_final_m_pct']:4.1f}%")

    print("\n=== EXP-13: DISTRIBUTIONAL SYNTAX (TOP TIGHTEST CLUSTERS & PREPOSITION CANDIDATES) ===")
    e13b = res['EXP13_distributional_syntax']['voynich_currierB']
    print("  Top 12 Syntactic Twin Pairs (Voynich Currier B):", e13b['top_25_tightest_syntactic_pairs'][:12])
    print("  Preposition/Article-like candidates (Voynich B):")
    for r in e13b['top_12_preposition_article_like_candidates'][:10]:
        print(f"    {r['word']:8s} cnt={r['count']:3d} disp={r['doc_dispersion_pct']:5.1f}% init={r['line_init_ratio']:.2f} fin={r['line_final_ratio']:.2f} H_L={r['H_left']:.2f} H_R={r['H_right']:.2f} twins={r['top4_syntactic_twins'][:3]}")
    if res['EXP13_distributional_syntax'].get('control_italian_dante'):
        print("  Control — Preposition/Article-like detected in Italian (Dante):")
        for r in res['EXP13_distributional_syntax']['control_italian_dante']['top_12_preposition_article_like_candidates'][:8]:
            print(f"    {r['word']:8s} cnt={r['count']:3d} disp={r['doc_dispersion_pct']:5.1f}% fin={r['line_final_ratio']:.2f} H_R={r['H_right']:.2f}")

    print("\n=== EXP-14: MARGIN FORENSICS (f17r, f66r, f76r) ===")
    e14 = res['EXP14_margin_forensics']
    print("  f17r comments:", e14['f17r_zl3b_comments'][:10])
    print("  f66r margin glyphs:", [x[2] for x in e14['f66r_margin_glyphs']])
    print("  f76r margin glyphs:", [x[2] for x in e14['f76r_margin_glyphs']])
    print(f"  f76r ordered matches: first_char={e14['f76r_ordered_match_first_char']}/{len(e14['f76r_margin_glyphs'])}, last_char={e14['f76r_ordered_match_last_char']}/{len(e14['f76r_margin_glyphs'])}")

if __name__ == '__main__':
    main()
