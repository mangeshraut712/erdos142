import numpy as np
from analyze_regions import Q
A=np.array([
[-19340,573763,647914,-2182716,467300],
[334950,566590,-564680,-7687500,460000],
[318491,550786,-471160,-7361875,460000],
[491985,0,-5377049,-7687500,460000],
[205100,573763,-80000,-5689727,460000]
])
def score(N=100):
 w,t,s=np.meshgrid((np.arange(N)+.5)*(.5/N),(np.arange(N)+.5)*(.5/N),(np.arange(N)+.5)*(.25/N))
 mask=(t>=1.169*w-.324)&(s>=1.414*t-.436)
 w,t,s=w[mask],t[mask],s[mask]
 V=.492+1.497*s-.080*t
 hi=np.zeros_like(w)
 for a,b,c,d,g in A*1e-6:
    P=np.maximum(0,a+b*w+c*t+d*s)
    z=P*(2*g-V)/(2*g-P)
    hi=np.maximum(hi,z)
    hd=.25*.25/(N**3)
    print(N,'volume',np.sum(hi)*hd,'mass',np.sum(Q(s,hi))*hd*1.e9/(256*.560678**2),flush=True)
if __name__=='__main__':score()
