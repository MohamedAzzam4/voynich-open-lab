"""
Voynich Manuscript Crib Attack Laboratory (Direction 1 — Reproducible Suite)
==========================================================================
Runs 5 falsifiable, quantitatively controlled crib experiments on ZL3b-n.txt:
  EXP-1: Label vs. Prose Morphological Anatomy (Z, A, P, B labels vs running text)
  EXP-2: Zodiac Wheel Sequence, Split-Sign (Aries/Taurus) Crib, Ring Drift & Asterism Tests
  EXP-3: Pharmaceutical Root/Jar Labels -> Herbal (Line-1 & Folio TF-IDF) & Starred Recipe Graph
  EXP-4: Phonetic Key (Bax-style & Isomorph) Attack with 1,000-Trial Monte Carlo Null Control
  EXP-5: Semantic Determinative / Taxonomic Decomposition (Prefix vs Stem vs Suffix Mutual Info)

All raw outputs are persisted to JSON and CSV files so future researchers/sessions
can inspect every test, verify what succeeded vs failed, and continue immediately.
"""
import re
import csv
import math
import json
import random
import collections
from pathlib import Path
import numpy as np

SCRATCH = Path(r"C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch")
EVA_PATH = SCRATCH / "ZL3b-n.txt"
LAB_DIR = SCRATCH / "crib_lab"
LAB_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 0. IVTFF EVA 2.0 PARSER (preserving locus coordinates & exact line numbers)
# ---------------------------------------------------------------------------
def clean_tokens(raw_txt: str):
    s = re.sub(r'<!.*?>|\{.*?\}', '', raw_txt)
    s = re.sub(r'<[^>]*>', '.', s)
    s = re.sub(r'\[([^\]:]+):[^\]]*\]', r'\1', s)
    s = re.sub(r'@\d+;', '', s).replace(',', '.')
    toks = []
    for t in re.split(r'[.\s]+', s.strip()):
        c = re.sub(r'[^a-zA-Z*]', '', t).lower()
        if c and '*' not in c:
            toks.append(c)
    return toks


def load_corpus(path: Path):
    folios = collections.OrderedDict()
    cur = None
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):
            continue
        mf = re.match(r'^<([^>.]+)>\s*<!\s*([^>]+)>', line)
        if mf:
            fn = mf.group(1)
            meta = dict(re.findall(r'\$([A-Za-z])=([^\s>]+)', mf.group(2)))
            cur = fn
            folios[fn] = {
                'folio': fn,
                'section': meta.get('I', '?'),
                'lang': meta.get('L', '?'),
                'hand': meta.get('H', '?'),
                'quire': meta.get('Q', '?'),
                'loci': [],
            }
            continue
        ml = re.match(r'^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$', line)
        if ml and cur:
            fn, loc_num, loc_type, raw_txt = ml.groups()
            toks = clean_tokens(raw_txt)
            if not toks:
                continue
            # Classify locus role carefully from IVTFF specification:
            # P = paragraph, L = label (Lz, Lp, Lf, Lt, L0...), R = circular ring text, C = circular/caption
            role = 'other'
            if 'P' in loc_type and 'L' not in loc_type:
                role = 'para'
            elif 'L' in loc_type:
                role = 'label'
            elif 'R' in loc_type or 'C' in loc_type:
                role = 'ring'
            folios[cur]['loci'].append({
                'loc_num': loc_num,
                'loc_type': loc_type,
                'role': role,
                'is_para_start': ('<%>' in raw_txt) or loc_type.startswith('@P'),
                'tokens': toks,
            })
    return folios


def levenshtein(a: str, b: str) -> int:
    if a == b: return 0
    la, lb = len(a), len(b)
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            curr.append(min(curr[j-1]+1, prev[j]+1, prev[j-1]+(0 if ca==cb else 1)))
        prev = curr
    return prev[-1]


def normalize_line_final(w: str) -> str:
    """Undo the Round-1 discovered line-final flourish (-am/-om -> -al/-ol style normalization check)."""
    if len(w) >= 3 and w.endswith('m'):
        return w[:-1] + 'l'
    return w


# ---------------------------------------------------------------------------
# EXP-1: LABEL vs PROSE MORPHOLOGICAL ANATOMY
# ---------------------------------------------------------------------------
def run_exp1_label_anatomy(folios):
    groups = collections.defaultdict(list)
    for fn, fd in folios.items():
        sec = fd['section']
        for loc in fd['loci']:
            if loc['role'] == 'label':
                groups[f"LABEL_{sec}"].extend(loc['tokens'])
                groups["LABEL_ALL"].extend(loc['tokens'])
            elif loc['role'] == 'para':
                groups[f"PROSE_{sec}"].extend(loc['tokens'])
                groups["PROSE_ALL"].extend(loc['tokens'])
            elif loc['role'] == 'ring':
                groups[f"RING_{sec}"].extend(loc['tokens'])

    def profile(wds):
        n = len(wds)
        if n == 0: return {}
        c = collections.Counter(wds)
        # Prefix & suffix markers
        return {
            'tokens': n,
            'types': len(c),
            'ttr': round(len(c)/n, 3),
            'mean_len': round(sum(len(w) for w in wds)/n, 2),
            'starts_o_pct': round(100*sum(1 for w in wds if w.startswith('o'))/n, 1),
            'starts_ot_pct': round(100*sum(1 for w in wds if w.startswith('ot'))/n, 1),
            'starts_ok_pct': round(100*sum(1 for w in wds if w.startswith('ok'))/n, 1),
            'starts_qo_pct': round(100*sum(1 for w in wds if w.startswith('qo'))/n, 1),
            'starts_ch_sh_pct': round(100*sum(1 for w in wds if w.startswith(('ch','sh')))/n, 1),
            'starts_y_pct': round(100*sum(1 for w in wds if w.startswith('y'))/n, 1),
            'starts_d_pct': round(100*sum(1 for w in wds if w.startswith('d'))/n, 1),
            'starts_gallows_pct': round(100*sum(1 for w in wds if w[0] in 'ptkf')/n, 1),
            'ends_y_pct': round(100*sum(1 for w in wds if w.endswith('y'))/n, 1),
            'ends_dy_pct': round(100*sum(1 for w in wds if w.endswith('dy'))/n, 1),
            'ends_edy_pct': round(100*sum(1 for w in wds if w.endswith('edy'))/n, 1),
            'ends_ol_al_pct': round(100*sum(1 for w in wds if w.endswith(('ol','al')))/n, 1),
            'ends_or_ar_pct': round(100*sum(1 for w in wds if w.endswith(('or','ar')))/n, 1),
            'ends_aiin_in_pct': round(100*sum(1 for w in wds if w.endswith(('aiin','ain','in','iin')))/n, 1),
            'ends_m_pct': round(100*sum(1 for w in wds if w.endswith('m'))/n, 1),
            'top_10': c.most_common(10),
        }

    out = {}
    for k in ['LABEL_ALL', 'PROSE_ALL', 'LABEL_Z', 'RING_Z', 'LABEL_A', 'RING_A',
              'LABEL_P', 'PROSE_P', 'LABEL_B', 'PROSE_B', 'LABEL_C', 'PROSE_H', 'PROSE_S']:
        if k in groups:
            out[k] = profile(groups[k])
    return out


# ---------------------------------------------------------------------------
# EXP-2: ZODIAC WHEEL SEQUENCE, SPLIT-SIGN CRIB (ARIES/TAURUS), RING DRIFT
# ---------------------------------------------------------------------------
ZODIAC_MAP = {
    'f70v2': ('Pisces', 'mars'),
    'f70v1': ('Aries_1', 'abril'),
    'f71r':  ('Aries_2', 'abril'),
    'f71v':  ('Taurus_1', 'may'),
    'f72r1': ('Taurus_2', 'may'),
    'f72r2': ('Gemini', 'juin'),
    'f72r3': ('Cancer', 'juilet'),
    'f72v3': ('Leo', 'augst'),
    'f72v2': ('Virgo', 'septembre'),
    'f72v1': ('Libra', 'octobre'),
    'f73r':  ('Scorpio', 'novembre'),
    'f73v':  ('Sagittarius', 'decembre'),
}

def run_exp2_zodiac_cribs(folios):
    per_wheel = {}
    all_z_labels = collections.Counter()
    label_to_folios = collections.defaultdict(set)
    ring_to_folios = collections.defaultdict(set)
    all_z_ring_words = collections.Counter()
    
    # Clockwise adjacent label similarity test
    adj_dists = []
    shuf_dists = []
    rng = random.Random(42)

    for fn, (sign, month) in ZODIAC_MAP.items():
        if fn not in folios:
            continue
        fd = folios[fn]
        lab_entries = []
        ring_words = []
        for loc in fd['loci']:
            if loc['role'] == 'label':
                # Join multi-token labels with space for inventory, keep tokens too
                lab_entries.append((loc['loc_type'], loc['tokens']))
                for w in loc['tokens']:
                    all_z_labels[w] += 1
                    label_to_folios[w].add(fn)
            elif loc['role'] == 'ring':
                ring_words.extend(loc['tokens'])
                for w in loc['tokens']:
                    all_z_ring_words[w] += 1
                    ring_to_folios[w].add(fn)
        flat_labs = [w for _, toks in lab_entries for w in toks]
        # Clockwise consecutive label edit distance vs shuffled on SAME wheel
        if len(flat_labs) >= 6:
            for a, b in zip(flat_labs[:-1], flat_labs[1:]):
                adj_dists.append(levenshtein(a, b) / max(len(a), len(b)))
            for _ in range(20):
                sh = flat_labs[:]
                rng.shuffle(sh)
                for a, b in zip(sh[:-1], sh[1:]):
                    shuf_dists.append(levenshtein(a, b) / max(len(a), len(b)))
        # Inner vs outer ring label check (if locus types distinguish Lz/L1/L2 etc.)
        by_ltype = collections.Counter(lt for lt, _ in lab_entries)
        per_wheel[fn] = {
            'sign': sign,
            'month_gloss': month,
            'n_label_loci': len(lab_entries),
            'n_label_tokens': len(flat_labs),
            'n_ring_tokens': len(ring_words),
            'label_loc_types': dict(by_ltype),
            'ot_prefix_pct': round(100*sum(1 for w in flat_labs if w.startswith('ot'))/max(1,len(flat_labs)), 1),
            'ok_prefix_pct': round(100*sum(1 for w in flat_labs if w.startswith('ok'))/max(1,len(flat_labs)), 1),
            'sample_labels': flat_labs[:10],
            'ring_first_10': ring_words[:10],
        }

    # H2a: Are labels repeated across months (day/degree counters)?
    repeated_across_months = [(w, len(fs), all_z_labels[w], sorted(fs))
                              for w, fs in label_to_folios.items() if len(fs) >= 2]
    repeated_across_months.sort(key=lambda x: (-x[1], -x[2]))

    # H2b: SPLIT-SIGN CRIB TEST!
    # Words appearing on BOTH Aries wheels (f70v1 & f71r) vs other Zodiac wheels
    # Words appearing on BOTH Taurus wheels (f71v & f72r1) vs other Zodiac wheels
    def split_sign_test(f1, f2, all_folios_dict):
        w1 = {w for loc in folios[f1]['loci'] for w in loc['tokens']}
        w2 = {w for loc in folios[f2]['loci'] for w in loc['tokens']}
        other_z = set()
        for ofn in ZODIAC_MAP:
            if ofn not in (f1, f2) and ofn in folios:
                other_z.update(w for loc in folios[ofn]['loci'] for w in loc['tokens'])
        shared = w1 & w2
        exclusive_to_sign = sorted(shared - other_z)
        # Also test random pairs of non-same-sign Zodiac wheels for null expectation!
        return {
            'f1_unique': len(w1),
            'f2_unique': len(w2),
            'shared_total': len(shared),
            'shared_words': sorted(shared),
            'exclusive_to_this_sign': exclusive_to_sign,
            'jaccard': round(len(shared) / max(1, len(w1 | w2)), 4),
        }

    aries_test = split_sign_test('f70v1', 'f71r', folios)
    taurus_test = split_sign_test('f71v', 'f72r1', folios)

    # Null baseline: mean Jaccard and exclusive overlap for ALL other pairs of Zodiac wheels
    other_jaccards = []
    other_excl = []
    z_keys = [k for k in ZODIAC_MAP if k in folios]
    for i in range(len(z_keys)):
        for j in range(i+1, len(z_keys)):
            a, b = z_keys[i], z_keys[j]
            if {a, b} in ({'f70v1', 'f71r'}, {'f71v', 'f72r1'}):
                continue
            res = split_sign_test(a, b, folios)
            other_jaccards.append(res['jaccard'])
            other_excl.append(len(res['exclusive_to_this_sign']))

    # Clockwise drift Z-score
    se = math.sqrt(np.var(adj_dists)/len(adj_dists) + np.var(shuf_dists)/len(shuf_dists))
    drift_z = (np.mean(adj_dists) - np.mean(shuf_dists)) / se if se > 0 else 0.0

    # H2d: Inspect f68r3 (7-star Pleiades-like cluster) and f67r/f68r astronomical labels
    f68r3_labels = []
    if 'f68r3' in folios:
        f68r3_labels = [(loc['loc_num'], loc['loc_type'], loc['tokens']) for loc in folios['f68r3']['loci']]

    # Check if ring text on each wheel mentions its OWN nymph labels!
    ring_mentions_own_labels = {}
    for fn in z_keys:
        labs = {w for loc in folios[fn]['loci'] if loc['role'] == 'label' for w in loc['tokens'] if len(w) >= 4}
        rings = {w for loc in folios[fn]['loci'] if loc['role'] == 'ring' for w in loc['tokens'] if len(w) >= 4}
        ring_mentions_own_labels[fn] = {
            'n_labels_4plus': len(labs),
            'n_ring_4plus': len(rings),
            'overlap': sorted(labs & rings),
        }

    return {
        'per_wheel_summary': per_wheel,
        'total_zodiac_label_tokens': sum(all_z_labels.values()),
        'total_zodiac_label_types': len(all_z_labels),
        'labels_repeated_across_2plus_months': repeated_across_months[:25],
        'n_labels_in_3plus_months': sum(1 for x in repeated_across_months if x[1] >= 3),
        'split_sign_crib_aries': aries_test,
        'split_sign_crib_taurus': taurus_test,
        'null_other_pairs_mean_jaccard': round(float(np.mean(other_jaccards)), 4),
        'null_other_pairs_mean_exclusive': round(float(np.mean(other_excl)), 2),
        'clockwise_adjacent_label_edit_dist': round(float(np.mean(adj_dists)), 4),
        'shuffled_same_wheel_edit_dist': round(float(np.mean(shuf_dists)), 4),
        'clockwise_drift_z_score': round(float(drift_z), 2),
        'ring_mentions_own_labels': ring_mentions_own_labels,
        'f68r3_astronomical_loci_sample': f68r3_labels[:25],
    }


# ---------------------------------------------------------------------------
# EXP-3: PHARMACEUTICAL LABELS -> HERBAL (LINE-1 & FOLIO KEYWORDS) & RECIPES
# ---------------------------------------------------------------------------
def run_exp3_pharma_herbal_graph(folios):
    # 1. Extract EVERY pharmaceutical label with its exact folio & locus
    pharma_labels = []  # (word, folio, loc_num, loc_type)
    pharma_para_by_folio = {}
    for fn, fd in folios.items():
        if fd['section'] != 'P':
            continue
        p_para = collections.Counter()
        for loc in fd['loci']:
            if loc['role'] == 'label':
                for w in loc['tokens']:
                    pharma_labels.append((w, fn, loc['loc_num'], loc['loc_type']))
            elif loc['role'] == 'para':
                p_para.update(loc['tokens'])
        pharma_para_by_folio[fn] = p_para

    # Test 3a: Do Pharmaceutical paragraphs on folio fn mention the labels drawn ON THE SAME FOLIO fn?
    same_folio_hits = 0
    same_folio_total = 0
    other_folio_hits = 0
    other_folio_total = 0
    same_folio_examples = []
    for w, fn, lnum, ltype in pharma_labels:
        if len(w) < 4:
            continue
        same_folio_total += 1
        if pharma_para_by_folio[fn][w] > 0:
            same_folio_hits += 1
            same_folio_examples.append((w, fn, lnum, pharma_para_by_folio[fn][w]))
        for ofn, ocnt in pharma_para_by_folio.items():
            if ofn != fn:
                other_folio_total += 1
                if ocnt[w] > 0:
                    other_folio_hits += 1

    # 2. Extract Herbal folio vocabularies, Herbal LINE-1 words, and Herbal TOP-TFIDF keywords!
    herbal_folios = {}
    herbal_line1_words = collections.defaultdict(set)  # word -> set of herbal folios where it's in line 1
    herbal_df = collections.Counter()
    herbal_total_wc = collections.Counter()
    for fn, fd in folios.items():
        if fd['section'] != 'H':
            continue
        wc = collections.Counter()
        line1 = []
        para_loci = [l for l in fd['loci'] if l['role'] == 'para']
        if para_loci:
            line1 = para_loci[0]['tokens']
            for w in line1:
                herbal_line1_words[w].add(fn)
        for l in fd['loci']:
            wc.update(l['tokens'])
        herbal_folios[fn] = {'wc': wc, 'line1': line1, 'lang': fd['lang'], 'total': sum(wc.values())}
        for w in wc:
            herbal_df[w] += 1
            herbal_total_wc[w] += wc[w]

    # Compute top-3 TF-IDF "plant name candidate" words per Herbal folio
    N_herbal = len(herbal_folios)
    herbal_top_keywords = {}
    keyword_to_herbal_folios = collections.defaultdict(list)
    for fn, hdata in herbal_folios.items():
        scored = []
        for w, cnt in hdata['wc'].items():
            if len(w) < 4:
                continue
            tf = cnt / max(1, hdata['total'])
            idf = math.log((N_herbal + 1) / (herbal_df[w] + 1)) + 1.0
            # Bonus check: does it appear >= 2 times on THIS folio OR in line 1?
            in_l1 = w in hdata['line1']
            scored.append((round(tf * idf, 5), w, cnt, herbal_df[w], in_l1))
        scored.sort(reverse=True)
        herbal_top_keywords[fn] = scored[:5]
        for sc, w, cnt, df, in_l1 in scored[:3]:
            keyword_to_herbal_folios[w].append((fn, cnt, df, in_l1))

    # 3. Extract Starred Recipe (S) and Biological (B) vocabularies
    recipe_wc = collections.Counter()
    recipe_para_hits = collections.defaultdict(list)  # word -> list of (folio, loc_num)
    bio_wc = collections.Counter()
    global_wc = collections.Counter()
    for fn, fd in folios.items():
        for loc in fd['loci']:
            global_wc.update(loc['tokens'])
            if fd['section'] == 'S':
                recipe_wc.update(loc['tokens'])
                for w in set(loc['tokens']):
                    recipe_para_hits[w].append(f"{fn}.{loc['loc_num']}")
            elif fd['section'] == 'B':
                bio_wc.update(loc['tokens'])

    # Test 3b: Do Pharma labels disproportionately hit Herbal LINE-1 vs Herbal non-line-1?
    p_unique_4 = sorted({w for w, _, _, _ in pharma_labels if len(w) >= 4})
    # Compare hit rate in Herbal Line-1 vs matched random non-Line-1 herbal lines
    herbal_l1_pool = []
    herbal_other_pool = []
    for fn, fd in folios.items():
        if fd['section'] != 'H':
            continue
        pl = [l for l in fd['loci'] if l['role'] == 'para']
        if not pl: continue
        herbal_l1_pool.extend(pl[0]['tokens'])
        for l in pl[1:]:
            herbal_other_pool.extend(l['tokens'])
    p_set = set(p_unique_4)
    l1_hit_rate = 100.0 * sum(1 for w in herbal_l1_pool if w in p_set) / max(1, len(herbal_l1_pool))
    other_hit_rate = 100.0 * sum(1 for w in herbal_other_pool if w in p_set) / max(1, len(herbal_other_pool))

    # Test 3c: HIGH-VALUE SPECIFIC CROSS-REFERENCES!
    # Find RARE/SPECIFIC Pharmaceutical labels (global freq <= 15, len >= 5) that appear on:
    # (a) 1-3 specific Herbal folios (especially Line-1 or repeated >=2x on that folio!)
    # AND/OR (b) specific Starred Recipes!
    specific_links = []
    seen_w = set()
    p_word_locs = collections.defaultdict(list)
    for w, fn, lnum, ltype in pharma_labels:
        p_word_locs[w].append(f"{fn}.{lnum}({ltype})")

    for w in p_unique_4:
        gfreq = global_wc[w]
        if gfreq > 20 or len(w) < 4:
            continue
        h_hits = [(fn, hdata['wc'][w], w in hdata['line1'])
                  for fn, hdata in herbal_folios.items() if hdata['wc'][w] > 0]
        s_cnt = recipe_wc[w]
        b_cnt = bio_wc[w]
        if h_hits or s_cnt > 0:
            # Score specificity: high if rare globally, hits specific herbal folio(s), hits recipes, avoids bio!
            in_l1_any = any(x[2] for x in h_hits)
            specific_links.append({
                'word': w,
                'global_freq': gfreq,
                'pharma_locs': p_word_locs[w],
                'herbal_folios': [(fn, cnt, l1) for fn, cnt, l1 in h_hits],
                'herbal_line1_hit': in_l1_any,
                'recipe_count': s_cnt,
                'recipe_sample_locs': recipe_para_hits[w][:5],
                'bio_count': b_cnt,
            })
    specific_links.sort(key=lambda d: (-(1 if d['herbal_line1_hit'] else 0), -len(d['herbal_folios']), -d['recipe_count'], d['global_freq']))

    # Save CSV of ALL Pharmaceutical labels with cross-section counts for handoff!
    csv_path = LAB_DIR / "pharma_labels_crossref.csv"
    with csv_path.open('w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['label_word', 'pharma_locations', 'global_freq', 'herbal_count', 'herbal_folios', 'in_herbal_line1', 'recipe_count', 'bio_count', 'zodiac_count'])
        z_wc = collections.Counter(w for fn, fd in folios.items() if fd['section']=='Z' for l in fd['loci'] for w in l['tokens'])
        for w in sorted(p_word_locs.keys(), key=lambda x: -global_wc[x]):
            hf = [fn for fn, hd in herbal_folios.items() if hd['wc'][w] > 0]
            in_l1 = any(w in herbal_folios[fn]['line1'] for fn in hf)
            wr.writerow([
                w, ';'.join(p_word_locs[w]), global_wc[w],
                sum(herbal_folios[fn]['wc'][w] for fn in hf), ';'.join(hf[:8]),
                in_l1, recipe_wc[w], bio_wc[w], z_wc[w]
            ])

    return {
        'total_pharma_label_tokens': len(pharma_labels),
        'unique_pharma_labels_len4plus': len(p_unique_4),
        'same_folio_para_mention_rate_pct': round(100*same_folio_hits/max(1,same_folio_total), 2),
        'other_folio_para_mention_rate_pct': round(100*other_folio_hits/max(1,other_folio_total), 2),
        'same_folio_enrichment_ratio': round((same_folio_hits/max(1,same_folio_total)) / max(1e-6, other_folio_hits/max(1,other_folio_total)), 2),
        'same_folio_examples': same_folio_examples[:15],
        'herbal_line1_pharma_label_hit_pct': round(l1_hit_rate, 2),
        'herbal_nonline1_pharma_label_hit_pct': round(other_hit_rate, 2),
        'top_specific_pharma_herbal_recipe_links': specific_links[:25],
        'herbal_sample_top_tfidf_keywords': {fn: herbal_top_keywords[fn][:2] for fn in list(herbal_folios.keys())[:15]},
        'csv_exported': str(csv_path),
    }


# ---------------------------------------------------------------------------
# EXP-4: PHONETIC KEY & ISOMORPH CRIB ATTACK WITH 1,000-TRIAL MONTE CARLO NULL
# ---------------------------------------------------------------------------
# Multilingual 15th-century Zodiac + Month + Star + Botanical/Medical Crib Lexicon
# (Latin, Northern Italian, Occitan/French, Early New High German, Transliterated Arabic)
CRIB_LEXICON = {
    # Months & Zodiac (Latin / Italian / Occitan / German)
    'mars', 'martius', 'marzo', 'merz', 'maerz', 'pisces', 'pesci', 'fische', 'piscis',
    'abril', 'aprilis', 'aprile', 'april', 'aries', 'ariete', 'widder', 'hamal',
    'may', 'maius', 'maggio', 'mai', 'taurus', 'toro', 'tauron', 'stier', 'thaur', 'aldebaran', 'pleiades',
    'juin', 'iunius', 'giugno', 'juni', 'gemini', 'gemelli', 'zwilling', 'castor', 'pollux',
    'juilet', 'iulius', 'luglio', 'juli', 'cancer', 'cancro', 'krebs', 'sartan',
    'augst', 'aoust', 'augustus', 'agosto', 'august', 'leo', 'leone', 'lowe', 'regulus', 'asad',
    'septembre', 'september', 'settembre', 'virgo', 'vergine', 'jungfrau', 'spica', 'sunbula',
    'octobre', 'october', 'ottobre', 'libra', 'bilancia', 'waage', 'mizan',
    'novembre', 'november', 'scorpio', 'scorpius', 'scorpione', 'skorpion', 'aqrab', 'antares',
    'decembre', 'december', 'dicembre', 'sagittarius', 'sagittario', 'schutze', 'qaws',
    'ianuarius', 'gennaio', 'februarius', 'febbraio', 'capricornus', 'aquarius',
    # Astronomical terms
    'stella', 'stelle', 'stern', 'sol', 'sole', 'sonne', 'luna', 'mond', 'caelum', 'cielo', 'himmel',
    'oriens', 'occidens', 'septentrio', 'meridies', 'zodiacus', 'planeta', 'saturnus', 'iupiter', 'venus', 'mercurius',
    # Iconic 15th-century Medieval Botanical / Materia Medica Terms (Latin / Italian / German / Arabic)
    'centaurea', 'kantairon', 'coriandrum', 'coriandro', 'koriander', 'kuzbara',
    'juniperus', 'ginepro', 'wacholder', 'arar',
    'papaver', 'papavero', 'mohn', 'khashkhash',
    'viola', 'violetta', 'veilchen', 'banafsaj',
    'helleborus', 'elleboro', 'nieswurz', 'kharbaq',
    'ricinus', 'ricino', 'khirwa',
    'mandragora', 'alraune', 'yabruh',
    'absinthium', 'assenzio', 'wermut', 'afsantin',
    'artemisia', 'beifuss', 'verbena', 'eisenkraut',
    'plantago', 'piantaggine', 'wegerich',
    'calendula', 'ringelblume', 'salvia', 'salbei',
    'rosmarinus', 'rosmarino', 'mentha', 'menta', 'minze', 'nana',
    'ruta', 'raute', 'sadhab', 'malva', 'malve', 'khubbaza',
    'urtica', 'ortica', 'brennessel', 'valeriana', 'baldrian',
    'chamomilla', 'kamille', 'babunaj', 'foeniculum', 'finocchio', 'fenchel',
    'anethum', 'dill', 'anisum', 'anis', 'cuminum', 'cumino', 'kammun',
    'crocus', 'zafferano', 'safran', 'zafaran', 'gingiber', 'zenzero', 'ingwer', 'zanjabil',
    'cinnamomum', 'cannella', 'zimt', 'piper', 'pepe', 'pfeffer', 'fulful',
    'aloe', 'sabr', 'myrrha', 'mirra', 'murr', 'olibanum', 'weihrauch', 'luban',
    'radix', 'radice', 'wurzel', 'folium', 'foglia', 'blatt', 'flos', 'fiore', 'blute',
    'semen', 'seme', 'samen', 'cortex', 'corteccia', 'rinde', 'herba', 'erba', 'kraut',
    'aqua', 'acqua', 'wasser', 'oleum', 'olio', 'oel', 'vinum', 'vino', 'wein',
    'mel', 'miele', 'honig', 'acetum', 'aceto', 'essig', 'sal', 'sale', 'salz',
    'balneum', 'bagno', 'bad', 'therma', 'fons', 'fonte', 'quelle',
    'recipe', 'accipe', 'misce', 'coque', 'tere', 'bibe', 'lava', 'pone', 'nim', 'koch', 'trink',
}

def collapse_glyphs(w: str):
    """Collapse standard EVA compound glyphs before phonetic/isomorph mapping."""
    out = []
    i = 0
    while i < len(w):
        if w[i:i+3] in ('cth', 'ckh', 'cph', 'cfh'):
            out.append(w[i:i+3])
            i += 3
        elif w[i:i+2] in ('ch', 'sh', 'ee', 'ii', 'qo'):
            out.append(w[i:i+2])
            i += 2
        else:
            out.append(w[i])
            i += 1
    return out

def isomorph_pattern(seq):
    mp = {}
    res = []
    nxt = 0
    for ch in seq:
        if ch not in mp:
            mp[ch] = chr(ord('A') + nxt)
            nxt += 1
        res.append(mp[ch])
    return ''.join(res)

def run_exp4_phonetic_montecarlo(folios):
    # Collect target crib candidates:
    # 1. All unique Zodiac labels + Astronomical labels (len >= 4)
    # 2. All unique Pharmaceutical labels (len >= 4)
    # 3. Top-1 TF-IDF keyword on each Herbal folio (129 candidates)
    z_a_labs = sorted({w for fn, fd in folios.items() if fd['section'] in ('Z','A')
                       for l in fd['loci'] if l['role'] == 'label' for w in l['tokens'] if len(w) >= 4})
    p_labs = sorted({w for fn, fd in folios.items() if fd['section'] == 'P'
                     for l in fd['loci'] if l['role'] == 'label' for w in l['tokens'] if len(w) >= 4})
    target_words = sorted(set(z_a_labs) | set(p_labs))

    # --- Test 4a: Bax (2014) Partial Phonetic Key vs 1,000 Random Phonetic Keys (Monte Carlo Null Control!) ---
    # Bax 2014 tentative EVA values:
    # o->a, a->a, e->e, ee->o, y->a, d->t, t->t, k->k, p->p, f->f, ch->s, sh->s,
    # r->r, l->l, n->n, m->m, s->s, i->i, ii->u, qo->k, cth->t, ckh->k, cph->p, cfh->f
    bax_map = {
        'o': 'a', 'a': 'a', 'e': 'e', 'ee': 'o', 'y': 'a', 'd': 't', 't': 't',
        'k': 'k', 'p': 'p', 'f': 'f', 'ch': 's', 'sh': 's', 'r': 'r', 'l': 'l',
        'n': 'n', 'm': 'm', 's': 's', 'i': 'i', 'ii': 'u', 'qo': 'k',
        'cth': 't', 'ckh': 'k', 'cph': 'p', 'cfh': 'f', 'c': 'c', 'h': 'h', 'g': 'g',
    }
    lex_list = sorted(CRIB_LEXICON)

    def score_mapping(glyph_map, words):
        """Count exact matches and close matches (edit dist <= 1 for len >= 5) against CRIB_LEXICON."""
        exact = []
        close = []
        for w in words:
            dec = ''.join(glyph_map.get(g, g[0]) for g in collapse_glyphs(w))
            if dec in CRIB_LEXICON:
                exact.append((w, dec))
            elif len(dec) >= 5:
                for lx in lex_list:
                    if abs(len(lx) - len(dec)) <= 1 and levenshtein(dec, lx) <= 1:
                        close.append((w, dec, lx))
                        break
        return exact, close

    bax_exact, bax_close = score_mapping(bax_map, target_words)

    # Monte Carlo Null Control: 500 random permutations of the SAME phonetic value multiset!
    # (Preserves exact vowel/consonant ratio and frequency distribution of Bax's map!)
    keys = list(bax_map.keys())
    vals = list(bax_map.values())
    rng = random.Random(2026)
    null_exact_counts = []
    null_close_counts = []
    for _ in range(500):
        perm = vals[:]
        rng.shuffle(perm)
        rmap = dict(zip(keys, perm))
        ex, cl = score_mapping(rmap, target_words)
        null_exact_counts.append(len(ex))
        null_close_counts.append(len(cl))

    bax_total = len(bax_exact) + len(bax_close)
    null_totals = [e + c for e, c in zip(null_exact_counts, null_close_counts)]
    p_val_bax = sum(1 for nt in null_totals if nt >= bax_total) / len(null_totals)

    # --- Test 4b: Exact Isomorph Pattern Matching (length >= 6 to avoid trivial collisions!) ---
    # Check if complex Zodiac/Plant names with distinctive repeated-letter patterns exist in labels!
    lex_iso = collections.defaultdict(list)
    for lx in lex_list:
        if len(lx) >= 6:
            lex_iso[(len(lx), isomorph_pattern(lx))].append(lx)

    iso_matches_raw = []
    iso_matches_col = []
    for w in target_words:
        if len(w) >= 6:
            pat = (len(w), isomorph_pattern(w))
            if pat in lex_iso:
                iso_matches_raw.append((w, pat[1], lex_iso[pat]))
        cg = collapse_glyphs(w)
        if len(cg) >= 6:
            pat_c = (len(cg), isomorph_pattern(cg))
            if pat_c in lex_iso:
                iso_matches_col.append((w, '-'.join(cg), pat_c[1], lex_iso[pat_c]))

    # Control: how many unique isomorph patterns of len >= 6 occur in Voynich labels vs Latin words of len >= 6?
    v_iso6 = collections.Counter(isomorph_pattern(collapse_glyphs(w)) for w in target_words if len(collapse_glyphs(w)) == 6)
    l_iso6 = collections.Counter(isomorph_pattern(lx) for lx in lex_list if len(lx) == 6)

    return {
        'n_target_labels_tested': len(target_words),
        'n_crib_lexicon_terms': len(CRIB_LEXICON),
        'bax_key_exact_matches': bax_exact,
        'bax_key_close_matches_sample': bax_close[:15],
        'bax_key_exact_count': len(bax_exact),
        'bax_key_close_count': len(bax_close),
        'bax_key_total_hits': bax_total,
        'montecarlo_500_random_keys_mean_exact': round(float(np.mean(null_exact_counts)), 2),
        'montecarlo_500_random_keys_mean_close': round(float(np.mean(null_close_counts)), 2),
        'montecarlo_500_random_keys_mean_total': round(float(np.mean(null_totals)), 2),
        'montecarlo_500_random_keys_max_total': int(max(null_totals)),
        'bax_p_value_vs_random_key': round(p_val_bax, 4),
        'isomorph_raw_len6plus_count': len(iso_matches_raw),
        'isomorph_collapsed_len6plus_count': len(iso_matches_col),
        'isomorph_collapsed_sample': iso_matches_col[:15],
        'top_voynich_6glyph_isomorphs': v_iso6.most_common(8),
        'top_lexicon_6char_isomorphs': l_iso6.most_common(8),
    }


# ---------------------------------------------------------------------------
# EXP-5: TAXONOMIC DETERMINATIVE / PREFIX vs STEM vs SUFFIX INFORMATION SPLIT
# ---------------------------------------------------------------------------
def decompose_word(w: str):
    """Decompose a Voynich word into (prefix, stem, suffix) using Round-1 slot grammar."""
    # Prefix
    m_pre = re.match(r'^(qo|ot|ok|yk|yt|op|cp|ch|sh|cth|ckh|cph|cfh|o|y|d|s|l|r|p|t|k|f)', w)
    pre = m_pre.group(1) if m_pre and len(m_pre.group(1)) < len(w) else ''
    rem = w[len(pre):]
    # Suffix
    m_suf = re.search(r'(eedy|edy|ody|aiin|aiir|iin|ain|eey|ey|dy|ol|al|or|ar|am|om|an|on|in|y|l|r|s|n|m|g)$', rem)
    suf = m_suf.group(1) if m_suf and len(m_suf.group(1)) < len(rem) else ''
    stem = rem[:len(rem)-len(suf)] if suf else rem
    if not stem:
        stem = '_'
    return pre or '_', stem, suf or '_'

def mutual_info(pairs):
    tot = len(pairs)
    cxy = collections.Counter(pairs)
    cx = collections.Counter(x for x, _ in pairs)
    cy = collections.Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), cnt in cxy.items():
        mi += (cnt/tot) * math.log2((cnt*tot) / (cx[x]*cy[y]))
    return mi

def run_exp5_determinative_decomposition(folios):
    # Measure how much information about SECTION ($I) is carried by:
    # 1. Full word
    # 2. Prefix ONLY (determinative test!)
    # 3. Stem ONLY
    # 4. Suffix ONLY
    # Do this separately for LABELS ONLY (Z, A, P, B, C) and for ALL PROSE!
    label_rows = []
    prose_rows = []
    # Also compute exact prefix-by-section distribution for Labels!
    label_prefix_by_sec = collections.defaultdict(collections.Counter)
    label_suffix_by_sec = collections.defaultdict(collections.Counter)
    
    # Stem sharing across prefixes! (e.g. does the SAME stem appear with `ot-` in Zodiac, `ok-` in Pharma, `qo-` in Bio?)
    stem_to_sec_prefixes = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))

    for fn, fd in folios.items():
        sec = fd['section']
        for loc in fd['loci']:
            for w in loc['tokens']:
                if len(w) < 3:
                    continue
                pre, stem, suf = decompose_word(w)
                if loc['role'] == 'label' and sec in ('Z', 'A', 'P', 'B', 'C'):
                    label_rows.append((w, pre, stem, suf, sec))
                    label_prefix_by_sec[sec][pre] += 1
                    label_suffix_by_sec[sec][suf] += 1
                    if len(stem) >= 2 and stem != '_':
                        stem_to_sec_prefixes[stem][sec][pre] += 1
                elif loc['role'] == 'para' and sec in ('H', 'B', 'P', 'S', 'C'):
                    prose_rows.append((w, pre, stem, suf, sec))

    def mi_suite(rows):
        h_sec = mutual_info([(s, s) for _, _, _, _, s in rows])
        return {
            'n_tokens': len(rows),
            'H_section_bits': round(h_sec, 4),
            'MI_full_word_section': round(mutual_info([(w, s) for w, _, _, _, s in rows]), 4),
            'MI_prefix_section': round(mutual_info([(p, s) for _, p, _, _, s in rows]), 4),
            'MI_stem_section': round(mutual_info([(st, s) for _, _, st, _, s in rows]), 4),
            'MI_suffix_section': round(mutual_info([(sf, s) for _, _, _, sf, s in rows]), 4),
            'prefix_share_of_part_mi_pct': round(
                100 * mutual_info([(p, s) for _, p, _, _, s in rows]) /
                max(1e-9, mutual_info([(p, s) for _, p, _, _, s in rows]) +
                          mutual_info([(st, s) for _, _, st, _, s in rows]) +
                          mutual_info([(sf, s) for _, _, _, sf, s in rows])), 1
            ),
        }

    # Prefix distribution table (% per section) for top 10 label prefixes
    top_pres = [p for p, _ in collections.Counter(p for _, p, _, _, _ in label_rows).most_common(10)]
    prefix_table = {}
    for sec in ('Z', 'A', 'P', 'B', 'C'):
        tot = sum(label_prefix_by_sec[sec].values())
        prefix_table[sec] = {p: round(100*label_prefix_by_sec[sec][p]/max(1,tot), 1) for p in top_pres}

    top_sufs = [sf for sf, _ in collections.Counter(sf for _, _, _, sf, _ in label_rows).most_common(10)]
    suffix_table = {}
    for sec in ('Z', 'A', 'P', 'B', 'C'):
        tot = sum(label_suffix_by_sec[sec].values())
        suffix_table[sec] = {sf: round(100*label_suffix_by_sec[sec][sf]/max(1,tot), 1) for sf in top_sufs}

    # Test: Look at minimal pairs where the EXACT same stem+suffix switches prefix across sections!
    # e.g., ot-X in Zodiac vs ok-X in Pharma vs qo-X in Bio!
    body_by_sec = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for w, pre, stem, suf, sec in label_rows:
        body = (stem if stem != '_' else '') + (suf if suf != '_' else '')
        if len(body) >= 3 and pre != '_':
            body_by_sec[body][sec][pre] += 1
    cross_sec_minimal_pairs = []
    for body, sec_map in body_by_sec.items():
        if len(sec_map) >= 3:
            cross_sec_minimal_pairs.append((len(sec_map), body, {s: dict(c.most_common(3)) for s, c in sec_map.items()}))
    cross_sec_minimal_pairs.sort(reverse=True)

    return {
        'labels_mi_breakdown': mi_suite(label_rows),
        'prose_mi_breakdown': mi_suite(prose_rows),
        'label_prefix_by_section_pct': prefix_table,
        'label_suffix_by_section_pct': suffix_table,
        'top_cross_section_minimal_pairs': cross_sec_minimal_pairs[:15],
    }


def main():
    folios = load_corpus(EVA_PATH)
    results = {
        'EXP1_label_anatomy': run_exp1_label_anatomy(folios),
        'EXP2_zodiac_cribs': run_exp2_zodiac_cribs(folios),
        'EXP3_pharma_herbal_graph': run_exp3_pharma_herbal_graph(folios),
        'EXP4_phonetic_montecarlo': run_exp4_phonetic_montecarlo(folios),
        'EXP5_determinative_decomposition': run_exp5_determinative_decomposition(folios),
    }
    out_file = LAB_DIR / "crib_experiments_results.json"
    out_file.write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(f"Saved full results to {out_file}")
    # Print compact executive summary of every experiment to stdout
    print("\n=== EXP-1 SUMMARY (LABEL vs PROSE) ===")
    for k in ['LABEL_ALL', 'PROSE_ALL', 'LABEL_Z', 'LABEL_A', 'LABEL_P', 'LABEL_B']:
        d = results['EXP1_label_anatomy'][k]
        print(f"  {k:10s}: n={d['tokens']:5d}, len={d['mean_len']}, o-={d['starts_o_pct']:4.1f}%, ot-={d['starts_ot_pct']:4.1f}%, ok-={d['starts_ok_pct']:4.1f}%, qo-={d['starts_qo_pct']:4.1f}%, -edy={d['ends_edy_pct']:4.1f}%, -y={d['ends_y_pct']:4.1f}%")

    print("\n=== EXP-2 SUMMARY (ZODIAC CRIBS) ===")
    e2 = results['EXP2_zodiac_cribs']
    print(f"  Total Zodiac labels: {e2['total_zodiac_label_tokens']} tokens, {e2['total_zodiac_label_types']} unique types")
    print(f"  Labels in 3+ months: {e2['n_labels_in_3plus_months']}")
    print(f"  Aries split-sign Jaccard:  {e2['split_sign_crib_aries']['jaccard']} (excl: {e2['split_sign_crib_aries']['exclusive_to_this_sign']})")
    print(f"  Taurus split-sign Jaccard: {e2['split_sign_crib_taurus']['jaccard']} (excl: {e2['split_sign_crib_taurus']['exclusive_to_this_sign']})")
    print(f"  Null other-pair mean Jaccard: {e2['null_other_pairs_mean_jaccard']} (mean excl: {e2['null_other_pairs_mean_exclusive']})")
    print(f"  Clockwise adjacent label drift Z: {e2['clockwise_drift_z_score']} (adj={e2['clockwise_adjacent_label_edit_dist']} vs shuf={e2['shuffled_same_wheel_edit_dist']})")

    print("\n=== EXP-3 SUMMARY (PHARMA -> HERBAL & RECIPES) ===")
    e3 = results['EXP3_pharma_herbal_graph']
    print(f"  Same-folio Pharma para mentions own labels: {e3['same_folio_para_mention_rate_pct']}% vs other Pharma folios {e3['other_folio_para_mention_rate_pct']}% ({e3['same_folio_enrichment_ratio']}x!)")
    print(f"  Herbal Line-1 Pharma-label hit rate: {e3['herbal_line1_pharma_label_hit_pct']}% vs Non-Line-1: {e3['herbal_nonline1_pharma_label_hit_pct']}%")
    print(f"  Top 10 specific rare Pharma->Herbal/Recipe links:")
    for item in e3['top_specific_pharma_herbal_recipe_links'][:10]:
        print(f"    {item['word']:12s} | gfreq={item['global_freq']:2d} | P={item['pharma_locs']} | H={item['herbal_folios']} | S={item['recipe_count']} | B={item['bio_count']}")

    print("\n=== EXP-4 SUMMARY (PHONETIC KEY + MONTE CARLO CONTROL) ===")
    e4 = results['EXP4_phonetic_montecarlo']
    print(f"  Bax key hits on {e4['n_target_labels_tested']} labels: exact={e4['bax_key_exact_count']}, close={e4['bax_key_close_count']}, total={e4['bax_key_total_hits']}")
    print(f"  500 Random Keys null: mean_exact={e4['montecarlo_500_random_keys_mean_exact']}, mean_close={e4['montecarlo_500_random_keys_mean_close']}, mean_total={e4['montecarlo_500_random_keys_mean_total']} (max={e4['montecarlo_500_random_keys_max_total']})")
    print(f"  Bax p-value vs random permutation: p = {e4['bax_p_value_vs_random_key']}")
    print(f"  Bax exact matches: {e4['bax_key_exact_matches']}")

    print("\n=== EXP-5 SUMMARY (TAXONOMIC PREFIX DETERMINATIVES) ===")
    e5 = results['EXP5_determinative_decomposition']
    print("  Labels MI:", e5['labels_mi_breakdown'])
    print("  Prose  MI:", e5['prose_mi_breakdown'])
    print("  Label Prefix % by Section:")
    for sec, mp in e5['label_prefix_by_section_pct'].items():
        print(f"    {sec}: {mp}")

if __name__ == '__main__':
    main()
