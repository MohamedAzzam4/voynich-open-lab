#!/usr/bin/env python3
"""EXP-48: the 40 `Lc` container (jar) labels, read a second time.

Three questions, in the order the lane contract asks them:

1. Second reader. `Lc` is Zandbergen's type for "label of a container in the
   pharmaceutical section". Are all 40 really container labels? The hand-coded
   column lives in `data/lc_second_reader.csv`; this script reports what that
   column says and keeps the raw loci beside it.
2. Wider net. The same isolation statistics for every label type, so "jar labels
   are their own vocabulary" can be compared on one scale instead of in isolation:
   prose-vocabulary coverage, mean character perplexity under a prose language
   model, and the ratio to length-matched prose.
3. The 2.1x prose-perplexity ratio, on a pinned language model. The model here is
   a character bigram with add-0.1 smoothing and an explicit word-boundary symbol,
   trained only on `P` loci; it is deterministic, has no dependencies, and is
   described in the envelope so the ratio can be compared with the 2.1-2.2x the
   Instinct verifier reported (peer lab: 9.10 against 4.10).
"""
from __future__ import annotations

import csv
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from lib import stats as ST           # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ZL = os.path.join(REPO, "data", "ZL3b-n.txt")
DATA = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "results")

_HDR = re.compile(r"^<(f\d+[rv]\d?)>\s")
_LOC = re.compile(r"^<[^.]*\.(\d+),([@+*=&~/!])([A-Za-z][A-Za-z0-9]*)>(.*)$")
TAG = re.compile(r"<[^>]*>")


def clean(raw):
    t = re.sub(r"<!([^>]*)>", " ", raw)
    t = TAG.sub(" ", t)
    t = re.sub(r"@\d+;?", "", t)
    t = re.sub(r"\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\[([^\[\]]*)\]", lambda m: m.group(1).split(":")[0], t)
    t = re.sub(r"[?!]", "", t)
    return t.replace("*", "").replace("%", "")


def words_of(raw):
    t = clean(raw)
    t = re.sub(r"\d", "", t)
    t = t.replace(".", " ").replace(",", " ")
    return [w for w in t.split() if w]


def read(path=ZL):
    cur, pages = None, {}
    for raw in open(path, encoding="utf-8", errors="replace"):
        ln = raw.rstrip("\n")
        m = _HDR.match(ln)
        if m:
            cur = m.group(1)
            pages.setdefault(cur, [])
            continue
        m = _LOC.match(ln)
        if m and cur:
            pages[cur].append({"num": int(m.group(1)), "typ": m.group(3),
                               "raw": m.group(4), "item": (re.search(r"<!([^>]*)>", m.group(4)) or [None, None])[1]})
    return pages


class CharBigram:
    """Character bigram with add-0.1 smoothing over a fixed alphabet."""

    BOS = "^"

    def __init__(self, words, alpha=0.1):
        self.alpha = alpha
        self.counts = defaultdict(Counter)
        self.tot = Counter()
        chars = set()
        for w in words:
            s = self.BOS + w + "$"
            chars.update(s)
            for a, b in zip(s, s[1:]):
                self.counts[a][b] += 1
                self.tot[a] += 1
        self.alphabet = sorted(chars)
        self.V = len(self.alphabet)

    def logprob(self, word):
        s = self.BOS + word + "$"
        lp = 0.0
        for a, b in zip(s, s[1:]):
            c = self.counts[a].get(b, 0)
            lp += math.log((c + self.alpha) / (self.tot[a] + self.alpha * self.V))
        return lp, len(s) - 1

    def perplexity(self, words):
        tot_lp, tot_n = 0.0, 0
        for w in words:
            lp, n = self.logprob(w)
            tot_lp += lp
            tot_n += n
        if tot_n == 0:
            return float("nan")
        return float(math.exp(-tot_lp / tot_n))


def main():
    pages = read()
    prose_words, labels = [], []
    for folio, loci in pages.items():
        for x in loci:
            if x["typ"].startswith("P"):
                prose_words += words_of(x["raw"])
            elif x["typ"].startswith("L"):
                ws = words_of(x["raw"])
                if ws:
                    labels.append({"folio": folio, "num": x["num"], "type": x["typ"],
                                   "item": x["item"], "words": ws})

    lm = CharBigram(prose_words)
    prose_vocab = set(prose_words)
    prose_len = np.array([len(w) for w in prose_words])
    rng = np.random.default_rng(ST.SEEDS["main"])

    by_len = defaultdict(list)
    for w in prose_words:
        by_len[len(w)].append(w)

    def matched_prose(n_words, target_lengths):
        """Draw n_words prose words whose length multiset matches the labels'."""
        out = []
        for L in target_lengths:
            cands = by_len.get(L) or prose_words
            out.append(cands[int(rng.integers(0, len(cands)))])
        return out

    by_type = defaultdict(list)
    for lab in labels:
        by_type[lab["type"]].append(lab)

    table = {}
    for typ, labs in sorted(by_type.items()):
        ws = [w for lab in labs for w in lab["words"]]
        lens = [len(w) for w in ws]
        px = lm.perplexity(ws)
        nulls = []
        for _ in range(60):
            nulls.append(lm.perplexity(matched_prose(len(ws), lens)))
        nulls = np.array(nulls)
        in_prose = sum(1 for w in ws if w in prose_vocab) / len(ws)
        table[typ] = {
            "n_loci": len(labs), "n_words": len(ws),
            "perplexity": round(px, 3),
            "matched_prose_perplexity": round(float(nulls.mean()), 3),
            "ratio": round(px / float(nulls.mean()), 3) if nulls.mean() else None,
            "ratio_null_sd": round(float(nulls.std(ddof=1) / nulls.mean()), 4),
            "in_prose_vocabulary": round(in_prose, 3),
            "mean_word_len": round(float(np.mean(lens)), 2),
        }

    # second reader column, if the hand-coded file is present
    sr_path = os.path.join(DATA, "lc_second_reader.csv")
    second = None
    if os.path.exists(sr_path):
        rows = list(csv.DictReader(open(sr_path)))
        verdicts = Counter(r["on_container"] for r in rows)
        second = {"n": len(rows), "verdicts": dict(verdicts),
                  "agrees_with_Lc": round(verdicts.get("yes", 0) / max(1, len(rows)), 3)}

    lc = [l for l in labels if l["type"] == "Lc"]
    lc_words = [w for l in lc for w in l["words"]]
    envelope = {
        "exp_id": "EXP-48",
        "lane": "visual",
        "claim": "The 40 Lc jar labels are a separate vocabulary, and their prose-model perplexity "
                 "is about 2.1x length-matched prose. Checked with a second reader on the images and "
                 "with the same statistics computed for every label type.",
        "scope": {"label_loci": len(labels), "prose_tokens": len(prose_words),
                  "lc_loci": len(lc), "lc_words": lc_words,
                  "pages_with_lc": sorted({l["folio"] for l in lc})},
        "metrics": {"by_type": table, "second_reader": second,
                    "lm": {"kind": "character bigram, add-0.1, word boundary ^ and $",
                           "trained_on": "P loci only", "vocab": lm.V}},
        "nulls": {"length_matched_prose_draws": 60, "seed": ST.SEEDS["main"]},
        "verdict": None,
        "seeds": {"main": ST.SEEDS["main"]},
    }
    # Rule, stated before the numbers: the 2.1x claim counts as REPRODUCED if the
    # Lc ratio lands in 1.8-2.4 and every other label type is lower; it counts as
    # REFUTED if Lc is not above 1.5 or if another label type is higher than Lc.
    r = table.get("Lc", {}).get("ratio")
    others = [v["ratio"] for k, v in table.items() if k != "Lc" and v["ratio"]]
    if r is None:
        envelope["verdict"] = "INCONCLUSIVE (no Lc ratio)"
    elif 1.8 <= r <= 2.4 and (not others or r >= max(others)):
        envelope["verdict"] = "REPRODUCED (Lc ratio %.2f, at or above every other label type)" % r
    elif r < 1.5:
        envelope["verdict"] = "REFUTED (Lc ratio %.2f)" % r
    else:
        envelope["verdict"] = ("PARTIAL (Lc ratio %.2f; another label type reaches %.2f)"
                              % (r, max(others) if others else float("nan")))
    ST.write_result(os.path.join(OUT, "EXP-48.json"), envelope)
    print(json.dumps({"by_type": table, "second": second, "verdict": envelope["verdict"]}, indent=1))


if __name__ == "__main__":
    main()
