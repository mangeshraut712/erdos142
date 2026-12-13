#!/usr/bin/env python3
"""Finite checks for relative chirp spectra and completion-tip resampling."""
from cmath import exp
from collections import Counter
from itertools import product
from math import ceil, log, pi, prod, sqrt
from random import Random


def signed_span(vectors, p):
    return {(sum(c*u for c, (u, _) in zip(word, vectors)) % p,
             sum(c*v for c, (_, v) in zip(word, vectors)) % p)
            for word in product((-1, 0, 1), repeat=len(vectors))}


def spectra_tests():
    p = 23
    frequencies = list(product(range(p), repeat=2))
    exp_table = [exp(-2j*pi*x/p) for x in range(p)]
    chars = {v: [exp_table[(v[0]*x*x+v[1]*x) % p] for x in range(p)] for v in frequencies}
    parent = [(1, 1), (0, 2)]
    host = {x for x in range(p) if (x*x+x) % p < 17 and 2*x % p < 19}
    head_checks = entropy_checks = factor_checks = 0
    rng = Random(28142)
    for trial in range(8):
        occ = {x for x in host if rng.randrange(3) == 0}
        if not occ or occ == host:
            continue
        weights = {x: rng.randint(1, 5) for x in host-occ}
        law = {x: y/sum(weights.values()) for x, y in weights.items()}
        a, w = len(occ)/len(host), len(host)/p
        collision = len(host) * sum(y*y for y in law.values())
        moment = {u: sum(y*chars[u][x] for x, y in law.items()) for u in frequencies}
        host_mean = {u: sum(chars[u][x] for x in host)/len(host) for u in frequencies}
        for t in (0.03, 0.18, 0.45):
            old = {((m+n*0) % p,(m+2*n) % p) for m,n in product(range(-1,2),repeat=2)}
            chosen = []
            spectrum = {u for u in frequencies if abs(moment[u])+1e-14 >= t}
            while True:
                span = signed_span(chosen,p)
                cover = {((h[0]+s[0]) % p,(h[1]+s[1]) % p) for h,s in product(old,span)}
                remaining = spectrum-cover
                if not remaining:
                    break
                chosen.append(min(remaining))
                assert not (signed_span(chosen,p)-{(0,0)}) & old
                words = list(product((-1,0,1),repeat=len(chosen)))
                assert sum(all(sum(z*v[j] for z,v in zip(word,chosen)) % p == 0
                               for j in range(2)) for word in words) == 1
                kappa = max(abs(host_mean[u]) for u in signed_span(chosen,p)-{(0,0)})
                lam = t/2
                factors = [prod(1+lam*(chars[u][x]*moment[u].conjugate()/abs(moment[u])).real
                                for u in chosen) for x in range(p)]
                mean_log = sum(y*log(factors[x]) for x,y in law.items())
                avg = sum(factors[x] for x in host)/len(host)
                assert len(chosen)*(lam*t-lam**2) <= mean_log+1e-11
                assert mean_log <= log(collision)+log(avg)+1e-11
                assert avg <= 1+kappa*((1+lam)**len(chosen)-1)+1e-11
                entropy_checks += 1
            for c in range(p):
                head = [(c,s) for s in range(p) if (c,s) in spectrum]
                tail = w*sum(abs(moment[c,s])**2 for s in range(p) if (c,s) not in spectrum)
                weight = w*sum(abs(moment[u]) for u in head)
                assert abs(tail+w*sum(abs(moment[u])**2 for u in head)-collision)<1e-10
                assert weight <= collision/t+1e-10
                h = [w*sum(moment[u]*chars[u][x].conjugate() for u in head) for x in range(p)]
                error = sum(abs(len(host)*law.get(x,0)-h[x])**2 for x in host)/len(host)
                assert error <= tail+1e-10
                centered = max((abs(sum(((x in occ)-a)*chars[u][x] for x in host)/len(host))
                                for u in head if u != (0,0)),default=0)
                assert weight*centered+sqrt(a*(1-a)*tail)+1e-10 >= a
                if tail <= a/16:
                    arcs = max(1,ceil(16*pi*(len(parent)+len(chosen))*weight/sqrt(a)))
                    phases = parent+chosen
                    cells = {}
                    for x in host:
                        key = tuple(((f*x*x+b*x)%p)*arcs//p for f,b in phases)
                        cells.setdefault(key,[]).append(x)
                    resampled = sum(sum(law.get(x,0) for x in cell)*len(set(cell)&occ)/len(cell)
                                    for cell in cells.values())
                    assert resampled <= a/2+1e-10
                    factor_checks += 1
                head_checks += 1
    return entropy_checks,head_checks,factor_checks


def fejer_tests():
    p = 29
    chars = [exp(2j*pi*x/p) for x in range(p)]
    checks = 0
    for width, B in product((7,16,22),(2,4,7)):
        kernel = [abs(sum(chars[(j*x)%p] for j in range(B)))**2/B for x in range(p)]
        assert abs(sum(kernel)/p-1)<1e-11
        inner = [sum(kernel[h]*int((x-h)%p<width) for h in range(p))/p for x in range(p)]
        assert all(-1e-12 <= q <= 1+1e-12 for q in inner)
        error = sum(abs(inner[x]-int(x<width)) for x in range(p))/p
        edge = sum(min(h,p-h)*kernel[h] for h in range(p))/(p*p)
        assert error <= 2*edge+1e-10
        for c,s in [(1,0),(1,2),(0,3)]:
            lifted = sum(abs(inner[(c*x*x+s*x)%p]-int((c*x*x+s*x)%p<width))
                         for x in range(p))/p
            assert lifted <= 2*error+1e-10
            checks += 1
    return checks


def curvature_energy_tests():
    checks = 0
    for p in (61, 101):
        roots = [exp(-2j*pi*x/p) for x in range(p)]
        for host in (range(p), range(3*p//4)):
            weights = [1 + roots[(5*x*x+2*x) % p].real for x in host]
            total = sum(weights)
            w = len(host)/p
            collision = len(host)*sum(weight**2 for weight in weights)/total**2
            moment = {
                (c,s): sum(weight*roots[(c*x*x+s*x) % p] for x,weight in zip(host,weights))/total
                for c,s in product(range(p), repeat=2)
            }
            for t in (0.35, 0.6):
                heads = [{s for s in range(p) if abs(moment[c,s]) >= t} for c in range(p)]
                energies = [w*sum(abs(moment[c,s])**2 for s in heads[c]) for c in range(p)]
                count = sum(map(len,heads))
                assert count <= 2*collision**2/(w**2*t**4) + 1e-10
                assert sum(energies) <= collision*(1+(count-1)/sqrt(p)) + 1e-10
                for c in range(1,p):
                    assert heads[-c] == {-s % p for s in heads[c]}
                    assert abs(energies[c]-energies[-c]) < 1e-10
                    tail = w*sum(abs(moment[c,s])**2 for s in range(p) if s not in heads[c])
                    assert tail >= collision*(1-len(heads[c])/sqrt(p))/2 - 1e-10
                    checks += 1
                if len(host) == p and t == 0.35:
                    # The full-field law has a singleton head in each conjugate basis.
                    assert heads[5] == {2} and heads[-5] == {p-2} and count == 3
                    assert sum(energies) > 0.8*collision
    return checks


def planted_test():
    p, radius = 251, 5
    centers = (3, 56, 143)
    occ = {t+j for t in centers for j in range(3)}
    assert len(occ)==3*len(centers)
    assert not any(all((x+j*h)%p in occ for j in range(4))
                   for x in occ for h in range(1,p))
    observed = Counter()
    for x in range(p):
        for h in range(-radius,radius+1):
            if h==0:
                continue
            row = [(x+j*h)%p for j in range(4)]
            missing = [v for v in row if v not in occ]
            if len(missing)==1:
                observed[missing[0]] += radius+1-abs(h)
    expected = Counter()
    for t in centers:
        for shift in (-1,3):
            expected[(t+shift)%p] += 2*radius
    assert observed == expected
    return sum(observed.values())//radius


if __name__=="__main__":
    entropy, tails, factors = spectra_tests()
    print(f"PASS {entropy} entropy-product checks, {tails} head/tail checks, "
          f"{factors} passing resampling cases, {fejer_tests()} Fejer lift checks, "
          f"{curvature_energy_tests()} opposite-curvature tail checks, "
          f"{planted_test()} planted seed completions at the stated finite test radius")
