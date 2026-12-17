# Exploratory quadrature
import lower
import numpy as np
from pathlib import Path
T=np.load('replay/state.npz')
credit=T['credit']
s0=lower.supplements(1)[0]
grid=lower.grid
F=lower.primitive(credit)
V=564000+1414*grid
charge=(F(grid,np.full_like(grid,10**6))-F(grid,np.clip(V-10**6,0,10**6))+2)/2
net=s0-charge
high=(grid/1000+.493)/1.169
low=2*np.maximum(0,np.minimum(1,4.249*grid/1000-3.526)-(grid/1000-.676)/1.169)
def summarize(label,wt):
    bands=np.arange(840,1000,10)
    print(label, 'max scalar', np.maximum(0,net*wt)[840:].sum()/16000/.560674)
    for i in bands:
        print(i,np.round([s0[i],charge[i],net[i],wt[i],net[i]*wt[i]/1600/.560674],3))
summarize('high',high)
summarize('low',low)
