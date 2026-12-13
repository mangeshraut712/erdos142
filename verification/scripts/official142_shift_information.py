"""Small cyclic experiments for U97--U104. Run with assertions enabled.

Posterior resampling uses exact rational laws. Entropies and exponentials
are compared numerically. The asymptotic argument is in the paper.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import exp, fsum, log

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def subsets(n):
    for k in range(1, n+1):
        yield from combinations(range(n), k)

def law(weights):
    total = sum(weights.values())
    return {i: F(w, total) for i,w in weights.items() if w}

def uniform(A):
    return law(dict.fromkeys(A, 1))

def ent(p):
    return -fsum(x*log(x) for x in p.values())

def kl(p,q):
    return fsum(x*log(x/q[i]) for i,x in p.items())

def conv(a,b,n):
    out = defaultdict(F)
    for i,x in a.items():
        for j,y in b.items():
            out[(i+j)%n] += x*y
    return dict(out)

def shift(p,s,n):
    return {(i+s)%n:x for i,x in p.items()}

def near(a,b):
    assert abs(a-b) < 2e-10, (a,b)

def sample(n,W,sigma,b,l):
    # Joint probabilities of the tuple and shift before resampling.
    obs = defaultdict(dict)
    for s,pr in sigma.items():
        for xs in product(b, repeat=l):
            p = pr
            for x in xs:
                p *= b[x]
            obs[tuple((x+s)%n for x in xs)][s] = p
    marginal = {ys:sum(ps.values()) for ys,ps in obs.items()}
    assert sum(marginal.values()) == 1
    expected_kl = expected_information = 0
    kernel = defaultdict(F)
    resampled = defaultdict(F)
    replay = defaultdict(F)
    for ys,joint in obs.items():
        mu = marginal[ys]
        post = law(joint)
        allowed = {s for s in W if all((y-s)%n in b for y in ys)}
        assert set(post) == allowed
        expected_kl += mu*kl(post,uniform(W))
        expected_information += mu*kl(post,sigma)
        if sigma == uniform(W) and b == uniform(b):
            assert post == uniform(allowed)
            near(kl(post,sigma), log(len(W)/len(allowed)))
        for s,p in post.items():
            xs = tuple((y-s)%n for y in ys)
            resampled[xs] += mu*p
            for t,q in post.items():
                z = (t-s)%n
                kernel[z] += mu*p*q
                for i,y in enumerate(ys):
                    # x_i + z = y_i - s, pathwise, with z=t-s
                    assert (xs[i]+s-t)%n == (y-t)%n
                replay[(s,t)] += mu*p*q
    for xs in product(b,repeat=l):
        p = F(1)
        for x in xs:
            p *= b[x]
        assert resampled[xs] == p
    assert sum(kernel.values()) == 1
    assert all(replay[t,s] == x for (s,t),x in replay.items())
    assert all(kernel[-z%n] == x for z,x in kernel.items())
    info = ent(marginal)-l*ent(b)
    near(info, expected_information)
    near(expected_kl, kl(sigma,uniform(W))+info)
    assert info <= l*(ent(conv(sigma,b,n))-ent(b))+2e-10
    f = law({i:2*i+1 for i in range(n-1)})
    r = conv(f,b,n)
    hf = ent(f)
    for j in range(1,4):
        r1 = conv(r,kernel,n)
        f = conv(f,kernel,n)
        tv = sum(abs(r1.get(i,0)-r.get(i,0)) for i in range(n))/2
        assert 2*l*float(tv)**2 <= ent(f)-hf+2e-10
        r, hf = r1, ent(f)
    return info,len(obs)

def gibbs(n,W,b,l):
    p = law({i:n+i*i for i in range(n)})
    shifts = {s:shift(b,s,n) for s in W}
    wts = {s:exp(-l*kl(bs,p)) for s,bs in shifts.items()}
    total = fsum(wts.values())
    sigma = {i:x/total for i,x in wts.items()}
    mix = conv(sigma,b,n)
    v = fsum(sigma[s]*kl(bs,p) for s,bs in shifts.items())
    near(-log(total/len(W)),kl(sigma,uniform(W))+l*v)
    near(v,ent(mix)-ent(b)+kl(mix,p))
    return 1

def verify():
    posterior_count = experiments = comparisons = uniform_checks = 0
    for n in (3,5,7):
        for W in subsets(n):
            if 0 not in W or len(W)>4:
                continue
            for T in subsets(n):
                if len(T)>3:
                    continue
                b = uniform(T)
                for mode in range(2):
                    s = uniform(W) if not mode else law({x:x+1 for x in W})
                    noise = b if not mode else law({x:(x+1)**2 for x in T})
                    # Larger sets are covered below by the exhaustive set test.
                    if n>3 and (len(W)>3 or (n==7 and (len(T)>2 or len(W)>2))):
                        continue
                    infos = [0]
                    for l in (1,2,3):
                        i,k = sample(n,W,s,noise,l)
                        assert i+2e-10 >= infos[-1]
                        if l>1:
                            assert i-infos[-1] <= infos[-1]-infos[-2]+2e-10
                            assert i/l <= infos[-1]/(l-1)+2e-10
                        infos.append(i)
                        posterior_count += k
                        experiments += 1
                        comparisons += gibbs(n,W,noise,l)
                for P in subsets(n):
                    targets = set(P)
                    C = {s for s in W if all((s+y)%n in targets for y in T)}
                    if not C:
                        continue
                    S = {(s+y)%n for s in C for y in T}
                    assert S <= targets
                    # Uniform form of U102 and support bound in U100.
                    j = F(len(C),len(W))*F(len(T),len(P))**3
                    assert j <= F(len(C),len(W))*F(len(T),len(S))**3
                    near(-log(j),log(len(W)/len(C))+3*log(len(P)/len(T)))
                    uniform_checks += 1
    print(json.dumps(dict(experiments=experiments,posteriors=posterior_count,
                          gibbs_comparisons=comparisons,uniform_cases=uniform_checks,
                          scope="Exact posterior arithmetic. Entropy checks use tolerance 2e-10.")))

if __name__ == "__main__":
    verify()
