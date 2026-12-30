"""
Voynich Manuscript Cryptanalysis — Round 9 Closing Experiments (EXP-29 & EXP-30)
================================================================================
  EXP-29: The Great `{q, e, y, i}` Semantic Unification Test
          - Tests whether stripping the Round-8 empirically proven non-semantic layer
            (`{q, e, y}` and `{q, e, y, i}`) collapses the Currier A vs Currier B divide!
          - Strictly controls for topic by comparing:
              JSD(Herbal_A, Herbal_B)  vs  JSD(Herbal_A, Bio_B)  vs  JSD(Herbal_B, Bio_B)
            BEFORE and AFTER stripping `{q, e, y}` and `{q, e, y, i}`!
          - Measures combined Excess Word-to-Folio Topic MI and Same-Folio Pharma Enrichment!
  EXP-30: Repeat-Lag Decay Curve (Lag 1..10) & Bursty Continuation Proof
          - Measures exact conditional repeat chain probabilities:
              P(w_i == w_{i-1}), P(w_{i+1} == w_i | w_i == w_{i-1}), P(4th | 3rd)
            vs memoryless independent-collision expectation!
          - Computes the complete Repetition-Lag Decay Curve (lag k = 1, 2, 3, ..., 10)
            for Voynich A, Voynich B, Genuine Latin, 14th-c. Italian, German Medical, and
            Lossy Slot Cipher (Model B1) — revealing whether lag=1 is SUPPRESSED (natural
            languages) or PEAKED (monotonic local echo)!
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
from run_round3_experiments import js_divergence
from run_round7_experiments import encode_calibrated_slot_cipher
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import load_latin_corpus, load_german_or_italian


# ---------------------------------------------------------------------------
# EXP-29: {q, e, y, i} SEMANTIC UNIFICATION TEST (CURRIER A vs CURRIER B!)
# ---------------------------------------------------------------------------
def cosine_counters(c1: collections.Counter, c2: collections.Counter) -> float:
    keys = set(c1.keys()) & set(c2.keys())
    num = sum(c1[k] * c2[k] for k in keys)
    d1 = math.sqrt(sum(v * v for v in c1.values()))
    d2 = math.sqrt(sum(v * v for v in c2.values()))
    return num / max(1e-9, d1 * d2)

def compute_excess_topic_mi(docs, n_shuf=5):
    lengths = [len(d) for d in docs]
    flat = [w for d in docs for w in d if w]
    wc = collections.Counter(flat)
    vocab = {w for w, c in wc.items() if c >= 3}

    def calc_mi(dlist):
        pair_c, w_c, d_c = collections.Counter(), collections.Counter(), collections.Counter()
        tot = 0
        for di, d in enumerate(dlist):
            for w in d:
                if w in vocab:
                    pair_c[(w, di)] += 1; w_c[w] += 1; d_c[di] += 1; tot += 1
        if tot == 0: return 0.0
        return sum((c/tot)*math.log2((c*tot)/(w_c[w]*d_c[di])) for (w, di), c in pair_c.items())

    real_mi = calc_mi(docs)
    rng = random.Random(29)
    all_toks = [w for d in docs for w in d]
    nulls = []
    for _ in range(n_shuf):
        sh = all_toks[:]
        rng.shuffle(sh)
        sd, pos = [], 0
        for L in lengths:
            sd.append(sh[pos:pos+L]); pos += L
        nulls.append(calc_mi(sd))
    return round(real_mi, 4), round(float(np.mean(nulls)), 4), round(real_mi - float(np.mean(nulls)), 4)

def run_exp29_unification(folios):
    # Separate cleanly: Herbal_A, Herbal_B, Bio_B, Recipes_B, and all folios (>=30 words)
    def extract_buckets(transform_fn):
        buckets = collections.defaultdict(collections.Counter)
        docs = []
        pharma_labs = []
        pharma_paras = {}
        folio_vecs = []  # (fn, sec, lang, Counter)
        for fn, fd in folios.items():
            wds = []
            p_para = collections.Counter()
            for loc in fd['loci']:
                tw = [transform_fn(w) for w in loc['tokens']]
                tw = [x for x in tw if x]
                wds.extend(tw)
                if fd['section'] == 'P':
                    if loc['role'] == 'label':
                        for raw_w, x in zip(loc['tokens'], tw):
                            if len(raw_w) >= 4 and len(x) >= 2:
                                pharma_labs.append((raw_w, x, fn))
                    elif loc['role'] == 'para':
                        p_para.update(tw)
            if fd['section'] == 'P':
                pharma_paras[fn] = p_para
            if len(wds) >= 30:
                docs.append(wds)
                if fd['section'] in ('H', 'B', 'S') and fd['lang'] in ('A', 'B'):
                    folio_vecs.append((fn, fd['section'], fd['lang'], collections.Counter(wds)))
            key = f"{fd['section']}_{fd['lang']}"
            buckets[key].update(wds)

        # JSD & Cosine comparisons!
        jsd_HA_HB = round(js_divergence(buckets['H_A'], buckets['H_B']), 4)
        jsd_HA_BB = round(js_divergence(buckets['H_A'], buckets['B_B']), 4)
        jsd_HB_BB = round(js_divergence(buckets['H_B'], buckets['B_B']), 4)
        jsd_HB_SB = round(js_divergence(buckets['H_B'], buckets['S_B']), 4)
        jsd_HA_SB = round(js_divergence(buckets['H_A'], buckets['S_B']), 4)
        cos_HA_HB = round(cosine_counters(buckets['H_A'], buckets['H_B']), 4)
        cos_HA_BB = round(cosine_counters(buckets['H_A'], buckets['B_B']), 4)
        cos_HB_BB = round(cosine_counters(buckets['H_B'], buckets['B_B']), 4)

        # Also test a simple linear/Naive-Bayes Currier A vs B classifier accuracy on Herbal A vs Herbal B folios!
        # Wait: measure nearest-centroid (Cosine to Herbal_A vs Herbal_B centroid, leave-one-out!)
        h_folios = [(fn, lg, cnt) for fn, sec, lg, cnt in folio_vecs if sec == 'H']
        loo_correct = 0
        for idx, (fn, lg, cnt) in enumerate(h_folios):
            cA = buckets['H_A'].copy()
            cB = buckets['H_B'].copy()
            if lg == 'A': cA.subtract(cnt); cA = +cA
            else: cB.subtract(cnt); cB = +cB
            pred = 'A' if cosine_counters(cnt, cA) >= cosine_counters(cnt, cB) else 'B'
            if pred == lg: loo_correct += 1
        loo_acc = round(100.0 * loo_correct / max(1, len(h_folios)), 1)

        # Same-folio Pharma enrichment!
        sh, st, oh, ot = 0, 0, 0, 0
        for raw_w, x, fn in pharma_labs:
            st += 1
            if pharma_paras[fn][x] > 0: sh += 1
            for ofn, oc in pharma_paras.items():
                if ofn != fn:
                    ot += 1
                    if oc[x] > 0: oh += 1
        p_same = round(100*sh/max(1,st), 2)
        p_other = round(100*oh/max(1,ot), 2)
        p_enr = round((sh/max(1,st))/max(1e-6, oh/max(1,ot)), 2)

        # Global Excess Topic MI!
        rm, nm, ex = compute_excess_topic_mi(docs, n_shuf=5)

        # Top 10 shared words in Herbal A and Herbal B after transform
        top_HA = buckets['H_A'].most_common(10)
        top_HB = buckets['H_B'].most_common(10)

        return {
            'JSD_HerbalA_vs_HerbalB': jsd_HA_HB,
            'JSD_HerbalB_vs_BioB': jsd_HB_BB,
            'JSD_HerbalA_vs_BioB': jsd_HA_BB,
            'JSD_HerbalB_vs_RecipesB': jsd_HB_SB,
            'JSD_HerbalA_vs_RecipesB': jsd_HA_SB,
            'Cosine_HerbalA_vs_HerbalB': cos_HA_HB,
            'Cosine_HerbalB_vs_BioB': cos_HB_BB,
            'Cosine_HerbalA_vs_BioB': cos_HA_BB,
            'LOO_HerbalA_vs_HerbalB_classifier_acc_pct': loo_acc,
            'pharma_same_folio_pct': p_same,
            'pharma_other_folio_pct': p_other,
            'pharma_enrichment_ratio': p_enr,
            'global_excess_topic_MI_bits': ex,
            'top10_HerbalA': top_HA[:8],
            'top10_HerbalB': top_HB[:8],
        }

    transforms = [
        ('0_Raw_EVA', lambda w: w),
        ('1_Strip_q_only', lambda w: w.replace('q', '')),
        ('2_Strip_q_e_y', lambda w: re.sub(r'[qey]', '', w)),
        ('3_Strip_q_e_y_i', lambda w: re.sub(r'[qeyi]', '', w)),
        ('4_Strip_q_e_y_i_l', lambda w: re.sub(r'[qeyil]', '', w)),
        ('5_Keep_ONLY_Semantic_Core_d_o_a_r_h_k_m_f', lambda w: re.sub(r'[^doarhkmf]', '', w)),
    ]
    out = {}
    for name, fn in transforms:
        out[name] = extract_buckets(fn)
    return out


# ---------------------------------------------------------------------------
# EXP-30: REPEAT-LAG DECAY CURVE (LAG 1..10) & BURSTY CONTINUATION PROOF!
# ---------------------------------------------------------------------------
def lag_repeat_curve(lines, max_lag=10):
    """
    Compute exact within-line word repetition rate at lags k = 1..max_lag (for len(w) >= 2),
    PLUS shuffled-within-line / shuffled-corpus baseline at every lag!
    """
    obs_hits = [0] * (max_lag + 1)
    obs_tot = [0] * (max_lag + 1)
    for ln in lines:
        L = len(ln)
        for i in range(L):
            if len(ln[i]) < 2: continue
            for k in range(1, max_lag + 1):
                if i + k < L:
                    obs_tot[k] += 1
                    if ln[i] == ln[i + k]:
                        obs_hits[k] += 1
    rates = {k: round(100.0 * obs_hits[k] / max(1, obs_tot[k]), 3) for k in range(1, max_lag + 1)}

    # Also compute exact conditional continuation chain:
    # P(w[i+1]==w[i]), P(w[i+2]==w[i] | w[i+1]==w[i]), P(w[i+3]==w[i] | w[i+2]==w[i+1]==w[i])
    c1_tot, c1_hit = 0, 0
    c2_tot, c2_hit = 0, 0
    c3_tot, c3_hit = 0, 0
    for ln in lines:
        L = len(ln)
        for i in range(L - 1):
            if len(ln[i]) < 2: continue
            c1_tot += 1
            if ln[i] == ln[i+1]:
                c1_hit += 1
                if i + 2 < L:
                    c2_tot += 1
                    if ln[i] == ln[i+2]:
                        c2_hit += 1
                        if i + 3 < L:
                            c3_tot += 1
                            if ln[i] == ln[i+3]:
                                c3_hit += 1

    # Shuffled-corpus baseline (same line lengths, completely random word order)
    flat = [w for ln in lines for w in ln]
    rng = random.Random(30)
    rng.shuffle(flat)
    sh_hits, sh_tot = 0, 0
    for a, b in zip(flat[:-1], flat[1:]):
        if len(a) >= 2:
            sh_tot += 1
            if a == b: sh_hits += 1
    base_rate = round(100.0 * sh_hits / max(1, sh_tot), 3)

    p1 = c1_hit / max(1, c1_tot)
    p2_given_1 = c2_hit / max(1, c2_tot)
    p3_given_2 = c3_hit / max(1, c3_tot)

    return {
        'shuffled_random_baseline_pct': base_rate,
        'lag_rates_pct': rates,
        'lag1_to_lag2_ratio': round(rates[1] / max(1e-6, rates[2]), 2),
        'lag1_to_baseline_ratio': round(rates[1] / max(1e-6, base_rate), 2),
        'chain_P_2nd_repeat_pct': round(100 * p1, 3),
        'chain_P_3rd_given_2nd_pct': round(100 * p2_given_1, 2),
        'chain_P_4th_given_3rd_pct': round(100 * p3_given_2, 2),
        'burstiness_multiplier_P3_over_P2': round(p2_given_1 / max(1e-9, p1), 2),
        'counts_pairs_doubles_triples_quads': [c1_tot, c1_hit, c2_hit, c3_hit],
    }

def run_exp30_repeat_lag_curve(folios):
    va_lines = [l['tokens'] for fd in folios.values() if fd['lang']=='A' for l in fd['loci'] if l['role']=='para' and l['tokens']]
    vb_lines = [l['tokens'] for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] if l['role']=='para' and l['tokens']]
    vall_lines = [l['tokens'] for fd in folios.values() for l in fd['loci'] if l['role']=='para' and l['tokens']]

    lat_w, _ = load_latin_corpus()
    others = load_german_or_italian()
    it_w = others.get('Italian (Dante 14th c.)', [])[:20000]
    de_w = others.get('German (Goethe Faust)', [])[:20000]

    # Also test continuous 20-word windows for natural languages so line wrap doesn't truncate lag 1..10!
    def chunk_lines(wds, L=12):
        return [wds[i:i+L] for i in range(0, len(wds), L)]

    # Also test our Round-7 Lossy Slot Cipher (`1core_coarse` on Latin)!
    enc_lat_lines, _ = encode_calibrated_slot_cipher(lat_w[:20000], mode='1core_coarse', line_len=12)

    # Also check: What words immediately PRECEDE and FOLLOW all 290 exact repeats in Voynich?
    prev_of_rep = collections.Counter()
    next_of_rep = collections.Counter()
    for ln in vall_lines:
        for i in range(len(ln) - 1):
            if ln[i] == ln[i+1] and len(ln[i]) >= 2:
                if i > 0: prev_of_rep[ln[i-1]] += 1
                if i + 2 < len(ln): next_of_rep[ln[i+2]] += 1

    return {
        'Voynich_ALL_Prose': lag_repeat_curve(vall_lines, max_lag=8),
        'Voynich_Currier_A': lag_repeat_curve(va_lines, max_lag=8),
        'Voynich_Currier_B': lag_repeat_curve(vb_lines, max_lag=8),
        'Latin_Caesar': lag_repeat_curve(chunk_lines(lat_w[:20000]), max_lag=8) if lat_w else {},
        'Italian_Dante': lag_repeat_curve(chunk_lines(it_w), max_lag=8) if it_w else {},
        'German_Goethe': lag_repeat_curve(chunk_lines(de_w), max_lag=8) if de_w else {},
        'Lossy_Slot_Cipher_Latin': lag_repeat_curve(enc_lat_lines, max_lag=8),
        'voynich_repeat_context_top10_prev': prev_of_rep.most_common(10),
        'voynich_repeat_context_top10_next': next_of_rep.most_common(10),
    }


def main():
    folios = load_corpus(EVA_PATH)
    res = {
        'EXP29_qeyi_unification': run_exp29_unification(folios),
        'EXP30_repeat_lag_curve': run_exp30_repeat_lag_curve(folios),
    }
    out_path = LAB_DIR / "round9_experiments_results.json"
    out_path.write_text(json.dumps(res, indent=2), encoding='utf-8')
    print(f"Saved Round 9 results to {out_path}\n")

    print("=== EXP-29: {q, e, y, i} UNIFICATION TEST (HERBAL A vs HERBAL B!) ===")
    for name, d in res['EXP29_qeyi_unification'].items():
        print(f"  {name:42s} | JSD(HA,HB)={d['JSD_HerbalA_vs_HerbalB']:.4f} | JSD(HB,Bio)={d['JSD_HerbalB_vs_BioB']:.4f} | Cos(HA,HB)={d['Cosine_HerbalA_vs_HerbalB']:.4f} | LOO_AB_acc={d['LOO_HerbalA_vs_HerbalB_classifier_acc_pct']:5.1f}% | TopicMI={d['global_excess_topic_MI_bits']:.4f} | PharmaEnr={d['pharma_enrichment_ratio']:.2f}x")

    print("\n=== EXP-30: REPETITION-LAG DECAY CURVE (LAG 1..8) & BURSTY CONTINUATION ===")
    for k in ('Voynich_ALL_Prose', 'Voynich_Currier_A', 'Voynich_Currier_B', 'Latin_Caesar', 'Italian_Dante', 'German_Goethe', 'Lossy_Slot_Cipher_Latin'):
        d = res['EXP30_repeat_lag_curve'].get(k, {})
        if not d: continue
        lr = d['lag_rates_pct']
        lags_str = ' '.join(f"L{j}={lr[j]:.2f}%" for j in range(1, 7))
        print(f"  {k:24s} | base={d['shuffled_random_baseline_pct']:.2f}% | {lags_str} | L1/L2={d['lag1_to_lag2_ratio']:.2f} | P2={d['chain_P_2nd_repeat_pct']:.2f}% -> P3|2={d['chain_P_3rd_given_2nd_pct']:.2f}% (burst={d['burstiness_multiplier_P3_over_P2']}x)")

if __name__ == '__main__':
    main()
