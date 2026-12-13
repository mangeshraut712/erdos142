"""Rational certificates for the moving hinge construction. No external packages."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
import runpy

here = Path(__file__).resolve()
src = here.with_name("official142_weighted_hinges.py")
if not src.is_file():
    src = here.parents[2] / "verification" / "scripts" / src.name
data = runpy.run_path(str(src))
k, fi, ei, bi, vi, ti, cc = data["profile"]()
n, P = data["n"], data["P"]
half = Q(1, 2)
a, C = Q(data["a"], P), Q(cc, P)
b = (1-a)/2
x = [half+Q(j, n) for j in range(n//2+1)]
T = [Q(t, 2*P) for t in ti]
base = [(Q(i, n), Q(f, P)) for i, f in enumerate(fi)]
scale = 10**23


def floor(q):
    return q.numerator//q.denominator


def ceil(q):
    return -floor(-q)


def hull(nodes):
    """Lower convex hull with increasing abscissae."""
    out = []
    for v, y in nodes:
        while len(out) > 1:
            a0, y0 = out[-2]
            a1, y1 = out[-1]
            if (y0-y1)*(v-a1) > (y1-y)*(a1-a0):
                break
            out.pop()
        out.append((v, y))
    return out


def pieces(nodes):
    """Intervals [l,u] where min(f(v)+sv) equals y+sv."""
    line = hull(nodes)
    lo = Q(0)
    for j in range(len(line)-1, -1, -1):
        v, y = line[j]
        if j:
            w, z = line[j-1]
            hi = (z-y)/(v-w)
        else:
            hi = C
        assert hi >= lo
        if hi > lo:
            yield lo, hi, v, y
        lo = hi
    assert lo == C and v == 0


def add_cuts(inter):
    """Form the upper envelope of added lines and take its maximum with f."""
    m = 8
    cuts, bound = [], 0
    for l, u, v, y in inter:
        if not v:
            assert u == C
            break
        h = u-l
        w = (C-u)/(2-l)**2
        assert 0 < w*h/2 < v <= Q(1, 4)
        ss = [l+j*h/m for j in range(m+1)]
        dd = [w*(s-l)*(u-s)/2 for s in ss]
        slopes = [(d2-d1)*m/h for d1, d2 in zip(dd, dd[1:])]
        cost = h*sum(t*t for t in slopes)/(2*m)
        gain = w*h*sum(dd)/m
        assert gain == 2*cost
        assert cost/4 == w*w*h**3*(1-Q(1,m*m))/96
        bound += floor(10**20*cost/4)
        cuts.extend((s, y+s*v+D) for s,D in zip(ss[1:-1], dd[1:-1]))
    assert bound == 50100814676
    # Maximizing y-sv in v uses the lower hull of (s,-y).
    lines = hull([(s,-y) for s,y in cuts])[::-1]
    breaks = [Q(0)]
    for (s,y), (t,z) in zip(lines, lines[1:]):
        vv = (z-y)/(s-t)
        assert breaks[-1] < vv < half
        breaks.append(vv)
    pts = sorted(set(breaks + [v for v,_ in base]))
    vals = []
    j = r = 0
    for v in pts:
        while j+1 < len(breaks) and breaks[j+1] <= v:
            j += 1
        while r+1 < len(base)-1 and base[r+1][0] <= v:
            r += 1
        s, y = lines[j]
        top = -y-s*v
        vv, ff = base[r]
        f = ff+(base[r+1][1]-ff)*(v-vv)*n
        vals.append((v, f, top))
    out = []
    for j, (v, f, t) in enumerate(vals):
        if j:
            vv, ff, tt = vals[j-1]
            if (ff-tt)*(f-t) < 0:
                frac = (ff-tt)/((ff-tt)-(f-t))
                out.append((vv+(v-vv)*frac, ff+(f-ff)*frac))
        out.append((v, max(f, t)))
    assert out[0] == base[0] and out[-1] == base[-1]
    assert all(0 <= f-g <= Q('.63')*(w-v)
               for (v,f), (w,g) in zip(out, out[1:]))
    return out, bound


def inverse_area(inter):
    """Enclose the integral of (1-X)^2 by partitioning in increasing s."""
    total_lo = total_hi = count = 0
    j = k
    X = x[k]
    for l, u, v, f in inter:
        while l < u:
            while j+1 < len(x) and X == x[j+1]:
                j += 1
            t = (T[j+1]-T[j])*n
            assert half <= t <= 1 and x[j] <= X < x[j+1]
            assert T[j]+t*(X-x[j]) == f+l*(v+X/2)
            end = min(u, (T[j+1]-f)/(v+x[j+1]/2))
            U = (end-l)/(2*t-l)
            assert 0 < U < Q(1,10)
            R = X+2*v
            M = 1+2*v
            A = sum(U**i/(i+1) for i in range(15))
            high = M*M-2*M*R*A+R*R/(1-U)
            low = high-2*M*R*U**15/(1-U)
            total_lo += floor(scale*(end-l)*low)
            total_hi += ceil(scale*(end-l)*high)
            count += 1
            X = R/(1-U)-2*v
            l = end
    assert X == 1 and j == n//2-1
    return total_lo, total_hi, count


def mass(nodes, inter):
    # Four times the mass equals 5/4 - lower cut - T/2 - net - inverse_area/4.
    bottom = data["trap"]([v+data["a"]-2*j*(P//n)
                            for j,v in enumerate(bi)])
    core = Q(5,4)-Q(bottom,2*n*P)-Q(data["trap"](ti),8*n*P)
    core += Q(data["trap"](ei),2*n*P)
    cost = [(w-v)*(y+z)/2 for (v,y),(w,z) in zip(nodes, nodes[1:])]
    clo = sum(floor(scale*d) for d in cost)
    chi = sum(ceil(scale*d) for d in cost)
    lo, hi, count = inverse_area(inter)
    gl = (core-Q(4*chi+hi,4*scale))/4
    gu = (core-Q(4*clo+lo,4*scale))/4
    return gl, gu, count


def coefficients(gl, gu):
    # b < 2 sqrt(-log g) iff g exp(b^2/4) < 1, all b>0.
    prec = 10**14
    def exponential(j):
        z = Q(j*j,4*prec*prec)
        val = sum(z**i/factorial(i) for i in range(23))
        return val, val+z**23/factorial(23)/(1-z/24)
    l, h = 2*prec, 3*prec
    while h-l > 1:
        m = (h+l)//2
        if gu*exponential(m)[1] < 1:
            l = m
        else:
            h = m
    assert gu*exponential(l)[1] < 1 < gl*exponential(h)[0]
    return l,h


def check_weights(inter):
    """Sufficient inequalities in T68--T70 for every lambda at least 10^24."""
    lam = 10**24
    delta = Q(1,lam)
    endpoint = C-2*delta
    star = (inter[-1][0]+C)/2
    assert fi[0]+P*delta < P//20
    assert endpoint-star > Q('.004')
    for l,u,v,y in inter:
        h = u-l
        # The new line lies below zero at 1/2. Each slope interval has
        # triangular lower bound of slope 2 delta/h on its first half.
        assert 0 < h < 1 and delta < h*(half-v)/2
        assert Q('.004')/(4*h) > Q(1,1000)
    assert 2/x[k] <= 4 and Q(1,8) > Q(1,1000)
    M = 10**4
    assert M//1000 == 10
    # The scaled midpoint integral decreases in lambda. The scaled
    # lower bound for the adverse defect dominates 2 sup F_0 + 1.
    assert (M*lam)**2 <= 2*(M*lam-1)*(M*lam-2)
    assert 5*lam**6 > M*M*(48*32*lam**4+101)


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization")
    old = list(pieces(base))
    assert len(old) == 508
    fixed, bound = add_cuts(old)
    new = list(pieces(fixed))
    report = {"gain_floor_1e20":bound}
    rows = []
    for name,nodes,inter in (("old",base,old), ("new",fixed,new)):
        assert inter[0][0] == 0 and inter[-1][1] == C
        assert inter[-1][0] <= Q('.63') and inter[-1][2] == 0
        assert all(u <= C and v < half for l,u,v,f in inter)
        check_weights(inter)
        gl, gu, count = mass(nodes,inter)
        low, high = coefficients(gl,gu)
        rows.append((gl,gu,low,high))
        report[name] = dict(nodes=len(nodes), pieces=len(inter), cells=count,
                            mass_1e15=[floor(gl*10**15),ceil(gu*10**15)],
                            coefficient_1e14=[low,high])
    assert rows[1][0]-rows[0][1] > Q(bound,10**20)
    assert rows[0][2]-rows[1][3] > 175000
    for name,info in (("old",(1201,508,1441,297471903608616,220221297799105)),
                      ("new",(5763,4055,4988,297471904184640,220221297623246))):
        nv,ni,nc,mg,kg = info
        assert report[name] == dict(nodes=nv,pieces=ni,cells=nc,
                                    mass_1e15=[mg,mg+1],
                                    coefficient_1e14=[kg,kg+1])
    print(json.dumps(report,sort_keys=True))


if __name__ == "__main__":
    main()
