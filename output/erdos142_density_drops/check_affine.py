"""Check finite affine covering certificates with exact rational arithmetic.

Run with python3 check_affine.py > affine_checks.json.  The checks are finite
tests of the identities in drops.tex.  They do not replace the general proof.
"""
from fractions import Fraction as F
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled. Run without -O.")

MAX_N = 24
SCALES = (F(1, 7), F(2, 3), F(1), F(11, 4), F(13), F(100))
# log 2 = 2 atanh(1/3).  Truncating this positive series gives a lower bound.
LOG2_LOWER = 2 * sum(F(1, (2*k+1) * 3**(2*k+1)) for k in range(5))


def decreasing(a):
    return all(x >= y for x, y in zip(a, a[1:]))


def solve(matrix, rhs):
    """Exact forward elimination and back substitution, including empty systems."""
    n = len(rhs)
    assert len(matrix) == n and all(len(row) == n for row in matrix)
    rows = [list(row) + [b] for row, b in zip(matrix, rhs)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if rows[i][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(k+1, n):
            if rows[i][k]:
                ratio = rows[i][k] / rows[k][k]
                for j in range(k, n+1):
                    rows[i][j] -= ratio * rows[k][j]
    x = [F(0)] * n
    for i in reversed(range(n)):
        rest = sum(rows[i][j] * x[j] for j in range(i+1, n))
        x[i] = (rows[i][-1] - rest) / rows[i][i]
    assert all(sum(a*b for a, b in zip(row, x)) == y
               for row, y in zip(matrix, rhs))
    return x


def renewal(w, n, t):
    """Solve P*w=1 with no truncation error at the requested indices."""
    P = []
    for j in range(n+1):
        P.append((1 - sum(P[i] * w[j-i] for i in range(j))) / w[0])
    assert P[0] == t+1 and P[1] == 2*(t+1)/(t+2) < 2
    assert decreasing(P) and P[-1] >= 1
    assert all(sum(P[i] * w[j-i] for i in range(j+1)) == 1
               for j in range(n+1))
    differences = [P[0]] + [y-x for x, y in zip(P, P[1:])]
    for j in range(1, n+1):
        assert sum(differences[i]*w[j-i] for i in range(j)) == -differences[j]*w[0]
    return P


def primal(n, t, w, P):
    """Construct inward columns K and solve Kp=1 independently of the dual."""
    K = [[w[abs(a-i)] if (a >= i if 2*i < n else a <= i) else F(0)
          for i in range(n)] for a in range(n)]
    h = [1 + max(i, n-1-i) for i in range(n)]
    for i, col in enumerate(zip(*K)):
        assert sum(col) == h[i] / (t+h[i])
        # The path Laplacian has reflecting endpoints and negative diagonal.
        lap = [sum(col[b]-col[a] for b in (a-1, a+1) if 0 <= b < n)
               for a in range(n)]
        assert sum(lap) == 0 and lap[i] <= 0
        assert all(x >= 0 for a, x in enumerate(lap) if a != i)

    p = solve(K, [F(1)] * n)
    assert min(p) >= 0
    omega = [x * length / (t+length) for x, length in zip(p, h)]
    assert sum(omega) == n
    assert sum(p) == n + t * sum(x / length for x, length in zip(omega, h))

    width = (n+1)//2
    harmonic = F(n, width) * sum(F(1, h[i]) for i in range(width))
    assert harmonic < 2 * LOG2_LOWER
    for side in (list(range(width)), list(range(n-1, width-1, -1))):
        if not side:
            continue
        # Count sites from the endpoint inward. Remove the opposite origins.
        opposite = [i for i in range(n) if i not in side]
        u = [1 - sum(K[a][i] * p[i] for i in opposite) for a in side]
        delta = [y-x for x, y in zip(u, u[1:])]
        assert min(u) >= 0 and decreasing(u) and decreasing(delta)
        for a, i in enumerate(side):
            assert p[i] == P[a] * u[0] + sum(P[j]*delta[a-j-1] for j in range(a))
        assert decreasing([p[i] for i in side])
        assert decreasing([omega[i] for i in side])
        H = sum(F(1, h[i]) for i in side)
        assert n * H <= len(side) * harmonic
        assert len(side) * sum(omega[i]/h[i] for i in side) <= H * sum(
            omega[i] for i in side)
    assert n < sum(p) <= n + harmonic*t
    return K, p, harmonic


def dual(n, w, P):
    """Solve the radial fixed point, summing the entire infinite tail exactly."""
    m, c = (n-1)//2, n % 2
    # H[i][a] is the coefficient tail for y >= a.  All y+c > m have e=1.
    end = m+1-c
    H = [[sum((P[i-j]*w[j+a] for j in range(1, i+1)), F(0))
          for a in range(end+1)] for i in range(m+1)]
    matrix, rhs = [], []
    for i in range(1, m+1):
        assert H[i][0] == 1 - P[i]*w[0] < 1
        assert decreasing(H[i]) and H[i][-1] >= 0
        assert all(x >= y for x, y in zip(H[i], H[i-1]))
        # Unknowns are e[1],...,e[m].  The other boundary is e[0]=0.
        matrix.append([F(i == x) - H[i][x-c] + H[i][x-c+1]
                       for x in range(1, m+1)])
        rhs.append(H[i][end])
    e = [F(0)] + solve(matrix, rhs)
    assert decreasing(e[::-1]) and e[-1] < 1
    # Recheck the ungrouped renewal recurrence. The tail of w[k]-w[k+1] is w[k].
    for i in range(1, m+1):
        assert e[i] == sum(P[i-j] * (
            sum((w[j+y]-w[j+y+1])*e[y+c] for y in range(end)) + w[j+end])
            for j in range(1, i+1))
    g = [1-x for x in e]
    Y = [sum(w[i-x]*g[x] for x in range(i+1)) +
         sum(w[i+1+y]*g[y+c] for y in range(end)) for i in range(m+1)]
    assert min(Y) == max(Y) > 0
    return [g[m - min(a, n-1-a)] / Y[0] for a in range(n)]


def check_ray(q, w, sites):
    """Compress the ray to consecutive integers and then turn it inward."""
    n = len(q)
    lo = max(min(b, n-1-b)-j for j, b in enumerate(sites))
    hi = min(max(b, n-1-b)-j for j, b in enumerate(sites))
    assert 0 <= lo <= hi <= n-len(sites)
    direction = 1 if 2*lo < n else -1
    for j, b in enumerate(sites):
        inward = lo + direction*j
        assert 0 <= inward < n and q[b] <= q[lo+j] <= q[inward]
    assert sum(w[j]*q[b] for j, b in enumerate(sites)) <= 1


def check():
    cases = columns = affine = nontrivial = 0
    maximum = F(0)
    example = None
    for n in range(1, MAX_N+1):
        for t in SCALES:
            w = [t/((t+j)*(t+j+1)) for j in range(n+2)]
            assert min(w) > 0 and decreasing(w)
            assert all(w[j-1] + w[j+1] >= 2*w[j] and
                       w[j-1]*w[j+1] >= w[j]**2 for j in range(1, n+1))
            P = renewal(w, n, t)
            K, p, harmonic = primal(n, t, w, P)
            q = dual(n, w, P)
            assert q == q[::-1] and min(q) > 0
            assert all(sum(x*y for x, y in zip(col, q)) == 1 for col in zip(*K))
            assert sum(p) == sum(q)
            # A ray starting outside can drop its initial zeros. All larger
            # absolute steps are identical to step n on a single in-range site.
            for a in range(n):
                for d in range(-n, n+1):
                    if d == 0:
                        continue
                    sites = range(a, n if d > 0 else -1, d)
                    check_ray(q, w, sites)
                    affine += 1
                    nontrivial += int(len(sites) >= 2)
            if n == 5 and t == F(2, 3):
                example = {"n": n, "t": str(t), "primal": list(map(str, p)),
                           "dual": list(map(str, q)), "objective": str(sum(p))}
            maximum = max(maximum, harmonic)
            columns += n
            cases += 1
    assert example and cases == MAX_N * len(SCALES)
    assert affine == 2*len(SCALES)*sum(n*n for n in range(1, MAX_N+1))
    assert nontrivial == len(SCALES)*sum(n*(n-1) for n in range(1, MAX_N+1))
    return {"status": "PASS", "n_range_inclusive": [1, MAX_N],
            "t": list(map(str, SCALES)), "cases": cases,
            "inward_columns": columns, "signed_affine_rays": affine,
            "rays_with_at_least_two_sites": nontrivial,
            "largest_harmonic_coefficient": str(maximum),
            "lower_bound_for_twice_log_2": str(2*LOG2_LOWER),
            "example": example}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
