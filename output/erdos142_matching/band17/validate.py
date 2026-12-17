import ast,subprocess
assert __debug__
cases=0
for line in open('tests.log'):
    if ' M ' not in line:continue
    k=int(line[0])
    R,M=map(ast.literal_eval,line.split(' r ')[1].split(' M '))
    for n in range(1,len(R)):
        for q in range(2,n+1):
            if n%q==0:assert k*M[n]<=q*R[n//q]
        for g in range(1,M[n]+2):
            # Q=1 and mock r=k(g-1) selects threshold g directly
            res=subprocess.check_output(['./search'],input=f'{k} 1 {n} {k*(g-1)}\n',text=True)
            *_,goal,yes=map(int,res.split()[:6])
            assert goal==g and bool(yes)==(g<=M[n])
            if yes:
                labels=list(map(int,res.split()[6:]))
                union=sum(labels)
                actual={sum(1<<(x+i*d) for i in range(k)) for d in range(1,n) for x in range(n-d*(k-1)) if all(union>>(x+i*d)&1 for i in range(k))}
                assert union.bit_count()==g*k and set(labels)==actual and len(labels)==g
            cases+=1
print(cases,'threshold crosschecks')
entries=open('in.txt').read().splitlines()
out=open('search.log').read().splitlines()
assert len(entries)==len(out)==174
for line,result in zip(entries,out):
    k,q,m,r=map(int,line.split())
    assert result==f'{line} {q*r//k+1} 0'
print(len(entries),'larger comparisons')
