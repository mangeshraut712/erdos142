from fractions import Fraction as F
import sys
sys.path.insert(0,'../moduli_review')
import grids as grid
h=F('.1139999999');v=F(0)
w=(2-h-F('.51'))/F('1.5'); t=F('.8860000002')
x=(w,2+t,F('1.2'),F('.5'))
assert grid.W(v,w)==2-h and min(h%grid.gamma,(-h)%grid.gamma)>F('1e-22')
assert 1-h<t<F('.772')+h+grid.gamma<grid.C
assert grid.rec('T',w,(t,)+x[2:])
print('valid upper lift at h',h,'accepted by oracle',grid.rec('T',v,x))
assert not grid.lifts(x[1],F('.772')+h+grid.gamma,grid.C)
assert grid.lifts(x[1],1-h,grid.C)==[(t,F(2))]
assert not grid.rec('T',v,(w,t)+x[2:])
