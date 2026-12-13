"""Independent rational checks for the analytic losses and displayed decimals.
Uses Python's arbitrary precision integers and fractions. No local search.
"""
from fractions import Fraction as F
from pathlib import Path
import json

def log_bounds(x, m=20):
    assert x > 1
    z = (x-1)/(x+1)
    s = 2*sum(z**(2*i+1)/(2*i+1) for i in range(m))
    return s, s+2*z**(2*m+1)/((2*m+1)*(1-z*z))

def root_check(t, lo, hi):
    assert F(lo)**2 < t[0] <= t[1] < F(hi)**2
    print(lo, "< coefficient <", hi)

def affine_checks():
    # Read directly from the row table, in millionths.
    paths = [
        [(0,307150,903015,-1725584), (403938,54471,356229,-306039),
         (500000,-25219,297046,-29318)],
        [(0,559996,-11000,-3146067), (500000,59996,-11000,-337079)],
        [(0,377613,648298,-1506755), (154806,272654,468104,-987946),
         (415202,96106,165002,-141755), (500000,18368,139481,83400)]]
    b,d,p = map(F, (".560", "1.411", ".011"))
    v,u = F(".678"),F("1.164")
    c, h = (1-v)/u, F(1,2)
    def V(r,t): return b+d*t-p*r
    def kink(k):
        r = (1-b-d*k)/(d*u-p)
        return r,k+u*r
    edge = [(h,F(".414")), (F(".558"),F(".408512")), (F(".642"),F(".425288")), (1,F(".842"))]
    assert all(t==v+u*r-1+z for (r,t),z in zip(edge,[F(".154"),F(".081"),0,0]))
    cap = [(0,0),(c,0),(h,v+u*h-1),(h,h),(0,h)]
    clean = [(0,v-h), (h,v-h+u*h), kink(v-h)]
    transfer = [(-1,0),(-v/u,0),(-1,1),(c,1),kink(v),(-1,(1-b-p)/d)]
    for i,rows in enumerate(paths):
        old = None
        for row in rows:
            g,A,B,C = (F(j,10**6) for j in row)
            def L(r,t):return A+B*r+C*t
            assert C<d and (i==2 or C<0)
            assert all(L(r,t)<=V(r,t)-1 for r,t in edge+[(0,h),(h,h),(0,F(".414"))])
            assert all(L(r,t)<=V(r,t)-g for r,t in cap)
            assert all(L(r,t)<=max(0,V(r,t)-1) for r,t in (clean if i<2 else transfer))
            if old:
                g0,A0,B0,C0=old
                for r in (0,h):
                    for t in (0,h):
                        assert -2 < (L(r,t)-A0-B0*r-C0*t)/(g-g0) < 5
            assert max(L(r,t) for r in (0,h) for t in (0,h))<F(".8")
            old=g,A,B,C
    # The optional fourth coordinate.
    A,B,C,D = map(F, (".09025",".5692",".29065","4.044"))
    assert all(A+B*r+C*t<=D*(V(r,t)-1) for r,t in edge)
    assert C<d*D
    s0=(1-b+p*h)/d
    assert A+B*h+C*s0<F(".467") and C/d-D < F("-3.8")
    assert F(".467") < F("3.8")/8 and s0+1/(8*d)<F(".414")
    assert F(".492")-F(".080")*s0>F(".4667")
    assert F(".492")-F(".080")*s0>A+B*h+C*s0
    assert F("1.497")>(C+F(".080"))/d
    # Mixed triples starting in Q.
    t0=(1-b-p*v/u)/(d-p/u)
    assert A+B*(t0-v)/u+C*t0<F("-.00009")
    assert (B/u+C)/(d-p/u)-D<-3
    # Mixed triples starting in Q'.
    a,br,ct=A-D*b,B+D*p,C-D*d
    assert (a,br,ct)==(F("-2.17439"),F(".613684"),F("-5.415434"))
    assert ct+br*d/F(".160") < 0 and d/F(".160") > 1/u
    t=-F(".558")/d
    assert a+br*(2*c+(d*t+F(".478"))/F(".160"))+ct*t < F("-.00009")
    print("All affine vertex, support, slope and transfer inequalities passed.")

def strip_checks():
    b,m,p = F(".492"), F("1.497"), F(".080")
    left, right = F(".00001"), F(".2424")
    gap=F("1e-18")
    assert (2-b-p-right)/m > F(".78")
    assert (2-F(".560")-F(".011")-right)/F("1.411")>F(".828")
    assert 2*(2-right)-(b+m+p)>1
    assert 2-right > F("1.75") and 2*(1-right)>1
    assert F(".48")*2<1 and F(".48")*right<1-right
    assert F(".00302")+F(".497")-F(".5")==F(".00002")
    assert m+b<2
    assert F(".492")-F(".08")*F(".78")-F(".11102") < F(".32")
    assert F(".4")*left+gap/left<F(".00001")
    # In the integral an index in a band is rounded down by at most left.
    # Check the linear comparisons and the denominators at both endpoints.
    for h in (0,right):
        d=F(".784")-F(".697")*h
        assert d>F(".595") and h/d<F(".454")
        assert F(".32")-F("1.097")*h < F(".48")*d
        assert F(".216")-F(".8")*h>0
        assert (h-left)*d >= (h-2*left)*(d+F(".697")*left)
        assert F(".284")+F(".035")*h<F(".294")
        for w in [F(".78"),F(1)]:
            x=F(".38097")-F("1.097")*h-F(".08")*w
            y=x-F(".216")+F(".8")*h
            assert 0<y<x<F(".33")
    # Bound the second derivative divided by the squared height speed.
    x=F(".34")
    d=F(".784")-F(".697")*right
    assert 2*F(".697")*F(".784")/d**3 < F("5.2")
    assert F(".294")*x*x/2+F(".22")*x**3+F(11,240)*x**4 < F(".027")
    assert (F(".294")+F("1.32")*x+F(".55")*x*x)*F("1.097")**2<F(".98")
    assert F(".297")*F("1.411")>p
    assert F(".035")*x/2<F(".8")*F(".284")
    assert (F("5.2")*F(".027")+F(".454")*F(".98"))/(8*F(".560650"))<F(".132")
    # Every rectangle touching a nonzero corner lies inside the active range.
    assert m/1000+p/100 < F(".0024")
    assert F(".240")+F(".0024")==right
    assert F(".0024")-m/1000-p/100>2*left
    assert (right+F(".0024"))<F(".25")
    assert F(".27")>right and F(".035")<=F(".07")*(1-F(".48"))
    # Bounds for bands with discarded endpoints and coefficients of the operators.
    assert 2*24241*gap < F("1e-12")
    assert 100*F("1e-12")*2*10**9 < 1
    assert 2*F(".5")/8*(F(".560650")**-1-F(".560650001")**-1)*10**9 < 1
    assert 10000**2*5000*4*100*10<2**63
    # Count of the high-precision quadrature numerators for the 128-bit replay.
    bound=(600*294000000*10**9+264*330000000*10**9+55*330000000**2)*330000000**2
    assert bound<2**127-1
    print("Ordinary strips, integration and semiconcavity checks passed.")

def main():
    strip_checks()
    affine_checks()
    assert __debug__
    data = json.loads((Path(__file__).with_name("triple_witness.json")).read_text())
    assert (data["steps"], data["rate"], data["R"], data["M"], data["shape"]) == (
        40, 560650, 801380517, 1429377538, [201, 3002])
    assert data["extra_cell_count"] == 23977811255 and data["extra_margin_term"] == 297654
    assert data["third_cell_count"] == 756902343 and data["third_term"] == 3597
    S, n, J = 10**9, 1000, 100
    M, R = data["M"], data["R"]
    lam = F(data["rate"], 10**6)
    diff, e, c = F(1, 10**9), F(1, 10**18), F(1, 10**12)
    mu = lam+diff
    assert M == R//lam and M <= 2*S and 2*S*c < F(1, 16)
    gl, gh = log_bounds(1/lam)
    ll, lh = log_bounds(F(2))
    root_check((8*gl,8*gh), "2.15157329", "2.15157330")
    root_check((8*gl/lh,8*gh/ll), "2.58430289", "2.58430290")
    assert data["strip_sums"]==[4028404966,4368175890] and data["removal"]==[1271007318,1368659754]
    for name in ("X","Z","core"):
        low, high, total, dw, dv = data[name]
        assert 0 < low <= high <= 2*S
        assert low*201*3002 <= total <= high*201*3002
        assert dw <= F(17,10)*S and dv <= S//10
    # All cut speeds, the two branches of g, and the smooth pieces of W.
    speeds = [F(1497,1000), F(1411,1000), F(1164,1000)]
    ms, ps = F(3,2), F(8,100)
    b = F(678,1000)
    m = speeds[2]
    assert max(speeds) <= ms and F(11,1000) <= ps
    assert max(abs(m-F(73,58)),abs(m-F(81,84))) <= ms
    for y,z in ((F(1,2),F(154,1000)), (F(558,1000),F(81,1000)), (F(642,1000),F(0))):
        assert m*y+b-1+z >= F(178,1000)+F(385,1000)*y
        assert max(abs(m),abs(m-2*(1-z)/y)) <= 3
        assert 4*(1-z)/y**2 <= 16
    # Scale of the final affine test. On its support the height profile
    # is below 0.47 and twice the breakpoint is 0.9334.
    assert 2*F('0.4667') > F('0.47')
    assert F('0.492')+F('1.497')/8 < F('0.7')
    assert F('0.560')-F('0.011')/2 > F('0.5')
    assert F('0.492')+F('1.497')/4+F('0.080') < 2
    assert F('0.492')+F('1.497') < 2
    assert F('0.560')+F('1.411')+F('0.011') < 2
    # A spacing 1e-8 preserves a 1e-6 margin after nearest rounding.
    assert 5*F('1e-8') < F('1e-7')
    assert 9*10**8 * F(2, 2**100) < F('1e-7')
    # Positivity of (U-1)(1/2+w)+(1/2-w) by the discriminant.
    assert (m/2+b-2)**2 < 4*m*b/2
    assert F(322,1164) <= F(277,1000)
    assert F(1411,1000)*m > F(11,1000)
    assert b+m-1+F(154,1000)<1
    # Semi-concavity estimates, gap costs and strict rate improvement.
    Bw = (F(17,10)*ms**2+F(1,5)*ms)/2
    Bv = F(17,10)*ps**2/2
    Bq = F(17,10)*(3**2+ms**2)+F(1,5)*(3+ms)+2*16
    assert Bw == F("2.0625") and Bv == F("0.00544") and Bw < 4 and Bq < 53
    interp = (Bw+F(".132")*ms**2)*S/(8*n*n)+(Bv+F(".132")*ps**2)*S/(8*J*J)
    quad = (3*Bw/4+F(53,32))*S/(12*n*n)
    assert interp < 374 and quad < 267
    d1,d2,d3 = data["node_margins"]
    assert (d1,d2,d3) == (485,532,636)
    margin = min(d1-interp,d2-interp,d3-quad)
    losses = (M*diff/mu, 2*S*diff/(64*lam*mu), 2*S*(lam**-2-mu**-2)/256, 2*S*diff, 100*F('1e-12')*2*S,2*S*(1/lam-1/mu)/8)
    assert margin > 110 and all(x <= y for x,y in zip(losses,(4,1,1,2,1,1)))
    assert sum(losses) < 10
    print("Knot loss", interp, "quadrature loss", quad, "minimum surplus",margin)
    print("After rate change and gaps the proved surplus exceeds 100.")

if __name__ == "__main__":
    main()
