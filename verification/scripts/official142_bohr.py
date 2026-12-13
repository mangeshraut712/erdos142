"""Finite checks for the localized three-term Fourier proof (U1)."""
import json
from fractions import Fraction

import numpy as np


def bohr(q, frequencies, width):
    return {x for x in range(q) if all(
        min(f*x % q, -f*x % q) <= width*q for f in frequencies
    )}


def regularity_checks():
    checks = 0
    eps = Fraction(1, 200)
    for q in (45, 75, 127, 301):
        for frequencies in ((1,), (2, 9), (3, 7, 11)):
            rho = Fraction(1, 8)
            lam = eps / (100 * len(frequencies))
            # Between consecutive critical widths all three sets stay fixed.
            breaks = {rho/2, rho}
            for x in range(q):
                w = Fraction(max(min(f*x % q, -f*x % q) for f in frequencies), q)
                for t in (w/(1+lam), w, w/(1-lam)):
                    if rho/2 < t < rho:
                        breaks.add(t)
            borders = sorted(breaks)
            for a, b in zip(borders, borders[1:]):
                t = (a+b)/2
                host = bohr(q, frequencies, t)
                shell = bohr(q, frequencies, (1+lam)*t) - bohr(q, frequencies, (1-lam)*t)
                if len(shell) <= eps*len(host):
                    break
            else:
                raise AssertionError("No regular width")
            assert len(host) >= q*(t/2)**len(frequencies)
            double = {2*x % q for x in host}
            inv_two = pow(2, -1, q)
            assert double == bohr(q, [f*inv_two % q for f in frequencies], t)
            for shift in bohr(q, frequencies, lam*t):
                translated = {(x+shift) % q for x in host}
                assert len(host ^ translated) <= 2*eps*len(host)
            checks += 1
    return checks


def conv(f, g):
    return np.fft.ifft(np.fft.fft(f) * np.fft.fft(g)).real / len(f)


def correlation_checks():
    q = 19
    inv_two = (q+1)//2
    sims = 0
    xs = np.arange(q)
    for mask in range(1, 1 << 8):
        points = [x for x in range(8) if mask & (1 << x)]
        if any(x+2*d in points and x+d in points for x in points for d in range(1, 8)):
            continue
        occupied = np.isin(xs, points).astype(float)
        for width in (1, 2):
            v = np.minimum(xs, q-xs) <= width
            mu = v / np.mean(v)
            kernel = conv(mu, mu)
            parent = np.minimum(xs, q-xs) <= 3*width
            for z in range(q):
                at_shift = occupied[(xs+z) % q]
                f = parent * at_shift
                g = parent * occupied[(z+inv_two*xs) % q]
                trilinear = np.array([np.mean(f*g[(xs+h) % q]) for h in xs])
                smoothed = np.mean(conv(f, mu)*conv(g, mu))
                assert abs(np.mean(kernel*trilinear)-smoothed) < 1e-12
                # Only the diagonal term s=h survives at an occupied endpoint z+h.
                assert np.max(np.abs(q*at_shift*trilinear - at_shift*f*g[2*xs % q])) < 1e-12
                assert np.mean(kernel*at_shift*trilinear) <= 1/q+1e-12
                centered = kernel*(at_shift-np.mean(kernel*at_shift))
                hat = np.fft.fft(centered)/q
                assert abs(hat[0]) < 1e-12
                assert abs(np.mean(centered*trilinear)) <= (
                    np.max(abs(hat))*np.sqrt(np.mean(f*f)*np.mean(g*g))+1e-12
                )
                sims += 1
    return sims


if __name__ == "__main__":
    print(json.dumps({"regularity_instances": regularity_checks(),
                      "local_fourier_instances": correlation_checks()}))
