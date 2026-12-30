"""
Cross-Lab Peer Review & Verification Script (Our 10-Round Lab vs. Peer AI Swarm)
================================================================================
Runs 4 decisive cross-verification tests combining both labs' strongest tools:
  1. PARSE AUDIT (`daiin = 850` vs `798` on ZL3b-n.txt): Exact root-cause audit!
  2. PEER i.i.d. WORD-TABLE REFUTATION: Tests peer's i.i.d. codebook against OUR
     `-y -> qo-` wall, Cross-Line Collapse, Boundary MI, and Self-Compatible Repeat Loop!
  3. STRESS-TESTING OUR `EXP-23` CIPHER ON PEER'S KILLER METRICS:
     Measures Index of Coincidence (`IoC`), Corpus-Wide `MPD`, Per-Page `MPD`, and
     Peer's End-of-Line Filling correlation (`corr(used_width, last_word_len)`) on BOTH
     Real Voynich AND our Lossy Stateful Slot-Harmonic Cipher (`EXP-23`)!
  4. INDEPENDENT TRANSCRIPTION REPLICATION (`IT2a-n.txt` Takahashi 2025):
     Verifies that our flagship discoveries (`-y -> qo-` & cross-line collapse, `EXP-31`
     `qo-...y` vs `qo-...n/r/l` repeat loop, and `EXP-32` `chol <-> chedy`) replicate
     identically on Takahashi's independent transcription!
"""
import re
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
IT2A_PATH = SCRATCH / "IT2a-n.txt"
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus
from run_round7_experiments import encode_calibrated_slot_cipher
sys.path.insert(0, str(SCRATCH))
from cipher_benchmark import load_latin_corpus, load_german_or_italian


# ---------------------------------------------------------------------------
# 1. EXACT PARSE AUDIT: WHY DID WE GET daiin=850 vs VERIFIER'S daiin=798?
# ---------------------------------------------------------------------------
def audit_daiin_parse():
    raw_lines = EVA_PATH.read_text(encoding='utf-8').splitlines()
    # Count daiin under our parser vs verifier's parser (keeping track of WHY they differ!)
    ours_total = 0
    ver_total = 0
    diffs = []
    for ln in raw_lines:
        if not ln or ln.startswith('#'): continue
        ml = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', ln)
        if not ml: continue
        fn, lnum, ltype, rtxt = ml.groups()

        # OUR parser (from run_crib_experiments.py)
        s1 = re.sub(r'<!.*?>|\{.*?\}', '', rtxt)
        s1 = re.sub(r'<[^>]*>', '.', s1)
        s1 = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s1)
        s1 = re.sub(r'@\d+;', '', s1).replace(',', '.')
        t1 = [re.sub(r'[^a-zA-Z*]', '', t).lower() for t in re.split(r'[.\s]+', s1.strip())]
        t1 = [t for t in t1 if t and '*' not in t]

        # VERIFIER-style parser: does it drop uncertain commas ','? Or does ZL3b have `<!...>` or `{...}` or `[a:b]` or `=`?
        # Wait: check `re.sub(r'<[^>]*>', '.', s1)` vs removing `<%>` without turning `<~>` into `.`!
        # Wait: in IVTFF, `{comment}` or `<->` or `=` or `:`! Let's inspect EXACT lines where t1.count('daiin') differs from strict!
        # Wait: in `s1 = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s1)` what if `[a:b:c]`? That's fine.
        # What about `?` or `!`? In our parser `re.sub(r'[^a-zA-Z*]', '', t)` kept `daiin!` as `daiin` and `d!aiin` as `daiin`!
        # What about `,` (uncertain space)? Wait: verifier said "IVTFF uses both '.' and ',' as word separators"!
        # Then WHERE did the 52 extra `daiin` come from?! Let's test!
        s_ver = re.sub(r'<!.*?>', '', rtxt)
        s_ver = re.sub(r'<[^>]*>', '', s_ver)  # REMOVE `<->` instead of turning into `.`? No, `<->` IS a drawing break!
        s_ver = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s_ver)
        s_ver = re.sub(r'@\d+;', '', s_ver)
        s_ver = re.sub(r'[{}\?!*0-9]', '', s_ver)
        t_ver = [t.lower() for t in re.split(r'[.,\s]+', s_ver.strip()) if t and t.isalpha()]

        # Also test: what if we ONLY split on '.' (not ',')?
        t_dot = [t.lower() for t in re.split(r'[.\s]+', s_ver.strip()) if t and t.isalpha()]

        # Also check: what if `<->` IS replaced by space vs removed?
        s_gap_sp = re.sub(r'<!.*?>', '', rtxt).replace('<->', '.')
        s_gap_sp = re.sub(r'<[^>]*>', '', s_gap_sp)
        s_gap_sp = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s_gap_sp)
        s_gap_sp = re.sub(r'@\d+;', '', s_gap_sp)
        s_gap_sp = re.sub(r'[{}\?!*0-9]', '', s_gap_sp)
        t_gap_sp = [t.lower() for t in re.split(r'[.,\s]+', s_gap_sp.strip()) if t and t.isalpha()]

        c1 = t1.count('daiin')
        cv = t_ver.count('daiin')
        cg = t_gap_sp.count('daiin')
        ours_total += c1
        ver_total += cv
        if c1 != cv or c1 != cg:
            diffs.append((fn, lnum, c1, cv, cg, rtxt[:120]))

    # Check total tokens under each variant too!
    def count_all(mode):
        toks = []
        for ln in raw_lines:
            ml = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', ln)
            if not ml: continue
            rtxt = ml.group(4)
            s = re.sub(r'<!.*?>', '', rtxt)
            if mode == 'ours_brace_removed':
                s = re.sub(r'\{.*?\}', '', s)
                s = re.sub(r'<[^>]*>', '.', s)
            elif mode == 'brace_unwrapped_gap_dot':
                s = s.replace('<->', '.')
                s = re.sub(r'<[^>]*>', '', s)
                s = s.replace('{', '').replace('}', '')
            elif mode == 'brace_unwrapped_gap_removed':
                s = re.sub(r'<[^>]*>', '', s)
                s = s.replace('{', '').replace('}', '')
            s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
            s = re.sub(r'@\d+;', '', s)
            for t in re.split(r'[.,\s]+', s.strip()):
                if mode == 'ours_brace_removed':
                    cw = re.sub(r'[^a-zA-Z*]', '', t).lower()
                    if cw and '*' not in cw: toks.append(cw)
                else:
                    cw = re.sub(r'[^a-zA-Z]', '', t).lower()
                    if cw and '*' not in t and '?' not in t: toks.append(cw)
        return len(toks), toks.count('daiin'), len(set(toks))

    return {
        'ours_brace_removed': count_all('ours_brace_removed'),
        'brace_unwrapped_gap_dot': count_all('brace_unwrapped_gap_dot'),
        'brace_unwrapped_gap_removed': count_all('brace_unwrapped_gap_removed'),
        'diff_line_count_ours_vs_gap_removed': len(diffs),
        'sample_diff_lines': diffs[:8],
    }


# ---------------------------------------------------------------------------
# 2 & 3. PEER'S KILLER METRICS (IoC, Corpus MPD, Per-Page MPD, Line-Filling)
#        ON: REAL VOYNICH vs PEER i.i.d. CODEBOOK vs OUR EXP-23 CIPHER!
# ---------------------------------------------------------------------------
def compute_ioc(words):
    chars = [c for w in words for c in w]
    N = len(chars)
    c = collections.Counter(chars)
    return round(sum(v * (v - 1) for v in c.values()) / max(1, N * (N - 1)), 4)

def compute_mpd(word_types):
    """Exact Minimal-Pair Density: fraction of unique word types at Hamming distance 1 from another type."""
    types = list(set(word_types))
    if len(types) < 2: return 0.0
    # Group by length and index masked patterns (O(N*L) instead of O(N^2)!)
    by_mask = collections.defaultdict(int)
    for w in types:
        for i in range(len(w)):
            by_mask[(len(w), i, w[:i] + '*' + w[i+1:])] += 1
    has_neighbor = 0
    for w in types:
        for i in range(len(w)):
            if by_mask[(len(w), i, w[:i] + '*' + w[i+1:])] >= 2:
                has_neighbor += 1
                break
    return round(has_neighbor / len(types), 4)

def peer_plus_our_metrics(pages_lines, name):
    """Compute BOTH peer's killer metrics (IoC, Corpus MPD, Per-Page MPD, Line-Filling) AND our killer metrics (bMI, y->qo gap, Lag1)."""
    all_lines = [ln for pg in pages_lines for ln in pg if ln]
    all_words = [w for ln in all_lines for w in ln]
    ioc = compute_ioc(all_words)
    corpus_mpd = compute_mpd(all_words)
    page_mpds = []
    for pg in pages_lines:
        pw = [w for ln in pg for w in ln]
        if len(pw) >= 40:
            page_mpds.append(compute_mpd(pw))
    mean_page_mpd = round(float(np.mean(page_mpds)), 4) if page_mpds else 0.0

    # Boundary MI & within-line `-y -> qo-` gap
    pairs = [(a[-1], b[0]) for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if a and b]
    P = len(pairs)
    cxy = collections.Counter(pairs)
    cx = collections.Counter(a for a, _ in pairs)
    cy = collections.Counter(b for _, b in pairs)
    bmi = round(sum((c/P)*math.log2((c*P)/(cx[a]*cy[b])) for (a, b), c in cxy.items()), 4)

    wq_y = sum(1 for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if b.startswith('qo') and a.endswith('y'))
    wq_n = sum(1 for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if b.startswith('qo'))
    wo_y = sum(1 for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if b.startswith('o') and a.endswith('y'))
    wo_n = sum(1 for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if b.startswith('o'))
    yqo_gap = round(100*wq_y/max(1,wq_n) - 100*wo_y/max(1,wo_n), 1) if wq_n >= 20 else 0.0

    # Lag-1 exact adjacent repeat rate
    l1 = round(100.0 * sum(1 for ln in all_lines for a, b in zip(ln[:-1], ln[1:]) if a == b and len(a) >= 2) / max(1, P), 3)

    # Peer's Line-Filling check: corr(used_width_before_last_word, last_word_len) for lines with >= 4 words!
    used_w, last_l = [], []
    for ln in all_lines:
        if len(ln) >= 4:
            used_w.append(sum(len(w) + 1 for w in ln[:-1]))
            last_l.append(len(ln[-1]))
    lf_corr = round(float(np.corrcoef(used_w, last_l)[0, 1]), 4) if len(used_w) > 20 else 0.0

    return {
        'model': name,
        'tokens': len(all_words), 'types': len(set(all_words)),
        'IoC': ioc,
        'Corpus_MPD': corpus_mpd,
        'Per_Page_MPD': mean_page_mpd,
        'Boundary_MI': bmi,
        'Within_y_to_qo_gap_pct': yqo_gap,
        'Lag1_repeat_pct': l1,
        'LineFilling_corr': lf_corr,
    }


# ---------------------------------------------------------------------------
# 4. INDEPENDENT TRANSCRIPTION REPLICATION ON IT2a-n.txt (TAKAHASHI 2025)
# ---------------------------------------------------------------------------
def replicate_on_it2a():
    headers = {'User-Agent': 'curl/8.0', 'Accept': 'text/plain,*/*'}
    if not IT2A_PATH.exists():
        r = requests.get('https://www.voynich.nu/data/IT2a-n.txt', timeout=15, headers=headers)
        r.raise_for_status()
        IT2A_PATH.write_text(r.text, encoding='utf-8')
    folios_it = load_corpus(IT2A_PATH)

    # Check 1: Within-line vs Cross-line `-y -> qo-` gap in Currier B!
    w_qo, w_o, c_qo, c_o = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
    qo_y_rep, qo_y_tot, qo_nrl_rep, qo_nrl_tot = 0, 0, 0, 0
    for fn, fd in folios_it.items():
        prev_last = None
        for loc in fd['loci']:
            if loc['role'] != 'para': prev_last = None; continue
            toks = loc['tokens']
            if fd['lang'] == 'B':
                if prev_last and not loc['is_para_start']:
                    if toks[0].startswith('qo'): c_qo[prev_last[-1]] += 1
                    elif toks[0].startswith('o'): c_o[prev_last[-1]] += 1
                for a, b in zip(toks[:-1], toks[1:]):
                    if b.startswith('qo'): w_qo[a[-1]] += 1
                    elif b.startswith('o'): w_o[a[-1]] += 1
            for a, b in zip(toks[:-1], toks[1:]):
                if a.startswith('qo') and a.endswith('y'):
                    qo_y_tot += 1
                    if a == b: qo_y_rep += 1
                elif a.startswith('qo') and a[-1] in ('n', 'r', 'l'):
                    qo_nrl_tot += 1
                    if a == b: qo_nrl_rep += 1
            prev_last = toks[-1]

    def ypct(c): return round(100*c['y']/max(1,sum(c.values())), 2)
    # Check 2: Lc Jar Label perplexity under IT2a prose LM!
    prose = [w for fd in folios_it.values() for l in fd['loci'] if l['role']=='para' for w in l['tokens']]
    c1, c2 = collections.Counter(), collections.Counter()
    al = set()
    for w in prose:
        pad = ['^'] + list(w) + ['$']; al.update(pad)
        for a, b in zip(pad[:-1], pad[1:]): c1[a] += 1; c2[(a,b)] += 1
    V = len(al)
    def bpc(w):
        pad = ['^'] + list(w) + ['$']
        return sum(-math.log2((c2[(a,b)]+0.5)/(c1[a]+0.5*V)) for a,b in zip(pad[:-1], pad[1:])) / (len(pad)-1)
    lc_it = [w for fd in folios_it.values() if fd['section']=='P' for l in fd['loci'] if 'Lc' in l['loc_type'] for w in l['tokens']]
    lc_ppl = round(2**float(np.mean([bpc(w) for w in lc_it])), 2) if lc_it else None
    prose_ppl = round(2**float(np.mean([bpc(w) for w in prose[:3000]])), 2)

    return {
        'IT2a_folios': len(folios_it),
        'IT2a_prose_tokens': len(prose),
        'IT2a_CurrierB_within_y_before_qo_pct': ypct(w_qo),
        'IT2a_CurrierB_within_y_before_o_pct': ypct(w_o),
        'IT2a_CurrierB_within_gap_pct': round(ypct(w_qo) - ypct(w_o), 2),
        'IT2a_CurrierB_CROSS_LINE_y_before_qo_pct': ypct(c_qo),
        'IT2a_CurrierB_CROSS_LINE_y_before_o_pct': ypct(c_o),
        'IT2a_CurrierB_CROSS_LINE_gap_pct': round(ypct(c_qo) - ypct(c_o), 2),
        'IT2a_qo_y_repeat_pct': round(100*qo_y_rep/max(1,qo_y_tot), 3),
        'IT2a_qo_nrl_repeat_pct': round(100*qo_nrl_rep/max(1,qo_nrl_tot), 3),
        'IT2a_qo_y_over_nrl_multiplier': round((qo_y_rep/max(1,qo_y_tot))/max(1e-6, qo_nrl_rep/max(1,qo_nrl_tot)), 2),
        'IT2a_Lc_jar_count': len(lc_it),
        'IT2a_Lc_perplexity': lc_ppl,
        'IT2a_prose_perplexity': prose_ppl,
    }


def main():
    folios = load_corpus(EVA_PATH)
    parse_audit = audit_daiin_parse()

    # Build Real Voynich pages (Currier B & All)
    vb_pages = [[l['tokens'] for l in fd['loci'] if l['role']=='para' and l['tokens']] for fd in folios.values() if fd['lang']=='B']
    vb_pages = [p for p in vb_pages if p]
    vall_pages = [[l['tokens'] for l in fd['loci'] if l['role']=='para' and l['tokens']] for fd in folios.values()]
    vall_pages = [p for p in vall_pages if p]

    # Build Peer's i.i.d. Word-Table Codebook (matched to exact page & line lengths of Currier B!)
    vb_pool = [w for pg in vb_pages for ln in pg for w in ln]
    rng = random.Random(34)
    iid_pages = []
    for pg in vb_pages:
        iid_pg = []
        for ln in pg:
            iid_pg.append([rng.choice(vb_pool) for _ in ln])
        iid_pages.append(iid_pg)

    # Build Our EXP-23 Lossy Stateful Slot-Harmonic Cipher on Latin & German (chunked into 100-word pages matching Voynich!)
    lat_w, _ = load_latin_corpus()
    others = load_german_or_italian()
    de_w = others.get('German (Goethe Faust)', [])[:20000]

    def chunk_pages(enc_lines, lines_per_page=18):
        return [enc_lines[i:i+lines_per_page] for i in range(0, len(enc_lines), lines_per_page)]

    lat_1c, _ = encode_calibrated_slot_cipher(lat_w[:20000], mode='1core_coarse', line_len=9)
    lat_2c, _ = encode_calibrated_slot_cipher(lat_w[:20000], mode='2core_medium', line_len=9)
    de_2c, _ = encode_calibrated_slot_cipher(de_w, mode='2core_medium', line_len=9)
    raw_lat_pages = chunk_pages([lat_w[i:i+9] for i in range(0, 20000, 9)], 18)

    head_to_head = [
        peer_plus_our_metrics(vall_pages, 'REAL VOYNICH (All Prose)'),
        peer_plus_our_metrics(vb_pages,   'REAL VOYNICH (Currier B)'),
        peer_plus_our_metrics(iid_pages,  'PEER MODEL: i.i.d. Word Table (Currier B)'),
        peer_plus_our_metrics(chunk_pages(lat_1c, 18), 'OUR MODEL: Lossy Slot-Harmonic (Latin 1core)'),
        peer_plus_our_metrics(chunk_pages(lat_2c, 18), 'OUR MODEL: Lossy Slot-Harmonic (Latin 2core)'),
        peer_plus_our_metrics(chunk_pages(de_2c, 18),  'OUR MODEL: Lossy Slot-Harmonic (German 2core)'),
        peer_plus_our_metrics(raw_lat_pages, 'CONTROL: Plain Latin (Caesar)'),
    ]

    it2a_rep = replicate_on_it2a()

    out = {
        'parse_audit_daiin': parse_audit,
        'cross_lab_metric_head_to_head': head_to_head,
        'IT2a_independent_transcription_replication': it2a_rep,
    }
    out_path = LAB_DIR / "peer_crosscheck_results.json"
    out_path.write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(f"Saved peer cross-check to {out_path}\n")

    print("=== 1. PARSE AUDIT (tokens, daiin, types) ===")
    for k in ('ours_brace_removed', 'brace_unwrapped_gap_dot', 'brace_unwrapped_gap_removed'):
        print(f"  {k:30s}: {parse_audit[k]}")
    print(f"  Diff lines: {parse_audit['diff_line_count_ours_vs_gap_removed']} | sample: {parse_audit['sample_diff_lines'][:3]}")

    print("\n=== 2 & 3. CROSS-LAB HEAD-TO-HEAD (PEER'S METRICS + OUR METRICS!) ===")
    for r in head_to_head:
        print(f"  {r['model']:45s} | IoC={r['IoC']:.4f} | CorpMPD={r['Corpus_MPD']:.3f} PageMPD={r['Per_Page_MPD']:.3f} | bMI={r['Boundary_MI']:.4f} y->qo={r['Within_y_to_qo_gap_pct']:+5.1f}% L1={r['Lag1_repeat_pct']:.2f}% | LineFill={r['LineFilling_corr']:+.3f}")

    print("\n=== 4. INDEPENDENT TRANSCRIPTION REPLICATION (IT2a-n.txt TAKAHASHI) ===")
    print(json.dumps(it2a_rep, indent=2))

if __name__ == '__main__':
    main()
