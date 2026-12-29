from rounding import valid, signature
def build(level,d):
    a=(0,)
    for _ in range(level):
        s=2*a[-1]+d
        a=tuple(x+y for x in (0,s,(7*s+1)//2,5*s+1,8*s+1) for y in a)
    return a
for j in range(1,4):
    a,b=(build(j,d) for d in (1,3))
    assert valid(a,1) and valid(b,3) and signature(a)==signature(b)
    assert (a[-1],b[-1])==tuple(x*(17**j-1)//16 for x in (9,25))
    print(len(a),a[-1],b[-1])
spans={}
for line in open('search.log'):
    d,t,m,*a=map(int,line.split())
    assert len(a)==t and a[0]==0 and a[-1]==m and valid(a,d)
    spans[d,t]=m
for t in range(3,21):
    assert spans[3,t]==3*spans[1,t]
for line in open('spans.log'):
    t,m,n=map(int,line.split()[:3])
    if t>=3:assert (m,n)==(spans[1,t],spans[3,t])
print('all witness and overlap checks passed')
