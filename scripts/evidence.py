"""Read stored diagnostic results without inferring a proof or a successful run."""
from __future__ import annotations

import json
from pathlib import Path
import re

SUPERSEDED = {
    "CHIRP_RESIDUAL_LOW_MEAN_20261109", "CR26_ITERATION_INTEGRATION_20261109",
    "QUADRATIC_BOHR_REGULARITY_20261109", "RECURRENCE_CLOSURE_LEAN_20261109",
    "GOWERS_U3_LOW_MEAN_20261024", "END_TO_END_ITERATION_CLOSURE_VERIFICATION_20261021",
}


def read_evidence(path: Path) -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    data = raw if isinstance(raw, dict) else {}
    count = None
    for key in ("total_checks", "checks", "reported_checks", "counts"):
        value = data.get(key)
        if type(value) is int:
            count = value
            break
        if isinstance(value, dict):
            count = sum(n for n in value.values() if type(n) is int)
            break
    match = re.search(r"_(20\d\d)(\d\d)(\d\d)$", path.stem)
    date = data.get("date") or ("-".join(match.groups()) if match else "—")
    status = data.get("status") or "Recorded"
    scope = data.get("scope") or ""
    if isinstance(scope, list):
        scope = " · ".join(map(str, scope))
    if path.stem in SUPERSEDED:
        status = "Superseded proof claim"
        scope = "Historical diagnostic. See the corrections in docs/PROGRESS.md."
    return {"name": path.stem, "date": str(date), "status": str(status),
            "checks": count if type(count) is int else None, "scope": str(scope)}


def results(root: Path) -> list[dict]:
    return [read_evidence(path) for path in sorted((root / "verification/results").glob("*.json"))]
