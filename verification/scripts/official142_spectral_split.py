"""Finite checks for the variable-threshold positive spectral split (U24)."""

import json
from fractions import Fraction
from math import isqrt, log

import numpy as np


def split_bounds():
    # A nonnegative weighted spectral measure divided by b_* d^2 beta.
    # Exhaust the critical retained masses as exact fractions, independently
    # checking the two gains, including the transfer back to parent density.
    checked = 0
    for retained in range(992, 1011):
        for captured in range(retained + 1):
            high = Fraction(captured, 1000)
            residual = Fraction(retained - captured, 1000)
            factor = Fraction(99, 100) * Fraction(106, 100) * Fraction(999, 1000)
            if high >= Fraction(97, 100):
                assert factor * high >= Fraction(101, 100)
            else:
                assert residual >= Fraction(22, 1000)
                assert factor * residual * 1000 >= 2
            checked += 1
    return checked


def fourier(values):
    return np.fft.fft(values) / len(values)


def positive_sum_cases():
    # A subgroup supplies the first numerical case, and a quadratic-residue
    # spectrum supplies the other. These check the positive-sum deduction;
    # AP-freeness and the preceding sifting mechanism are separately needed
    # to infer the hypotheses in an application.
    p = 20011
    assert p % 4 == 3 and all(p % j for j in range(2, isqrt(p) + 1))
    residues = np.zeros(p)
    squares = np.arange(1, (p+1)//2, dtype=np.int64) ** 2 % p
    residues[squares] = 1
    delta = np.zeros(p)
    delta[0] = 1
    sub = (np.arange(45) % 3 == 0).astype(float)
    for phi, y, t, height, expect_cheap in [
        (sub, sub, sub, 3, True),
        (delta, residues, delta, 2, False),
    ]:
        d = phi.mean()
        theta2 = 1/(1000*log(4/d))
        fy2 = abs(fourier(y / y.mean()))**2
        ft2 = abs(fourier(t / t.mean()))**2
        energy = abs(fourier(phi))**2
        weight = energy * fy2 * ft2**20
        large_t = ft2 >= .25-1e-12
        large_y = fy2 >= theta2
        assert weight[large_t].sum() >= .992 * height * d**2
        common = large_t & large_y
        cheap = weight[common].sum() >= .97 * height * d**2
        assert bool(cheap) == expect_cheap
        if cheap:
            assert energy[large_y].sum() >= .97 * height * d**2
        else:
            assert np.allclose(fy2[1:], (p+1)/(p-1)**2, rtol=1e-9, atol=1e-13)
            assert energy[large_t].sum() >= .022 * height * d**2 / theta2
        # T or Y are subgroups in the respective branch, so convolution
        # with the selected uniform kernel is a direct finite Parseval test.
        kernel = (y if cheap else t)
        smoothed = np.fft.ifft(np.fft.fft(phi) * fourier(kernel / kernel.mean())).real
        assert np.isclose(np.mean(smoothed**2), (energy*(fy2 if cheap else ft2)).sum())
        assert smoothed.max() >= (1.01 if cheap else 2*log(4/d))*d
    return 2


def riesz_checks():
    # Powers of three have no zero signed subsums in this group. A narrow
    # set at the origin has controlled bias on each chosen character.
    size = 2189
    x = np.arange(size)
    tested = 0
    for count in range(1, 6):
        frequencies = 3 ** np.arange(count)
        cosines = np.cos(2*np.pi*frequencies[:, None]*x/size)
        for theta in (.125, .25, .5):
            selected = cosines.min(axis=0) >= theta
            factor = np.prod(1+(theta/2)*cosines, axis=0)
            assert selected.any() and np.all(cosines[:, selected].mean(axis=1) >= theta)
            assert np.isclose(factor.mean(), 1)
            assert np.log(factor[selected].mean()) >= count*theta**2/4 - 1e-12
            assert np.exp(count*theta**2/4) <= 1/selected.mean()
            tested += 1
    return tested


if __name__ == "__main__":
    print(json.dumps({"rational_split_cases": split_bounds(),
                      "Fourier_alternatives": positive_sum_cases(),
                      "Riesz_product_checks": riesz_checks()}))
