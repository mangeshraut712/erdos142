"""Boundary and support checks for §§3, 5, 6 and 9 of the torus papers.

Use the TeX tables directly, independently of the two volume programs.
The comparisons are exact. These tests do not establish the induction.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
UNIT = 10**6
GAP = F(1, 10**18)


def check_windows():
    # One lift. A translation by two modulo four gives the same lengths.
    def survivors(u):
        left = max(0, u - 1)
        return (max(0, min(1 - GAP, u) - left),
                max(0, u - max(1 + GAP, left)))

    choices = [F(".412"), 1 - GAP, 1, 1 + GAP, 2 - GAP, 2,
               2 + GAP / 2, 2 + GAP, F("2.069")]
    for u in choices:
        c = min(2, u)
        expected = min(1, c) - max(0, c - 1), max(0, c - 1)
        actual = survivors(u)
        assert all(0 <= x - y <= GAP for x, y in zip(expected, actual))
        if u > 2:
            assert actual == (0, 1 - max(0, 2 + GAP - u))
            assert survivors(2)[1] < actual[1]
    assert survivors(2 + GAP / 2)[1] - survivors(2)[1] == GAP / 2


def check_switches(cut):
    # All low interpolation rectangles, with heights in millionths.
    b, m, p = cut
    assert p < 0 < m
    left = F(2000 - b - abs(p), m) - (F(".2424") + GAP) * 1000 / m
    assert left > F(".78" if b == 492 else ".828")
    active = strip = 0
    for v in range(-100, 100):
        start = (2000 - b) * 1000 - 10 * p * v
        for w in range(1000):
            h = start - m * w
            corners = h, h - m, h - 10 * p, h - 10 * p - m
            lo, hi = min(corners), max(corners)
            if lo < 242400 and hi >= 10:
                active += 1
                assert -2400 <= lo <= hi <= 244800
            if any(2400 < value < 240000 for value in corners):
                strip += 1
                assert 100 < lo <= hi < 242300
    assert active > strip > 0
    return active, strip


def rows(article, header):
    body = article.split(header, 1)[1].split(r'\end{array}', 1)[0]
    for line in body.splitlines():
        if re.match(r'^\s*\d+&', line):
            yield tuple(map(int, line.strip().split(r'\\')[0].rstrip('&').split('&')))


def heights(forms, vertices):
    return [max((a + b * r + c * t) / UNIT for a, b, c in forms)
            for r, t in vertices]


def check_support(env, triple):
    # Maximum over the knots controls interpolation in the path parameter.
    forms = []
    for line in rows(env, 'p&A&B&C&p&A&B&C'):
        assert len(line) in (4, 8)
        forms.extend(line[i+1:i+4] for i in range(0, len(line), 4))
    assert len(forms) == 31
    half, zero = F(1, 2), F(0)
    verts = [(zero, zero), (F(324, 1169), zero), (half, F(".2605")),
             (half, half), (zero, half)]
    expected = ['0.563995', '0.563995', '0.4249454115', '0.2709955', '0.2342965']
    assert heights(forms, verts) == list(map(F, expected))
    assert all(value in env for value in expected)
    assert max(map(F, expected)) < F(".564")
    assert F(".564") + F("1.414") * half - 1 < F(".564")
    paths = [line[2:] for line in rows(triple, r'\text{path}&10^6g')]
    assert len(paths) == 9
    assert max(heights(paths, product((zero, half), repeat=2))) == F(".7586575")
    assert '0.7586575' in triple and F(".7586575") < F(".78")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    env, triple = [(ROOT / (name + '.tex')).read_text()
                   for name in ('envelopes', 'triple_lift')]
    cuts = [list(rows(source, '&1000b&1000m&1000p')) for source in (env, triple)]
    assert cuts[0][0] == cuts[1][0] == (0, 492, 1497, -80)
    assert cuts[1][1] == (1, 560, 1411, -11)
    check_windows()
    check_support(env, triple)
    counts = [check_switches(line[1:]) for line in cuts[1][:2]]
    print("Window lengths and support ceilings passed. Active and strip rectangles", counts)
