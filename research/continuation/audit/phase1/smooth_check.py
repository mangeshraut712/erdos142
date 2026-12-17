"""Finite certificates for the smooth-step grid argument. Python stdlib only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import hashlib, json


def check_sources():
    dec = Path(__file__).resolve().parents[4] / 'output' / 'erdos142_dec13'
    expected = dict(
        powers='a4686efc0fb0e57adb691b55c71c3dd449b4d68174adab96ab685371d44331ed',
        grid='a4a5944000bdab91eeaddf1b56fe0703b2cc347d6e0665d34a9bb0e6527b0707',
        concentration='9f0fc32daecc920ff15bb4e81f8173c72659c328f11c948902334778c3cd00e0',
    )
    for name, digest in expected.items():
        if dec.is_dir():
            data = (dec / (name + '.tex')).read_bytes()
            assert hashlib.sha256(data).hexdigest() == digest
    return expected


def nearest(x):
    return abs(x - round(x))


def phase_cases():
    counts = Counter()
    for den in range(1, 61):
        for num in range(-den, den + 1):
            u = F(num, den)
            for k in range(1, 9):
                x = nearest(u * k)
                for m in (1, 3, 5, 7, 9, 25):
                    y = nearest(u * m)
                    if x*m + k*y < 1:
                        if gcd(k, m) == 1:
                            assert nearest(u) * k == x
                            counts['coprime'] += 1
                        elif nearest(u)*k > x:
                            counts['noncoprime_failures'] += 1
                    elif x*m + k*y == 1 and gcd(k,m) == 1 and nearest(u)*k > x:
                        counts['threshold_failures'] += 1
    assert all(counts[i] for i in ('coprime','noncoprime_failures','threshold_failures'))
    return counts


def difference(x, y):
    return tuple(a-b for a,b in zip(x,y))


def dot(u, v):
    return sum(a*b for a,b in zip(u,v))


def cell_cases():
    counts = Counter()
    for p, k, radius, dim in ((3,2,9,3), (3,3,27,2), (5,2,25,2),
                              (7,2,49,2), (11,1,9,3)):
        # An exactly linear distinguished phase and an undistinguished phase
        # satisfying 2*xi = 3*chi modulo one. The latter needs its coarse arc.
        slope = (7, -11, 17)[:dim]
        coarse = (1,2,-1)[:dim]
        for case in range(4):
            den = (256, 1999, 8101, 10003)[case]
            cells = defaultdict(list)
            for v in product(range(radius), repeat=dim):
                x = F(dot(slope,v), den)
                y = (3*x + dot(coarse,v))/2
                key = ((x % radius)*32//1, (y % 1)*16//1)
                cells[key].append(v)
            counts['records'] += sum(map(len,cells.values()))
            for cell in cells.values():
                rp = set()
                # For every branch pick a reference vector independently.
                for j in range(k):
                    pj = p**j
                    reps = {}
                    digits = defaultdict(set)
                    for v in cell:
                        key = tuple(a % pj for a in v)
                        if key not in reps:
                            reps[key] = v
                        u = reps[key]
                        d = difference(v,u)
                        z = tuple(a//pj for a in d)
                        assert tuple(a*pj for a in z)==d
                        x = F(dot(slope,z),den)
                        y = (3*x + dot(coarse,z))/2
                        assert nearest(x) <= F(1,32*pj)
                        assert nearest(pj*y) <= F(1,16)
                        assert nearest(y) <= F(3,64*pj)
                        rp.add(tuple((a*4)%p for a in z))
                        digits[key].add(tuple((a//pj)%p for a in v))
                        counts['divided_points'] += 1
                        if j and any(z):
                            counts['nonzero_divisions'] += 1
                    assert max(map(len,digits.values())) <= len(rp)
                    counts['prefixes'] += len(reps)
                assert len(cell) <= len(rp)**k
                counts['cells'] += 1
            assert len(cells)*max(map(len,cells.values())) >= radius**dim
    assert counts['nonzero_divisions']
    return counts


def translations():
    counts = Counter()
    q = 9
    mods = (401, 409)
    box = list(product(range(-4,5),repeat=2))
    for p in (3,5,7,11,13):
        for coeff in ((1,7),(3,5),(4,-3)):
            residues = {}
            for x in box:
                if dot(coeff,x) % 5 in [0,1]:
                    residues.setdefault(tuple(a%p for a in x),x)
            for h in box:
                targets = [v for v in box if all(a%p==0 for a in difference(v,h))]
                sums = set(tuple((a+b)%mod for a,b,mod in zip(x,y,mods))
                           for x in targets for y in residues.values())
                assert len(sums)==len(targets)*len(residues)
                counts['classes'] += 1
                counts['sum_checks'] += len(sums)
    return counts


def egcd(a,b):
    if b==0:
        return abs(a), (-1 if a<0 else 1), 0
    r,x,y=egcd(b,a%b)
    return r,y,x-(a//b)*y


def bezout():
    counts = Counter()
    for q,n in ((5,4),(7,3),(13,2),(17,1)):
        for d in product(range(-q,q+1),repeat=n):
            if not any(d):
                continue
            b=gcd(*d)
            e=tuple(v//b for v in d)
            keep=next(j for j,u in enumerate(e) if u)
            u=[]
            r=0
            for v in e:
                r,x,y=egcd(r,v)
                u=[x*w for w in u]+[y]
            assert dot(u,e)==r==1
            u=[v%abs(e[keep]) for v in u]
            u[keep]=0
            adj=1-dot(u,e)
            assert adj%e[keep]==0
            u[keep]=adj//e[keep]
            assert dot(u,d)==b
            assert max(map(abs,u))<=1+n*q
            assert sum(abs(x) for x in u)*q <= n*q*(1+n*q)
            counts['vectors'] += 1
            if max(map(abs,u))>q:
                counts['above_q'] += 1
            if all(abs(v)!=b for v in d):
                counts['no_single_coordinate'] += 1
    return counts


def denominators():
    counts = Counter()
    for h in (2,3,5,7,11):
        for q in range(3,110,2):
            factors=[p for p in range(2,h+1) if all(p%d for d in range(2,p))]
            D=1
            for p in factors:
                s=1
                while s*p<=2*q:
                    s*=p
                D*=s
            assert D<=(2*q)**h
            for b in range(1,q+1):
                c=b
                for p in factors:
                    while c%p==0:
                        c//=p
                if c==1:
                    assert D%(2*b)==0
                    counts['admitted']+=1
                else:
                    assert D%b
                    counts['excluded']+=1
    return counts


def outer_gaps():
    z=F(1,10**9)
    gaps=dict(posterior=F(1,10)-206*z, stability=F(1,3)-200*z,
              disintegration=F(1,8)-50*z, overlap=F(1,10000)-28*z,
              motion=60-35-2*z)
    assert min(gaps.values())>0
    return {k:str(v) for k,v in gaps.items()}


if __name__=='__main__':
    print(json.dumps({f.__name__:f() for f in (check_sources,phase_cases,cell_cases,
        translations,bezout,denominators,outer_gaps)},indent=2,sort_keys=True))
