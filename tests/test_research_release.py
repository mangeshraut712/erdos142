"""Regression tests for the published study and its evidence."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.evidence import read_evidence, results
from scripts.generate_dashboard import build_dashboard_html
from verification import update_checkpoint_hashes as updater

ROOT = Path(__file__).resolve().parents[1]


class TestResearchRelease(unittest.TestCase):
    def test_papers_have_sources_and_pdfs_in_index(self):
        papers = ROOT / "output/erdos142_dec13"
        index = (papers / "README.md").read_text()
        self.assertGreaterEqual(len(list(papers.glob("*.tex"))), 21)
        for source in papers.glob("*.tex"):
            self.assertIn(f"]({source.name})", index)
            self.assertIn(f"](../pdf/{source.stem}.pdf)", index)

    def test_dashboard_matches_every_result(self):
        html = build_dashboard_html()
        self.assertEqual(html, (ROOT / "docs/dashboard.html").read_text())
        self.assertEqual(len(results(ROOT)), len(list((ROOT / "verification/results").glob("*.json"))))
        self.assertIn("Superseded proof claim", html)

    def test_interval_explorer_preserves_the_recorded_sets(self):
        html = build_dashboard_html()
        intervals = json.loads(html.split("const intervals = ", 1)[1].split(";", 1)[0])
        source = ROOT / "verification/results/OFFICIAL142_CUTOFFS_20261212.json"
        records = json.loads(source.read_text())["runs"]
        self.assertEqual(set(intervals), {"3", "4", "5"})
        self.assertEqual(sum(map(len, intervals.values())), 320)
        for k, rows in records.items():
            for n, row in enumerate(rows, 1):
                self.assertEqual(row["n"], n)
                points = intervals[k][n - 1]
                self.assertEqual(points, [x + 1 for x in row["extremizer"]])
                self.assertEqual(len(points), row["r"])
        self.assertEqual(intervals["3"][8], [1, 2, 4, 8, 9])

    def test_missing_metadata_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "DATA_20261213.json"
            p.write_text("[]")
            row = read_evidence(p)
            self.assertEqual(row["date"], "2026-12-13")
            self.assertEqual(row["status"], "Recorded")
            self.assertIsNone(row["checks"])
            p.write_text(json.dumps({"scope": ["a", "b"], "checks": 0, "counts": 41}))
            row = read_evidence(p)
            self.assertEqual(row["scope"], "a · b")
            self.assertEqual(row["checks"], 0)

    def test_missing_evidence_cannot_pass_or_be_silently_dropped(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(updater, "ROOT", Path(directory)):
            folder = Path(directory) / "checkpoints"
            folder.mkdir()
            manifest = folder / "AUTONOMOUS_CHECKPOINT_test.json"
            original = json.dumps({"file_sha256": {"missing.json": "123"}})
            manifest.write_text(original)
            with patch("sys.stderr"):
                for check_only in (True, False):
                    self.assertEqual(updater.update_checkpoint(check_only=check_only), 1)
                    self.assertEqual(manifest.read_text(), original)


class TestEvidenceCountAliases(unittest.TestCase):
    def test_invalid_count_aliases_do_not_hide_later_counts(self):
        cases = [
            ({'total_checks': None, 'checks': 17}, 17),
            ({'total_checks': True, 'checks': 17}, 17),
            ({'total_checks': '17', 'reported_checks': 19}, 19),
            ({'total_checks': [], 'counts': {'a': 2, 'b': 3, 'c': True}}, 5),
            ({'total_checks': 0, 'checks': 17}, 0),
            ({'total_checks': {'a': 0}, 'checks': 17}, 0),
            ({'total_checks': False}, None),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'DATA_20261214.json'
            for data, expected in cases:
                with self.subTest(data=data):
                    path.write_text(json.dumps(data))
                    self.assertEqual(read_evidence(path)['checks'], expected)
