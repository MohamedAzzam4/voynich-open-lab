"""The four formal models, as generators that can be scored on the same metrics.

Every model returns page_lines: [page][line][word], generated with the manuscript's
own line-length distribution so line statistics are comparable across corpora.

  VerboseCipher(k)     a fixed k-glyph code per plaintext letter, applied to a real
                       Latin text. This is the family the earlier lane rejected on
                       entropy; here it is scored on arrangement as well.
  WordCodebook(variant) a fixed code group per plaintext word (or per 1-3 word
                       phrase), i.e. a nomenclator with a key. Variants: opaque
                       random codes with manuscript-matched length ('opaque'),
                       manuscript words as codes ('ms_words'), phrase entries
                       ('phrase'), and phonotactically legal syllable codes
                       ('syllabic').
  Grammar(rules)       a constrained generator: word-internal glyph bigrams, then
                       optional rules on top:
                         'junction'  next onset conditioned on the previous word's
                                     last glyph (the boundary table)
                         'lineedges' line-initial / line-final words drawn from a
                                     top-N formula table
                         'repeat'    copy the previous word at the observed rate
  IIDTable()           words drawn i.i.d. from the manuscript's word frequencies.
  MarkovWords()        a first-order word model estimated on the manuscript (the
                       in-sample upper bound on what word-to-word dependence can do).
"""
from __future__ import annotations

import collections
import random
from typing import Dict, List, Sequence

from lib.ivtff import glyphs


class Tables:
    """Everything a generator may know, learned from the manuscript once."""

    def __init__(self, page_lines):
        words = [w for page in page_lines for ln in page for w in ln]
        self.words = words
        self.word_freq = collections.Counter(words)
        self.len_freq = collections.Counter(len(w) for w in words)
        self.line_lens = [len(ln) for page in page_lines for ln in page if ln]
        # glyph unigrams and word-internal bigrams with ^ / $ sentinels
        uni: collections.Counter = collections.Counter()
        bi: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for w in words:
            g = ["^"] + glyphs(w) + ["$"]
            for i, sym in enumerate(g):
                if sym not in ("^", "$"):
                    uni[sym] += 1
                if i:
                    bi[g[i - 1]][sym] += 1
        self.glyph_uni = uni
        self.glyph_bi = bi
        self.final_glyph = collections.Counter(glyphs(w)[-1] for w in words)
        # final-glyph distribution split by position: interior vs line-final
        fin_int = collections.Counter()
        fin_end = collections.Counter()
        for page in page_lines:
            for ln in page:
                if not ln:
                    continue
                for i, w in enumerate(ln):
                    (fin_end if i == len(ln) - 1 else fin_int)[glyphs(w)[-1]] += 1
        self.final_glyph_interior = fin_int
        self.final_glyph_linefinal = fin_end
        # boundary table: P(first glyph | last glyph of previous word)
        bnd: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for page in page_lines:
            for ln in page:
                for a, b in zip(ln[:-1], ln[1:]):
                    bnd[glyphs(a)[-1]][glyphs(b)[0]] += 1
        self.boundary = bnd
        self.boundary_base = collections.Counter()
        for c in bnd.values():
            self.boundary_base.update(c)
        # line-edge formula tables
        first = collections.Counter(ln[0] for page in page_lines for ln in page if ln)
        last = collections.Counter(ln[-1] for page in page_lines for ln in page if ln)
        self.line_first = first
        self.line_last = last
        self.n_lines = sum(first.values())
        # line-final formula table keyed by ending class, and line-initial by onset
        self.last_by_ending = collections.defaultdict(collections.Counter)
        self.last_ending = collections.Counter()
        self.first_by_onset = collections.defaultdict(collections.Counter)
        self.first_onset = collections.Counter()
        for page in page_lines:
            for ln in page:
                if not ln:
                    continue
                e = _ending(ln[-1])
                self.last_by_ending[e][ln[-1]] += 1
                self.last_ending[e] += 1
                o = _onset(ln[0])
                self.first_by_onset[o][ln[0]] += 1
                self.first_onset[o] += 1
        # immediate-repeat rate
        same = tot = 0
        for page in page_lines:
            for ln in page:
                for a, b in zip(ln[:-1], ln[1:]):
                    tot += 1
                    same += a == b
        self.repeat_rate = same / tot if tot else 0.0
        # word bigram table (for the in-sample Markov upper bound)
        wb: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for page in page_lines:
            for ln in page:
                for a, b in zip(ln[:-1], ln[1:]):
                    wb[a][b] += 1
        self.word_bigram = wb
        # position-conditioned word tables: interior vs line-final
        interior = collections.Counter()
        linefinal = collections.Counter()
        for page in page_lines:
            for ln in page:
                if not ln:
                    continue
                for i, w in enumerate(ln):
                    (linefinal if i == len(ln) - 1 else interior)[w] += 1
        self.word_freq_interior = interior
        self.word_freq_linefinal = linefinal


def _onset(w: str) -> str:
    for p in ("cth", "ckh", "cph", "cfh", "qo", "ch", "sh", "ct", "ck", "cp", "cf"):
        if w.startswith(p):
            return p
    return w[:1]


def _ending(w: str) -> str:
    two = w[-2:]
    return two if two in ("dy", "ey", "in", "ii", "ai", "ar", "or", "al", "ol",
                          "am", "om", "an", "ls", "ly", "ry", "ir", "ee",
                          "ch", "sh", "ed") else w[-1:]


def _draw(counter: collections.Counter, rng: random.Random):
    r = rng.random() * sum(counter.values())
    acc = 0.0
    for k, v in counter.items():
        acc += v
        if acc >= r:
            return k
    return next(iter(counter))


def _top(counter: collections.Counter, n: int) -> collections.Counter:
    return collections.Counter(dict(counter.most_common(n)))


# ------------------------------------------------------------------ plumbing
def chunk(words: Sequence[str], line_lens: Sequence[int], rng: random.Random) -> List[List[List[str]]]:
    """Lay a word stream into lines drawn from a line-length distribution."""
    pages: List[List[List[str]]] = []
    line: List[str] = []
    i = 0
    target = rng.choice(line_lens)
    for w in words:
        line.append(w)
        if len(line) >= target:
            pages.append([line])
            line = []
            target = rng.choice(line_lens)
    if line:
        pages.append([line])
    return pages


def words_from_controls(name: str, limit: int = 40000) -> List[str]:
    from lib import corpora
    return corpora.words(name, min_len=1, limit=limit)


# ------------------------------------------------------------------- models
def verbose_cipher(plain: Sequence[str], k: int, rng: random.Random,
                   line_lens: Sequence[int]) -> List[List[List[str]]]:
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    code = {}
    used = set()
    for ch in alphabet:
        while True:
            c = "".join(rng.choice(alphabet) for _ in range(k))
            if c not in used:
                used.add(c)
                code[ch] = c
                break
    out = []
    for w in plain:
        enc = "".join(code.get(ch, code["e"]) for ch in w if ch.isalpha())
        if enc:
            out.append(enc)
    return chunk(out, line_lens, rng)


def word_codebook(plain: Sequence[str], variant: str, tables: Tables,
                  rng: random.Random, line_lens: Sequence[int]) -> List[List[List[str]]]:
    types = sorted(set(plain))
    lens = list(tables.len_freq.elements())
    glyph_pool = list(tables.glyph_uni.elements())
    if variant == "ms_words":
        pool = list(tables.word_freq)
        rng.shuffle(pool)
        code = {t: pool[i % len(pool)] for i, t in enumerate(types)}
    elif variant == "opaque":
        code = {t: "".join(rng.choice(glyph_pool) for _ in range(rng.choice(lens))) for t in types}
    elif variant == "syllabic":
        onsets = ["", "y", "p", "t", "k", "d", "s", "o", "qo", "ch", "sh", "ct", "ck", "cp", "cf", "l", "r"]
        nuclei = ["a", "o", "e", "ai", "ee", "ii", "y", "i"]
        codas = ["", "n", "l", "r", "m", "y", "d", "in", "iin", "dy"]
        code = {}
        for t in types:
            n = rng.choice(lens)
            s = ""
            while len(s) < n:
                s += rng.choice(onsets) + rng.choice(nuclei) + rng.choice(codas)
            code[t] = s[:n]
    elif variant == "phrase":
        raise ValueError("phrase variant builds its own units")
    else:
        raise ValueError(variant)
    out = [code[w] for w in plain if w in code]
    return chunk(out, line_lens, rng)


def phrase_codebook(plain: Sequence[str], tables: Tables, rng: random.Random,
                    line_lens: Sequence[int], max_phrase: int = 3) -> List[List[List[str]]]:
    pool = list(tables.word_freq)
    rng.shuffle(pool)
    code: Dict[str, str] = {}
    out = []
    i = 0
    while i < len(plain):
        n = rng.randint(1, max_phrase)
        ph = " ".join(plain[i:i + n])
        i += n
        if ph not in code:
            code[ph] = pool[len(code) % len(pool)]
        out.append(code[ph])
    return chunk(out, line_lens, rng)


def _formula(table: collections.Counter, junction_glyph, rng: random.Random):
    """Pick a formula word, respecting the junction onset when one is demanded."""
    if junction_glyph:
        sub = collections.Counter({k: v for k, v in table.items()
                                   if k.startswith(junction_glyph)})
        if sub:
            return _draw(sub, rng)
    return _draw(table, rng)


def grammar(tables: Tables, rng: random.Random, n_tokens: int,
            rules: Sequence[str] = ()) -> List[List[List[str]]]:
    """Constrained generator. Only the named rules are switched on."""
    lens = list(tables.len_freq.elements())
    bigram = tables.glyph_bi
    first_tab = _top(tables.line_first, 50) if "lineedges" in rules else None
    last_tab = _top(tables.line_last, 50) if "lineedges" in rules else None
    pages: List[List[List[str]]] = []
    made = 0
    prev_last_glyph = None
    while made < n_tokens:
        target = rng.choice(tables.line_lens)
        line: List[str] = []
        while len(line) < target and made < n_tokens:
            pos = len(line)
            junc = None
            if "junction" in rules and prev_last_glyph is not None and prev_last_glyph in tables.boundary:
                junc = _draw(tables.boundary[prev_last_glyph], rng)
            if pos == 0 and "lineinitial_onset" in rules:
                o = _draw(tables.first_onset, rng)
                w = _draw(tables.first_by_onset[o], rng)
            elif pos == target - 1 and "linefinal_ending" in rules:
                e = _draw(tables.last_ending, rng)
                w = _draw(tables.last_by_ending[e], rng)
            elif pos == 0 and first_tab is not None:
                w = _formula(first_tab, junc, rng)
            elif pos == target - 1 and last_tab is not None:
                w = _formula(last_tab, junc, rng)
            elif ("repeat" in rules and line and
                  rng.random() < tables.repeat_rate):
                w = line[-1]
            else:
                n = rng.choice(lens)
                if "junction" in rules and prev_last_glyph is not None and prev_last_glyph in tables.boundary:
                    g0 = _draw(tables.boundary[prev_last_glyph], rng)
                else:
                    g0 = _draw(tables.glyph_uni, rng)
                g = [g0]
                while len(g) < n:
                    if len(g) == n - 1:
                        pool_fin = (tables.final_glyph_linefinal
                                    if pos == target - 1 else tables.final_glyph_interior)
                        g.append(_draw(pool_fin, rng))
                        break
                    nxt = bigram.get(g[-1])
                    pool = collections.Counter({k: v for k, v in nxt.items() if k != "$"}) if nxt else None
                    if not pool:
                        pool = tables.glyph_uni
                    g.append(_draw(pool, rng))
                w = "".join(g)
            if not w:
                continue
            line.append(w)
            made += 1
            prev_last_glyph = glyphs(w)[-1]
        if line:
            pages.append([line])
    return pages


def _table_repeat_baseline(tables: Tables, rng: random.Random, n: int = 6000) -> float:
    """Immediate-repeat rate of the table+junction model with no repeat rule."""
    wf = tables.word_freq
    by_first: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for w, c in wf.items():
        by_first[glyphs(w)[0]][w] += c
    prev = None
    same = tot = 0
    for _ in range(n):
        g0 = None
        if prev is not None and prev in tables.boundary:
            g0 = _draw(tables.boundary[prev], rng)
        w = _draw(by_first.get(g0, wf) if g0 else wf, rng)
        if prev is not None:
            tot += 1
            same += w == prev
        prev = glyphs(w)[-1]
    return same / tot if tot else 0.0


def table_positional(tables: Tables, rng: random.Random, n_tokens: int,
                     rules: Sequence[str] = ("junction", "positional", "repeat"),
                     _trial: bool = False) -> List[List[List[str]]]:
    """A position-conditioned word table plus the junction rule and a repeat rate.

    Word frequencies are estimated separately for interior and line-final positions,
    which is the mechanism the line-final -m enrichment requires; the junction rule
    then conditions the onset within whichever table applies. The repeat rate is
    calibrated on the model's own baseline, not on the manuscript's.
    """
    tabs = {"int": tables.word_freq_interior, "fin": tables.word_freq_linefinal}
    by_first = {}
    for key, tab in tabs.items():
        d: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for w, c in tab.items():
            d[glyphs(w)[0]][w] += c
        by_first[key] = d
    p_rep = 0.0
    if "repeat" in rules and not _trial:
        trial = table_positional(tables, random.Random(rng.random()),
                                 min(8000, n_tokens),
                                 tuple(r for r in rules if r != "repeat"), _trial=True)
        same = tot = 0
        for page in trial:
            for ln in page:
                for a, b in zip(ln[:-1], ln[1:]):
                    tot += 1
                    same += a == b
        base = same / tot if tot else 0.0
        p_rep = max(0.0, (tables.repeat_rate - base) / (1.0 - base))
    pages: List[List[List[str]]] = []
    made = 0
    prev_last = None
    while made < n_tokens:
        target = rng.choice(tables.line_lens)
        line: List[str] = []
        while len(line) < target and made < n_tokens:
            pos = len(line)
            key = "fin" if (pos == target - 1 and "positional" in rules) else "int"
            g0 = None
            if ("junction" in rules and prev_last is not None
                    and prev_last in tables.boundary):
                g0 = _draw(tables.boundary[prev_last], rng)
            pool = by_first[key].get(g0) if g0 else None
            if not pool:
                pool = tabs[key]
            if "repeat" in rules and line and rng.random() < p_rep:
                w = line[-1]
            else:
                w = _draw(pool, rng)
            line.append(w)
            made += 1
            prev_last = glyphs(w)[-1]
        if line:
            pages.append([line])
    return pages


def table_junction(tables: Tables, rng: random.Random, n_tokens: int,
                   rules: Sequence[str] = ("junction",)) -> List[List[List[str]]]:
    """A closed word table plus the boundary-junction rule.

    The word is drawn from the manuscript's own frequency table, conditioned on the
    first glyph the junction table demands for this position. No word-internal
    generation at all, so the character statistics are the real vocabulary's.
    """
    wf = tables.word_freq
    by_first: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for w, c in wf.items():
        by_first[glyphs(w)[0]][w] += c
    first_tab = _top(tables.line_first, 50) if "lineedges" in rules else None
    last_tab = _top(tables.line_last, 50) if "lineedges" in rules else None
    # calibrated repeat probability: the table repeats by itself, so the rule only
    # supplies the difference between the observed rate and the table's own rate
    p_rep = 0.0
    if "repeat" in rules:
        base = _table_repeat_baseline(tables, rng)
        p_rep = max(0.0, (tables.repeat_rate - base) / (1.0 - base))
    pages: List[List[List[str]]] = []
    made = 0
    prev_last = None
    while made < n_tokens:
        target = rng.choice(tables.line_lens)
        line: List[str] = []
        while len(line) < target and made < n_tokens:
            pos = len(line)
            g0 = None
            if ("junction" in rules and prev_last is not None
                    and prev_last in tables.boundary):
                g0 = _draw(tables.boundary[prev_last], rng)
            pool = by_first.get(g0, wf) if g0 else wf
            if pos == 0 and "lineformula" in rules:
                o = _draw(tables.first_onset, rng)
                w = _draw(tables.first_by_onset[o], rng)
            elif pos == target - 1 and "lineformula" in rules:
                e = _draw(tables.last_ending, rng)
                w = _draw(tables.last_by_ending[e], rng)
            elif pos == 0 and first_tab is not None:
                w = _formula(first_tab, g0, rng)
            elif pos == target - 1 and last_tab is not None:
                w = _formula(last_tab, g0, rng)
            elif ("repeat" in rules and line and rng.random() < p_rep):
                w = line[-1]
            else:
                w = _draw(pool, rng)
            line.append(w)
            made += 1
            prev_last = glyphs(w)[-1]
        if line:
            pages.append([line])
    return pages


def iid_table(tables: Tables, rng: random.Random, n_tokens: int) -> List[List[List[str]]]:
    pool = tables.word_freq
    pages: List[List[List[str]]] = []
    made = 0
    while made < n_tokens:
        target = rng.choice(tables.line_lens)
        line = [_draw(pool, rng) for _ in range(target)]
        made += len(line)
        pages.append([line])
    return pages


def markov_words(tables: Tables, rng: random.Random, n_tokens: int) -> List[List[List[str]]]:
    pages: List[List[List[str]]] = []
    made = 0
    w = _draw(tables.word_freq, rng)
    while made < n_tokens:
        target = rng.choice(tables.line_lens)
        line = []
        for _ in range(target):
            line.append(w)
            nxt = tables.word_bigram.get(w)
            w = _draw(nxt, rng) if nxt else _draw(tables.word_freq, rng)
        made += len(line)
        pages.append([line])
    return pages
