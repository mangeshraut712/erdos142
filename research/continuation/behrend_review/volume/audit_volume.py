"""Independent small exact volume checks. Use the saved 886 G entries
and extrema in the witness, not the production profile code."""
from audit_rates import Q, S, p, lam, W
import json, math
from itertools import product

def right():
    # Analytic antiderivative in s. The integrand after integration
    # between affine graphs is cubic on each projected triangle.
    table=json.loads((p.parents[1]/'output/erdos142_dec13/envelope/planes.json').read_text())
    planes=[(Q(i,10**6),Q(j,10**6),Q(k,10**6)) for _,rows in table for i,j,k in rows]
    assert len(planes)==31 and max(c for a,b,c in planes)<Q('1.414')
    knots=[500,505,520,535,540,555,565,580,600,620,640,645]
    gs=[159,151,130,111,105,88,77,61,41,22,4,0]
    g={Q(x,1000):Q(y,1000) for x,y in zip(knots,gs)}
    base=sorted(g)+[Q(x,1000) for x in range(649,758,4)]
    assert len(base)==40 and base[-1]==Q('.757')
    t=lambda r:Q('1.169')*r-Q('.324')+g.get(r,0)
    for x,y in zip(base,base[1:]):
        assert abs(t(y)-t(x))<=Q('1.5')*(y-x)
    def row(r,x):
        a=t(r)+x
        l=Q('1.414')*a-Q('.436')
        assert l>=Q('.12')
        h=max(l,*(i+j*r+k*a for i,j,k in planes))
        return a,l,Q(math.ceil(h*S),S)
    for r in base+[Q(1)]:
        _,l,u=row(r,Q('.112') if r<Q('.757') else 0)
        assert l==u
    def integral(a,l,u):
        A=Q('.278692')-Q('.075628')*a+Q('.001743')*a*a
        B=Q('1.404124')-Q('.050737')*a
        return A*(u-l)+B*(u*u-l*l)/2+Q('.396183')*(u**3-l**3)/3
    def quad(T):
        # Degree-three Hammer rule, independent of the tetrahedral split.
        def f(alpha):
            return integral(*(sum(a*x for a,x in zip(alpha,col)) for col in zip(*T)))
        return -Q(9,16)*f([Q(1,3)]*3)+Q(25,48)*sum(
            f([Q(3 if i==j else 1,5) for j in range(3)]) for i in range(3))
    for i,j,k in product(range(4),repeat=3):
        if i+j+k>3: continue
        exact=Q(2*math.factorial(i)*math.factorial(j)*math.factorial(k),math.factorial(2+i+j+k))
        rule=-Q(9,16)*Q(1,3)**(i+j+k)+Q(25,48)*Q(3**i+3**j+3**k,5**(i+j+k))
        assert rule==exact
    cells=active=0
    total=0
    rows=[[row(r,Q(j,500)) for j in range(57)] for r in base]
    for i,(l,h) in enumerate(zip(base,base[1:])):
        area=(h-l)/1000
        for j in range(56):
            a,b=rows[i][j:j+2]; c,d=rows[i+1][j:j+2]
            for T in [(a,b,c),(b,c,d)]:
                cells+=1
                if all(y==z for x,y,z in T):continue
                active+=1
                assert all(Q('.4')<=x<=Q('.6') and Q('.12')<=y<=z<=Q('.45') for x,y,z in T)
                total+=area*quad(T)
    assert (cells,active)==(4368,2616)
    raw=math.ceil(S*total/(16*lam))
    bill=math.ceil(Q('1.16')*raw)
    assert raw==103317 and bill==119848
    return [cells,active,raw,bill]

def gate():
    v0=Q('.0915'); beta=Q('.436')/Q('1.414')
    pts=[v0,v0+Q('.055')/Q('.28'),beta,beta+Q('.055')/(Q('1.414')*Q('.65'))]
    assert pts==sorted(pts)
    def integrand(v):
        D=max(0,Q('1.414')*v-Q('.436'))
        f=Q('.055')-Q('.65')*D
        a=min(v-v0,f/Q('.28'))
        b=f-Q('.28')*a
        assert 0<=D<=D+f<Q('.085') and 0<=b<=f
        P=Q('.29')-Q('.07')*v+Q('1.56')*D
        return (P*(f*f-b*b)/2+Q('1.56')*(f**3-b**3)/6)/Q('.28')
    total=sum((b-a)*(integrand(a)+4*integrand((a+b)/2)+integrand(b))/6
              for a,b in zip(pts,pts[1:]))
    bill=math.ceil(total*S*Q('1.24')/(32*Q('1.169')*lam))
    assert bill==16795
    return bill

def signed():
    # Work in units of 10^-6, integrate the triangle kernels directly.
    G=W['nested']
    assert len(G)==886 and sum(G)==497981927 and min(G)>0 and max(G)<=10**6
    def N(j,u):
        z=510000-100*j
        y=z+min(0,3*u//2)
        assert u%2==0
        def H(b):
            x=Q(max(b-443000,0),10**6)
            return S*x*x*(Q('.9657')+Q('.3')*x)/(6*Q('.563'))
        def tri(b):
            n=0
            for i,g in enumerate(G):
                left=b-500*i
                if left<=0: break
                dx=min(500,left)
                n+=g*dx*(2*left-dx)
            return Q(S*n,10**18)/(6*Q('.563'))
        return math.floor(H(z)-H(y))+math.floor(tri(z)-tri(y))
    hi=0
    lo=0
    for j in range(1,309):
        v=Q(j,1000)
        upper=1414*j-436000
        bottom=max(-218000,upper+2)
        assert upper<bottom<-2
        high_length=min(Q(1,2),1+(v-Q('.001')-Q('.676'))/Q('1.169'))
        low_length=min(Q(1,2),(v-Q('.001')+Q('.324'))/Q('1.169'))
        val=N(j,bottom)-N(j,-2)-3
        assert val>0
        hi+=high_length*math.floor(2*N(j,upper)/Q('.563'))/64000
        lo+=low_length*val/(64000*Q('.563'))
    assert math.floor(hi)==W['zstrip_floor']==233250
    assert math.floor(lo)==W['single_floor']==88045
    return dict(ordinary_gate=663671,high=math.floor(hi),per_lift=math.floor(lo),
                discarded_max=663671+math.floor(hi)+3*math.floor(lo))

def curvature():
    q=Q('.563')
    jump=lambda x:(2*Q('.9657')*x+Q('.9')*x*x)/(4*q)+Q(sum(W['nested']),2*2000*10**6)/q
    assert jump(Q('.108'))<Q('.36')<Q(W['crossing_zero'],S)
    assert jump(Q('.067'))/2<Q('.18')
    assert Q('.18')*Q('.0025')*S/4 < 460000//4
    assert 2*W['maximum_low_end']-W['M']-1249000000<0
    extra=Q('.1')**2*((2*Q('.9657')+Q('1.8')*Q('.167'))/(24*q)+1/(12*q))
    assert 2*extra<Q('.008')
    assert extra+Q('.23')*Q('2.15')**2/6<Q('.19')
    assert Q('.23')*Q('.15')**2/6<Q('.0009')
    w=(Q('1.7')*Q('1.5')**2+Q('.26')*Q('1.5'))/2
    v=Q('1.7')*Q('.1')**2/2
    profile=(w+Q('.19'))*S/(8*1000**2)+(v+Q('.0009'))*S/(8*100**2)
    scalar=(3*w/4+Q(53,32))*S/(12*1000**2)
    assert profile==Q(6475,16) and scalar<270
    assert Q('1.16')*(Q('.396183')/1000**2+Q('.001743')/100**2)/4<Q('.000001')
    return {'profile':str(profile),'scalar':str(scalar),'high_jump_positive_term':str(jump(Q('.108'))),
            'signed_low_jump':str(jump(Q('.067'))/2)}

if __name__=='__main__':
    print(json.dumps(dict(right=right(), gate=gate(), signed=signed(), curvature=curvature()),indent=2))
