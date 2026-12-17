from pathlib import Path
import json
assert __debug__
data=json.loads(Path('cells_witness.json').read_text())
w,a=data['witness'],data['algebra']
assert a['rate']==562007 and a['coefficient_times_1e10']==[21470742393,21470742394]
assert w['nested_stats'][-1]==438076127
assert w['extra_margin_term']==657291
assert w['corner_count']==737
assert w['zstrip_floor']==199732 and w['single_floor']==75792
m,n,l=w['node_margins']
from fractions import Fraction as F
reserve=F(a['reserve_lower'])
assert reserve==min(min(m,n)-F(6133,16)-F(1,2),l-270)-10
g=str(reserve.numerator)+'/'+str(reserve.denominator)
xlo,xhi,xtot,xw,xv=w['X']
zlo,zhi,ztot,zw,zv=w['Z']
assert zv==0
print(r'''The final knot data give
\[
\begin{array}{c|rrrr}
 &\text{minimum}&\text{maximum}&
            \max |Y_w|&\max |Y_v|\\ \hline
 X&%d&%d&%d&%d\\
 Z&%d&%d&%d&0
\end{array}
\]
and $R=%d$, $M=%d$.
The minimum gaps in \eqref{geom:maintail}, \eqref{geom:mainprofile}
for $X$, and \eqref{geom:mainfull}, multiplied by $S$,
are $%d,%d,%d$.
The right and high removal majorants have gaps at least
$%d/10^{12}$ and $%d/S$. There are $%d$ knots with
the extra charge at $W=1$. Further checksums are
\[
\begin{array}{lr}
 \#Q'\text{ cells},\ \#Q_+\text{ cells} & %d,\ %d\\
 \text{combined ordinary cell credit} & %d\\
 \sum_i G_i & %d\\
 \max D_+\cdot 10^6 & %d\\
 \text{signed low sum after the extra charge} & %d\\
 \text{undivided high change in }X & %d\\
 \text{undivided high change per row in }Z & %d
\end{array}
\]
The margins for $X,Z,R$ are $%d,%d,%d$.
Including the trim and the ten units justified below,
the remaining surplus is at least
\[
  \min\{%d-6133/16-1/2,\ %d-270\}-10=%s.
\]'''%(xlo,xhi,xw,xv,zlo,zhi,zw,w['R'],w['M'],w['tail_gap'],w['nested_gap'],w['negative_gap'],w['quadratic_gap'],w['gate_gap'],w['corner_count'],w['extra_cell_count'],w['extension_cells'],w['extra_margin_term'],w['nested_stats'][-1],w['max_density'],w['signed_sum'],w['gross_x_sum']-w['cost_x_sum'],w['gross_z_row']-w['cost_z_row'],m,n,l,min(m,n),l,g))
