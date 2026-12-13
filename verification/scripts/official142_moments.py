"""Finite checks for the weighted moments, pair selection and shifts in (U11)."""

from itertools import product
import json

import numpy as np

from official142_batch import fourier, interval_mask
from official142_bohr import conv


def correlate(f, g):
    return np.array([np.mean(f * np.roll(g, -h)) for h in range(len(f))])


def moment_checks(modulus):
    sites = np.arange(modulus)
    parent = interval_mask(modulus, 4)
    beta = parent.mean()
    v = interval_mask(modulus, 1)
    kernel = correlate(v / v.mean(), v / v.mean())
    inverse_two = pow(2, -1, modulus)
    count = 0
    for mask in range(1, 1 << 5):
        occupied = np.isin(sites, [i for i in range(5) if mask & (1 << i)]).astype(float)
        for center in (0, 1, 3):
            f = parent * occupied[(center + sites) % modulus]
            g = parent * occupied[(center + inverse_two * sites) % modulus]
            f0 = f - f.mean() / beta * parent
            g0 = g - g.mean() / beta * parent
            mixed = correlate(f0, g0)
            ff = correlate(f0, f0)
            gg = correlate(g0, g0)
            assert np.max(np.abs(fourier(ff) - np.abs(fourier(f0)) ** 2)) < 1e-12
            for p in (2, 4, 6):
                left = np.mean(kernel * mixed ** p) ** 2
                right = np.mean(kernel * ff ** p) * np.mean(kernel * gg ** p)
                assert left <= right + 1e-15
            for self_corr in (ff, gg):
                for degree in (1, 3, 5):
                    assert np.mean(kernel * self_corr ** degree) >= -1e-15
            count += 1
    return count


def pair_selection(modulus, degree):
    sites = np.arange(modulus)
    parent = interval_mask(modulus, 3)
    v = interval_mask(modulus, 1)
    possible = np.flatnonzero(v)
    plus = np.flatnonzero(conv(parent, v) > 1e-10)
    beta_plus = len(plus) / modulus
    kernel = correlate(v / v.mean(), v / v.mean())
    comparisons = 0
    for mask in (7, 11, 15, 19, 21):
        phi = parent * np.isin(sites, [j - 1 if j else modulus - 1
                                      for j in range(5) if mask & (1 << j)] + [0])
        auto = correlate(phi, phi)
        threshold = (auto.max() + np.mean(kernel * auto)) / 2
        selected_differences = auto >= threshold
        total_pairs = 0
        good_pairs = 0
        weighted_pairs = 0.0
        for samples in product(plus, repeat=degree):
            survivors = [v0 for v0 in possible if all(phi[(s + v0) % modulus] for s in samples)]
            total_pairs += len(survivors) ** 2
            weighted_pairs += sum(auto[(x-y) % modulus] for x in survivors for y in survivors)
            good_pairs += sum(selected_differences[(x - y) % modulus] for x in survivors for y in survivors)
        divisor = len(plus) ** degree * len(possible) ** 2
        predicted = kernel * (auto / beta_plus) ** degree
        assert abs(total_pairs / divisor - np.mean(predicted)) < 1e-12
        assert abs(good_pairs / divisor - np.mean(predicted * selected_differences)) < 1e-12
        assert abs(weighted_pairs / total_pairs - np.mean(predicted * auto) / np.mean(predicted)) < 1e-12
        comparisons += 3
    return comparisons


def shift_checks(modulus):
    sites = np.arange(modulus)
    region = interval_mask(modulus, 6).astype(bool)
    y_set = np.array([0, 1, modulus - 1])
    mu_y = np.isin(sites, y_set) / (len(y_set) / modulus)
    tested_shifts = np.array([0, 1])
    mu_t = np.isin(sites, tested_shifts) / (len(tested_shifts) / modulus)
    h_kernel = correlate(mu_t, mu_t)
    smooth = interval_mask(modulus, 1)
    smooth /= smooth.mean()
    power = 3
    h_power = h_kernel.copy()
    for _ in range(power - 1):
        h_power = conv(h_power, h_kernel)
    count = 0
    for selected in ([0, 1, 3, 5], [0, 3, 6, 8], [1, 2, 3, 4, 5]):
        indicator = np.isin(sites, selected).astype(float)
        f = conv(mu_y, indicator)
        localized = f * region
        for j in (-1, 0, 1):
            sample = (y_set + j) % modulus
            assert np.max(np.abs(conv(f, h_power)[sample] - conv(localized, h_power)[sample])) < 1e-11
            # Two tuples obtained from a common tuple by subtracting t or u.
            original = np.array([1, 3, 4])
            for t, u in product(tested_shifts, repeat=2):
                first = indicator[(sites[:, None] - (original - t)) % modulus].mean(axis=1)
                second = indicator[(sites[:, None] - (original - u)) % modulus].mean(axis=1)
                assert np.max(np.abs(first - second[(sites + t - u) % modulus])) < 1e-12
        difference = conv(conv(localized, h_power), smooth) - conv(localized, h_power)
        spec = np.abs(fourier(mu_t)) >= 0.5
        max_phase = np.max(np.abs(1 - fourier(smooth)[spec]))
        bound = (max_phase + 2 * 4 ** (-power)) * np.sqrt(region.sum() / len(y_set))
        assert abs(np.mean(difference[y_set])) <= bound + 1e-11
        count += 1
    return count


def boundary_checks(modulus):
    sites = np.arange(modulus)
    parent = interval_mask(modulus, 5)
    small = interval_mask(modulus, 1)
    mu_small = small / small.mean()
    strip = parent - interval_mask(modulus, 3)
    expanded = conv(strip, small) > 1e-10
    assert np.all(~expanded | ((interval_mask(modulus, 6) - interval_mask(modulus, 2)) > 0))
    count = 0
    for mask in range(1, 1 << 6):
        occupied = np.isin(sites, [(i - 3) % modulus for i in range(6)
                                 if mask & (1 << i)]).astype(float)
        for inv in (1, pow(2, -1, modulus)):
            fiber = occupied[(inv * sites) % modulus]
            cap = np.max(conv(fiber, mu_small))
            assert np.mean(strip * fiber) <= cap * expanded.mean() + 1e-12
            for h in (-2, -1, 1, 2):
                lost = parent * (1 - np.roll(parent, h))
                assert np.all(lost <= strip)
                assert np.mean(lost * fiber) <= cap * expanded.mean() + 1e-12
            count += 1
    return count


def positive_energy(modulus):
    sites = np.arange(modulus)
    count = 0
    for t_set in ([0, 1], [1, 3, 4], [2, 5, 7, 9]):
        mu_t = np.isin(sites, t_set) / (len(t_set) / modulus)
        h = correlate(mu_t, mu_t)
        t_hat = np.abs(fourier(mu_t))
        large = t_hat >= 0.5
        for y_set in ([0, 2, 3], [1, 4, 7, 8]):
            mu_y = np.isin(sites, y_set) / (len(y_set) / modulus)
            y_difference = correlate(mu_y, mu_y)
            for anchor in (0, 2, 4):
                phi = np.isin(sites, [(anchor + s) % modulus for s in (0, 1, 3, 7)]).astype(float)
                auto = correlate(phi, phi)
                energy = np.abs(fourier(phi) * fourier(mu_y)) ** 2
                physical = y_difference.copy()
                for m in (1, 2, 3, 4):
                    physical = conv(physical, h)
                    terms = energy * t_hat ** (2 * m)
                    b_m = np.mean(auto * physical)
                    assert abs(b_m - terms.sum()) < 1e-12
                    assert terms[~large].sum() <= 4 ** (-m) * energy.sum() + 1e-12
                    assert energy.sum() <= phi.mean() + 1e-12
                    for radius in (0, 1):
                        j = interval_mask(modulus, radius)
                        j /= j.mean()
                        j_energy = np.abs(fourier(j)) ** 2
                        mean_on_j = np.mean(auto * conv(physical, correlate(j, j)))
                        assert abs(mean_on_j - np.dot(terms, j_energy)) < 1e-12
                        assert mean_on_j >= j_energy[large].min() * (b_m - 4 ** (-m) * energy.sum()) - 1e-12
                        assert mean_on_j <= np.max(conv(phi, j)) * phi.mean() + 1e-12
                        count += 1
    return count


def adaptive_orders():
    """Check tilted lower tails and means at an order with stable adjacent slopes."""
    checked = 0
    width = 10000
    for loss in (2., 4., 8., 16., 32., 64.):
        first = int(32000*loss) + 2
        js = np.arange(int(np.ceil(loss+2)) + 2)
        orders = first + width*js
        for peak_fraction in (0.25, 0.5, 0.9):
            peak = loss * peak_fraction
            for crossing in (0.8, 1.2, 1.6, 2.2):
                # The rare atom has mass exp(-cost) and can dominate high moments.
                cost = first * crossing * (peak-0.1)
                log_mass = np.array([np.log1p(-np.exp(-cost)), -cost])
                log_values = np.array([0.1, peak])
                log_moments = np.logaddexp(log_mass[0]+orders*log_values[0],
                                            log_mass[1]+orders*log_values[1])
                slopes = np.diff(log_moments)/width
                assert np.min(slopes) > np.log(1.06)
                assert np.max(slopes) <= loss+1e-8
                chosen = np.flatnonzero(np.diff(slopes) <= 1)[0]
                q = orders[chosen+1]
                slope = slopes[chosen]
                log_tilt = q*log_values+log_mass-log_moments[chosen+1]
                tail = np.exp(log_tilt[log_values < slope-np.log(1.005)]).sum()
                assert tail <= 1.005**(-width) * 1.000001
                mean = np.exp(log_tilt+log_values).sum()
                assert mean <= np.exp(slope+1+1e-8)
                assert 4*np.exp(1)*4.**(-20) < 0.001
                checked += 1
    return checked


def mixed_deficit_checks():
    """Check the exact correlations in the weighted moment-order example."""
    checked = 0
    for p in (7, 11, 19, 23, 43, 47, 59):
        squares = {x*x % p for x in range(p)}
        signs = [1 if x in squares else -1 for x in range(p)]
        plus = [1+s for s in signs]
        minus = [1-s for s in signs]
        assert sum(signs) == 1
        for h in range(p):
            cc = sum(signs[x]*signs[(x+h) % p] for x in range(p))
            assert cc == (p if h == 0 else -1)
            assert sum(plus[x]*minus[(x+h) % p] for x in range(p)) == p-cc
            for weights, offset in ((plus, 2), (minus, -2)):
                raw = sum(weights[x]*weights[(x+h) % p] for x in range(p))
                assert raw == p+offset+cc
                assert p*raw <= 3*sum(weights)**2
            checked += 1
    return checked


if __name__ == "__main__":
    moduli = (15, 21, 23)
    print(json.dumps({
        "adaptive_order_instances": adaptive_orders(),
        "exact_mixed_deficit_shifts": mixed_deficit_checks(),
        "weighted_moment_instances": sum(moment_checks(n) for n in moduli),
        "exact_sifting_expectations": sum(pair_selection(n, q) for n in moduli for q in (2, 3)),
        "localized_shift_and_tail_instances": sum(shift_checks(n) for n in moduli),
        "occupied_boundary_instances": sum(boundary_checks(n) for n in moduli),
        "positive_energy_and_tail_instances": sum(positive_energy(n) for n in moduli),
    }))
