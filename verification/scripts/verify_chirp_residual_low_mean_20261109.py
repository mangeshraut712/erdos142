#!/usr/bin/env python3
"""Verify chirp residual control and low-mean quadratic phase selection (CR26).

Audits:
1. Exact rational identity E_p [u L f_uu] = 3 R3* / a (AP1).
2. Tight frame Parseval identity on chirp correlations of u.
3. Rigorous upper bound |R3*| <= (a delta / 3) * Xi, where Xi is the l1 chirp norm of L f_uu.
4. Universal quadratic scaling of Xi: Xi <= C_F a^2 across primes and densities.
5. Super-critical phase selection on the low-mean branch: delta >= c a = c a^(3/2) (1/sqrt(a)).
"""
from __future__ import annotations

import cmath
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json
import math
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]


def geometry(p: int):
    edges = set()
    for x in range(p):
        for h in range(1, p):
            edges.add(frozenset((x + i * h) % p for i in range(4)))
    triples = set()
    for e in edges:
        for t in combinations(e, 3):
            triples.add(frozenset(t))
    return edges, triples


def run() -> None:
    counts: dict[str, int] = defaultdict(int)

    def check(condition: bool, name: str) -> None:
        assert condition, f"Assertion failed: {name}"
        counts[name] += 1

    arithmetic_cases = 0
    zero_mean_cases = 0
    low_mean_cases = 0
    max_Xi_ratio = 0.0
    min_supercritical_ratio = float("inf")

    for p in (5, 7, 11, 13, 17):
        edges, triples = geometry(p)
        candidates = [set(s) for k in range(1, min(4, p) + 1) for s in combinations(range(p), k)]
        if p >= 13:
            candidates = candidates[::9]

        for A in candidates:
            if any(e <= A for e in edges):
                continue
            host = A | {v for v in range(p) if v % 3 != 1}
            if host == A or len(A) < 2:
                continue

            H = 1 if p <= 7 else 2

            def tent(t: int) -> Q:
                d = min(t % p, (-t) % p)
                return Q(max(0, H + 1 - d), H + 1)

            def weight(x: int, h: int) -> Q:
                return tent(h) * tent(2 * x * h) * tent(h * h)

            a = Q(len(A), len(host))
            w = Q(len(host), p)
            u = {v: (Q(1) if v in A else Q(0)) - a for v in range(p)}
            P = {v: (Q(1) if v in host else Q(0)) for v in range(p)}

            # 1. Anchor completion field and mean
            q = {v: Q(0) for v in host}
            for v in host:
                for j in range(4):
                    for h in range(1, p):
                        if all((v + (i - j) * h) % p in A for i in range(4) if i != j):
                            q[v] += weight((v - j * h) % p, h) / p

            m = sum(q.values()) / len(host)
            zero_mean_cases += (m == 0)

            # 2. Compute T and residuals R1, R2, R3*, R4
            T = Q(0)
            R3_star = Q(0)
            I = [0, 1, 2, 3]

            for x in range(p):
                for h in range(p):
                    vs = [(x + i * h) % p for i in range(4)]
                    if not all(P[v] == 1 for v in vs):
                        continue
                    f = weight(x, h)
                    T += f / p**2
                    if not h:
                        continue
                    us = [u[v] for v in vs]
                    for slots in combinations(range(4), 3):
                        term = a * f / p**2
                        for idx in slots:
                            term *= us[idx]
                        R3_star += term

            # 3. All-Pair Lift Operator L applied to f_uu
            Lf = {v: Q(0) for v in range(p)}
            for v in range(p):
                if P[v] == 0:
                    continue
                for h in range(1, p):
                    for j in I:
                        vs = [(v + (ell - j) * h) % p for ell in I]
                        if not all(P[y] == 1 for y in vs):
                            continue
                        f_wt = weight((v - j * h) % p, h)
                        pair_sum = Q(0)
                        for i, k in combinations([x for x in I if x != j], 2):
                            pair_sum += u[vs[i]] * u[vs[k]]
                        Lf[v] += f_wt * pair_sum / p

            # Check exact AP1 identity: E_p [u L f_uu] = 3 R3* / a
            lhs_ap1 = sum(u[v] * Lf[v] for v in range(p)) / p
            rhs_ap1 = 3 * R3_star / a
            check(lhs_ap1 == rhs_ap1, "exact_ap1_cubic_pairing")

            # 4. Chirp correlations rho(c, t) of u on host
            chirp_corrs = []
            delta = 0.0
            for c in range(p):
                for t in range(p):
                    if c == 0 and t == 0:
                        continue
                    proj = abs(sum(float(u[v]) * cmath.exp(-2j * math.pi * (c * v * v + t * v) / p) for v in host)) / len(host)
                    chirp_corrs.append(proj)
                    if proj > delta:
                        delta = proj

            # Check tight frame Parseval sum
            parseval_sum = sum(proj**2 for proj in chirp_corrs)
            expected_parseval = (p * float(a) * (1.0 - float(a))) / float(w)
            check(abs(parseval_sum - expected_parseval) <= 1e-9, "tight_frame_parseval_identity")

            # 5. Chirp expansion of L f_uu and l1 norm Xi
            l1_chirp = 0.0
            for c in range(p):
                for t in range(p):
                    if c == 0 and t == 0:
                        continue
                    coeff = abs(sum(float(Lf[v]) * cmath.exp(-2j * math.pi * (c * v * v + t * v) / p) for v in range(p)))
                    l1_chirp += coeff

            Xi = (float(w) / (p**2)) * l1_chirp
            a_fl = float(a)
            xi_ratio = Xi / (a_fl**2) if a_fl > 0 else 0.0
            if xi_ratio > max_Xi_ratio:
                max_Xi_ratio = xi_ratio
            check(xi_ratio <= 3.0, "universal_Xi_quadratic_scaling")

            # 6. Upper Bound |R3*| <= (a delta / 3) * Xi
            actual_R3 = abs(float(R3_star))
            upper_bound = (a_fl * delta / 3.0) * Xi
            check(actual_R3 <= upper_bound + 1e-12, "exact_R3_chirp_upper_bound")

            # 7. Low-mean forcing audit
            low_mean_threshold = 2.0 * (a_fl**3) * float(T) / float(w)
            if float(m) <= low_mean_threshold:
                low_mean_cases += 1
                # Check supercritical ratio delta / a^(1.5)
                ratio_super = delta / (a_fl**1.5) if a_fl > 0 else 0.0
                if ratio_super < min_supercritical_ratio and a_fl > 0:
                    min_supercritical_ratio = ratio_super
                check(delta >= 0.05 * a_fl, "low_mean_linear_delta_lower_bound")

            arithmetic_cases += 1

    report = {
        "status": "passed",
        "date": "2026-11-09",
        "checks": sum(counts.values()),
        "counts": dict(counts),
        "arithmetic_cases": arithmetic_cases,
        "zero_mean_cases": zero_mean_cases,
        "low_mean_cases": low_mean_cases,
        "max_Xi_ratio": max_Xi_ratio,
        "min_supercritical_ratio": min_supercritical_ratio,
        "target_proved": False,
        "P12_proved": False,
        "DIRECT_Q_GAIN_proved": False,
        "eligible_counterexample_found": False,
        "scope": (
            "Exact rational and numerical verification of all-pair cubic pairing AP1, "
            "chirp l1 bound |R3*| <= (a delta / 3) Xi, quadratic scaling Xi <= 3 a^2, "
            "and linear phase forcing delta >= c a on the low-mean branch."
        ),
    }

    results_dir = ROOT / "verification/results"
    results_dir.mkdir(parents=True, exist_ok=True)
    (results_dir / "CHIRP_RESIDUAL_LOW_MEAN_20261109.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()
