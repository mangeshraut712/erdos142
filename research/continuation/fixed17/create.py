T={}
for line in open('bounds.log'):
 k,n,r,d,w,f=map(int,line.split());T.setdefault(k,{})[n]=(r,d)
for k,R in T.items():
 cap=[0]+[x[1] for x in R.values()]
 for n in range(len(cap),500):
  cap.append(min(cap[i]+cap[n-i] for i in range(1,max(R)+1)))
 for n in range(27,49):
    if n in R:continue
    targets=[(n//m)*r for m,(r,_) in R.items() if n%m==0 and m<n and (n//m)*r<cap[n]]
    if targets:print(k,n,min(targets)+1,*cap[1:n+1])
