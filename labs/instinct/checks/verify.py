#!/usr/bin/env python3
"""
Independent checks on the claims in this repository.

Written by the `instinct` lab (branch `instinct-four`), 2026-12-30.
Deliberately does NOT import any of the existing scripts: it re-parses the
transcriptions from scratch so that the numbers below are an independent
recomputation, not a re-run of the code that produced the claims.

Run from the repository root:

    python3 labs/instinct/checks/verify.py            # prints a table
    python3 labs/instinct/checks/verify.py --json     # writes checks/results.json

Only the Python standard library is required. Control corpora (Italian,
English, Latin) are fetched from Project Gutenberg if the network is
available; if it is not, the Voynich numbers still compute and the control
rows are marked as skipped.
"""

import collections
import json
import math
import os
import re
import sys
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DATA = os.path.join(ROOT, "data")


# ---------------------------------------------------------------- parsing ---
def parse(path):
    """IVTFF -> ordered folios with loci. Conventions are stated in the report."""
    folios = collections.OrderedDict()
    cur = None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            mf = re.match(r"^<([^>.]+)>\s*<!\s*([^>]+)>", line)
            if mf:
                cur = mf.group(1)
                meta = dict(re.findall(r"\$([A-Za-z])=([^\s>]+)", mf.group(2)))
                folios[cur] = {
                    "lang": meta.get("L", "?"),
                    "hand": meta.get("H", "?"),
                    "section": meta.get("I", "?"),
                    "loci": [],
                }
                continue
            ml = re.match(r"^<([^.]+)\.([^,]+),([^>]+)>\s+(.*)$", line)
            if ml and cur:
                _fn, num, typ, raw = ml.groups()
                s = re.sub(r"<!.*?>", "", raw)
                s = s.replace("<->", ".")              # drawing gap -> word break
                s = re.sub(r"<[^>]*>", ".", s)
                s = re.sub(r"\{([^}]*)\}", r"\1", s)   # unwrap braces
                s = re.sub(r"\[([^\]:]+):[^\]]*\]", r"\1", s)
                s = re.sub(r"@\d+;", "", s).replace(",", ".")
                toks = [re.sub(r"[^a-z*]", "", t) for t in re.split(r"[.\s]+", s) if t]
                toks = [t for t in toks if t and "*" not in t]
                if "P" in typ and "L" not in typ:
                    role = "para"
                elif "L" in typ:
                    role = "label"
                else:
                    role = "other"
                folios[cur]["loci"].append({"n": num, "role": role, "toks": toks})
    return folios


def para_lines(folios, lang=None):
    out = []
    for fn, fd in folios.items():
        if lang and fd["lang"] != lang:
            continue
        for l in fd["loci"]:
            if l["role"] == "para" and l["toks"]:
                out.append((fn, l["n"], l["toks"]))
    return out


# ------------------------------------------------------------- statistics ---
def pairs_for(lines):
    """(prev_word, next_word, 'in'|'cross') over running text."""
    pairs = []
    for _fn, _n, t in lines:
        pairs.extend((a, b, "in") for a, b in zip(t, t[1:]))
    byfolio = collections.defaultdict(list)
    for fn, _n, t in lines:
        byfolio[fn].append(t)
    for _fn, ls in byfolio.items():
        pairs.extend((a[-1], b[0], "cross") for a, b in zip(ls, ls[1:]))
    return pairs


def sandhi(pairs, kind):
    """P(prev ends in -y) before a qo- word vs before a bare o- word."""
    c = collections.Counter()
    for a, b, k in pairs:
        if k != kind:
            continue
        tgt = "qo" if b.startswith("qo") else ("o" if b.startswith("o") else None)
        if tgt:
            c[(tgt, a.endswith("y"))] += 1
    n_qo = c[("qo", True)] + c[("qo", False)]
    n_o = c[("o", True)] + c[("o", False)]
    p_qo = 100.0 * c[("qo", True)] / max(1, n_qo)
    p_o = 100.0 * c[("o", True)] / max(1, n_o)
    return {"n_qo": n_qo, "n_o": n_o,
            "p_y_before_qo": round(p_qo, 2),
            "p_y_before_o": round(p_o, 2),
            "gap": round(p_qo - p_o, 2)}


def mutual_information(pairs):
    n = len(pairs)
    if not n:
        return 0.0, 0
    joint = collections.Counter(pairs)
    left = collections.Counter(a for a, _ in pairs)
    right = collections.Counter(b for _, b in pairs)
    mi = 0.0
    for (a, b), c in joint.items():
        p = c / n
        mi += p * math.log2(p / ((left[a] / n) * (right[b] / n)))
    return round(mi, 4), n


def entropy(counter, n):
    return -sum((v / n) * math.log2(v / n) for v in counter.values())


def char_stats(lines):
    """Within-word vs across-word character MI, and each as a share of the
    entropy of the character being predicted. This is the calibration the
    '30x an i.i.d. table' framing leaves out."""
    within, across = [], []
    for _fn, _n, t in lines:
        for w in t:
            within.extend(zip(w, w[1:]))
        across.extend((a[-1], b[0]) for a, b in zip(t, t[1:]))
    out = {}
    for name, pr in (("within_word", within), ("across_word", across)):
        if not pr:
            continue
        mi, n = mutual_information(pr)
        right = collections.Counter(b for _, b in pr)
        h = entropy(right, n)
        out[name] = {"mi_bits": mi, "h_next_char": round(h, 3),
                     "mi_share_of_h": round(100 * mi / h, 1) if h else None,
                     "n": n}
    if out.get("within_word") and out.get("across_word"):
        out["within_over_across"] = round(
            out["within_word"]["mi_bits"] / out["across_word"]["mi_bits"], 1)
    return out


def self_repeat(lines, pred):
    occ, rep = collections.Counter(), collections.Counter()
    for _fn, _n, t in lines:
        occ.update(t)
        for a, b in zip(t, t[1:]):
            if a == b:
                rep[a] += 1
    words = [w for w in occ if pred(w) and occ[w] >= 40]
    total = sum(occ[w] for w in words)
    return {"types": len(words), "occurrences": total,
            "adjacent_repeats": sum(rep[w] for w in words),
            "rate_pct": round(100 * sum(rep[w] for w in words) / max(1, total), 3)}


def repeated_ngrams(lines, n):
    g = collections.Counter()
    for _fn, _n, t in lines:
        for i in range(len(t) - n + 1):
            g[tuple(t[i:i + n])] += 1
    rep = {k: v for k, v in g.items() if v > 1}
    return {"total": sum(g.values()), "distinct": len(g),
            "repeated_types": len(rep), "instances": sum(rep.values())}


def iid_null_ngrams(lines, n, sims=5, seed=7):
    """How many repeated n-grams an i.i.d. draw from the same word table
    produces with the same line lengths. This is the control the repository's
    'no copying' result needs and does not have."""
    import random
    vocab = [w for _fn, _n, t in lines for w in t]
    cnt = collections.Counter(vocab)
    pop = list(cnt)
    wts = [cnt[w] for w in pop]
    rng = random.Random(seed)
    counts = []
    for _ in range(sims):
        sim = [[rng.choices(pop, wts, k=len(t))[0] for _ in range(len(t))] for _fn, _n, t in lines]
        counts.append(repeated_ngrams([(None, None, t) for t in sim], n)["repeated_types"])
    return {"sims": sims, "repeated_types": counts,
            "mean": round(sum(counts) / len(counts), 1)}


def cross_transcription(zl, it):
    """How much the two transcriptions disagree, and whether the boundary
    effect survives on the lines where they agree exactly."""
    def keyed(f):
        d = {}
        for fn, fd in f.items():
            for l in fd["loci"]:
                if l["role"] == "para" and l["toks"]:
                    d[(fn, l["n"])] = l["toks"]
        return d
    Z, I = keyed(zl), keyed(it)
    common = set(Z) & set(I)
    exact = [k for k in common if Z[k] == I[k]]
    zt = sum(len(Z[k]) for k in common)
    same = sum(sum(1 for a, b in zip(Z[k], I[k]) if a == b) for k in common)
    def s(keys):
        pr = pairs_for([(k[0], k[1], Z[k]) for k in keys])
        return sandhi(pr, "in")
    disagree = [k for k in common if Z[k] != I[k]]
    return {"common_lines": len(common),
            "exact_match_lines": len(exact),
            "exact_match_pct": round(100 * len(exact) / max(1, len(common)), 1),
            "positional_token_identity_pct": round(100 * same / max(1, zt), 1),
            "sandhi_agreeing_lines": s(exact),
            "sandhi_disagreeing_lines": s(disagree)}


GUTENBERG = [
    ("italian-dante", "https://www.gutenberg.org/cache/epub/1000/pg1000.txt"),
    ("english-austen", "https://www.gutenberg.org/cache/epub/1342/pg1342.txt"),
    ("latin-pliny", "https://www.gutenberg.org/cache/epub/218/pg218.txt"),
]


def control_lines(url, ntokens, width=7):
    body = urllib.request.urlopen(url, timeout=30).read().decode("utf-8", "ignore")
    if "*** START" in body:
        body = body.split("*** START")[1].split("*** END")[0]
    body = re.sub(r"[^a-zA-Z ]+", " ", body.lower())
    toks = [w for w in body.split() if w][:ntokens]
    return [toks[i:i + width] for i in range(0, len(toks), width)]


# ------------------------------------------------------------------- main ---
def main():
    zl = parse(os.path.join(DATA, "ZL3b-n.txt"))
    it = parse(os.path.join(DATA, "IT2a-n.txt"))
    lines_b = para_lines(zl, "B")
    pairs_b = pairs_for(lines_b)

    results = {
        "data": {
            "zl_folios": len(zl),
            "it_folios": len(it),
            "paragraph_lines_zl": len(para_lines(zl)),
            "tokens_zl_all_loci": sum(len(l["toks"]) for fd in zl.values() for l in fd["loci"]),
        },
        "sandhi_currier_B": {"within_line": sandhi(pairs_b, "in"),
                             "across_line": sandhi(pairs_b, "cross")},
        "boundary_mi_currier_B_bits": mutual_information(
            [(a[-1], b[0]) for a, b, k in pairs_b if k == "in"])[0],
        "char_mi_currier_B": char_stats(lines_b),
        "self_repeat": {
            "qo_dash_y": self_repeat(lines_b, lambda w: w.startswith("qo") and w.endswith("y")),
            "qo_dash_nrl": self_repeat(lines_b, lambda w: w.startswith("qo") and w[-1] in "nrl"),
        },
        "phrase_repetition": {str(n): repeated_ngrams(para_lines(zl), n) for n in (4, 5, 6)},
        "phrase_repetition_iid_null_5gram": iid_null_ngrams(para_lines(zl), 5),
        "cross_transcription": cross_transcription(zl, it),
    }

    # calibration: the same boundary measure on real languages
    calib = {"voynich_currier_B": {
        "across_word_mi_bits": results["char_mi_currier_B"]["across_word"]["mi_bits"],
        "across_word_mi_share_of_h_pct": results["char_mi_currier_B"]["across_word"]["mi_share_of_h"],
    }}
    ntok = results["data"]["tokens_zl_all_loci"]
    for name, url in GUTENBERG:
        try:
            calib[name] = char_stats([(None, None, t) for t in control_lines(url, ntok)])
        except Exception as exc:                      # offline is not a failure
            calib[name] = {"skipped": str(exc)}
    results["boundary_calibration"] = calib

    print(json.dumps(results, indent=2))
    if "--json" in sys.argv:
        out = os.path.join(os.path.dirname(__file__), "results.json")
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=2)
        print("\nwrote", out, file=sys.stderr)


if __name__ == "__main__":
    main()
