"""Finite Fourier checks for the frequency selection proof in (U3)."""

import itertools
import json

import numpy as np

from official142_bohr import conv


def interval_mask(modulus, radius):
    sites = np.arange(modulus)
    return (np.minimum(sites, modulus - sites) <= radius).astype(float)


def fourier(values):
    return np.fft.fft(values) / len(values)


def sample_products(modulus, whole):
    sites = np.arange(modulus)
    depth = 3
    generators = [1, 2, 3, 5, modulus - 2]
    weights = np.array([1, 2, 3, 4, 5], dtype=float) / 15
    support = interval_mask(modulus, 3)
    fine = np.ones(modulus) if whole else interval_mask(modulus, 1)
    enlarged = np.ones(modulus) if whole else interval_mask(modulus, 3 + 2 * depth)
    mu_v, mu_q, mu_plus = [mask / mask.mean() for mask in (support, fine, enlarged)]
    kernel = conv(mu_v, mu_v)
    majorant = conv(mu_v, mu_plus)
    for _ in range(2 * depth):
        majorant = conv(majorant, mu_q)
    ratio = enlarged.sum() / support.sum()
    assert np.all(kernel <= ratio * majorant + 1e-11)
    base = set(np.flatnonzero(np.abs(fourier(mu_q)) >= 0.5 - 1e-12))
    outside = sorted(set(sites) - base)
    assert np.all(np.abs(fourier(majorant)[outside]) <= 2 ** (-2 * depth) + 1e-12)

    indicator = np.isin(sites, [0, 2, 3, 7, 10, 12]).astype(float)
    b = np.mean(kernel * indicator)
    occupied_hat = fourier(kernel * indicator)[generators]
    kernel_hat = fourier(kernel)[generators]
    eta = min(1, np.dot(weights, np.abs(occupied_hat - b * kernel_hat)) / b)
    if np.dot(weights, np.abs(occupied_hat)) / b >= eta / 2:
        density, spectrum = kernel * indicator, occupied_hat
    else:
        density, spectrum = kernel, kernel_hat
    phases = np.exp(1j * np.angle(spectrum))
    characters = np.exp(2j * np.pi * np.outer(generators, sites) / modulus)
    factors = 1 + (phases[:, None] * characters).real
    expectation = 0
    discarded_weight = 0
    largest_dependent_probability = 0
    count = 0
    for sample in itertools.product(range(len(generators)), repeat=depth):
        span = {0}
        retained = []
        discarded = 0
        for position in sample:
            covered = {(a + h) % modulus for a in span for h in base}
            probability = sum(p for p, g in zip(weights, generators) if g in covered)
            largest_dependent_probability = max(largest_dependent_probability, probability)
            frequency = generators[position]
            if frequency in covered:
                discarded += 1
            else:
                retained.append(position)
                span |= {(s + shift) % modulus for s in span for shift in (frequency, -frequency)}
        kept_product = factors[retained].prod(axis=0)
        product = factors[list(sample)].prod(axis=0)
        assert np.mean(majorant * kept_product) <= 1 + 2 ** (-depth) + 1e-11
        assert np.all(product <= 2 ** discarded * kept_product + 1e-11)
        probability = np.prod(weights[list(sample)])
        discarded_weight += probability * 2 ** discarded
        expectation += probability * np.mean(kernel * product)
        count += 1
    jensen_value = np.mean(density * (weights @ factors) ** depth)
    assert expectation + 1e-11 >= jensen_value >= b * (1 + eta / 2) ** depth - 1e-11
    assert discarded_weight <= (1 + largest_dependent_probability) ** depth + 1e-11
    assert expectation <= ratio * (1 + 2 ** (-depth)) * discarded_weight + 1e-11
    return count


def energy_checks(modulus):
    sites = np.arange(modulus)
    parent = interval_mask(modulus, 6)
    beta = parent.mean()
    v = interval_mask(modulus, 2)
    kernel = conv(v / v.mean(), v / v.mean())
    kernel_hat = fourier(kernel).real
    parent_hat = fourier(parent)
    boundary = np.array([np.mean((np.roll(parent, h) - parent) ** 2) for h in sites])
    spectral_boundary = 2 * np.sum((1 - kernel_hat) * np.abs(parent_hat) ** 2)
    assert abs(np.mean(kernel * boundary) - spectral_boundary) < 1e-11
    smooth = interval_mask(modulus, 1)
    mu_j = smooth / smooth.mean()
    rho = conv(parent, mu_j)
    volume = np.mean(rho > 1e-10)
    epsilon = volume / beta - 1
    inverse_two = pow(2, -1, modulus)
    count = 0
    for mask in range(1, 1 << 5):
        occupied = np.isin(sites, [i for i in range(5) if mask & (1 << i)]).astype(float)
        for center in range(7):
            local = occupied[(sites + center) % modulus]
            b = np.mean(kernel * local)
            if b < 1e-10:
                continue
            f = parent * local
            g = parent * occupied[(center + inverse_two * sites) % modulus]
            u_hat = fourier(kernel * (local - b))
            assert np.all(np.abs(u_hat) ** 2 <= 2 * b * (1 - b) * (1 - kernel_hat) + 1e-11)
            cutoff = occupied.mean() / 8
            shell = np.abs(u_hat) >= b * cutoff
            leakage = np.sum(np.abs(parent_hat[shell]) ** 2)
            assert leakage <= spectral_boundary / (b * cutoff ** 2) + 1e-10
            pair_weights = np.abs(fourier(f)[shell] * fourier(g)[shell])
            total = np.sum(pair_weights)
            moment = np.dot(pair_weights, np.abs(u_hat[shell]))
            if total > 1e-10:
                eta = min(1, moment / (b * total))
                assert eta >= cutoff - 1e-11 and eta * total >= moment / (2 * b) - 1e-11
            for fiber in (f, g):
                x = fiber.mean() / beta
                p = conv(fiber, mu_j)
                upper = p.max()
                variance = np.mean((p - x * rho) ** 2)
                assert variance <= (2 * x * (upper - x) + 4 * epsilon * x * x) * beta + 1e-11
                assert abs(variance - np.sum(np.abs(fourier(fiber - x * parent) * fourier(mu_j)) ** 2)) < 1e-11
            count += 1
    return count


if __name__ == "__main__":
    moduli = (23, 27, 35)
    print(json.dumps({
        "ordered_weighted_character_samples": sum(
            sample_products(n, whole) for n in moduli for whole in (True, False)),
        "local_frequency_and_variance_instances": sum(energy_checks(n) for n in moduli),
    }))
