#!/usr/bin/env python3
"""CLI research status dashboard for Erdős 142 research pack.

Prints an ANSI-formatted status overview including:
- External local bound, official problem status, and the independent proof attempt
- Verified theorems ledger (BP24, MS24, PC24, GI24, IE24, OD23, CL23, LM23, etc.)
- Active physical obstructions (Spatial Decoupling, Bilinear Ceiling, Factorial Scarcity)
- Verification suite metrics (total checks across all test runs)
- Open critical lemmas (P12, W8, DIRECT-Q-GAIN, low-mean branch)
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.evidence import results

# ANSI color codes
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
RESET = "\033[0m"


def format_num(n: int) -> str:
    return f"{n:,}"


def main() -> int:
    print(f"\n{BOLD}{CYAN}══════════════════════════════════════════════════════════════════════{RESET}")
    print(f"{BOLD}{CYAN}           ERDŐS PROBLEM 142 — RESEARCH PROGRAM STATUS DASHBOARD       {RESET}")
    print(f"{BOLD}{CYAN}══════════════════════════════════════════════════════════════════════{RESET}\n")

    # 1. Target and Program Status
    print(f"{BOLD}Target:{RESET}            {YELLOW}Official Erdős 142, asymptotic equivalent for r_k(N){RESET}")
    print("                   Study guide: docs/STUDY.md · Working papers: output/erdos142_dec13/README.md")
    print(f"{BOLD}Earlier target:{RESET}    {GREEN}r_4(N) = o(N / log N), proved by external corollary{RESET}")
    print(f"{BOLD}Independent proof:{RESET} {YELLOW}OPEN — phase selection on mixed hosts{RESET}")
    print(f"{BOLD}Latest audit:{RESET}      docs/audits/LOCAL_TARGET_20261211.md")
    print("                   The December audit supersedes the November closure claims.")

    # 2. Checkpoint Summary
    checkpoint_paths = sorted((ROOT / "checkpoints").glob("AUTONOMOUS_CHECKPOINT_*.json"))
    if checkpoint_paths:
        latest_cp = checkpoint_paths[-1]
        try:
            cp_data = json.loads(latest_cp.read_text(encoding="utf-8"))
            tracked_files = len(cp_data.get("file_sha256", {}))
            print(f"{BOLD}Checkpoint:{RESET}        {GREEN}{latest_cp.name}{RESET} ({tracked_files} tracked SHA-256 digests)")
        except Exception as e:
            print(f"{BOLD}Checkpoint:{RESET}        {latest_cp.name} (error loading: {e})")

    print(f"\n{BOLD}{BLUE}── Active Structural Obstructions ─────────────────────────────────────{RESET}")
    obstructions = [
        ("Spatial Decoupling", "Pointwise hole annihilation B(v)K(v,c)=0 forces <u, Kf> = -a <g,f> identically"),
        ("Universal Bilinear Ceiling", "|E[psibar Kf]| <= 6w a^(3/2) <= 6 a^(3/2); ratio to a^(3/2) uniformly bounded"),
        ("Factorial Scarcity", "Only a sparse subfamily of triples extends to a four-term progression"),
        ("Cross-Host Invariance", "On the overlap, changing the centering constant preserves pairings against mean-zero tests"),
        ("Local Law CL23", "Consistent Boolean laws on floor(1/a)+1 vertices satisfy R3+R4 = -a^4 on 4-APs"),
    ]
    for name, desc in obstructions:
        print(f"  • {BOLD}{name}:{RESET} {desc}")

    print(f"\n{BOLD}{BLUE}── Key Verified Theorems (Selected) ───────────────────────────────────{RESET}")
    theorems = [
        ("Quarter arc (Dec 11)", "A selected phase with correlation delta gives cell discrepancy at least delta/4"),
        ("MS24 (Oct 24)", "Multi-scale Bohr host overlap invariance and cross-host spatial decoupling"),
        ("BP24 (Oct 24)", "Universal bilinear pair incidence ceiling: |E[psibar Kf]| <= 6 a^(3/2)"),
        ("PC24 (Oct 24)", "Arithmetic completion pairs have <= 9 valid extensions in 4-AP geometry"),
        ("GI24 (Oct 24)", "Explicit zero-completion patterns of size >= (2sqrt(2)/9) n / sqrt(n-1)"),
        ("IE24 (Oct 24)", "Weighted completion incidence operator Euclidean norm ||K||^2 <= 72 a w / p"),
        ("OD23 (Oct 23)", "Sharp completion degree q(v) <= 2aw and variance Var(q) <= 2aw m - m^2"),
        ("CL23 (Oct 23)", "Consistent local Boolean law existence on floor(1/a)+1 vertices with zero triples"),
        ("LM23 (Oct 23)", "Exact completion mean moment cone and valid variance upper bound"),
    ]
    for tag, desc in theorems:
        print(f"  {GREEN}✓{RESET} {BOLD}{tag}:{RESET} {desc}")

    # 3. Aggregate Verification Results
    print(f"\n{BOLD}{BLUE}── Verification Suite Status ──────────────────────────────────────────{RESET}")
    evidence = results(ROOT)
    total_checks = sum(row["checks"] or 0 for row in evidence)
    passed_results = sum(row["status"] == "passed" for row in evidence)
    total_results = len(evidence)

    print(f"  • Result artifacts: {BOLD}{passed_results}/{total_results} marked passed after corrections{RESET}")
    print(f"  • Total finite checks reported: {BOLD}{format_num(total_checks)}{RESET}")

    print(f"\n{BOLD}{BLUE}── Open Conjectures and Lemmas ────────────────────────────────────────{RESET}")
    open_lemmas = [
        ("DIRECT-Q-GAIN", "Super-critical density gain delta >= c_eps a^(3/2) F_eps(a) with F_eps(a) -> inf"),
        ("P12", "Quadratic phase correlation under failed linear selection"),
        ("W8", "Weighted energy bound controlling the cubic and quartic residuals"),
        ("Low-Mean Branch", "Uniform phase gain when the completion mean satisfies m <= 2 a^3 T / w"),
    ]
    for tag, desc in open_lemmas:
        print(f"  {YELLOW}?{RESET} {BOLD}{tag}:{RESET} {desc}")

    print(f"\n{BOLD}{CYAN}══════════════════════════════════════════════════════════════════════{RESET}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
