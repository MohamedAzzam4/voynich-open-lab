"""
EXP-6 Deep Verification & Visual PDF Matching:
  1. Test 1B: q-detachment hypothesis (does stripping 'q-' from prose link directly to 'o-' labels,
     and does it raise same-folio Pharma paragraph->label mention rate?)
  2. Test 4B: Strict length>=5 & section-aligned Bax key validation (eliminating 3-4 letter collision artifact)
  3. Test 3D: Gallows-'p' Line-1 bias control for opchy/opchor, plus exact top Herbal-Pharma rare pairs
  4. Inspection of EXP-2/3/4/5 detailed hits + f68r3 Pleiades 7-star labels
"""
import re
import json
import random
import collections
from pathlib import Path
import numpy as np

SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
LAB_DIR = SCRATCH / "crib_lab"
EVA_PATH = SCRATCH / "ZL3b-n.txt"

import sys
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus, collapse_glyphs, levenshtein, CRIB_LEXICON

def main():
    folios = load_corpus(EVA_PATH)
    prev = json.loads((LAB_DIR / "crib_experiments_results.json").read_text(encoding='utf-8'))

    # --- 1. q-DETACHMENT HYPOTHESIS (qoX in prose <-> oX in labels) ---
    prose_qo_twins = collections.Counter()  # oX -> count of qoX in prose
    prose_o_counts = collections.Counter()  # oX -> count of oX in prose
    label_o_counts = collections.Counter()  # oX -> count of oX in labels
    for fn, fd in folios.items():
        for loc in fd['loci']:
            for w in loc['tokens']:
                if loc['role'] == 'para':
                    if w.startswith('qo') and len(w) >= 4:
                        prose_qo_twins[w[1:]] += 1
                    elif w.startswith('o') and len(w) >= 3:
                        prose_o_counts[w] += 1
                elif loc['role'] == 'label':
                    if w.startswith('o') and len(w) >= 3:
                        label_o_counts[w] += 1

    o_label_types = set(label_o_counts.keys())
    with_qo_twin = o_label_types & set(prose_qo_twins.keys())
    with_o_prose = o_label_types & set(prose_o_counts.keys())
    top_qo_pairs = []
    for ox in sorted(with_qo_twin, key=lambda x: -(label_o_counts[x] + prose_qo_twins[x]))[:20]:
        top_qo_pairs.append({
            'label_oX': ox,
            'label_count': label_o_counts[ox],
            'prose_qoX': 'q' + ox,
            'prose_qoX_count': prose_qo_twins[ox],
            'prose_bare_oX_count': prose_o_counts[ox],
        })

    # Re-test Same-Folio Pharma Paragraph -> Own Labels AFTER stripping 'q-' and line-final '-m'->'-l/-r'!
    pharma_labels = []
    pharma_para_raw = {}
    pharma_para_deq = {}
    for fn, fd in folios.items():
        if fd['section'] != 'P': continue
        raw_c, deq_c = collections.Counter(), collections.Counter()
        for loc in fd['loci']:
            if loc['role'] == 'label':
                for w in loc['tokens']:
                    if len(w) >= 4:
                        pharma_labels.append((w, fn, loc['loc_num']))
            elif loc['role'] == 'para':
                for w in loc['tokens']:
                    raw_c[w] += 1
                    deq = w[1:] if w.startswith('qo') else w
                    deq_c[deq] += 1
        pharma_para_raw[fn] = raw_c
        pharma_para_deq[fn] = deq_c

    same_deq, tot_s, other_deq, tot_o = 0, 0, 0, 0
    deq_hits_examples = []
    for w, fn, lnum in pharma_labels:
        tot_s += 1
        if pharma_para_deq[fn][w] > 0:
            same_deq += 1
            if pharma_para_raw[fn][w] == 0:
                deq_hits_examples.append((w, 'q'+w, fn, lnum))
        for ofn, c in pharma_para_deq.items():
            if ofn != fn:
                tot_o += 1
                if c[w] > 0:
                    other_deq += 1

    # --- 2. STRICT LENGTH>=5 + SECTION-ALIGNED BAX KEY TEST ---
    bax_map = {
        'o': 'a', 'a': 'a', 'e': 'e', 'ee': 'o', 'y': 'a', 'd': 't', 't': 't',
        'k': 'k', 'p': 'p', 'f': 'f', 'ch': 's', 'sh': 's', 'r': 'r', 'l': 'l',
        'n': 'n', 'm': 'm', 's': 's', 'i': 'i', 'ii': 'u', 'qo': 'k',
        'cth': 't', 'ckh': 'k', 'cph': 'p', 'cfh': 'f', 'c': 'c', 'h': 'h', 'g': 'g',
    }
    lex5 = sorted([x for x in CRIB_LEXICON if len(x) >= 5])
    lex5_set = set(lex5)
    z_a_labs = sorted({w for fn, fd in folios.items() if fd['section'] in ('Z','A')
                       for l in fd['loci'] if l['role'] == 'label' for w in l['tokens'] if len(w) >= 5})
    p_labs = sorted({w for fn, fd in folios.items() if fd['section'] == 'P'
                     for l in fd['loci'] if l['role'] == 'label' for w in l['tokens'] if len(w) >= 5})
    target5 = sorted(set(z_a_labs) | set(p_labs))

    def eval_key_len5(gmap):
        exact, close = [], []
        for w in target5:
            dec = ''.join(gmap.get(g, g[0]) for g in collapse_glyphs(w))
            if len(dec) < 5: continue
            if dec in lex5_set:
                exact.append((w, dec))
            else:
                for lx in lex5:
                    if abs(len(lx) - len(dec)) <= 1 and levenshtein(dec, lx) <= 1:
                        close.append((w, dec, lx))
                        break
        return exact, close

    bax5_ex, bax5_cl = eval_key_len5(bax_map)
    # Frequency/class-matched null: shuffle vowels among vowels, consonants among consonants!
    vowels = ['a', 'e', 'i', 'o', 'u']
    v_keys = [k for k, v in bax_map.items() if v in vowels]
    c_keys = [k for k, v in bax_map.items() if v not in vowels]
    v_vals = [bax_map[k] for k in v_keys]
    c_vals = [bax_map[k] for k in c_keys]
    rng = random.Random(2026)
    null5_tot = []
    for _ in range(300):
        pv, pc = v_vals[:], c_vals[:]
        rng.shuffle(pv); rng.shuffle(pc)
        rm = dict(zip(v_keys, pv))
        rm.update(dict(zip(c_keys, pc)))
        ex, cl = eval_key_len5(rm)
        null5_tot.append(len(ex) + len(cl))
    bax5_tot = len(bax5_ex) + len(bax5_cl)
    p5 = sum(1 for x in null5_tot if x >= bax5_tot) / len(null5_tot)

    # --- 3. GALLOWS-'p' LINE-1 BIAS CONTROL ---
    # For ALL words containing 'p' in Herbal prose, what % of their occurrences fall in Line 1?
    h_l1_p, h_all_p = 0, 0
    h_l1_all, h_all_all = 0, 0
    for fn, fd in folios.items():
        if fd['section'] != 'H': continue
        pl = [l for l in fd['loci'] if l['role'] == 'para']
        for idx, l in enumerate(pl):
            for w in l['tokens']:
                h_all_all += 1
                if idx == 0: h_l1_all += 1
                if 'p' in w:
                    h_all_p += 1
                    if idx == 0: h_l1_p += 1
    p_line1_rate = 100.0 * h_l1_p / max(1, h_all_p)
    base_line1_rate = 100.0 * h_l1_all / max(1, h_all_all)

    # Also find the BEST non-'p' (unbiased!) rare Pharma->Herbal links (words without 'p' or 'f'!)
    unbiased_links = [d for d in prev['EXP3_pharma_herbal_graph']['top_specific_pharma_herbal_recipe_links']
                      if 'p' not in d['word'] and 'f' not in d['word']]

    # --- 4. DETAILED CHECK OF EXP-2/4/5 HIGHLIGHTS ---
    out = {
        'TEST_1B_q_detachment': {
            'unique_o_labels_len3plus': len(o_label_types),
            'pct_with_exact_qoX_twin_in_prose': round(100*len(with_qo_twin)/max(1,len(o_label_types)), 1),
            'pct_with_exact_bare_oX_in_prose': round(100*len(with_o_prose)/max(1,len(o_label_types)), 1),
            'top_20_label_oX_vs_prose_qoX_twins': top_qo_pairs,
            'pharma_same_folio_after_q_strip_pct': round(100*same_deq/max(1,tot_s), 2),
            'pharma_other_folio_after_q_strip_pct': round(100*other_deq/max(1,tot_o), 2),
            'pharma_enrichment_after_q_strip': round((same_deq/max(1,tot_s))/max(1e-6, other_deq/max(1,tot_o)), 2),
            'newly_matched_via_q_strip': deq_hits_examples[:15],
        },
        'TEST_4B_strict_len5_bax_control': {
            'n_labels_len5plus': len(target5),
            'n_lexicon_len5plus': len(lex5),
            'bax_len5_exact': bax5_ex,
            'bax_len5_close': bax5_cl,
            'bax_len5_total': bax5_tot,
            'class_matched_null_300_mean': round(float(np.mean(null5_tot)), 2),
            'class_matched_null_300_max': int(max(null5_tot)),
            'bax_len5_p_value': round(p5, 4),
            'prev_bax_close_matches': prev['EXP4_phonetic_montecarlo']['bax_key_close_matches_sample'],
        },
        'TEST_3D_gallows_p_bias_control': {
            'baseline_herbal_word_in_line1_pct': round(base_line1_rate, 2),
            'p_containing_herbal_word_in_line1_pct': round(p_line1_rate, 2),
            'p_line1_bias_multiplier': round(p_line1_rate / max(1e-6, base_line1_rate), 2),
            'unbiased_non_p_pharma_herbal_links': unbiased_links[:12],
        },
        'EXP2_zodiac_repeated_labels_top12': prev['EXP2_zodiac_cribs']['labels_repeated_across_2plus_months'][:12],
        'EXP2_f68r3_pleiades_labels': prev['EXP2_zodiac_cribs']['f68r3_astronomical_loci_sample'],
        'EXP5_cross_section_minimal_pairs': prev['EXP5_determinative_decomposition']['top_cross_section_minimal_pairs'][:10],
    }
    out_path = LAB_DIR / "exp6_deep_verification.json"
    out_path.write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()
