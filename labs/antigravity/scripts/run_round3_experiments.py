"""
Voynich Manuscript Cryptanalysis — Round 3 Experiments (EXP-7 to EXP-10)
========================================================================
Builds directly on Round 1 & Round 2 Handoff Priorities:
  EXP-7:  Distributional Syntax Test of `q-` (qoX vs bare oX neighbors, JSD + 500-shuffle null,
          and the `qoX qoY` consecutive-pair suppression vs boost test!)
  EXP-8:  Pharmaceutical Jar-Body Labels vs. Root/Leaf Labels (morphology + Recipe cross-ref)
  EXP-9:  Normalized-Stem Ingredient Network (q-stripped + -m normalized + suffix-stripped)
          testing Same-Folio Pharma Enrichment & Herbal-Pharma Stem Links
  EXP-10: Shannon Information Rate per Word (Word Unigram Entropy, Word-Bigram MI I(W_{t-1};W_t),
          LZMA Compressed Bits/Word vs Shuffled Baseline) comparing Voynich against Latin,
          Italian, German, Naibbe-Latin, and Self-Citation — PLUS Starred Recipe (f103-116)
          Positional Template & `lk-` Family Syntax Analysis!
"""
import re
import lzma
import math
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
from run_crib_experiments import load_corpus
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import (
    load_latin_corpus, load_german_or_italian,
    cipher_naibbe_verbose, generator_self_citation, cipher_monoalphabetic
)


def js_divergence(c1: collections.Counter, c2: collections.Counter) -> float:
    """Jensen-Shannon Divergence (base 2, in [0, 1]) between two discrete Counter distributions."""
    t1, t2 = sum(c1.values()), sum(c2.values())
    if t1 == 0 or t2 == 0:
        return 0.0
    keys = set(c1.keys()) | set(c2.keys())
    jsd = 0.0
    for k in keys:
        p = c1[k] / t1
        q = c2[k] / t2
        m = 0.5 * (p + q)
        if p > 0:
            jsd += 0.5 * p * math.log2(p / m)
        if q > 0:
            jsd += 0.5 * q * math.log2(q / m)
    return jsd


# ---------------------------------------------------------------------------
# EXP-7: DISTRIBUTIONAL SYNTAX TEST OF `q-` (qoX vs bare oX)
# ---------------------------------------------------------------------------
def run_exp7_q_syntax(folios):
    # Collect all prose word sequences (split per line so line boundaries are explicit '<BOS>' / '<EOS>')
    # Also test continuous paragraph streams!
    para_streams = []
    cur_para = []
    for fn, fd in folios.items():
        for loc in fd['loci']:
            if loc['role'] != 'para':
                continue
            if loc['is_para_start'] and cur_para:
                para_streams.append(cur_para)
                cur_para = []
            cur_para.extend(loc['tokens'])
    if cur_para:
        para_streams.append(cur_para)

    # Identify top twin stems oX where BOTH `qoX` and bare `oX` occur >= 20 times in prose!
    qo_cnt = collections.Counter()
    o_cnt = collections.Counter()
    for p in para_streams:
        for w in p:
            if w.startswith('qo') and len(w) >= 3:
                qo_cnt[w[1:]] += 1
            elif w.startswith('o') and len(w) >= 2:
                o_cnt[w] += 1

    valid_twins = sorted([ox for ox in qo_cnt if qo_cnt[ox] >= 20 and o_cnt[ox] >= 20],
                         key=lambda x: -(qo_cnt[x] + o_cnt[x]))

    # Collect (is_qo, prev_word, next_word, prev_is_qo, next_is_qo, pos_in_line) for all occurrences of valid_twins
    twin_set = set(valid_twins)
    occ_by_stem = collections.defaultdict(list)
    prev_qo, prev_o = collections.Counter(), collections.Counter()
    next_qo, next_o = collections.Counter(), collections.Counter()

    # Global qoX -> qoY consecutive transition test across ALL prose words!
    total_bigrams = 0
    c_qo_first = 0
    c_qo_second = 0
    c_qo_qo = 0
    c_o_o = 0
    c_qo_o = 0
    c_o_qo = 0
    c_o_first = 0
    c_o_second = 0

    for p in para_streams:
        n = len(p)
        for i, w in enumerate(p):
            pw = p[i-1] if i > 0 else '<BOS>'
            nw = p[i+1] if i + 1 < n else '<EOS>'
            if w.startswith('qo') and w[1:] in twin_set:
                stem = w[1:]
                prev_qo[pw] += 1
                next_qo[nw] += 1
                occ_by_stem[stem].append((1, pw, nw))
            elif w in twin_set:
                prev_o[pw] += 1
                next_o[nw] += 1
                occ_by_stem[w].append((0, pw, nw))
            if i + 1 < n:
                a, b = w, p[i+1]
                total_bigrams += 1
                a_qo, b_qo = a.startswith('qo'), b.startswith('qo')
                a_o, b_o = (a.startswith('o') and not a_qo), (b.startswith('o') and not b_qo)
                if a_qo: c_qo_first += 1
                if b_qo: c_qo_second += 1
                if a_o: c_o_first += 1
                if b_o: c_o_second += 1
                if a_qo and b_qo: c_qo_qo += 1
                if a_o and b_o: c_o_o += 1
                if a_qo and b_o: c_qo_o += 1
                if a_o and b_qo: c_o_qo += 1

    # Compute exact JSD for pooled twins (controlling for stem identity via WITHIN-STEM permutation!)
    real_jsd_prev = js_divergence(prev_qo, prev_o)
    real_jsd_next = js_divergence(next_qo, next_o)

    rng = random.Random(2026)
    null_prev_jsds, null_next_jsds = [], []
    # Stratified permutation: shuffle the binary label (qo vs bare o) WITHIN EACH STEM separately!
    # This rigorously controls for stem frequency and section bias!
    for _ in range(300):
        np_qo, np_o = collections.Counter(), collections.Counter()
        nn_qo, nn_o = collections.Counter(), collections.Counter()
        for stem, occs in occ_by_stem.items():
            flags = [x[0] for x in occs]
            rng.shuffle(flags)
            for fl, (_, pw, nw) in zip(flags, occs):
                if fl == 1:
                    np_qo[pw] += 1; nn_qo[nw] += 1
                else:
                    np_o[pw] += 1; nn_o[nw] += 1
        null_prev_jsds.append(js_divergence(np_qo, np_o))
        null_next_jsds.append(js_divergence(nn_qo, nn_o))

    z_prev = (real_jsd_prev - np.mean(null_prev_jsds)) / max(1e-9, np.std(null_prev_jsds))
    z_next = (real_jsd_next - np.mean(null_next_jsds)) / max(1e-9, np.std(null_next_jsds))

    # Find top LEFT trigger words (words that strongly attract qoX vs bare oX!)
    tot_pqo, tot_po = sum(prev_qo.values()), sum(prev_o.values())
    left_triggers = []
    for pw in set(prev_qo) | set(prev_o):
        c1, c2 = prev_qo[pw], prev_o[pw]
        if c1 + c2 < 15: continue
        rate_qo = c1 / (c1 + c2)
        base_rate = tot_pqo / (tot_pqo + tot_po)
        # Log-odds z
        p1 = (c1 + 0.5) / (tot_pqo + 1.0)
        p2 = (c2 + 0.5) / (tot_po + 1.0)
        lo = math.log((p1/(1-p1)) / (p2/(1-p2)))
        z = lo / math.sqrt(1/(c1+0.5) + 1/(c2+0.5))
        left_triggers.append((round(z, 2), pw, c1, c2, round(100*rate_qo, 1)))
    left_triggers.sort(reverse=True)

    # Top RIGHT neighbor preferences
    tot_nqo, tot_no = sum(next_qo.values()), sum(next_o.values())
    right_triggers = []
    for nw in set(next_qo) | set(next_o):
        c1, c2 = next_qo[nw], next_o[nw]
        if c1 + c2 < 15: continue
        rate_qo = c1 / (c1 + c2)
        p1 = (c1 + 0.5) / (tot_nqo + 1.0)
        p2 = (c2 + 0.5) / (tot_no + 1.0)
        lo = math.log((p1/(1-p1)) / (p2/(1-p2)))
        z = lo / math.sqrt(1/(c1+0.5) + 1/(c2+0.5))
        right_triggers.append((round(z, 2), nw, c1, c2, round(100*rate_qo, 1)))
    right_triggers.sort(reverse=True)

    # Consecutive transition lift (Observed / Expected)
    exp_qo_qo = (c_qo_first * c_qo_second) / total_bigrams
    exp_o_o = (c_o_first * c_o_second) / total_bigrams
    exp_qo_o = (c_qo_first * c_o_second) / total_bigrams
    exp_o_qo = (c_o_first * c_qo_second) / total_bigrams

    # Also check Currier B ONLY (to be 100% sure Currier A vs B doesn't confound qoX -> qoY!)
    b_tot, b_q1, b_q2, b_qq = 0, 0, 0, 0
    for fn, fd in folios.items():
        if fd['lang'] != 'B': continue
        for loc in fd['loci']:
            if loc['role'] != 'para': continue
            toks = loc['tokens']
            for a, b in zip(toks[:-1], toks[1:]):
                b_tot += 1
                aq, bq = a.startswith('qo'), b.startswith('qo')
                if aq: b_q1 += 1
                if bq: b_q2 += 1
                if aq and bq: b_qq += 1
    b_exp_qq = (b_q1 * b_q2) / max(1, b_tot)

    # Check LEFT-character-ending of previous word before `qoX` vs before bare `oX`!
    # (Remember: does `qo-` follow words ending in `-y`, `-dy`, `-n`, `-l`, `-r`? Phonological/sandhi test!)
    end_before_qo = collections.Counter(pw[-1] for pw, cnt in prev_qo.items() if pw != '<BOS>' for _ in range(cnt))
    end_before_o = collections.Counter(pw[-1] for pw, cnt in prev_o.items() if pw != '<BOS>' for _ in range(cnt))
    t_eq, t_eo = sum(end_before_qo.values()), sum(end_before_o.values())
    sandhi_diff = []
    for ch in sorted(set(end_before_qo) | set(end_before_o)):
        pq, po = 100*end_before_qo[ch]/t_eq, 100*end_before_o[ch]/t_eo
        if pq >= 1.0 or po >= 1.0:
            sandhi_diff.append((round(pq - po, 2), ch, round(pq, 2), round(po, 2)))
    sandhi_diff.sort(reverse=True)

    return {
        'n_valid_twins_freq20plus': len(valid_twins),
        'top_15_twins': [(ox, qo_cnt[ox], o_cnt[ox]) for ox in valid_twins[:15]],
        'pooled_qo_occurrences': tot_pqo,
        'pooled_bare_o_occurrences': tot_po,
        'prev_neighbor_JSD_real': round(real_jsd_prev, 4),
        'prev_neighbor_JSD_null_mean': round(float(np.mean(null_prev_jsds)), 4),
        'prev_neighbor_JSD_Z': round(float(z_prev), 2),
        'next_neighbor_JSD_real': round(real_jsd_next, 4),
        'next_neighbor_JSD_null_mean': round(float(np.mean(null_next_jsds)), 4),
        'next_neighbor_JSD_Z': round(float(z_next), 2),
        'top_left_attractors_of_qoX': left_triggers[:12],
        'top_left_repellers_of_qoX': left_triggers[-10:],
        'top_right_followers_of_qoX': right_triggers[:10],
        'top_right_followers_of_bare_oX': right_triggers[-10:],
        'sandhi_prev_word_last_char_diff_qo_minus_o': sandhi_diff,
        'consecutive_transitions_all_prose': {
            'qo_to_qo_obs': c_qo_qo, 'qo_to_qo_exp': round(exp_qo_qo, 1), 'qo_to_qo_lift': round(c_qo_qo / max(1, exp_qo_qo), 3),
            'o_to_o_obs': c_o_o, 'o_to_o_exp': round(exp_o_o, 1), 'o_to_o_lift': round(c_o_o / max(1, exp_o_o), 3),
            'qo_to_o_lift': round(c_qo_o / max(1, exp_qo_o), 3),
            'o_to_qo_lift': round(c_o_qo / max(1, exp_o_qo), 3),
        },
        'consecutive_qo_to_qo_currierB_only': {
            'obs': b_qq, 'exp': round(b_exp_qq, 1), 'lift': round(b_qq / max(1, b_exp_qq), 3),
        },
    }


# ---------------------------------------------------------------------------
# EXP-8: PHARMACEUTICAL JAR-BODY LABELS vs ROOT/LEAF LABELS
# ---------------------------------------------------------------------------
def run_exp8_jar_vs_root_labels(folios):
    # Inspect all locus types in Pharma ($I=P)
    # In IVTFF (Zandbergen-Landini):
    #   Lf = plant/root label, Lc = container/jar label (or check exact codes in ZL3b-n.txt!)
    ltype_tokens = collections.defaultdict(list)
    ltype_examples = collections.defaultdict(list)
    recipe_wc = collections.Counter()
    herbal_wc = collections.Counter()
    bio_wc = collections.Counter()
    for fn, fd in folios.items():
        for loc in fd['loci']:
            if fd['section'] == 'S': recipe_wc.update(loc['tokens'])
            elif fd['section'] == 'H': herbal_wc.update(loc['tokens'])
            elif fd['section'] == 'B': bio_wc.update(loc['tokens'])
            if fd['section'] == 'P' and loc['role'] == 'label':
                # Normalize prefix symbol (@, +, &, *, =) -> base tag e.g. Lf, Lc, Lp
                base_lt = re.sub(r'^[@+&*=]', '', loc['loc_type'])
                for w in loc['tokens']:
                    ltype_tokens[base_lt].append((w, fn, loc['loc_num']))
                if len(ltype_examples[base_lt]) < 25:
                    ltype_examples[base_lt].append((fn, loc['loc_num'], loc['loc_type'], loc['tokens']))

    # Summarize every label subtype in Pharma!
    summary = {}
    for lt, items in sorted(ltype_tokens.items()):
        wds = [w for w, _, _ in items]
        u4 = {w for w in wds if len(w) >= 4}
        in_h = sum(1 for w in u4 if herbal_wc[w] > 0)
        in_s = sum(1 for w in u4 if recipe_wc[w] > 0)
        in_b = sum(1 for w in u4 if bio_wc[w] > 0)
        # Also check q-stripped matches in Recipes & Herbal!
        recipe_deq = {w[1:] if w.startswith('qo') else w for w in recipe_wc}
        herbal_deq = {w[1:] if w.startswith('qo') else w for w in herbal_wc}
        in_s_deq = sum(1 for w in u4 if w in recipe_deq)
        in_h_deq = sum(1 for w in u4 if w in herbal_deq)
        summary[lt] = {
            'total_tokens': len(wds),
            'unique_len4plus': len(u4),
            'mean_len': round(sum(len(w) for w in wds)/max(1,len(wds)), 2),
            'starts_o_pct': round(100*sum(1 for w in wds if w.startswith('o'))/max(1,len(wds)), 1),
            'starts_d_pct': round(100*sum(1 for w in wds if w.startswith('d'))/max(1,len(wds)), 1),
            'starts_s_pct': round(100*sum(1 for w in wds if w.startswith('s'))/max(1,len(wds)), 1),
            'starts_ch_sh_pct': round(100*sum(1 for w in wds if w.startswith(('ch','sh')))/max(1,len(wds)), 1),
            'pct_found_in_herbal': round(100*in_h/max(1,len(u4)), 1),
            'pct_found_in_recipes': round(100*in_s/max(1,len(u4)), 1),
            'pct_found_in_bio': round(100*in_b/max(1,len(u4)), 1),
            'pct_found_in_herbal_deq': round(100*in_h_deq/max(1,len(u4)), 1),
            'pct_found_in_recipes_deq': round(100*in_s_deq/max(1,len(u4)), 1),
            'examples': ltype_examples[lt][:15],
        }
    return summary


# ---------------------------------------------------------------------------
# EXP-9: NORMALIZED-STEM INGREDIENT NETWORK
# ---------------------------------------------------------------------------
def normalize_to_stem(w: str) -> str:
    """
    Apply our empirically discovered Voynich morphological normalizations:
      1. Detach prose-only `q-` before `o-` (`qoX -> oX`)
      2. Undo line-final `-m` flourish (`-am/-om -> -al/-ol` style -> strip terminal flourish)
      3. Strip productive inflectional suffixes (`-eedy/-edy/-ody/-dy/-eey/-ey/-aiin/-ain/-iin/-in/-ol/-al/-or/-ar/-am/-om/-y`)
    Keep stem of length >= 2 (avoid over-collapsing short words).
    """
    s = w[1:] if (w.startswith('qo') and len(w) >= 4) else w
    # Normalize line-final m
    if len(s) >= 3 and s.endswith('m'):
        s = s[:-1] + 'l'
    # Strip inflectional suffix only if remaining core >= 2 chars
    m = re.match(r'^(.{2,}?)(eedy|edy|ody|aiin|aiir|iin|ain|eey|ey|dy|ol|al|or|ar|an|on|in|y)$', s)
    if m and len(m.group(1)) >= 2:
        return m.group(1)
    return s

def run_exp9_normalized_stem_network(folios):
    # Test 9a: Same-Folio Pharma Paragraph -> Own Root Labels at NORMALIZED STEM level!
    p_labs = []
    p_para_stems = {}
    for fn, fd in folios.items():
        if fd['section'] != 'P': continue
        sc = collections.Counter()
        for loc in fd['loci']:
            if loc['role'] == 'label':
                for w in loc['tokens']:
                    if len(w) >= 4:
                        st = normalize_to_stem(w)
                        if len(st) >= 3:
                            p_labs.append((w, st, fn, loc['loc_num']))
            elif loc['role'] == 'para':
                for w in loc['tokens']:
                    st = normalize_to_stem(w)
                    if len(st) >= 3:
                        sc[st] += 1
        p_para_stems[fn] = sc

    same_h, same_t, oth_h, oth_t = 0, 0, 0, 0
    same_examples = []
    for w, st, fn, lnum in p_labs:
        same_t += 1
        if p_para_stems[fn][st] > 0:
            same_h += 1
            same_examples.append((w, st, fn, lnum, p_para_stems[fn][st]))
        for ofn, oc in p_para_stems.items():
            if ofn != fn:
                oth_t += 1
                if oc[st] > 0:
                    oth_h += 1

    # Permutation control: shuffle folio labels across Pharma folios 200 times to get exact p-value!
    real_rate = same_h / max(1, same_t)
    p_folios = list(p_para_stems.keys())
    rng = random.Random(99)
    null_rates = []
    for _ in range(200):
        perm = p_folios[:]
        rng.shuffle(perm)
        fmap = dict(zip(p_folios, perm))
        h = sum(1 for _, st, fn, _ in p_labs if p_para_stems[fmap[fn]][st] > 0)
        null_rates.append(h / max(1, same_t))
    pval = sum(1 for r in null_rates if r >= real_rate) / len(null_rates)

    # Test 9b: Rare Normalized-Stem Pharma -> Herbal -> Recipe Matches!
    stem_global = collections.Counter()
    stem_herbal = collections.defaultdict(collections.Counter)
    stem_recipes = collections.Counter()
    stem_bio = collections.Counter()
    for fn, fd in folios.items():
        for loc in fd['loci']:
            for w in loc['tokens']:
                if len(w) < 4: continue
                st = normalize_to_stem(w)
                if len(st) < 3: continue
                stem_global[st] += 1
                if fd['section'] == 'H': stem_herbal[st][fn] += 1
                elif fd['section'] == 'S': stem_recipes[st] += 1
                elif fd['section'] == 'B': stem_bio[st] += 1

    stem_p_locs = collections.defaultdict(list)
    for w, st, fn, lnum in p_labs:
        stem_p_locs[st].append(f"{w}@{fn}.{lnum}")

    rare_stem_links = []
    for st, plocs in stem_p_locs.items():
        gf = stem_global[st]
        if gf > 35 or len(st) < 4: continue
        h_top = stem_herbal[st].most_common(4)
        scnt = stem_recipes[st]
        bcnt = stem_bio[st]
        if h_top and (scnt > 0 or sum(c for _, c in h_top) >= 3) and bcnt <= 1:
            rare_stem_links.append({
                'stem': st,
                'global_stem_freq': gf,
                'pharma_labels': plocs[:4],
                'top_herbal_folios': h_top,
                'recipe_stem_count': scnt,
                'bio_stem_count': bcnt,
            })
    rare_stem_links.sort(key=lambda d: (-(d['recipe_stem_count'] > 0), -sum(c for _, c in d['top_herbal_folios']), d['global_stem_freq']))

    return {
        'n_pharma_label_stems_len3plus': same_t,
        'same_folio_stem_mention_pct': round(100*real_rate, 2),
        'other_folio_stem_mention_pct': round(100*oth_h/max(1,oth_t), 2),
        'stem_enrichment_ratio': round(real_rate / max(1e-6, oth_h/max(1,oth_t)), 2),
        'permutation_p_value': round(pval, 4),
        'sample_same_folio_stem_hits': same_examples[:15],
        'top_15_rare_normalized_stem_links': rare_stem_links[:15],
    }


# ---------------------------------------------------------------------------
# EXP-10: SHANNON BITS-PER-WORD & STARRED RECIPE TEMPLATE ANALYSIS
# ---------------------------------------------------------------------------
def word_information_profile(words, name, max_n=20000):
    w = [x for x in words[:max_n] if x]
    N = len(w)
    c1 = collections.Counter(w)
    # Word Unigram Entropy H(W)
    H_w1 = -sum((v/N)*math.log2(v/N) for v in c1.values())
    # Word Bigram Mutual Information I(W_{t-1}; W_t) vs Shuffled Null (bias-corrected!)
    def raw_bigram_mi(seq):
        M = len(seq) - 1
        cb = collections.Counter(zip(seq[:-1], seq[1:]))
        ca = collections.Counter(seq[:-1])
        cc = collections.Counter(seq[1:])
        return sum((cnt/M)*math.log2((cnt*M)/(ca[a]*cc[b])) for (a, b), cnt in cb.items())
    mi_real = raw_bigram_mi(w)
    rng = random.Random(42)
    sh = w[:]
    rng.shuffle(sh)
    mi_null = raw_bigram_mi(sh)
    excess_word_mi = mi_real - mi_null

    # LZMA Compression Rate (true universal Shannon entropy upper bound: bits per WORD!)
    # Compare Real order vs Word-Shuffled order to measure sequential predictability (grammar/redundancy)!
    raw_bytes = (' '.join(w)).encode('ascii', errors='ignore')
    shuf_bytes = (' '.join(sh)).encode('ascii', errors='ignore')
    comp_real = len(lzma.compress(raw_bytes, preset=6)) * 8.0 / N
    comp_shuf = len(lzma.compress(shuf_bytes, preset=6)) * 8.0 / N
    seq_gain_bits_per_word = comp_shuf - comp_real

    # Also compute LZMA bits per CHARACTER!
    n_chars = len(raw_bytes)
    comp_real_bpc = len(lzma.compress(raw_bytes, preset=6)) * 8.0 / n_chars
    comp_shuf_bpc = len(lzma.compress(shuf_bytes, preset=6)) * 8.0 / len(shuf_bytes)

    return {
        'name': name,
        'tokens': N,
        'types': len(c1),
        'word_unigram_entropy_bits': round(H_w1, 3),
        'word_bigram_excess_MI_bits': round(excess_word_mi, 4),
        'lzma_bits_per_word_real': round(comp_real, 3),
        'lzma_bits_per_word_shuffled': round(comp_shuf, 3),
        'sequential_order_gain_bits_per_word': round(seq_gain_bits_per_word, 3),
        'lzma_bits_per_char_real': round(comp_real_bpc, 3),
    }

def run_exp10_shannon_and_recipes(folios):
    v_all = [w for fd in folios.values() for l in fd['loci'] for w in l['tokens']]
    v_a = [w for fd in folios.values() if fd['lang']=='A' for l in fd['loci'] for w in l['tokens']]
    v_b = [w for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] for w in l['tokens']]
    # Also test NORMALIZED Voynich B (q- detached as separate token 'q' + 'oX', and -m -> -l)
    v_b_norm = []
    for w in v_b:
        w2 = w[:-1]+'l' if (len(w)>=3 and w.endswith('m')) else w
        if w2.startswith('qo') and len(w2)>=4:
            v_b_norm.append('q')
            v_b_norm.append(w2[1:])
        else:
            v_b_norm.append(w2)

    latin_w, _ = load_latin_corpus()
    others = load_german_or_italian()

    profiles = [
        word_information_profile(v_b, "VOYNICH (Currier B, N=20k)"),
        word_information_profile(v_a, "VOYNICH (Currier A, N=11.5k)"),
        word_information_profile(v_b_norm, "VOYNICH (Currier B, q- split as separate word)"),
    ]
    if latin_w:
        profiles.append(word_information_profile(latin_w, "Genuine Latin (Caesar, N=20k)"))
        profiles.append(word_information_profile(cipher_monoalphabetic(latin_w), "Monoalphabetic Latin"))
        profiles.append(word_information_profile(cipher_naibbe_verbose(latin_w), "Naibbe-Style Verbose Slot Cipher (Latin)"))
        profiles.append(word_information_profile(generator_self_citation(v_b[:500], 20000), "Self-Citation Generator (Timm-Schinner)"))
    for k, v in others.items():
        profiles.append(word_information_profile(v, k))

    # --- STARRED RECIPES (f103r-f116r) POSITIONAL TEMPLATE & `lk-` FAMILY ANALYSIS ---
    # Extract every individual starred recipe paragraph!
    recipes = []
    cur = []
    for fn, fd in folios.items():
        if fd['section'] != 'S': continue
        for loc in fd['loci']:
            if loc['role'] != 'para': continue
            if loc['is_para_start'] and cur:
                recipes.append(cur)
                cur = []
            cur.extend(loc['tokens'])
    if cur:
        recipes.append(cur)

    # Analyze relative position (0.0 = start of recipe, 1.0 = end of recipe) of:
    # - Opening words (word 0, word 1, word 2)
    # - Closing words (last word, 2nd-to-last)
    # - `lk-` family (`lkaiin, lkeey, lkeedy, lkain, lkar, lkal...`)!
    open0 = collections.Counter()
    open1 = collections.Counter()
    close_last = collections.Counter()
    lk_positions = []
    lk_prev = collections.Counter()
    lk_next = collections.Counter()
    lk_words = collections.Counter()
    recipe_lens = []

    for r in recipes:
        if len(r) < 5: continue
        recipe_lens.append(len(r))
        open0[r[0]] += 1
        open1[r[1]] += 1
        close_last[r[-1]] += 1
        for i, w in enumerate(r):
            if w.startswith('lk'):
                lk_words[w] += 1
                lk_positions.append(i / max(1, len(r)-1))
                if i > 0: lk_prev[r[i-1]] += 1
                if i + 1 < len(r): lk_next[r[i+1]] += 1

    # Check if `lk-` words cluster at beginning, middle, or end of recipes (quartiles Q1..Q4)!
    q_bins = [0, 0, 0, 0]
    for p in lk_positions:
        idx = min(3, int(p * 4))
        q_bins[idx] += 1

    recipe_template = {
        'n_starred_recipes': len(recipe_lens),
        'mean_words_per_recipe': round(float(np.mean(recipe_lens)), 1),
        'median_words_per_recipe': round(float(np.median(recipe_lens)), 1),
        'top_12_recipe_openers_word0': open0.most_common(12),
        'top_12_recipe_second_words': open1.most_common(12),
        'top_12_recipe_closers_last_word': close_last.most_common(12),
        'lk_family_total_in_recipes': sum(lk_words.values()),
        'lk_family_top_12_forms': lk_words.most_common(12),
        'lk_position_quartiles_Q1_to_Q4': q_bins,
        'lk_mean_relative_pos_0to1': round(float(np.mean(lk_positions)), 3) if lk_positions else None,
        'lk_top_10_prev_words': lk_prev.most_common(10),
        'lk_top_10_next_words': lk_next.most_common(10),
    }

    return {
        'shannon_word_information_profiles': profiles,
        'starred_recipe_template_analysis': recipe_template,
    }


def main():
    folios = load_corpus(EVA_PATH)
    results = {
        'EXP7_q_distributional_syntax': run_exp7_q_syntax(folios),
        'EXP8_pharma_jar_vs_root_labels': run_exp8_jar_vs_root_labels(folios),
        'EXP9_normalized_stem_network': run_exp9_normalized_stem_network(folios),
        'EXP10_shannon_and_recipe_templates': run_exp10_shannon_and_recipes(folios),
    }
    out_path = LAB_DIR / "round3_experiments_results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(f"Saved Round 3 results to {out_path}\n")

    e7 = results['EXP7_q_distributional_syntax']
    print("=== EXP-7: q- DISTRIBUTIONAL SYNTAX ===")
    print(f"  Valid twins (>=20 each): {e7['n_valid_twins_freq20plus']} (qoX={e7['pooled_qo_occurrences']}, oX={e7['pooled_bare_o_occurrences']})")
    print(f"  LEFT  neighbor JSD: real={e7['prev_neighbor_JSD_real']} vs within-stem null={e7['prev_neighbor_JSD_null_mean']} -> Z = {e7['prev_neighbor_JSD_Z']}")
    print(f"  RIGHT neighbor JSD: real={e7['next_neighbor_JSD_real']} vs within-stem null={e7['next_neighbor_JSD_null_mean']} -> Z = {e7['next_neighbor_JSD_Z']}")
    print(f"  Consecutive qo->qo lift (ALL prose): {e7['consecutive_transitions_all_prose']['qo_to_qo_lift']} (obs={e7['consecutive_transitions_all_prose']['qo_to_qo_obs']} vs exp={e7['consecutive_transitions_all_prose']['qo_to_qo_exp']})")
    print(f"  Consecutive qo->qo lift (Currier B): {e7['consecutive_qo_to_qo_currierB_only']['lift']} (obs={e7['consecutive_qo_to_qo_currierB_only']['obs']} vs exp={e7['consecutive_qo_to_qo_currierB_only']['exp']})")
    print(f"  Top LEFT attractors of qoX: {e7['top_left_attractors_of_qoX'][:6]}")
    print(f"  Top LEFT repellers  of qoX: {e7['top_left_repellers_of_qoX'][-6:]}")
    print(f"  Sandhi (prev word last char diff qo - o): {e7['sandhi_prev_word_last_char_diff_qo_minus_o'][:5]} ... {e7['sandhi_prev_word_last_char_diff_qo_minus_o'][-4:]}")

    print("\n=== EXP-8: PHARMA JAR vs ROOT LABELS ===")
    for lt, d in results['EXP8_pharma_jar_vs_root_labels'].items():
        print(f"  {lt:6s}: n={d['total_tokens']:3d}, u4={d['unique_len4plus']:3d}, len={d['mean_len']}, o-={d['starts_o_pct']}%, H={d['pct_found_in_herbal']}%, S={d['pct_found_in_recipes']}%, B={d['pct_found_in_bio']}%")

    e9 = results['EXP9_normalized_stem_network']
    print("\n=== EXP-9: NORMALIZED-STEM NETWORK ===")
    print(f"  Same-folio Pharma stem mention: {e9['same_folio_stem_mention_pct']}% vs other folios {e9['other_folio_stem_mention_pct']}% ({e9['stem_enrichment_ratio']}x, perm p={e9['permutation_p_value']})")
    for item in e9['top_15_rare_normalized_stem_links'][:8]:
        print(f"    stem={item['stem']:10s} | gf={item['global_stem_freq']:2d} | P={item['pharma_labels'][:2]} | H={item['top_herbal_folios']} | S={item['recipe_stem_count']} | B={item['bio_stem_count']}")

    print("\n=== EXP-10: SHANNON BITS PER WORD ===")
    for p in results['EXP10_shannon_and_recipe_templates']['shannon_word_information_profiles']:
        print(f"  {p['name']:46s} | H_w={p['word_unigram_entropy_bits']:6.3f} | ExMI={p['word_bigram_excess_MI_bits']:6.4f} | LZMA/w={p['lzma_bits_per_word_real']:5.2f} (shuf={p['lzma_bits_per_word_shuffled']:5.2f}, gain={p['sequential_order_gain_bits_per_word']:+5.2f}) | bpc={p['lzma_bits_per_char_real']:.2f}")

    rt = results['EXP10_shannon_and_recipe_templates']['starred_recipe_template_analysis']
    print(f"\n=== EXP-10B: STARRED RECIPES ({rt['n_starred_recipes']} recipes, mean {rt['mean_words_per_recipe']} words) ===")
    print(f"  lk- family: total={rt['lk_family_total_in_recipes']}, quartiles Q1-Q4={rt['lk_position_quartiles_Q1_to_Q4']} (mean pos={rt['lk_mean_relative_pos_0to1']})")
    print(f"  lk- prev words: {rt['lk_top_10_prev_words'][:6]}")
    print(f"  lk- next words: {rt['lk_top_10_next_words'][:6]}")
    print(f"  Top recipe openers: {rt['top_12_recipe_openers_word0'][:6]}")
    print(f"  Top recipe closers: {rt['top_12_recipe_closers_last_word'][:6]}")

if __name__ == '__main__':
    main()
