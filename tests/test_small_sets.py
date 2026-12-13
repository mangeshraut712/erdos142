"""Replay the finite checks behind the small-set counting note."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


class SmallSetsTest(unittest.TestCase):
    def test_exact_counts_and_sampling_bounds(self):
        note = Path(__file__).resolve().parents[1] / "output" / "erdos142_sparse_counts"
        output = subprocess.check_output(
            [sys.executable, "-B", str(note / "check_small_sets.py")], text=True
        )
        self.assertEqual(json.loads(output), json.loads((note / "checks.json").read_text()))
