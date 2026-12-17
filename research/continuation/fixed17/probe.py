T={}
for line in open('bounds.log'):
 k,n,r,d,w=map(int,line.split());T.setdefault(k,{})[n]=(r,d)
for k,R in T.items():
 cap=[0]+[x[1] for x in R.values()]
 for n in range(len(cap),500):
  cap.append(min(cap[i]+cap[n-i] for i in range(1,max(R)+1)))
 for m,(r,_) in R.items():
  if m==r: continue
  # Either verify Q through cutoff by repeated addition, or identify the unresolved cases
  bad=[q for q in range(2,11) if cap[m*q]>q*r]
  if bad: print(k,m,r,bad)
