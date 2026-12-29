from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np,sys
def flow(m,mode=0):
 arcs=[(i,j) for i in range(m) for j in range(i+1,m+1)]
 D={};eq={}
 for r,(i,j) in enumerate(arcs):
  if i:eq[i,r]=1
  if j<m:eq[j,r]=-1
  for x in range(i,j):D[x*m+j-i-1,r]=1
 def conv(D,n):
  a,b=zip(*D);return coo_matrix((list(D.values()),(a,b)),shape=(n,len(arcs)))
 a=linprog([-int(not i) for i,j in arcs],conv(D,m*m),np.ones(m*m),conv(eq,m),np.zeros(m),method="highs")
 print(m,-a.fun,-a.fun/m,-m/a.fun,flush=True)
 if mode:print([(arcs[r],round(x,5)) for r,x in enumerate(a.x) if x>1e-8])
for m in map(int,sys.argv[1:]):flow(m,m<=10)
