"""
EXP-7B: Cross-Line Sandhi Continuity Test & Full Word-Boundary Coupling Matrix
===============================================================================
Tests TWO explosive hypotheses spawned by EXP-7 (Z = +27.8 for `prev_end=-y -> qoX`):
  1. CROSS-LINE TEST: When `qoX` starts line k+1 (mid-paragraph), does the LAST word
     of line k STILL end in `-y` (~72%)?
     - YES -> Continuous text wrapped across lines!
     - NO  -> Line breaks reset the `-y -> qo-` mechanism (line-as-unit)!
  2. FULL BOUNDARY MATRIX: Across all prose bigrams (w_i, w_{i+1}), measure lift
     P(start_prefix(w_{i+1}) | end_char(w_i)) / P(start_prefix(w_{i+1})) for ALL major
     prefixes (qo, o, ot, ok, ch, sh, d, s, lk, y, t, k, p) vs ALL major endings (y, n, r, l, m, d, o, s)!
  3. CHECK NATURAL LANGUAGE CONTROL: Compute exact cross-word boundary Mutual Information
     I(last_char(w_i); first_char(w_{i+1})) for Voynich B vs Latin, Italian, German, Naibbe!
"""
import math
import json
import collections
from pathlib import Path
import sys

SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
LAB_DIR = SCRATCH / "crib_lab"
EVA_PATH = SCRATCH / "ZL3b-n.txt"
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import load_latin_corpus, load_german_or_italian, cipher_naibbe_verbose

def get_prefix(w: str) -> str:
    for p in ('qo', 'lk', 'ot', 'ok', 'ch', 'sh', 'cth', 'ckh'):
        if w.startswith(p):
            return p
    return w[0]

def boundary_mi(words):
    """Exact Mutual Information I(last_char(w_i); first_char(w_{i+1})) in bits."""
    pairs = [(a[-1], b[0]) for a, b in zip(words[:-1], words[1:]) if a and b]
    N = len(pairs)
    cxy = collections.Counter(pairs)
    cx = collections.Counter(x for x, _ in pairs)
    cy = collections.Counter(y for _, y in pairs)
    return sum((c/N)*math.log2((c*N)/(cx[x]*cy[y])) for (x, y), c in cxy.items())

def main():
    folios = load_corpus(EVA_PATH)

    # 1. Cross-line vs Within-line `-y -> qo-` test!
    within_before_qo = collections.Counter()
    within_before_o = collections.Counter()
    cross_before_qo = collections.Counter()
    cross_before_o = collections.Counter()

    # Global within-line boundary matrix
    mat = collections.Counter()
    end_tot = collections.Counter()
    pre_tot = collections.Counter()
    grand_tot = 0

    for fn, fd in folios.items():
        prev_line_last = None
        for loc in fd['loci']:
            if loc['role'] != 'para':
                prev_line_last = None
                continue
            toks = loc['tokens']
            if not toks:
                continue
            # Cross-line pair (only if NOT a new paragraph start!)
            if prev_line_last and not loc['is_para_start']:
                first_w = toks[0]
                if first_w.startswith('qo'):
                    cross_before_qo[prev_line_last[-1]] += 1
                elif first_w.startswith('o'):
                    cross_before_o[prev_line_last[-1]] += 1
            # Within-line pairs
            for a, b in zip(toks[:-1], toks[1:]):
                if b.startswith('qo'):
                    within_before_qo[a[-1]] += 1
                elif b.startswith('o'):
                    within_before_o[a[-1]] += 1
                ec = a[-1]
                pr = get_prefix(b)
                mat[(ec, pr)] += 1
                end_tot[ec] += 1
                pre_tot[pr] += 1
                grand_tot += 1
            prev_line_last = toks[-1]

    def y_rate(c):
        tot = sum(c.values())
        return round(100*c['y']/max(1,tot), 2), tot

    w_qo_y, w_qo_n = y_rate(within_before_qo)
    w_o_y, w_o_n = y_rate(within_before_o)
    c_qo_y, c_qo_n = y_rate(cross_before_qo)
    c_o_y, c_o_n = y_rate(cross_before_o)

    # Also check `-m` before cross-line `qo` vs `o`!
    c_qo_m = round(100*cross_before_qo['m']/max(1,c_qo_n), 2)
    c_o_m = round(100*cross_before_o['m']/max(1,c_o_n), 2)

    # 2. Top strongest lifts & suppressions in the full boundary matrix!
    focus_ends = ['y', 'n', 'r', 'l', 'm', 's', 'd', 'o']
    focus_pres = ['qo', 'ot', 'ok', 'o', 'ch', 'sh', 'd', 's', 'lk', 'y']
    lift_table = {}
    extreme_pairs = []
    for pr in focus_pres:
        lift_table[pr] = {}
        for ec in focus_ends:
            obs = mat[(ec, pr)]
            exp = (end_tot[ec] * pre_tot[pr]) / max(1, grand_tot)
            lift = obs / max(1e-6, exp)
            lift_table[pr][ec] = round(lift, 2)
            if exp >= 25:
                extreme_pairs.append((round(lift, 3), ec, pr, obs, round(exp, 1)))
    extreme_pairs.sort(reverse=True)

    # 3. Cross-word boundary MI comparison vs Natural Languages & Naibbe!
    v_b = [w for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] if l['role']=='para' for w in l['tokens']]
    v_a = [w for fd in folios.values() if fd['lang']=='A' for l in fd['loci'] if l['role']=='para' for w in l['tokens']]
    latin_w, _ = load_latin_corpus()
    others = load_german_or_italian()

    mi_bench = {
        'Voynich_Currier_B': round(boundary_mi(v_b), 4),
        'Voynich_Currier_A': round(boundary_mi(v_a), 4),
        'Latin_Caesar': round(boundary_mi(latin_w), 4) if latin_w else None,
        'Italian_Dante': round(boundary_mi(others.get('Italian (Dante 14th c.)', [])), 4),
        'German_Goethe': round(boundary_mi(others.get('German (Goethe Faust)', [])), 4),
        'Naibbe_Latin': round(boundary_mi(cipher_naibbe_verbose(latin_w)), 4) if latin_w else None,
    }

    out = {
        'cross_line_continuity_test': {
            'within_line_prev_ends_y_before_qo_pct': w_qo_y, 'within_qo_n': w_qo_n,
            'within_line_prev_ends_y_before_bare_o_pct': w_o_y, 'within_o_n': w_o_n,
            'CROSS_LINE_prev_ends_y_before_qo_pct': c_qo_y, 'cross_qo_n': c_qo_n,
            'CROSS_LINE_prev_ends_y_before_bare_o_pct': c_o_y, 'cross_o_n': c_o_n,
            'CROSS_LINE_prev_ends_m_before_qo_pct': c_qo_m,
            'CROSS_LINE_prev_ends_m_before_bare_o_pct': c_o_m,
        },
        'boundary_lift_table_prefix_given_prev_end': lift_table,
        'top_12_attracted_boundary_pairs_lift_end_pre_obs_exp': extreme_pairs[:12],
        'top_12_repelled_boundary_pairs_lift_end_pre_obs_exp': extreme_pairs[-12:],
        'boundary_MI_I_lastchar_firstchar_bits': mi_bench,
    }
    p = LAB_DIR / "exp7b_sandhi_matrix.json"
    p.write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()
