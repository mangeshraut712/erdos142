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

def strip_checks():
    b,m,p = F(".492"), F("1.497"), F(".080")
    left, right = F(".00001"), F(".2424")
    gap=F("1e-18")
    assert (2-b-p-right)/m > F(".78")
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
    assert F(".297")*F("1.497")>p
    assert F(".035")*x/2<F(".8")*F(".284")
    assert (F("5.2")*F(".027")+F(".454")*F(".98"))/(8*F(".560674"))<F(".132")
    # Every rectangle touching a nonzero corner lies inside the active range.
    assert m/1000+p/100 < F(".0024")
    assert F(".240")+F(".0024")==right
    assert F(".0024")-m/1000-p/100>2*left
    assert (right+F(".0024"))<F(".25")
    assert F(".27")>right and F(".035")<=F(".07")*(1-F(".48"))
    # Bounds for bands with discarded endpoints and coefficients of the operators.
    assert 2*24241*gap < F("1e-12")
    assert 100*F("1e-12")*2*10**9 < 1
    assert 2*F(".5")/8*(F(".560674")**-1-F(".560674001")**-1)*10**9 < 1
    assert 10000**2*5000*4*100*10<2**63
    # Count of the high-precision quadrature numerators for the 128-bit replay.
    bound=(600*294000000*10**9+264*330000000*10**9+55*330000000**2)*330000000**2
    assert bound<2**127-1
    print("Ordinary strips, integration and semiconcavity checks passed.")

def main():
    strip_checks()
    from vertices import verify
    print("Envelope comparisons",verify())
    assert __debug__
    data = json.loads((Path(__file__).with_name("witness.json")).read_text())
    assert (data["steps"], data["rate"], data["R"], data["M"], data["shape"]) == (
        40, 560674, 801774935, 1430019824, [201, 3002])
    assert data["extra_cell_count"] == 37701609230 and data["extra_margin_term"] == 555855
    assert data["extension_cells"] == 1651143871 and data["extension_cost"] == 105935
    S, n, J = 10**9, 1000, 100
    M, R = data["M"], data["R"]
    lam = F(data["rate"], 10**6)
    diff, e, c = F(1, 10**9), F(1, 10**18), F(1, 10**12)
    mu = lam+diff
    assert M == R//lam and M <= 2*S and 2*S*c < F(1, 16)
    gl, gh = log_bounds(1/lam)
    ll, lh = log_bounds(F(2))
    root_check((8*gl,8*gh), "2.15149370", "2.15149371")
    root_check((8*gl/lh,8*gh/ll), "2.58420730", "2.58420731")
    assert data["strip_sum"]==4028232504 and data["removal"]==1270900018
    for name in ("X","Z","core"):
        low, high, total, dw, dv = data[name]
        assert 0 < low <= high <= 2*S
        assert low*201*3002 <= total <= high*201*3002
        assert dw <= F(17,10)*S and dv <= S//10
    # All cut speeds, the two branches of g, and the smooth pieces of W.
    speeds = [F(1497,1000), F(1414,1000), F(1169,1000)]
    ms, ps = F(3,2), F(8,100)
    b = F(676,1000)
    m = speeds[2]
    assert max(speeds) <= ms and F(11,1000) <= ps
    assert max(abs(m-F(82,67)),abs(m-F(74,76))) <= ms
    for y,z in ((F(1,2),F(156,1000)), (F(567,1000),F(74,1000)), (F(643,1000),F(0))):
        assert 0 < m*y+b-1+z < 1
        assert max(abs(m),abs(m-2*(1-z)/y)) <= 3
        assert 4*(1-z)/y**2 <= 16
    # A single chord of the first quotient bounds the extra Q domain.
    assert b<F(".68") and m-2*(1-F(".156"))<=-F(".30")
    assert F(".492")+F("1.497")<2 and F(".564")+F("1.414")<2
    assert F(".564")>F(".5") and F(".564")+F("1.414")/2<2
    assert F(".676")>F(".5") and F(".676")+F("1.169")<2
    assert 2*F("1e-8")<F("1e-7")
    # Positivity of (U-1)(1/2+w)+(1/2-w) by the discriminant.
    assert (m/2+b-2)**2 < 4*m*b/2
    assert b+m*F(".643")-1+F(".156")<1
    assert b+m-1<1
    # Semi-concavity estimates, gap costs and strict rate improvement.
    Bw = (F(17,10)*ms**2+F(1,5)*ms)/2
    Bv = F(17,10)*ps**2/2
    Bq = F(17,10)*(3**2+ms**2)+F(1,5)*(3+ms)+2*16
    assert Bw == F("2.0625") and Bv == F("0.00544") and Bw < 4 and Bq < 53
    interp = (Bw+F(".132")*ms**2)*S/(8*n*n)+(Bv+F(".132")*ps**2)*S/(8*J*J)
    quad = (3*Bw/4+F(53,32))*S/(12*n*n)
    assert interp < 374 and quad < 267
    d1,d2,d3 = data["node_margins"]
    assert (d1,d2,d3) == (571,677,954)
    margin = min(d1-interp,d2-interp,d3-quad)
    losses = (M*diff/mu, 2*S*diff/(64*lam*mu), 4*S*diff/(64*lam*mu), 2*S*diff, 100*F('1e-12')*2*S,2*S*(1/lam-1/mu)/8)
    assert margin > 195 and all(x <= y for x,y in zip(losses,(4,1,1,2,1,1)))
    assert sum(losses) < 10
    print("Knot loss", interp, "quadrature loss", quad, "minimum surplus",margin)
    print("After rate change and gaps the proved surplus exceeds 185.")

if __name__ == "__main__":
    main()
