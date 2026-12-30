"""Shared code for the instinct-two branch.

Import from a lane with:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # labs/instinct-two
    from lib.ivtff import load_corpus
    from lib import metrics, stats, corpora

Every public function takes its convention as an argument or through a frozen
dataclass, and every result dict carries the convention it used, so two lanes can
never silently disagree about what a number means.
"""
__all__ = ["ivtff", "metrics", "stats", "corpora"]
