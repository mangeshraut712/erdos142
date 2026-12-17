"""Exact rank-mixture, conditional deficit and projected mask comparisons."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
import json


def mixture(parts,out):
    p=sorted(parts,reverse=True)+[0]
    weights=[i*(p[i-1]-p[i]) for i in range(1,len(p))]
    assert min(weights)>=0 and sum(weights)==sum(parts)
    assert [sum(F(weights[j],j+1) for j in range(i,len(parts))) for i in range(len(parts))]==p[:-1]
    # E log(T/J) <= E log(T/I) after clearing denominators and exponentiating.
    assert prod(j**v for j,v in enumerate(weights,1))>=prod(i**u for i,u in enumerate(p[:-1],1))
    out['ordered_mixtures']+=1


def lift(out):
    C=(0,1,3,4)
    rng=Random(142929)
    for a,b in [(1,0),(0,2),(1,1),(3,1),(2,-1),(2,3)]:
        fiber=defaultdict(list)
        for x,y in product(C,repeat=2):fiber[a*x+b*y].append((x,y))
        den=len(C)**2
        for _ in range(15):
            # Repeated weights model uniform conditional choice of representations.
            scales={s:rng.randrange(6)+1 for s in fiber}
            counts={s:len(items)*scales[s] for s,items in fiber.items()}
            M=sum(counts.values())
            forward=prod(F(den*counts[s],M*len(items))**counts[s] for s,items in fiber.items())
            backward=prod(F(den*scales[s],M)**scales[s] for s,items in fiber.items() for _ in items)
            assert forward==backward
            # Project first to y and then condition on it to audit the chain rule.
            projected=Counter()
            for x,y in product(C,repeat=2):projected[y]+=scales[a*x+b*y]
            first=prod(F(len(C)*w,M)**w for w in projected.values())
            second=prod(F(len(C)*scales[a*x+b*y],projected[y])**scales[a*x+b*y]
                        for x,y in product(C,repeat=2))
            assert backward==first*second and min(first,second)>=1
            out['conditional_deficit_chains']+=1


def masks(out):
    rng=Random(142330)
    for n in [4,8,16]:
        for p in [2,4,8]:
            for _ in range(12):
                # Walsh group: expected list length m need not be integral.
                m=F(p+1,2)
                heights=[x.bit_count()%2 for x in range(n)]
                words=Counter()
                for i in range(n):
                    for _ in range(rng.randrange(p+2)):
                        z=i+n*(heights[i]+2*rng.randrange(p))
                        words[z]+=1
                points={i+n*(heights[i]+2*v) for i in range(n) for v in range(p)}
                assert set(words)<=points
                if not words:continue
                f={z:rng.randrange(words[z]+1) for z in words}
                M=2*n*p
                signs=lambda x,j:(-1)**((x&j).bit_count())
                spec=[sum(w*signs(x,j) for x,w in f.items())/(m*n) for j in range(M)]
                alpha=sum(f.values())/(m*n)
                Lambda=M*max(words.values())/(m*n)
                assert sum(a*a for a in spec)<=alpha*Lambda
                assert sum(a**4 for a in spec)<=alpha**3*Lambda
                out['variable_mass_parseval']+=1


def main():
    out=Counter()
    for n in range(1,7):
        for p in product(range(1,5),repeat=n):mixture(p,out)
    lift(out);masks(out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__=='__main__':main()

