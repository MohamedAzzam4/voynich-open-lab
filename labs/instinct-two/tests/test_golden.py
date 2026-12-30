#!/usr/bin/env python3
"""Golden tests for the shared skeleton.

Run from the repository root:

    python3 -m unittest discover -s labs/instinct-two/tests -v

A failure here means a lane's numbers are not comparable with the published tables.
Do not relax a bound to make a new experiment pass; add a new assertion instead.
"""
from __future__ import annotations

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # labs/instinct-two
REPO = os.path.dirname(os.path.dirname(ROOT))      # repository root
sys.path.insert(0, ROOT)

from lib.ivtff import ParseSpec, load_corpus, glyphs   # noqa: E402
from lib import corpora, metrics                        # noqa: E402

ZL3B = os.path.join(REPO, "data", "ZL3b-n.txt")
IT2A = os.path.join(REPO, "data", "IT2a-n.txt")


class TestParse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.zl = load_corpus(ZL3B)
        cls.it = load_corpus(IT2A)

    def test_zl3b_scale(self):
        s = self.zl.summary()
        self.assertEqual(s["tokens"], 38982)
        self.assertEqual(s["types"], 8163)
        self.assertEqual(s["daiin"], 849)

    def test_it2a_scale(self):
        s = self.it.summary()
        self.assertEqual(s["tokens"], 37886)
        self.assertEqual(s["types"], 8078)
        self.assertEqual(s["daiin"], 864)

    def test_brace_variant_is_recorded_not_silent(self):
        strip = load_corpus(ZL3B, ParseSpec(braces="strip")).summary()
        self.assertEqual(strip["tokens"], 38963)
        self.assertEqual(strip["daiin"], 850)

    def test_gap_marker_is_a_separator(self):
        # <-> must not glue words: f1v.1 has ol<->o,l
        page = [p for p in self.zl.pages if p.folio == "f1v"][0]
        line = page.lines[0].words
        self.assertIn("ol", line)
        self.assertIn("o", line)


class TestMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.zl = load_corpus(ZL3B)
        cls.pages = cls.zl.page_lines()
        cls.m = metrics.corpus_metrics(cls.pages, corpus_for_cross=cls.zl)

    def test_entropy_and_ioc(self):
        self.assertAlmostEqual(self.m["H1_char"], 3.87, delta=0.02)
        self.assertAlmostEqual(self.m["H2_char_boundary"], 2.00, delta=0.03)
        self.assertAlmostEqual(self.m["IoC_raw"], 0.0767, delta=0.001)
        self.assertAlmostEqual(self.m["IoC_digraph"], 0.0815, delta=0.002)

    def test_mpd_both_definitions(self):
        self.assertAlmostEqual(self.m["MPD_char"], 0.782, delta=0.01)     # antigravity definition
        self.assertAlmostEqual(self.m["MPD_glyph"], 0.816, delta=0.01)    # verifier definition

    def test_boundary_mi(self):
        self.assertAlmostEqual(self.m["BMI_within"], 0.248, delta=0.005)
        self.assertLess(self.m["BMI_sequence"], self.m["BMI_within"])

    def test_sandhi_wall(self):
        w = self.m["sandhi_within"]
        self.assertAlmostEqual(w["qo_pct"], 78.05, delta=0.4)
        self.assertAlmostEqual(w["o_pct"], 37.95, delta=0.4)
        self.assertAlmostEqual(w["gap_pts"], 40.1, delta=0.6)
        c = self.m["sandhi_cross_continuation"]
        self.assertAlmostEqual(c["qo_pct"], 45.2, delta=0.8)
        self.assertLess(c["gap_pts"], 9.0)          # the wall collapses at a line break

    def test_arrangement_measures(self):
        self.assertAlmostEqual(self.m["lag1_min1_pct"], 0.84, delta=0.1)
        self.assertAlmostEqual(self.m["linefill_corr"], -0.20, delta=0.03)
        self.assertAlmostEqual(self.m["line_final_m_ratio"], 34.2, delta=2.0)
        self.assertAlmostEqual(self.m["top10_share"], 0.146, delta=0.01)
        self.assertAlmostEqual(self.m["per_page_letter_tvd"], 0.124, delta=0.01)


class TestCorpora(unittest.TestCase):
    def test_lock_present(self):
        lock = corpora._read_lock()
        self.assertGreaterEqual(len(lock), 4, "run tools/fetch_corpora.py")

    def test_each_pinned_corpus_verifies(self):
        status = corpora.verify_all()
        for name, state in status.items():
            self.assertEqual(state, "ok", f"{name}: {state}")

    def test_words_are_words(self):
        ws = corpora.words("latin_caesar", limit=20)
        self.assertGreater(len(ws), 10)
        self.assertTrue(all(w.isalpha() for w in ws))


class TestManuscript(unittest.TestCase):
    def test_pinned(self):
        lock = corpora._read_lock()
        self.assertIn("manuscript_pdf", lock)
        self.assertIn("manuscript_manifest", lock)

    def test_every_transcription_folio_resolves(self):
        import re
        with open(ZL3B, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        folios = sorted(set(re.findall(r"^<f(\d+[rv])", text, re.M)))
        self.assertGreater(len(folios), 190)
        for f in folios:
            entry = corpora.find(f)
            self.assertIn("image_url", entry)
            self.assertTrue(str(entry["image_url"]).startswith("https://"))

    def test_image_url_is_iiif(self):
        url = corpora.image_url("88v", 1200)
        self.assertIn("/full/1200,/0/default.jpg", url)


class TestGlyphs(unittest.TestCase):
    def test_digraphs_merge(self):
        self.assertEqual(glyphs("cthaiin"), ["cth", "a", "i", "i", "n"])
        self.assertEqual(glyphs("chol"), ["ch", "o", "l"])
        self.assertEqual(glyphs("qokeedy"), ["q", "o", "k", "e", "e", "d", "y"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
