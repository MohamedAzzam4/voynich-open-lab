"""
Voynich Manuscript Cryptanalysis — Round 8 Experiments (EXP-26 to EXP-28)
=========================================================================
  EXP-26: Multimodal Image-to-Text Correlation Directly on the User's PDF (Herbal Section!)
          - Maps exact Herbal folios f1v..f57r inside `Voynich-Manuscript.pdf` (accounting for
            missing f12, verified against folio ranges!).
          - Extracts real pigment/color & spatial layout features directly from every PDF page
            (Blue flower pigment, Red/Rust root/flower pigment, Green foliage, Brown/Ochre root,
            Upper-vs-Lower ink/color balance).
          - Runs Mantel Correlation + 1,000-trial Permutation Test between Voynich Text TF-IDF
            similarity and Visual Plant Pigment similarity — STRICTLY controlling for:
              (a) Currier A ONLY (Hand 1 ONLY!) so dialect/scribe cannot confound, AND
              (b) Non-adjacent folios (|folio_i - folio_j| >= 5) so paint-batch proximity cannot confound!
          - Surfaces top color-associated Voynich words & Top-6 textually closest non-adjacent plant pairs!
  EXP-27: Forensic Dissection of the Last Unsolved 3.2x Gap (All ~290 Exact Adjacent Repeats `w w`!)
          - Checks Scribe-by-Scribe, Section-by-Section, Line-Position, and `<->` Drawing/Stem-Gap
            dittography directly in raw IVTFF `ZL3b-n.txt`!
          - Extracts ALL triple repeats (`w w w`) and repeated 2-word phrases (`A B A B`)!
  EXP-28: Null-Character / Padding Stripping ("Skeleton Extraction") + Per-Glyph Semantic Ablation!
          - Progressively strips predictable Voynich padding (`q-`, `ii/ee`, `-y`, `h`, vowels) to test
            whether the stripped consonant skeleton matches European/Arabic H2 (~3.1-3.5 bits).
          - Runs Model-Free Per-Glyph Semantic Ablation: deletes each EVA character `g` one at a time
            and measures exact drop in Excess Word-to-Folio Topic Mutual Information (separating true
            information-bearing glyphs from padding/grammatical fillers!).
"""
import re
import math
import json
import random
import collections
from pathlib import Path
import numpy as np
import pypdfium2 as pdfium
import sys

PDF_PATH = Path(r"c:\Users\LOQ\Downloads\Voynich-Manuscript.pdf")
SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
LAB_DIR = SCRATCH / "crib_lab"
EVA_PATH = SCRATCH / "ZL3b-n.txt"
sys.path.insert(0, str(LAB_DIR))
from run_crib_experiments import load_corpus


# ---------------------------------------------------------------------------
# EXP-26: MULTIMODAL IMAGE-TO-TEXT CORRELATION ON USER'S PDF (HERBAL SECTION)
# ---------------------------------------------------------------------------
def build_herbal_folio_to_pdf_map():
    """
    Verified exact mapping for `Voynich-Manuscript.pdf` (Beinecke 2014 scan):
      - p.1 = Front cover, p.2 = Bookplate
      - p.3 = f1r, p.4 = f1v, ..., p.23 = f11r, p.24 = f11v
      - f12 is MISSING in the real Voynich Manuscript!
      - p.25 = f13r, p.26 = f13v, ..., p.31 = f16r (verified!), p.33 = f17r (verified!),
        p.67 = f34r (verified!), p.68 = f34v (verified!)
      - Check continuity up to f56v (before f57v cosmos / f58 text):
        Formula for f_k (k >= 13, k <= 56):
          f_k r = 3 + 2*(k - 2) = 2*k - 1  (check: k=16 -> 31 ✅, k=17 -> 33 ✅, k=34 -> 67 ✅!)
          f_k v = 2*k                      (check: k=34 -> 68 ✅!)
        And for k <= 11:
          f_k r = 2*k + 1  (check: k=1 -> 3 ✅, k=5 -> 11 ✅!)
          f_k v = 2*k + 2  (check: k=4 -> 10 ✅!)
    """
    mp = {}
    for k in range(1, 57):
        if k == 12:
            continue
        if k <= 11:
            mp[f"f{k}r"] = 2 * k + 1
            mp[f"f{k}v"] = 2 * k + 2
        else:
            mp[f"f{k}r"] = 2 * k - 1
            mp[f"f{k}v"] = 2 * k
    return mp


def extract_page_pigment_vector(doc, pdf_page_1idx: int):
    """
    Render a fast thumbnail (~160x220) of the PDF page and compute clean botanical pigment features
    (ignoring dark background borders & warm parchment cream):
      - green_pct, blue_pct, red_rust_pct, brown_ochre_pct (of painted botanical pixels)
      - painted_coverage_pct (total non-parchment painted area)
      - upper_blue, upper_red, lower_brown, lower_red (spatial flower vs root color!)
    """
    im = doc[pdf_page_1idx - 1].render(scale=0.18).to_pil().convert('RGB')
    arr = np.asarray(im, dtype=np.float32)
    H, W, _ = arr.shape
    # Crop inner 82% to exclude black scan borders & binding spine
    arr = arr[int(H*0.07):int(H*0.93), int(W*0.09):int(W*0.91)]
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    sat = (mx - mn) / (mx + 1e-5)
    val = mx / 255.0

    # Parchment is bright (val > 0.55) and low-saturation warm cream (sat < 0.22, r slightly > g > b)
    # Dark brown text ink is low-val (<0.42) and low-sat (<0.28)
    # Botanical pigments:
    # 1. Green foliage: g > r + 4 and g > b + 6 and val > 0.18 and val < 0.80
    is_green = (g > r + 4) & (g > b + 6) & (val > 0.16) & (val < 0.82)
    # 2. Blue/Indigo flowers: b > r + 6 and b >= g - 2 and val > 0.12 and val < 0.78
    is_blue = (b > r + 6) & (b >= g - 2) & (val > 0.12) & (val < 0.78)
    # 3. Red/Crimson/Rust pigment: r > g + 24 and r > b + 34 and sat > 0.28 and val > 0.20
    is_red = (r > g + 24) & (r > b + 34) & (sat > 0.28) & (val > 0.20)
    # 4. Ochre/Tan/Brown roots (distinct from parchment): r > g + 12 and g > b + 12 and sat > 0.24 and val > 0.22 and val < 0.72 and ~is_red
    is_brown = (r > g + 10) & (g > b + 12) & (sat > 0.23) & (val > 0.22) & (val < 0.74) & (~is_red)

    tot_px = float(arr.shape[0] * arr.shape[1])
    mid_h = arr.shape[0] // 2
    p_green = float(is_green.sum()) / tot_px
    p_blue = float(is_blue.sum()) / tot_px
    p_red = float(is_red.sum()) / tot_px
    p_brown = float(is_brown.sum()) / tot_px
    painted = p_green + p_blue + p_red + p_brown + 1e-6

    up_px = float(mid_h * arr.shape[1])
    lo_px = float((arr.shape[0] - mid_h) * arr.shape[1])
    vec = np.array([
        p_green / painted,
        p_blue / painted,
        p_red / painted,
        p_brown / painted,
        float(is_blue[:mid_h].sum()) / up_px * 10.0,
        float(is_red[:mid_h].sum()) / up_px * 10.0,
        float(is_green[:mid_h].sum()) / up_px * 3.0,
        float(is_red[mid_h:].sum()) / lo_px * 10.0,
        float(is_brown[mid_h:].sum()) / lo_px * 5.0,
        painted * 2.0,
    ], dtype=float)
    meta = {
        'green_pct': round(100 * p_green, 2),
        'blue_pct': round(100 * p_blue, 2),
        'red_pct': round(100 * p_red, 2),
        'brown_pct': round(100 * p_brown, 2),
        'painted_total_pct': round(100 * painted, 2),
    }
    return vec, meta


def run_exp26_multimodal_herbal(folios):
    f2p = build_herbal_folio_to_pdf_map()
    doc = pdfium.PdfDocument(str(PDF_PATH))

    # Collect Herbal folios present in both ZL3b and our verified PDF map (f1v..f56v)
    items = []
    for fn, pdf_pg in sorted(f2p.items(), key=lambda x: x[1]):
        if fn == 'f1r' or fn not in folios:
            continue
        fd = folios[fn]
        if fd['section'] != 'H':
            continue
        wds = [w for l in fd['loci'] for w in l['tokens']]
        if len(wds) < 25:
            continue
        fnum = int(re.search(r'\d+', fn).group())
        vec, pmeta = extract_page_pigment_vector(doc, pdf_pg)
        items.append({
            'folio': fn, 'fnum': fnum, 'pdf_page': pdf_pg,
            'lang': fd['lang'], 'hand': fd['hand'], 'quire': fd['quire'],
            'words': wds, 'vis_vec': vec, 'pigment': pmeta,
        })

    # Build TF-IDF matrix over Herbal words (df >= 2)
    def mantel_test(subset, label, min_folio_gap=5, n_perm=1000):
        M = len(subset)
        if M < 15:
            return {'label': label, 'n_folios': M, 'error': 'too few'}
        df = collections.Counter()
        for it in subset:
            for w in set(it['words']):
                df[w] += 1
        vocab = [w for w, c in df.items() if c >= 2 and len(w) >= 3]
        v_idx = {w: i for i, w in enumerate(vocab)}
        T = np.zeros((M, len(vocab)), dtype=float)
        for i, it in enumerate(subset):
            wc = collections.Counter(it['words'])
            tot = len(it['words'])
            for w, c in wc.items():
                if w in v_idx:
                    T[i, v_idx[w]] = (c / tot) * math.log((M + 1) / (df[w] + 1))
        T_norm = T / (np.linalg.norm(T, axis=1, keepdims=True) + 1e-9)
        S_txt = T_norm @ T_norm.T

        # Standardize visual pigment features (z-score) then cosine similarity
        V = np.array([it['vis_vec'] for it in subset], dtype=float)
        Vz = (V - V.mean(axis=0)) / (V.std(axis=0) + 1e-9)
        Vz_norm = Vz / (np.linalg.norm(Vz, axis=1, keepdims=True) + 1e-9)
        S_vis = Vz_norm @ Vz_norm.T

        # Extract ALL pairs vs NON-ADJACENT pairs (|fnum_i - fnum_j| >= min_folio_gap)
        all_mask = np.triu(np.ones((M, M), dtype=bool), k=1)
        fnums = np.array([it['fnum'] for it in subset])
        nonadj_mask = all_mask & (np.abs(fnums[:, None] - fnums[None, :]) >= min_folio_gap)

        r_all = float(np.corrcoef(S_txt[all_mask], S_vis[all_mask])[0, 1])
        r_nonadj = float(np.corrcoef(S_txt[nonadj_mask], S_vis[nonadj_mask])[0, 1])

        # Exact Mantel Permutation Test (1,000 row/col shuffles of S_vis!)
        rng = np.random.RandomState(26)
        txt_all_v = S_txt[all_mask]
        txt_na_v = S_txt[nonadj_mask]
        # Pre-normalize txt vectors for ultra-fast dot-product correlation
        ta_z = (txt_all_v - txt_all_v.mean()) / (txt_all_v.std() + 1e-9)
        tn_z = (txt_na_v - txt_na_v.mean()) / (txt_na_v.std() + 1e-9)
        ge_all, ge_na = 0, 0
        for _ in range(n_perm):
            perm = rng.permutation(M)
            Sp = S_vis[np.ix_(perm, perm)]
            va = Sp[all_mask]
            vn = Sp[nonadj_mask]
            ra = float(np.dot(ta_z, (va - va.mean()) / (va.std() + 1e-9)) / len(ta_z))
            rn = float(np.dot(tn_z, (vn - vn.mean()) / (vn.std() + 1e-9)) / len(tn_z))
            if ra >= r_all: ge_all += 1
            if rn >= r_nonadj: ge_na += 1

        # Top 8 most textually similar NON-ADJACENT herbal folio pairs (with their pigment comparison!)
        top_pairs = []
        for i in range(M):
            for j in range(i + 1, M):
                if abs(subset[i]['fnum'] - subset[j]['fnum']) >= min_folio_gap:
                    shared = sorted(set(subset[i]['words']) & set(subset[j]['words']),
                                    key=lambda w: df[w])[:6]
                    top_pairs.append({
                        'pair': f"{subset[i]['folio']}(p.{subset[i]['pdf_page']}) <-> {subset[j]['folio']}(p.{subset[j]['pdf_page']})",
                        'text_tfidf_cos': round(float(S_txt[i, j]), 4),
                        'vis_pigment_cos': round(float(S_vis[i, j]), 4),
                        'p1_pigments': subset[i]['pigment'],
                        'p2_pigments': subset[j]['pigment'],
                        'rarest_shared_words': shared,
                    })
        top_pairs.sort(key=lambda d: -d['text_tfidf_cos'])

        # Color-Word Correlation Hunt (strictly within this subset!)
        # For words occurring in >= 6 folios, correlate binary/TF presence with blue_pct, red_pct, green_pct!
        blues = np.array([it['pigment']['blue_pct'] for it in subset])
        reds = np.array([it['pigment']['red_pct'] for it in subset])
        greens = np.array([it['pigment']['green_pct'] for it in subset])
        color_hits = {'blue': [], 'red': [], 'green': []}
        for w in vocab:
            if df[w] < 6 or df[w] > M - 6: continue
            pres = np.array([1.0 if w in it['words'] else 0.0 for it in subset])
            for cname, carr in [('blue', blues), ('red', reds), ('green', greens)]:
                r_c = float(np.corrcoef(pres, carr)[0, 1])
                if not math.isnan(r_c):
                    color_hits[cname].append((round(r_c, 3), w, df[w]))
        for cname in color_hits:
            color_hits[cname].sort(reverse=True)
            color_hits[cname] = color_hits[cname][:6]

        return {
            'label': label, 'n_folios': M,
            'mantel_r_all_pairs': round(r_all, 4),
            'mantel_p_all_pairs': round((ge_all + 1) / (n_perm + 1), 4),
            'mantel_r_nonadj_gap5plus': round(r_nonadj, 4),
            'mantel_p_nonadj_gap5plus': round((ge_na + 1) / (n_perm + 1), 4),
            'top_6_text_similar_nonadj_pairs': top_pairs[:6],
            'top_pigment_correlated_words': color_hits,
        }

    herbal_A = [it for it in items if it['lang'] == 'A' and it['hand'] == '1']
    herbal_B = [it for it in items if it['lang'] == 'B']
    # Also check: do Currier A herbs vs Currier B herbs differ visually in pigment colors?!
    a_pig = {k: round(float(np.mean([it['pigment'][k] for it in herbal_A])), 2) for k in ('green_pct','blue_pct','red_pct','brown_pct','painted_total_pct')}
    b_pig = {k: round(float(np.mean([it['pigment'][k] for it in herbal_B])), 2) for k in ('green_pct','blue_pct','red_pct','brown_pct','painted_total_pct')}

    return {
        'total_herbal_folios_mapped': len(items),
        'currierA_vs_currierB_mean_pigments': {'Currier_A_Hand1': a_pig, 'Currier_B': b_pig},
        'mantel_ALL_Herbal': mantel_test(items, 'ALL Herbal (f1v-f56v)'),
        'mantel_CurrierA_Hand1_ONLY': mantel_test(herbal_A, 'Currier A / Hand 1 ONLY (Dialect & Scribe Controlled!)'),
        'mantel_CurrierB_ONLY': mantel_test(herbal_B, 'Currier B Herbal ONLY'),
    }


# ---------------------------------------------------------------------------
# EXP-27: FORENSIC DISSECTION OF ALL ~290 EXACT ADJACENT REPEATS (`w w`)
# ---------------------------------------------------------------------------
def run_exp27_repeat_forensics(folios):
    raw_lines = EVA_PATH.read_text(encoding='utf-8').splitlines()
    cur_fn = None
    cur_meta = {}

    repeats = []  # detailed record of every exact adjacent repeat w == w
    triples = []  # w == w == w!
    phrase_repeats = []  # A B A B!
    total_pairs_by_sec = collections.Counter()
    total_pairs_by_hand = collections.Counter()
    total_pairs_by_lang = collections.Counter()
    total_pairs_across_gap = 0
    repeat_pairs_across_gap = 0
    total_pairs_no_gap = 0
    repeat_pairs_no_gap = 0

    for ln in raw_lines:
        if not ln or ln.startswith('#'): continue
        mf = re.match(r'^<([^>.]+)>\s*<!\s*([^>]+)>', ln)
        if mf:
            cur_fn = mf.group(1)
            cur_meta = dict(re.findall(r'\$([A-Za-z])=([^\s>]+)', mf.group(2)))
            continue
        ml = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', ln)
        if not ml or 'P' not in ml.group(3) or 'L' in ml.group(3):
            continue
        fn, lnum, ltype, raw_txt = ml.groups()
        sec = cur_meta.get('I', '?')
        hand = cur_meta.get('H', '?')
        lang = cur_meta.get('L', '?')

        # Preserve `<->` (drawing/plant-stem interruption!) as a special sentinel token '<GAP>'!
        s = re.sub(r'<!.*?>|\{.*?\}', '', raw_txt)
        s = s.replace('<->', '.<GAP>.')
        s = re.sub(r'<[^>]*>', '.', s)
        s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
        s = re.sub(r'@\d+;', '', s).replace(',', '.')
        raw_toks = [t for t in re.split(r'[.\s]+', s.strip()) if t]

        # Build sequence of (clean_word, had_gap_before)
        seq = []
        gap_pending = False
        for t in raw_toks:
            if t == '<GAP>':
                gap_pending = True
                continue
            cw = re.sub(r'[^a-zA-Z*]', '', t).lower()
            if cw and '*' not in cw:
                seq.append((cw, gap_pending))
                gap_pending = False

        L = len(seq)
        for i in range(L - 1):
            w1, _ = seq[i]
            w2, had_gap = seq[i + 1]
            total_pairs_by_sec[sec] += 1
            total_pairs_by_hand[hand] += 1
            total_pairs_by_lang[lang] += 1
            if had_gap:
                total_pairs_across_gap += 1
            else:
                total_pairs_no_gap += 1
            if w1 == w2 and len(w1) >= 2:
                if had_gap:
                    repeat_pairs_across_gap += 1
                else:
                    repeat_pairs_no_gap += 1
                pos_cat = 'line_start' if i == 0 else ('line_end' if i + 1 == L - 1 else 'mid_line')
                repeats.append({
                    'word': w1, 'len': len(w1), 'folio': fn, 'loc': lnum,
                    'section': sec, 'hand': hand, 'lang': lang,
                    'across_drawing_gap': had_gap, 'pos': pos_cat,
                    'context': ' '.join(x[0] for x in seq[max(0, i-2):min(L, i+4)]),
                })
        # Check triples w w w!
        for i in range(L - 2):
            if seq[i][0] == seq[i+1][0] == seq[i+2][0] and len(seq[i][0]) >= 2:
                triples.append((seq[i][0], fn, lnum, sec, ' '.join(x[0] for x in seq[max(0,i-1):min(L,i+4)])))
        # Check 2-word phrase repeats A B A B (with A != B)!
        for i in range(L - 3):
            a, b, c, d = seq[i][0], seq[i+1][0], seq[i+2][0], seq[i+3][0]
            if a == c and b == d and a != b and len(a) >= 2 and len(b) >= 2:
                phrase_repeats.append((f"{a} {b}", fn, lnum, sec, ' '.join(x[0] for x in seq[max(0,i-1):min(L,i+5)])))

    rep_by_sec = collections.Counter(r['section'] for r in repeats)
    rep_by_hand = collections.Counter(r['hand'] for r in repeats)
    rep_by_lang = collections.Counter(r['lang'] for r in repeats)
    rep_by_pos = collections.Counter(r['pos'] for r in repeats)
    rep_by_word = collections.Counter(r['word'] for r in repeats)
    rep_by_folio = collections.Counter(r['folio'] for r in repeats)

    gap_rate = 100.0 * repeat_pairs_across_gap / max(1, total_pairs_across_gap)
    nogap_rate = 100.0 * repeat_pairs_no_gap / max(1, total_pairs_no_gap)

    return {
        'total_exact_adjacent_repeats_len2plus': len(repeats),
        'drawing_gap_dittography_test': {
            'pairs_across_drawing_gap': total_pairs_across_gap,
            'repeats_across_drawing_gap': repeat_pairs_across_gap,
            'repeat_rate_across_gap_pct': round(gap_rate, 3),
            'repeat_rate_no_gap_pct': round(nogap_rate, 3),
            'gap_enrichment_multiplier': round(gap_rate / max(1e-6, nogap_rate), 2),
        },
        'repeat_rate_by_section_pct': {
            s: {'repeats': rep_by_sec[s], 'pairs': total_pairs_by_sec[s],
                'rate_pct': round(100*rep_by_sec[s]/max(1,total_pairs_by_sec[s]), 3)}
            for s in sorted(total_pairs_by_sec) if total_pairs_by_sec[s] >= 200
        },
        'repeat_rate_by_hand_pct': {
            h: {'repeats': rep_by_hand[h], 'pairs': total_pairs_by_hand[h],
                'rate_pct': round(100*rep_by_hand[h]/max(1,total_pairs_by_hand[h]), 3)}
            for h in ('1', '2', '3', '4', '5') if total_pairs_by_hand[h] >= 200
        },
        'repeat_rate_by_lang_pct': {
            lg: {'repeats': rep_by_lang[lg], 'pairs': total_pairs_by_lang[lg],
                 'rate_pct': round(100*rep_by_lang[lg]/max(1,total_pairs_by_lang[lg]), 3)}
            for lg in ('A', 'B')
        },
        'repeat_by_line_position': dict(rep_by_pos),
        'mean_len_of_repeated_words': round(float(np.mean([r['len'] for r in repeats])), 2),
        'top_15_repeated_words': rep_by_word.most_common(15),
        'top_12_most_repetitive_folios': rep_by_folio.most_common(12),
        'exact_TRIPLE_repeats_w_w_w': triples,
        'exact_AB_AB_phrase_repeats': phrase_repeats[:20],
        'total_AB_AB_phrase_repeats': len(phrase_repeats),
        'sample_gap_repeats': [r for r in repeats if r['across_drawing_gap']][:10],
    }


# ---------------------------------------------------------------------------
# EXP-28: NULL-CHARACTER STRIPPING + PER-GLYPH SEMANTIC ABLATION!
# ---------------------------------------------------------------------------
def char_h1_h2(words):
    seq = []
    for w in words:
        if w:
            seq.extend(list(w)); seq.append(' ')
    M = len(seq)
    c1 = collections.Counter(seq)
    H1 = -sum((v/M)*math.log2(v/M) for v in c1.values())
    c2 = collections.Counter(zip(seq[:-1], seq[1:]))
    H2 = -sum((v/(M-1))*math.log2(v/(M-1)) for v in c2.values()) - H1
    lens = [len(w) for w in words if w]
    return {
        'nonempty_tokens': len(lens), 'unique_types': len(set(w for w in words if w)),
        'alphabet_size': len(c1) - 1, 'mean_len': round(float(np.mean(lens)), 2),
        'H1': round(H1, 3), 'H2': round(H2, 3),
    }

def run_exp28_null_stripping_and_ablation(folios):
    vb_words = [w for fd in folios.values() if fd['lang']=='B' for l in fd['loci'] if l['role']=='para' for w in l['tokens']]

    # Progressive Skeleton Stripping Levels:
    def strip_L1(w):
        s = re.sub(r'i{2,}', 'i', re.sub(r'e{2,}', 'e', w))
        if s.startswith('qo') and len(s) >= 4: s = s[1:]
        if len(s) >= 3 and s.endswith('m'): s = s[:-1] + 'l'
        return s

    def strip_L2(w):
        # Collapse benches/ligatures to single symbols, strip predictable boundary nulls (q-, final -y, n after i)
        s = strip_L1(w)
        s = s.replace('cth', 'T').replace('ckh', 'K').replace('cph', 'P').replace('cfh', 'F')
        s = s.replace('ch', 'C').replace('sh', 'S')
        s = s.replace('in', 'N')
        if len(s) >= 2 and s.endswith('y'): s = s[:-1]
        return s

    def strip_L3_consonant_skeleton(w):
        # Strip ALL high-frequency vowel/filler glyphs (o, e, y, i, a) -> pure Consonant Skeleton!
        s = strip_L2(w)
        s = re.sub(r'[oeyia]', '', s)
        return s

    skeleton_levels = [
        ('Level 0: Raw Currier B', char_h1_h2(vb_words)),
        ('Level 1: Ortho Clean (ii->i, ee->e, q-, -m->-l)', char_h1_h2([strip_L1(w) for w in vb_words])),
        ('Level 2: Collapsed Ligatures + Final -y Stripped', char_h1_h2([strip_L2(w) for w in vb_words])),
        ('Level 3: Consonant/Core Skeleton Only (strip o,e,y,i,a)', char_h1_h2([strip_L3_consonant_skeleton(w) for w in vb_words])),
    ]

    # --- EXP-28B: MODEL-FREE PER-GLYPH SEMANTIC INFORMATION ABLATION! ---
    # Compute Excess Mutual Information I(Word; Folio) - I_shuffled(Word; Folio) across ALL folios (>= 30 tokens)
    # when deleting EACH EVA character `g` one at a time!
    # Wait: to control for the fact that deleting a frequent character shrinks vocabulary size (which changes
    # finite-sample MI bias!), we ALWAYS subtract the EXACT shuffled-null MI of that ablated corpus!
    # Excess_MI(ablated_g) = MI_real(ablated_g) - MI_shuffled(ablated_g)!!
    folio_docs = []
    for fn, fd in folios.items():
        wds = [w for l in fd['loci'] for w in l['tokens']]
        if len(wds) >= 30:
            folio_docs.append(wds)
    lengths = [len(d) for d in folio_docs]

    def excess_topic_mi(docs, n_shuf=3):
        # Use words with count >= 3
        flat = [w for d in docs for w in d if w]
        wc = collections.Counter(flat)
        vocab = {w for w, c in wc.items() if c >= 3}

        def calc_mi(dlist):
            pair_c = collections.Counter()
            w_c = collections.Counter()
            d_c = collections.Counter()
            tot = 0
            for di, d in enumerate(dlist):
                for w in d:
                    if w in vocab:
                        pair_c[(w, di)] += 1; w_c[w] += 1; d_c[di] += 1; tot += 1
            if tot == 0: return 0.0
            return sum((c/tot)*math.log2((c*tot)/(w_c[w]*d_c[di])) for (w, di), c in pair_c.items())

        real_mi = calc_mi(docs)
        rng = random.Random(28)
        all_toks = [w for d in docs for w in d]
        nulls = []
        for _ in range(n_shuf):
            sh = all_toks[:]
            rng.shuffle(sh)
            sd, pos = [], 0
            for L in lengths:
                sd.append(sh[pos:pos+L]); pos += L
            nulls.append(calc_mi(sd))
        return real_mi, float(np.mean(nulls)), real_mi - float(np.mean(nulls))

    base_real, base_null, base_excess = excess_topic_mi(folio_docs, n_shuf=3)
    all_chars = collections.Counter(ch for d in folio_docs for w in d for ch in w)
    target_chars = [ch for ch, cnt in all_chars.most_common() if cnt >= 400]

    ablation_rows = []
    for ch in target_chars:
        abl_docs = [[w.replace(ch, '') for w in d] for d in folio_docs]
        rm, nm, ex = excess_topic_mi(abl_docs, n_shuf=3)
        delta = ex - base_excess  # Negative delta = DELETING THIS GLYPH LOST REAL SEMANTIC INFORMATION!
        # Normalize per 10,000 occurrences of that glyph (Information Density per glyph occurrence!)
        info_loss_per_10k = (-delta) / (all_chars[ch] / 10000.0)
        ablation_rows.append({
            'glyph': ch,
            'char_count': all_chars[ch],
            'excess_MI_after_delete': round(ex, 4),
            'delta_excess_MI': round(delta, 4),
            'semantic_loss_bits': round(-delta, 4),
            'semantic_density_per_10k_occ': round(info_loss_per_10k, 4),
        })
    ablation_rows.sort(key=lambda d: -d['semantic_loss_bits'])

    return {
        'EXP28A_skeleton_stripping': skeleton_levels,
        'EXP28B_per_glyph_semantic_ablation': {
            'baseline_real_MI': round(base_real, 4),
            'baseline_null_MI': round(base_null, 4),
            'baseline_excess_topic_MI_bits': round(base_excess, 4),
            'ranked_by_total_semantic_loss': ablation_rows,
            'ranked_by_semantic_density_per_10k': sorted(ablation_rows, key=lambda d: -d['semantic_density_per_10k_occ']),
        }
    }


def main():
    folios = load_corpus(EVA_PATH)
    res = {
        'EXP26_multimodal_herbal_pdf': run_exp26_multimodal_herbal(folios),
        'EXP27_repeat_forensics': run_exp27_repeat_forensics(folios),
        'EXP28_null_stripping_ablation': run_exp28_null_stripping_and_ablation(folios),
    }
    out_path = LAB_DIR / "round8_experiments_results.json"
    out_path.write_text(json.dumps(res, indent=2), encoding='utf-8')
    print(f"Saved Round 8 results to {out_path}\n")

    e26 = res['EXP26_multimodal_herbal_pdf']
    print("=== EXP-26: MULTIMODAL IMAGE-TO-TEXT CORRELATION (USER'S PDF!) ===")
    print(f"  Mapped Herbal folios: {e26['total_herbal_folios_mapped']}")
    print(f"  Mean pigments Currier A vs B: {e26['currierA_vs_currierB_mean_pigments']}")
    for k in ('mantel_ALL_Herbal', 'mantel_CurrierA_Hand1_ONLY', 'mantel_CurrierB_ONLY'):
        d = e26[k]
        print(f"  {d['label']:48s} (n={d['n_folios']:3d}): r_all={d['mantel_r_all_pairs']:+.4f} (p={d['mantel_p_all_pairs']:.4f}) | r_nonadj(>=5)={d['mantel_r_nonadj_gap5plus']:+.4f} (p={d['mantel_p_nonadj_gap5plus']:.4f})")
    print("  Top 4 Textually Closest NON-ADJACENT Currier A Herbal Pairs:")
    for p in e26['mantel_CurrierA_Hand1_ONLY']['top_6_text_similar_nonadj_pairs'][:4]:
        print(f"    {p['pair']} | txt_cos={p['text_tfidf_cos']} vis_cos={p['vis_pigment_cos']} | shared={p['rarest_shared_words']}")
    print("  Top Pigment-Correlated Words (Currier A Hand 1 ONLY):", e26['mantel_CurrierA_Hand1_ONLY']['top_pigment_correlated_words'])

    e27 = res['EXP27_repeat_forensics']
    print("\n=== EXP-27: FORENSIC DISSECTION OF ALL ADJACENT REPEATS (`w w`) ===")
    print(f"  Total exact repeats (len>=2): {e27['total_exact_adjacent_repeats_len2plus']}")
    print(f"  DRAWING-GAP `<->` DITTOGRAPHY TEST: {e27['drawing_gap_dittography_test']}")
    print(f"  By Lang: {e27['repeat_rate_by_lang_pct']}")
    print(f"  By Hand: {e27['repeat_rate_by_hand_pct']}")
    print(f"  By Section: {e27['repeat_rate_by_section_pct']}")
    print(f"  By Line Pos: {e27['repeat_by_line_position']} | mean len={e27['mean_len_of_repeated_words']}")
    print(f"  EXACT TRIPLES (w w w): {e27['exact_TRIPLE_repeats_w_w_w']}")
    print(f"  Total AB AB phrase repeats: {e27['total_AB_AB_phrase_repeats']} | sample: {e27['exact_AB_AB_phrase_repeats'][:6]}")

    e28 = res['EXP28_null_stripping_ablation']
    print("\n=== EXP-28A: SKELETON STRIPPING (DOES H2 RISE TO EUROPEAN/ARABIC ~3.1-3.5?) ===")
    for name, st in e28['EXP28A_skeleton_stripping']:
        print(f"  {name:55s}: H1={st['H1']:.3f} H2={st['H2']:.3f} len={st['mean_len']:.2f} alpha={st['alphabet_size']} types={st['unique_types']}")
    print(f"\n=== EXP-28B: PER-GLYPH SEMANTIC ABLATION (Baseline Excess Topic MI = {e28['EXP28B_per_glyph_semantic_ablation']['baseline_excess_topic_MI_bits']} bits) ===")
    print("  Ranked by TOTAL Semantic Loss when deleted (Highest = Core Meaning Carriers, Lowest/Neg = Fillers/Padding!):")
    for row in e28['EXP28B_per_glyph_semantic_ablation']['ranked_by_total_semantic_loss']:
        print(f"    glyph '{row['glyph']}' (n={row['char_count']:5d}): loss={row['semantic_loss_bits']:+.4f} bits | density/10k={row['semantic_density_per_10k_occ']:+.4f}")

if __name__ == '__main__':
    main()
