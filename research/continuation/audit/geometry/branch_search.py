from branch_scan import data
import numpy as np
if __name__=='__main__':
 b,t,f=data(400)
 a=[]
 for i in range(30):
    x=2*np.pi*i/30
    line=b*np.cos(x)+t*np.sin(x)
    for c in np.arange(-1.25,1.26,.05):
      a.append((np.sum(f*np.maximum(line+c,0)),c,np.cos(x),np.sin(x)))
 print(sorted(a,reverse=True)[:5])
