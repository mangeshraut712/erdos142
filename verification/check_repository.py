#!/usr/bin/env python3
"""Check current navigation, Python syntax, JSON, and latest checkpoint hashes."""
import ast
import hashlib
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Assertions must be enabled; remove -O and PYTHONOPTIMIZE.")
    code_dirs = ("verification", "output", "scripts", "tests")
    scripts = sorted([*ROOT.glob("*.py"), *(p for d in code_dirs for p in (ROOT / d).rglob("*.py"))])
    for script in scripts:
        ast.parse(script.read_text(), filename=str(script.relative_to(ROOT)))
    reports = sorted(set(ROOT.glob("*.json")) | set((ROOT / "checkpoints").rglob("*.json"))
                     | set((ROOT / "history").rglob("*.json"))
                     | set((ROOT / "output").rglob("*.json"))
                     | set((ROOT / "verification").rglob("*.json")))
    for report in reports:
        json.loads(report.read_text())
    navigation = ["README.md", "CURRENT_STATUS.md", "OPEN_LEMMAS.md", "VERIFYING.md",
                  "NEXT_AUTONOMOUS_ACTION.md", "docs/audits/O2_CONTINUATION_20261019.md",
                  "docs/README.md", "docs/PROGRESS.md", "docs/ROADMAP.md",
                  "SOLUTION_LEDGER.md", "PROOF_DEPENDENCIES.md", "VERIFIED_THEOREMS.md",
                  "FAILED_APPROACHES.md", "RESEARCH_JOURNAL.md", "AUTONOMOUS_RESUME_PROMPT.md",
                  "docs/PEER_REVIEW_GUIDE.md", "docs/manuscript/README.md",
                  "formalization/lean/README.md", "docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md"]
    navigation += ["docs/STUDY.md", "CONTRIBUTING.md", "docs/audits/README.md",
                   "docs/literature/OFFICIAL_142.md", "docs/PRIORITY_AND_ATTRIBUTION.md"]
    navigation += [p.relative_to(ROOT).as_posix() for p in (ROOT / "docs/audits").glob("REVIEW_*.md")]
    navigation += [p.relative_to(ROOT).as_posix() for p in (ROOT / "output").rglob("README.md")]
    links = 0
    for name in navigation:
        source = ROOT / name
        for target in re.findall(r"\]\(([^)]+)\)", source.read_text()):
            if target.startswith(("http:", "https:", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0].strip("<>")
            if relative:
                assert (source.parent / relative).exists(), f"Broken link in {name}: {target}"
                links += 1
    checkpoint_path = sorted((ROOT / "checkpoints").glob("AUTONOMOUS_CHECKPOINT_*.json"))[-1]
    checkpoint = json.loads(checkpoint_path.read_text())
    if checkpoint.get("target_id") == "official_142":
        assert checkpoint["target_proved"] is checkpoint["official_142_proved"]
        assert checkpoint["target_basis"] == "partial_results"
        interval = checkpoint["older_interval_target"]
    else:
        interval = checkpoint
    assert interval["target_proved"] is True
    assert interval["target_basis"] == "external_corollary"
    assert checkpoint["independent_iteration_proved"] is False
    assert checkpoint["official_142_proved"] is False
    assert (ROOT / checkpoint["report"]).is_file()
    for paper in (ROOT / "output/erdos142_dec13").glob("*.tex"):
        pdf = ROOT / "output/pdf" / (paper.stem + ".pdf")
        assert pdf.read_bytes().startswith(b"%PDF-"), f"Missing PDF for {paper.name}"
    for manifest in (ROOT / "output").glob("*/SHA256SUMS"):
        for line in manifest.read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            source = manifest.parent / name
            assert hashlib.sha256(source.read_bytes()).hexdigest() == digest, source
    hashes = checkpoint["file_sha256"]
    assert hashes, "The latest checkpoint must contain source hashes."
    for name, digest in hashes.items():
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        assert actual == digest, f"Checkpoint hash mismatch: {name}"
    print(json.dumps({"status": "passed", "python_files": len(scripts), "json_files": len(reports),
                      "local_links": links, "checkpoint": checkpoint_path.name,
                      "checkpoint_hashes": len(hashes)}, indent=2))


if __name__ == "__main__":
    main()
