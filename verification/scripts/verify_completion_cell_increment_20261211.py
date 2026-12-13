"""Check tip-partition and derivative-line increments on actual small AP-free sets."""
from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, pi, prod


def tent(x, radius, p):
    return max(0, radius + 1 - min(x % p, -x % p))


def edges(p, host, radius):
    result = []
    for x in host:
        for h in range(1, p):
            slots = tuple((x + i * h) % p for i in range(4))
            if not all(v in host for v in slots):
                continue
            weight = prod(tent(z, radius, p) for z in (h, 2 * x * h, h * h))
            result.append((slots, weight))
    return result


def statistics(host, active, tips, labels):
    groups = {}
    for x in host:
        groups.setdefault(labels[x], []).append(x)
    n = len(host)
    a = Fraction(len(active), n)
    cells = []
    for cell in groups.values():
        lam = Fraction(len(cell), n)
        density = Fraction(sum(x in active for x in cell), len(cell))
        tip_mass = sum(tips[x] for x in cell)
        cells.append((lam, density, tip_mass))
    tau = sum(v * b for _, b, v in cells) / a
    collision = sum(v*v / lam for lam, _, v in cells)
    error = sum((n*tips[x] - v/lam)**2 for cell, (lam, _, v) in zip(groups.values(), cells) for x in cell) / n
    assert a*tau == sum(abs(n*tips[x] - v/lam) for cell, (lam, _, v) in zip(groups.values(), cells) for x in cell if x in active) / n
    assert error > a/4 or tau <= Fraction(1, 2)
    if tau < 1:
        assert collision > 1
        bound = a*(1-tau)**2/collision
        assert max(b-a for _, b, _ in cells) >= a*(1-tau)**2/(collision-1)
        priors = [[Fraction(1, len(cells))]*len(cells), [lam for lam, _, _ in cells]]
        for prior in priors:
            assert any(lam*(b-a) >= bound*(z+lam)/2 and b-a >= bound/2
                       for (lam,b,_),z in zip(cells, prior))
    return collision, error, tau


def cosine_intervals(p):
    # The classical bounds 333/106 < pi < 355/113 plus Taylor's remainder
    # and |cos(x)-cos(y)| <= |x-y| enclose every cosine by rationals.
    brackets = []
    for y in range(p):
        scale = Fraction(2*min(y, p-y), p)
        angle = scale * Fraction(355, 113)
        error = scale * (Fraction(355, 113)-Fraction(333, 106)) + angle**17 / factorial(17)
        estimate = sum((-1)**j * angle**(2*j) / factorial(2*j) for j in range(9))
        brackets.append((estimate-error, estimate+error))
    return brackets


def derivative_and_spectrum(p, u, den, weights, weight_den, c, b):
    roots = [exp(2j*pi*x/p) for x in range(p)]
    def dft(values):
        return [sum(value*roots[-t*x % p] for x, value in enumerate(values))/p for t in range(p)]

    ghat = dft([value*roots[-c*x*x % p]/den for x, value in enumerate(u)])
    energy = [abs(coefficient)**2 for coefficient in ghat]
    fhat = dft([value/weight_den for value in weights])
    assert all(abs(z.imag) < 1e-12 and z.real >= -1e-12 for z in fhat)
    smoothed = [sum(fhat[(v-t) % p].real*energy[t] for t in range(p)) for v in range(p)]
    v = max(range(p), key=smoothed.__getitem__)
    energy_pair = sum(energy[t]*smoothed[t] for t in range(p))
    assert energy_pair <= sum(energy)*smoothed[v] + 1e-12
    signed_line = 0j
    line = quartic = reconstructed_quartic = 0
    line_poly = [0]*p
    for h, weight in enumerate(weights):
        derivative = [u[x]*u[(x+h) % p] for x in range(p)]
        spectrum = dft([val/den**2 for val in derivative])
        t = (2*c*h+b) % p
        shifted = sum(ghat[k]*ghat[(k-b) % p].conjugate()*roots[k*h % p] for k in range(p))
        assert abs(spectrum[t]*roots[-c*h*h % p] - shifted) < 1e-12
        line += weight*abs(spectrum[t])**2
        signed_line += weight*abs(spectrum[t])**2*roots[2*t*h % p]
        quartic += weight*sum(derivative[x]*derivative[(x+2*h) % p] for x in range(p))/(p*den**4)
        reconstructed_quartic += weight*sum(abs(z)**2*roots[2*t0*h % p].real
                                             for t0, z in enumerate(spectrum))
        for x, y in product(range(p), repeat=2):
            line_poly[t*(y-x) % p] += weight*derivative[x]*derivative[y]
    line /= p*weight_den
    assert line <= energy_pair + 1e-12
    if c % p:
        assert abs(signed_line)/(p*weight_den) <= sum(energy)**2/p**0.5 + 1e-12
    assert abs(quartic-reconstructed_quartic)/(p*weight_den) < 1e-12
    # Certify a lower bound on the actual mass independently of the complex DFT.
    brackets = cosine_intervals(p)
    lower = sum(value*brackets[j][value < 0] for j, value in enumerate(line_poly))
    lower /= p**3 * den**4 * weight_den
    assert float(lower) <= line + 1e-12
    return v, smoothed[v], lower


def derivative_windows(p, freqs, radius, host, active, c, b, s, large_pair=False):
    assert active <= host and all(not all((x+i*h) % p in active for i in range(4))
                                  for x in active for h in range(1, p))
    n = len(host)
    w, a = Fraction(n, p), Fraction(len(active), n)
    U = w*a*(1-a)
    u = [n*(x in active)-len(active)*(x in host) for x in range(p)]
    weight_den = (radius+1)**len(freqs)
    weights = [prod(tent(f*h, radius, p) for f in freqs) for h in range(p)]
    mu = Fraction(sum(weights), p*weight_den)
    v, best, line_lower = derivative_and_spectrum(p, u, n, weights, weight_den, c, b)
    phase = [(c*x*x+v*x) % p for x in range(p)]
    p2 = Fraction(sum(weights[h]*u[x]*u[(x+h) % p] for h, x in product(range(p), repeat=2)),
                  p*p*n*n*weight_den)
    boundary = Fraction(sum(weights[h]*u[x] for h, x in product(range(p), host) if (x+h) % p in host),
                        p*p*n*weight_den)
    t0 = p2 + a*boundary

    # The complete coefficient arrays for |sum_W u e(-phase)|² must be the
    # same as double-point sampling, including empty windows and repetitions.
    windows = p**len(freqs)
    rho = Fraction(weight_den, windows)
    window_poly = [0]*p
    coverage = [[0]*p for _ in range(p)]
    local_square = mean_mass = mass_square = discrepancy_square = 0
    boundary_sum = mixed_product = discarded_product = 0
    children = linear_children = boundary_children = 0
    for starts in product(range(p), repeat=len(freqs)):
        window = [x for x in range(p)
                  if all((f*x-y) % p <= radius for f, y in zip(freqs, starts))]
        for x, y in product(window, repeat=2):
            coverage[x][y] += 1
            window_poly[(phase[y]-phase[x]) % p] += u[x]*u[y]
        section = [x for x in window if x in host]
        z = Fraction(len(section), p)
        mean_mass += z
        mass_square += z*z
        d = Fraction(sum(u[x] for x in section), p*n)
        local_square += d*d
        boundary_sum += d*z
        occupied_mass = Fraction(len(active.intersection(section)), p)
        assert d + a*z == occupied_mass
        mixed_product += d*occupied_mass
        if t0 > 0 and d > 0:
            gain = d/z
            if z < t0/(2*w):
                discarded_product += d*occupied_mass
            elif gain*(gain+a) >= t0/(2*w*mu):
                linear_children += 1
            if s and z >= s/(32*U*w) and gain*(gain+a) >= s/(32*U*w*mu):
                boundary_children += 1
        if s is None or large_pair:
            continue
        # A half-open semicircle cuts an odd p-grid in either of these lengths.
        candidates = [(0, 0)]
        for start, length in product(range(p), (p//2, p//2+1)):
            cell = [x for x in section if (phase[x]-start) % p < length]
            candidates.append((sum(u[x] for x in cell), len(cell)))
        total, size = max(candidates)
        D = Fraction(total, p*n)
        discrepancy_square += D**2
        if size:
            gain = Fraction(total, n*size)
            children += Fraction(size, p) >= s/(32*U*w) and gain**2 >= s/(32*U*w*mu) and gain > 0

    assert all(coverage[x][y] == weights[(y-x) % p] for x, y in product(range(p), repeat=2))
    double_poly = [0]*p
    for x, y in product(range(p), repeat=2):
        double_poly[(phase[y]-phase[x]) % p] += weights[(y-x) % p]*u[x]*u[y]
    assert window_poly == double_poly
    roots = [exp(2j*pi*x/p) for x in range(p)]
    localized = sum(z*roots[j] for j, z in enumerate(window_poly)) / (windows*p*p*n*n)
    assert abs(localized - float(rho)*best) < 1e-12
    assert local_square/windows == rho*p2
    assert mean_mass/windows == rho*w and mass_square/windows <= rho*w*mu
    assert boundary_sum/windows == rho*boundary
    assert mixed_product/windows == rho*t0
    if t0 > 0:
        assert discarded_product/windows <= rho*t0/2 and linear_children > 0
    if large_pair:
        assert 0 < 8*U*a*abs(boundary) < s < min(line_lower, 4*U*p2)
        assert boundary < 0 and t0 > s/(8*U) and boundary_children > 0
    elif s is not None:
        assert 0 < 4*U*p2 < s < line_lower
        assert discrepancy_square/windows >= rho*s/(16*U) and children > 0
    return windows, children, large_pair and boundary_children > 0


def derivative_lines():
    cases = [
        (7, (1,), 2, set(range(7)), {0, 3}, 1, 0, Fraction(1, 175)),
        (11, (1,), 4, set(range(1, 10)), {1, 6}, 7, 9, Fraction(1, 1000)),
        (17, (1,), 7, set(range(3, 15)), {3, 11}, 15, 15, Fraction(1, 2500)),
        (19, (2,), 7, {x for x in range(19) if 2*x % 19 < 16}, {0, 4}, 18, 14, Fraction(7, 20000)),
        (13, (1, 2), 5, {x for x in range(12) if 2*x % 13 < 12}, {0, 3}, 3, 4, None),
        (11, (1,), 4, set(range(5)), {0, 1}, 2, 0, Fraction(36, 33275), True),
    ]
    outputs = [derivative_windows(*case) for case in cases]
    print(f'{sum(n for n, _, _ in outputs)} translated windows checked in {len(cases)} derivative-line cases; '
          f'{sum(count > 0 for _, count, _ in outputs)} small-pair and '
          f'{sum(large_pair for _, _, large_pair in outputs)} large-pair cases certify simultaneous size and gain.')


def check_graph_energy(p, roots, weights, power, norm_sq):
    linear = {(h, (3*h+1) % p) for h in range(p)}
    partial = {(h, pow(h, -1, p)) for h in range(1, p, 2)}
    quadratic = {(h, (h*h+2) % p) for h in range(p)}
    for region in (linear, partial, quadratic, linear | quadratic):
        differences = Counter(((h-j) % p, (t-k) % p)
                              for h, t in region for j, k in region)
        energy = sum(n*n for n in differences.values())
        fourier_moment = sum(abs(sum(roots[(s*h-d*t) % p] for h, t in region)/p)**4
                             for d, s in product(range(p), repeat=2))
        assert abs(fourier_moment-energy/p**2) < 1e-10
        covered_mass = sum(weights[h]*power[h][t] for h, t in region)/p
        gamma = covered_mass/norm_sq**2
        assert gamma**4 <= energy/p**3+1e-12
        if len({h for h, _ in region}) == len(region):
            multiplicities = [max(differences[v, b] for b in range(p)) for v in range(p)]
            assert sum(multiplicities)*p >= energy
            threshold = p*gamma**4/2
            assert sum(n >= threshold for n in multiplicities[1:]) >= threshold-1

    side = isqrt(p)
    box_graph = [(i+side*j, j) for i in range(side) for j in range(side)]
    assert len({h for h, _ in box_graph}) == side**2
    differences = Counter(((h-j) % p, (t-k) % p)
                          for h, t in box_graph for j, k in box_graph)
    assert sum(n*n for n in differences.values()) == ((2*side**3+side)//3)**2
    for slope in range(p):
        intercepts = Counter((t-slope*h) % p for h, t in box_graph)
        assert max(intercepts.values()) <= side


def angular_derivative_mass():
    points_checked = 0
    for p in (7, 11, 17):
        roots = [exp(2j*pi*j/p) for j in range(p)]
        inverses = {h: pow(h, -1, p) for h in range(1, p)}
        reciprocal_counts = {}
        for x, y in product(inverses, repeat=2):
            key = ((x+y) % p, (inverses[x]+inverses[y]) % p)
            reciprocal_counts[key] = reciprocal_counts.get(key, 0) + 1
        collisions = sum(n*n for n in reciprocal_counts.values())
        assert collisions == 3*(p-1)*(p-2)
        complete_sums = [[sum(roots[(m*h+n*inv) % p] for h, inv in inverses.items())/p
                          for n in range(p)] for m in range(p)]
        assert abs(sum(abs(z)**4 for row in complete_sums for z in row)-collisions/p**2) < 1e-11

        host = set(range(p-2))
        active = {0, 1, 3}
        density = len(active)/len(host)
        u = [(x in active)-density*(x in host) for x in range(p)]
        radius = p//2-1
        weights = [tent(h, radius, p)*tent(2*h, radius, p)/(radius+1)**2 for h in range(p)]
        power = [[abs(sum(u[x]*u[(x+h) % p]*roots[-t*x % p] for x in range(p))/p)**2
                  for t in range(p)] for h in range(p)]
        norm_sq = sum(x*x for x in u)/p
        off_axis_mass = norm_sq**2-sum(x**4 for x in u)/p**2
        assert abs(sum(sum(row) for row in power[1:])/p-off_axis_mass) < 1e-12
        for h, t in product(range(p), repeat=2):
            transformed = sum(power[d][s]*roots[(s*h-d*t) % p]
                              for d, s in product(range(p), repeat=2))/p
            assert abs(transformed-power[h][t]) < 1e-12
        points_checked += p*p

        masses = [sum(weights[h]*power[h][q*inv % p] for h, inv in inverses.items())/p
                  for q in range(p)]
        axis_correlations = [sum(u[x]**2*u[(x+h) % p]**2 for x in range(p))/p for h in range(p)]
        baseline = sum(weights[h]*axis_correlations[h] for h in inverses)/p**2
        assert abs(sum(masses)/p-baseline) < 1e-12
        l4_bound = (3/(p-1))**0.25*off_axis_mass
        assert sum(abs(value-baseline)**4 for value in masses[1:])**0.25 <= l4_bound+1e-12
        largest = sorted(masses[1:], reverse=True)
        for k in range(1, p):
            assert sum(largest[:k]) <= k*baseline+k**0.75*l4_bound+1e-12
        signed_off_diagonal = sum(mass*roots[2*q % p] for q, mass in enumerate(masses))
        direct = sum(weights[h]*u[x]*u[(x+h) % p]*u[(x+2*h) % p]*u[(x+3*h) % p]
                     for h in inverses for x in range(p))/p**2
        assert abs(direct-signed_off_diagonal) < 1e-12

        full_baseline = baseline+weights[0]*axis_correlations[0]/p**2
        for leading in (1, 2):
            graph_mass = sum(weights[h]*power[h][(leading*h*h+3*h-1) % p] for h in range(p))/p
            assert abs(graph_mass-full_baseline) <= off_axis_mass/p**0.5+1e-12
        check_graph_energy(p, roots, weights, power, norm_sq)
    print(f'{points_checked} derivative powers checked against their two-dimensional Fourier transform; '
          'reciprocal fourth moments, angular mass, graph bounds and additive energies checked at three primes.')


def main():
    evaluated = deficits = tip_laws = 0
    for p in (7, 11):
        for host in [list(range(p)), [x for x in range(p-1) if x*x % p < p-2]]:
            configurations = edges(p, host, p//2-1)
            for mask in range(1, 1 << len(host)):
                active = {x for i, x in enumerate(host) if mask >> i & 1}
                if any(all(v in active for v in slots) for slots,_ in configurations):
                    continue
                weights = dict.fromkeys(host, 0)
                for slots, weight in configurations:
                    holes = [v for v in slots if v not in active]
                    if len(holes) == 1:
                        weights[holes[0]] += weight
                mass = sum(weights.values())
                if not mass:
                    continue
                tips = {x: Fraction(w, mass) for x, w in weights.items()}
                assert all(tips[x] == 0 for x in active)
                # These partitions successively reveal two allowed polynomial intervals.
                label_list = [{x: 0 for x in host}, {x: x < p//2 for x in host},
                              {x: (x < p//2, x*x % p < p//2) for x in host},
                              {x: x for x in host}]
                total = None
                last_collision = 1
                for labels in label_list:
                    collision, error, tau = statistics(host, active, tips, labels)
                    if total is None:
                        total = collision + error
                    assert total == collision + error and collision >= last_collision
                    last_collision = collision
                    evaluated += 1
                    deficits += tau < 1
                tip_laws += 1
    assert tip_laws and deficits > tip_laws
    print(f'{evaluated} exact partition checks on {tip_laws} nonzero Boolean tip laws; {deficits} deficit cases.')
    derivative_lines()
    angular_derivative_mass()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
