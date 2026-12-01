"""October 2 verification scripts write results with Path but never imported it."""
from __future__ import annotations

import ast
import importlib.util
from pathlib import Path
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
        path = SCRIPTS / "verify_parameter_audit_20261002.py"
        spec = importlib.util.spec_from_file_location("parameter_audit", path)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        # NameError on Path was raised before any file work.
        module.main()


if __name__ == "__main__":
    unittest.main()
