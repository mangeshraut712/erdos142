"""Exact witness, slope and contraction checks for the single-slab guard converse."""
import json
from fractions import Fraction as F
from itertools import product


def check_profile(offset):
    a = F(offset, 10**6)
    assert F('.0467') < a < F('.0468')
    Y = 1-a
    left, right = F('.335'), F('.355')
    tmax = F('.0001')
    assert right-left-F(1,200) == F('.015')
    assert 200*F(5,10**7) == tmax

    def x(d):
        return F('.63')+d

    def c(d):
        return 2*(d-a)/x(d)

    def yd(d):
        return Y-c(d)*(x(d)-F(1,2))

    def upper(z,d):
        return min(Y,Y-c(d)*(z-F(1,2)),F('2.63')-2*z)

    def inside(point,d=right):
        u,v=point
        return 0<u<1 and F('.30')<v<upper(u,d)

    assert F('.59')<=c(F('.33'))<c(left)<c(right)<F('.64')
    assert 2*(F('.63')+a)>x(right)**2
    assert 2*x(F('.33'))-1-F('.63')>F('.18')
    assert (1-x(right))*(1-F('.64')/2)>F('.01')
    assert (left-F('.33'))*(x(left)-F(1,2))>2*tmax
    assert 10*(x(left)-F(1,2))>2
    # Entire ranges for the extra R witness and the other endpoint at the
    # fixed and moving vertices, first at epsilon = 0.
    uy_min = 1-right+(1-x(right))*F('.59')/2
    uy_max = 1-left+(1-x(left))*F('.64')/2+2*tmax
    assert F('.58') < F('1.26')-uy_max < F('1.26')-uy_min < F('.62')
    assert F('.63') < 1-right-(1-x(left))*F('.64')/2-2*tmax
    assert 1-left < F('.67')
    assert F('.015') == 1-x(right) and 1-x(left)==F('.035')

    def check_carry(u,v,m,carry):
        assert tuple(u[i]+v[i]-2*m[i] for i in (0,1)) == carry

    boxes = [(F('.72'),F('.7')), (F('.28'),F('.9')),
             (F('.78'),F('.54')), (F('.22'),2*Y-1-F('.54'))]
    corners = [(u+F(i,1000),v+F(j,1000)) for u,v in boxes
               for i,j in product((-1,1),repeat=2)]
    corners += list(product((F('.012'),F('.038')),(F('.57'),F('.63'))))
    o=(F(1,2),F(1,2))
    radius = F(1,1000)
    for z in corners:
        for i,j in product((-1,1),repeat=2):
            assert inside((z[0]+i*radius,z[1]+j*radius),F('.33'))
        # Extrapolate by a factor 1.01 to check a uniform contraction.
        assert inside(z) and inside(tuple(y+F(101,100)*(v-y) for y,v in zip(o,z)))

    # A uniform radius around all R witnesses stays inside D_0.33.
    assert x(right)+radius<1 and uy_min-radius>F('.30') and uy_max+radius<Y
    assert F('.01')-2*tmax>3*radius
    assert (left-F('.33'))*(x(left)-F(1,2))-2*tmax>(1+F('.64'))*radius
    for i,j in product((-1,1),repeat=2):
        assert inside((o[0]+i*F('.06'),o[1]+j*F('.06')))
    # The rational values here are examples. All checks with epsilon
    # are affine in epsilon for fixed parameters, with limits in the
    # closed polygons. The generic bounds above justify the continuous test.
    tested = 0
    for eps in (F(1,10**6), F(1,10**5), F(1,10**4)):
        L = eps,F('.3')+eps
        B = 1-eps,F('.3')+eps
        T = eps,Y-eps
        K = 1-eps,F('.63')-eps
        Ap = F('.5')-eps,Y-eps
        for i,(sx,sy),m,carry in ((0,(1,1),L,(1,1)),(0,(-1,1),B,(-1,1)),
                                  (2,(1,-1),T,(1,-1))):
            u,v=[(X+sx*eps,Z+sy*eps) for X,Z in boxes[i:i+2]]
            assert 2*u[0]+u[1]>F('2.05')
            assert inside(u) and inside(v) and inside(m)
            check_carry(u,v,m,carry)
            tested += 1
        u = 1-eps,Y-F('.5')-eps
        assert inside(u) and inside(Ap) and B[1]<u[1]<K[1]
        assert 2*u[0]+u[1]>F('2.05')
        check_carry(u,u,Ap,(1,-1))
        tested += 1
        for d,t in product([left+F(i,1000) for i in range(21)],
                           (F(1,10**8),F(1,10**6),tmax)):
            X=x(d)
            assert yd(d)==1-d+(1-X)*c(d)/2
            u = X,yd(d)+2*t
            assert inside(u,F('.33')) and inside(u,d-10*t)
            assert X>F('.61') and u[1]>yd(d)+t
            v = 1-X-2*eps,F('1.26')-u[1]-2*eps
            assert F('.012')<v[0]<F('.038') and F('.57')<v[1]<F('.63')
            assert inside(v) and inside(K)
            check_carry(u,v,K,(-1,0))
            v = eps,2*(1-d)-4*eps-u[1]
            m = (1+X)/2+eps/2,1-d-2*eps
            assert L[1]<v[1]<T[1] and inside(v) and inside(m,d)
            check_carry(u,v,m,(-1,0))
            tested += 2
    return {"offset":str(a),"slope_interval":[str(c(left)),str(c(right))],
            "compact_vertices":len(corners),"carry_tests":tested,
            "possible_contraction":str(F(1)-F(1,202))}


def jacobians():
    tests=0
    for x,y in product(range(-3,4),repeat=2):
        if not x and not y:
            continue
        for a,b,c in product(range(1,5),range(-2,3),range(1,5)):
            if a*c<=b*b:
                continue
            # Gradient (x,y), Hessian ((a,b),(b,c)).
            arg_x=F(x*b-y*a,x*x+y*y)
            arg_y=F(x*c-y*b,x*x+y*y)
            det=x*arg_y-y*arg_x
            assert det == F(y*y*a-2*x*y*b+x*x*c,x*x+y*y)>0
            tests += 1
    return tests


def product_constants():
    q = F(201,202)
    c1 = (1-q)*F('.015')/4000
    h = F('.02')
    C2 = 2/(h*h)
    assert C2 == 5000
    b0 = F(1,10**7)
    assert h*h/2 > b0 and 3*F('.001')**2/8 > b0
    xi = b0/16
    assert xi < b0/8
    # c1/e_i >= 2 Lambda if 0<e_i<=2 ebar and Lambda<=c1/(4 ebar).
    assert c1/2 == 2*(c1/4)
    # In logarithms the compensating exponent exactly balances the low sites.
    assert (1-xi)*(xi/(1-xi)) == xi
    cases=0
    for r in range(1,65):
        for split in range(r+1):
            for v in (F(0), F(1,10**8), F(2,10**6)):
                losses=[F(0)]*split+[v]*(r-split)
                avg=sum(losses)/r
                good=[e for e in losses if e<=2*avg]
                assert 2*len(good)>=r
                if avg<F('0.00000025'):
                    budget=min(r,1/avg) if avg else r
                    lam=c1*budget/4
                    assert all(e<F('0.0000005') and (not e or c1/e>=2*lam) for e in good)
                    assert (r*avg+budget)**2>=r
                else:
                    assert 4000000*r*avg>=r
                cases+=1
    return {"mixed_loss_cases":cases, "c1":str(c1), "C2":str(C2),
            "b0":str(b0),"compensating_exponent":str(xi/(1-xi))}


if __name__=="__main__":
    print(json.dumps({"profiles":[check_profile(a) for a in (46766,46776)],
                      "angle_jacobians":jacobians(),"mixed_product":product_constants()}, sort_keys=True))
