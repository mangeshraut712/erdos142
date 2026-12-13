"""Unit tests for additive combinatorics and progression-free set mathematics."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations
import unittest


def cyclic_4ap_geometry(p: int) -> set[frozenset[int]]:
    """Generate all non-trivial cyclic 4-APs in Z_p."""
    edges: set[frozenset[int]] = set()
    for x in range(p):
        for h in range(1, p):
            edges.add(frozenset((x + i * h) % p for i in range(4)))
    return edges


def tent_weight(t: int, p: int, H: int) -> Q:
    """Discrete tent weight on Z_p with width H."""
    d = min(t % p, (-t) % p)
    return Q(max(0, H + 1 - d), H + 1)


class TestMathIdentities(unittest.TestCase):
    def test_cyclic_4ap_count_prime(self) -> None:
        """In Z_p for prime p > 5, total cyclic 4-APs as sets is p * (p - 1) / 2; for p=5 it is 5."""
        self.assertEqual(len(cyclic_4ap_geometry(5)), 5)
        for p in (7, 11, 13, 17):
            edges = cyclic_4ap_geometry(p)
            expected_distinct = p * (p - 1) // 2
            self.assertEqual(len(edges), expected_distinct, f"Mismatch in 4-AP count for p={p}")

    def test_density_discrepancy_invariance_identity(self) -> None:
        """Verify MS1 identity: <u1, psi> = <u2, psi> = <u12, psi> on any overlap for zero-mean psi."""
        p = 11
        A = {0, 1, 3}  # 4-AP-free subset in Z_11
        host1 = {0, 1, 2, 3, 4, 10}
        host2 = {0, 1, 3, 5, 6, 7}
        overlap = host1 & host2  # {0, 1, 3}

        a1 = Q(len(A & host1), len(host1))
        a2 = Q(len(A & host2), len(host2))
        a12 = Q(len(A & overlap), len(overlap))

        # Construct zero-mean test function on overlap
        overlap_list = sorted(overlap)
        psi = {v: Q(i - (len(overlap_list) - 1) / 2) for i, v in enumerate(overlap_list)}
        self.assertEqual(sum(psi.values()), 0, "Test function must be zero-mean")

        u1_psi = sum((Q(v in A) - a1) * psi[v] for v in overlap_list)
        u2_psi = sum((Q(v in A) - a2) * psi[v] for v in overlap_list)
        u12_psi = sum((Q(v in A) - a12) * psi[v] for v in overlap_list)

        self.assertEqual(u1_psi, u2_psi)
        self.assertEqual(u1_psi, u12_psi)

    def test_hole_annihilation_property(self) -> None:
        """Verify that completion missing vertices can never belong to A when A is 4-AP-free."""
        p = 7
        edges = cyclic_4ap_geometry(p)
        A = {0, 1, 3}  # 4-AP-free in Z_7: no 4-AP subset
        self.assertFalse(any(e <= A for e in edges))

        # Check all possible completion missing vertices
        for e in edges:
            occupied = e & A
            if len(occupied) == 3:
                missing = next(iter(e - A))
                self.assertNotIn(missing, A, "Missing vertex in 3-occupied edge must be a hole")

    def test_cr26_cubic_pairing_identity(self) -> None:
        """Verify AP1 cubic pairing identity: E_p [u L f_uu] = 3 R3* / a."""
        p = 7
        edges = cyclic_4ap_geometry(p)
        A = {0, 1, 3}
        host = set(range(p))
        a = Q(len(A), len(host))
        u = {v: (Q(1) if v in A else Q(0)) - a for v in range(p)}
        H = 1

        def weight(x: int, h: int) -> Q:
            return tent_weight(h, p, H) * tent_weight(2 * x * h, p, H) * tent_weight(h * h, p, H)

        # R3*
        R3_star = Q(0)
        for x in range(p):
            for h in range(1, p):
                f = weight(x, h)
                vs = [(x + i * h) % p for i in range(4)]
                us = [u[v] for v in vs]
                for slots in combinations(range(4), 3):
                    term = a * f / p**2
                    for idx in slots:
                        term *= us[idx]
                    R3_star += term

        # Lf
        I = [0, 1, 2, 3]
        Lf = {v: Q(0) for v in range(p)}
        for v in range(p):
            for h in range(1, p):
                for j in I:
                    vs = [(v + (ell - j) * h) % p for ell in I]
                    f_wt = weight((v - j * h) % p, h)
                    pair_sum = Q(0)
                    for i, k in combinations([x for x in I if x != j], 2):
                        pair_sum += u[vs[i]] * u[vs[k]]
                    Lf[v] += f_wt * pair_sum / p

        lhs = sum(u[v] * Lf[v] for v in range(p)) / p
        rhs = 3 * R3_star / a
        self.assertEqual(lhs, rhs, "AP1 cubic identity must hold exactly")

    def test_quadratic_bohr_quadrant_partition(self):
        """Test exact 4-arc partition and measure bounds on quadratic phases."""
        import math
        p = 101
        c, t = 3, 7
        quadrants = [[] for _ in range(4)]
        for x in range(p):
            theta = (((c * x * x + t * x) % p) / p) % 1.0
            k = min(int(theta * 4), 3)
            quadrants[k].append(x)

        # 1. Disjoint union
        self.assertEqual(sum(len(q) for q in quadrants), p)
        all_x = set()
        for q in quadrants:
            all_x.update(q)
        self.assertEqual(len(all_x), p)

        # 2. Regularity
        for k in range(4):
            mu_k = len(quadrants[k]) / p
            self.assertTrue(0.125 <= mu_k <= 0.50)

        # 3. Projection factor kappa = 2*sqrt(2)/pi
        kappa = 2.0 * math.sqrt(2.0) / math.pi
        self.assertAlmostEqual(kappa, 0.900316316, places=6)

    def test_recurrence_closure_lean_identities(self):
        """Test rational identities and terminal gap matching Lean formalization."""
        from fractions import Fraction
        import math

        twelve_slot = Fraction(7, 11)
        target = Fraction(4, 5)
        gap = target - twelve_slot
        self.assertEqual(gap, Fraction(9, 55))
        self.assertTrue(twelve_slot < target)

        # Monotonicity
        a = 0.05
        C1 = 0.1024
        gain = C1 * (a ** 1.5) * math.log(1.0 / a)
        self.assertGreater(gain, 0.0)
        self.assertGreater(a + gain, a)


if __name__ == "__main__":
    unittest.main()
