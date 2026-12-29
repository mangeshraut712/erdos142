from math import exp,log
n=10
def edges(n):
    return [sum(1<<(x+i*d) for i in range(3)) for d in range(1,n) for x in range(n-2*d)]
bad=edges(n)
rows=[sum(1<<(2*i) for i in range(n) if x>>i&1) for x in range(1<<n) if not any(x&e==e for e in bad)]
g=max(x.bit_count() for x in rows)
mixed=[e for e in edges(2*n) if e&sum(1<<(2*i) for i in range(n)) and e&sum(1<<(2*i+1) for i in range(n))]
M={}
for x in rows:
    for y in rows:
        z=x|2*y
        j=z.bit_count()
        M[j]=min(M.get(j,100),sum(z&e==e for e in mixed))
assert g==5 and M[10]==2 and M[9]==0
print('n',n,'g',g,'minimum crossings',M)
for a in (.01,.05,.1,.25,.5,.75):
    c=-log(a)/(1-a)
    u=min(2,1/a)
    value=u*exp(-c*a*u)
    peak=1/(exp(1)*c*a)
    assert exp(-a*c)<=value+1e-10 and value<=peak+1e-10
    print(a,round(value,6),round(peak,6))
