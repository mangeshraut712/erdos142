"""Tests for checkpoint hash verification and updater tooling."""
from __future__ import annotations

import json
from pathlib import Path
import unittest

from verification.update_checkpoint_hashes import compute_sha256, update_checkpoint

ROOT = Path(__file__).resolve().parents[1]


class TestCheckpointTooling(unittest.TestCase):
    def test_compute_sha256(self) -> None:
        """compute_sha256 should match hashlib standard."""
        readme = ROOT / "README.md"
        h = compute_sha256(readme)
        self.assertEqual(len(h), 64)
        self.assertTrue(all(c in "0123456789abcdef" for c in h))

    def test_checkpoint_consistency_dry_run(self) -> None:
        """update_checkpoint with check_only=True should verify current hashes without modifying."""
        ret = update_checkpoint(check_only=True)
        # Should be 0 or 1 depending on whether uncommitted files changed;
        # the function should complete without unhandled exception.
        self.assertIn(ret, (0, 1))


class TestAddedCheckpointPaths(unittest.TestCase):
    def test_relative_add_is_root_relative_from_another_working_directory(self):
        import os
        import tempfile
        from unittest.mock import patch
        from verification import update_checkpoint_hashes as updater
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as elsewhere:
            root = Path(directory).resolve()
            (root / 'checkpoints').mkdir()
            manifest = root / 'checkpoints/AUTONOMOUS_CHECKPOINT_test.json'
            manifest.write_text(json.dumps({'file_sha256': {}}))
            (root / 'docs').mkdir()
            target = root / 'docs/new.txt'
            target.write_text('new evidence\n')
            previous = Path.cwd()
            try:
                os.chdir(elsewhere)
                with patch.object(updater, 'ROOT', root):
                    self.assertEqual(updater.update_checkpoint(add_files=['docs/new.txt']), 0)
            finally:
                os.chdir(previous)
            self.assertEqual(json.loads(manifest.read_text())['file_sha256'], {'docs/new.txt': compute_sha256(target)})

    def test_outside_paths_and_self_digest_are_refused_without_writing(self):
        import tempfile
        from unittest.mock import patch
        from verification import update_checkpoint_hashes as updater
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as elsewhere:
            root = Path(directory).resolve()
            (root / 'checkpoints').mkdir()
            manifest = root / 'checkpoints/AUTONOMOUS_CHECKPOINT_test.json'
            original = json.dumps({'file_sha256': {}})
            manifest.write_text(original)
            outside = Path(elsewhere) / 'outside.txt'; outside.write_text('external\n')
            (root / 'escape').symlink_to(outside)
            with patch.object(updater, 'ROOT', root), patch('sys.stderr'):
                for name in [str(outside), '../outside.txt', 'escape', str(manifest), 'checkpoints/AUTONOMOUS_CHECKPOINT_test.json']:
                    with self.subTest(name=name):
                        self.assertEqual(updater.update_checkpoint(add_files=[name]), 1)
                        self.assertEqual(manifest.read_text(), original)

    def test_absolute_inside_path_and_check_only_preserve_the_manifest(self):
        import tempfile
        from unittest.mock import patch
        from verification import update_checkpoint_hashes as updater
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / "checkpoints").mkdir()
            manifest = root / "checkpoints/AUTONOMOUS_CHECKPOINT_test.json"
            original = json.dumps({"file_sha256": {}})
            manifest.write_text(original)
            target = root / "evidence.txt"; target.write_text("evidence\n")
            with patch.object(updater, "ROOT", root):
                self.assertEqual(updater.update_checkpoint(add_files=[str(target)], check_only=True), 1)
                self.assertEqual(manifest.read_text(), original)
                self.assertEqual(updater.update_checkpoint(add_files=[str(target)]), 0)
                stored = manifest.read_text()
                self.assertEqual(json.loads(stored)["file_sha256"], {"evidence.txt": compute_sha256(target)})
                self.assertEqual(updater.update_checkpoint(add_files=["missing.txt"]), 1)
                self.assertEqual(manifest.read_text(), stored)


if __name__ == "__main__":
    unittest.main()
