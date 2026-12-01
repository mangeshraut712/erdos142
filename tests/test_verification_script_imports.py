"""October 2 verification scripts write results with Path but never imported it."""
from __future__ import annotations

import ast
import contextlib
import importlib.util
import io
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "verification" / "scripts"


def _uses_path_without_import(path: Path) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    uses = any(isinstance(node, ast.Name) and node.id == "Path" for node in ast.walk(tree))
    imports = any(
        (
            isinstance(node, ast.ImportFrom)
            and node.module == "pathlib"
            and any(alias.name == "Path" for alias in node.names)
        )
        or (
            isinstance(node, ast.Import)
            and any(alias.name == "pathlib" for alias in node.names)
        )
        for node in ast.walk(tree)
    )
    return uses and not imports


class TestVerificationScriptImports(unittest.TestCase):
    def test_scripts_that_use_path_import_it(self) -> None:
        missing = sorted(
            path.name
            for path in SCRIPTS.glob("*.py")
            if _uses_path_without_import(path)
        )
        self.assertEqual(missing, [])

    def test_parameter_audit_main_resolves_path(self) -> None:
        # Run a copy inside a scratch verification/ layout so main() writes its
        # result file there and never touches the checkpoint-hashed results.
        name = "verify_parameter_audit_20261002.py"
        source_json = "candidate_lemmas_verification_20261002.json"
        with tempfile.TemporaryDirectory() as tmp:
            scratch = Path(tmp)
            (scratch / "scripts").mkdir()
            (scratch / "results").mkdir()
            shutil.copy(SCRIPTS / name, scratch / "scripts" / name)
            shutil.copy(ROOT / "verification" / "results" / source_json, scratch / "results" / source_json)
            spec = importlib.util.spec_from_file_location("parameter_audit", scratch / "scripts" / name)
            module = importlib.util.module_from_spec(spec)
            assert spec.loader is not None
            spec.loader.exec_module(module)
            # NameError on Path was raised before any file work.
            with contextlib.redirect_stdout(io.StringIO()):
                module.main()
            self.assertTrue(
                (scratch / "results" / "parameter_audit_verification_20261002.json").exists()
            )


if __name__ == "__main__":
    unittest.main()
