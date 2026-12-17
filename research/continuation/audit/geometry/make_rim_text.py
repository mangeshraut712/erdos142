from pathlib import Path
import json
s=Path('geometry_main.tex').read_text()
def rep(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
def chunk(a,b,w):
    global s
    assert a in s and b in s and s.index(b,s.index(a))>s.index(a)
    s=s[:s.index(a)]+w+s[s.index(b,s.index(a)):]
for a,b in [
    ('562007','562123'),('2.1470742393','2.1466897154'),('2.1470742394','2.1466897155'),
    ('0.320','0.410'),('3.0535','2.9185'),('0.160','0.070'),('0.4505','0.4955'),
    ('199732','233250'),('199700','233250'),('75792','88045'),('75750','88045'),
    ('1.15P','1.16P'),('1.15(','1.16('),('1.15 S','1.16 S'),('1.15\\cdot','1.16\\cdot'),
    ('103338','103317'),('118839','119848'),('1.23P_0','1.24P_0'),('1.23 S','1.24 S'),('16663','16795'),
    ('657291','663671'),('0.00112','0.00120'),('400000','460000'),('438076127','497981927'),
    ('below $0.3$.','below $0.36$.'),('0)\\ge0.3S','0)\\ge0.36S'),
    ('<0.13S','<0.18S'),('0.13S(0.0015','0.18S(0.0015'),
    ('{0.8}{12','{1}{12'),('Here $0.8$ bounds','Here $1$ bounds'),
    ('0.090','0.230'),('0.075','0.19'),('0.00034','0.0009'),('2b_0<0.006','2b_0<0.008'),('6133','6475'),
    ('cells_summary.tex','rim_summary.tex'),('verify\\_cells','verify\\_rim'),
    ('cells\\_witness','rim\\_witness'),('CellsInput.lean','RimInput.lean'),('185 local','198 local')]:
    rep(a,b)
rep('A translation and a moving\nplane exclude mixed midpoints at these coordinates.','A translation, a moving plane and two short exclusions\nat the edges of the terminal set rule out mixed midpoints.')
rep(r'''     d(t)=1.5(t-C)+0.410,\qquad A(t)=2.15t-2.9185 .''',
r'''     d(t)=1.5(t-C)+0.410,\quad A(t)=2.15t-2.9185,\quad
     \delta_0(t)=(d(t)-0.140)_+ .''')
rep('of $s,a,b$ in $[0,2)$,',r'''of $s,a,b$ in $[0,2)$. Put
\[
      \Psi(y)=\max\left(0.444+1.5 y,\frac{1423+4300y}{3000}\right).
\]
Require''')
rep('0.444+1.5\\eta','\\Psi(\\eta)')
chunk('subset retaining $L$','For $j\\le4$ set',r'''subset obtained by the following restrictions. Drop
$Q_+,Q'$. Write $s_0,a_x$ for the first two outer
coordinates of $F_j$, before the translation
\eqref{geom:maind}. Require
\begin{equation}\label{geom:mainclip}
\begin{aligned}
    s_0&<1-\delta_0(t) &&\text{in }L,\\
    s_0&<3-\delta_0(t) &&\text{in }H,\\
    a_x&\ge A(t)+1.5(s_0-2) &&\text{in }H,Q .
\end{aligned}
\end{equation}
The two edges removed have width at most $0.270$.
''')
chunk('$u=\\sigma-d(t)/2=', 'Only $H,Q$ remain',r'''$u=\sigma-d(t)/2$, so $2u\ge-\delta_0(t)$.
Undoing the translation gives $s_0+s_z\equiv2u\pmod4$.
Since $t_z>1$ its high input gives
\[
 s_z\ge W(w_z-2,t_z-2)>0.581+3\tau+1.5(C-t)>2u .
\]
Hence $2u<s_0+s_z<6<8+2u$, forcing $s_0+s_z=4+2u$.
In particular $s_0>1-\delta_0(t)$, so $L$ is excluded.
Now $1<s_0<3-\delta_0(t)$ by \eqref{geom:mainclip}
and $s_0<2.5$ in $Q$. Therefore $s_z>1$ as well.
''')
chunk('The high input of $H$ gives','Consequently\n$b_x+b_z=',r'''Write $R_0=a_x-2$ and $Q_0=s_z-2$. Both are
less than one. Since $a_z\ge W(t_z-2,Q_0)>0.410+1.5Q_0$,
we also have $R_0+1.5Q_0<1.590+2\eta$. Thus
\begin{align*}
 b_x+b_z&\ge V(R_0)+W(Q_0,a_z-2)\\
 &=1.074+3\eta-0.086R_0-0.1Q_0\ge2\Psi(\eta)>2\phi .
\end{align*}
For the two branches of $\Psi$, first use $R_0,Q_0<1$,
then decompose $0.086R_0+0.1Q_0$ as
$(0.086-1/15)R_0+(R_0+1.5Q_0)/15$.
''')
rep('0.444+1.5j/K','\\Psi(j/K)')
rep('only $320\\le','only $140\\le')
chunk('Indeed $W(\\sigma,\\eta)', 'Where\n\\eqref{geom:mainoffset}',r'''When $\sigma\ge0.1$ and $\eta<1$ we have $W(\sigma,\eta)<2$.
When $\sigma<0.1$ we have $\eta<W(\tau,\sigma)<0.66$.
For $W(\tau,\sigma)<2$ use $\sigma<0.4955+1.5\tau$
when $\tau<0.1$, or $\sigma<1$ otherwise. ''')
rep('On $t_{j-1}<t\\le t_j$ use $A_j=A(t_j)$.','On $t_{j-1}<t\\le t_j$ use $A_j=A(t_j)$ and\n$d_j=\\delta_0(t_j)$.')
rep('-\\max\\{-1,b_{jk}\\}', '-\\max\\{-1,\\min(b_{jk},1-d_j)\\}')
rep('In $H$ use $a\\ge U(r)$ for the upper end.',r'''In $H$ the edge removal can also occur for $r\ge1-d_j$.
Use $a\ge U(r)$ for the upper end.''')
rep('\\mathcal D_j=0.00120+', '\\mathcal D_j=0.00120+1.44d_j/8+')
rep('Indeed retain $L$ including its four signed lift choices.',r'''Indeed all four signed lift choices in $L$ have $r<1/2$
and survive. In the deleted region of $L$, the ordinary
window for $a$ has length one and two lifts. The comparison
on each is at most $1.44S$, since $M$ and $Z$ obey this
bound. Two circle factors give $1.44d_j/8$.''')
rep('There is no gate there and\n$A(C)+1.5/2<2$,','There is no gate there, $2.5<3-0.270$ and\n$A(C)+1.5/2<2$,')
rep('Then $U(r)-1\\le a<U(r)$.','Then $U(r)-1\\le a<U(r)$.')
rep('Both profiles $Y$ satisfy',r'''In particular $X>0.230S$ on low slices,
and $R/S>4\mu^2(0.230)$, so the restricted
comparisons stay positive. Both profiles $Y$ satisfy''')
Path('geometry_rim.tex').write_text(s)
for p in ['cells_summary.py','cells_aux.py','verify_cells.sh','verify_cells_terminal.py']:
    s=Path(p).read_text()
    for a,b in [('cells','rim'),('CellsInput','RimInput'),('geometry_main','geometry_rim'),('562007','562123'),('21470742393','21466897154'),('21470742394','21466897155'),('438076127','497981927'),('657291','663671'),('199732','233250'),('75792','88045'),('6133','6475'),('[140,45]','[153,45]'),('-eq 25','-eq 27')]:
        s=s.replace(a,b)
    s=s.replace("Q'\\text{ rims}", "Q'\\text{ cells}").replace("Q_+\\text{ rims}", "Q_+\\text{ cells}")
    path=Path(p.replace('cells','rim'));path.write_text(s)
    if path.suffix=='.sh':path.chmod(0o700)
Path('rim_cert.py').write_text(Path('rim_cert.py').read_text().replace('cells_aux','rim_aux'))
