exec(open('create.py').read().split('for k,R in T.items():')[0])
for k,R in T.items():
 cap=list(range(201))
 for n,(_,d) in R.items():cap[n]=d
 for line in open('results'):
    kk,n,g,w=map(int,line.split())
    if k==kk and not w:cap[n]=min(cap[n],g-1)
 for n in range(1,len(cap)):
    cap[n]=min(cap[n],min([cap[i]+cap[n-i] for i in range(1,n)]+[n]))
 print(k,'first failing cap by m',[(m,[q for q in (2,3) if cap[m*q]>q*r]) for m,(r,_) in R.items() if any(cap[m*q]>q*r for q in (2,3))][:4])
