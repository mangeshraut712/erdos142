### CR. Independent parity rows and nearby source blocks

For $k\ge6$ we can force a choice between many long blocks within the source parity classes and many pairs of shorter blocks of the **same odd step** across those classes. The latter pairs must also satisfy a location constraint. The construction combines CE.2 and CQ, with distinct shifts on the two parity classes of one optimizer.

#### CR.1 · A cover counted by distinct starts

Use $Q,M,n,g,\delta$ as in CQ.2, trimming the maximum source to $2x+6M<N$. This removes at most $3M+1$ final positions and still costs $o(\delta g)$ occupied sites. After any further deletion of at most $\delta g/4$ sites let the source be $B$, and put
$$
 C_r=\{z:2z+r\in B\},\quad U_r(q)=2C_r\cup(2C_r+q),\quad
 Y=2U_0(t)\cup(2U_1(u)+h),\qquad t,u,h\in Q.                    \tag{464}
$$
Here $r=0,1$. The two stages separate copies by parity, so $|Y|=2|B|$, and $4z+2q+h\le 2x+6M$ gives the fit. Each $C_r$ is free. Thus every length-$k$ progression in $U_r(q)$ has odd step. Delete the set of distinct starts of these progressions at cost $c_r(q)$ and call the resulting free row $V_r(q)$. Any other cover works with its own cost.

Put $a=\lceil k/2\rceil$, $b=\lfloor k/2\rfloor$. Let $S_{r,j}(q,d)$ be the starts in $V_r(q)$ of length-$j$ progressions of positive odd step $d$. For a starting row $r$, its shift $q$, opposite shift $v$, and start $z$, define
$$
 H_r(q,v,z)=
 \bigcup_{d:\ z\in S_{r,a}(q,d)}
 \{h\in Q:z+(d+(2r-1)h)/2\in S_{1-r,b}(v,d)\}.
$$
Indeed after row deletion only odd physical steps can occur. Alternate positions give exactly the two row progressions in this formula, by subtracting $2z+rh$ from the second physical entry. Paying that first physical entry once suffices for all steps there. Consequently with $F=2|B|-r_k(N)$,
$$
 F\le \frac1M\sum_{r,q}c_r(q)
     +\frac1{M^3}\sum_{r,q,v,z}|H_r(q,v,z)|.                    \tag{465}
$$
The sum over $z$ uses the starting row. This is an upper bound on a sufficient deletion cost averaged over tests. The union prevents charging a site twice for different steps. For fixed $d,q,v,z$ the height set in braces has size at most $r_k(M)$ since its opposite start runs through consecutive integers in a free row.

#### CR.2 · Eliminating the shifted rows

For $j\in\{a,b,k\}$ let $\mathcal A_{r,j}$ consist of pairs $(x,d)$ with $d>0$ odd for which $x+id\in C_r$ for $0\le i<\lceil j/2\rceil$. Write $w_{r,j}(x,d)$ for the number of pairs $(q,l)\in Q\times\{0,1\}$ satisfying
$$
 x+\frac{d+(2l-1)q}{2}+id\in C_r
 \qquad(0\le i<\lfloor j/2\rfloor).                             \tag{466}
$$
Keep only positive-weight blocks. In the uncut row the start is $2x+lq$, and alternating copies proves this correspondence in both directions. As $(q,l)$ varies, the first tested site ranges bijectively over $2M$ consecutive integers. Hence each weight is at most $R=r_k(2M)$.

For each $r$ pair $(x,d)\in\mathcal A_{r,a}$ with $(y,d)\in\mathcal A_{1-r,b}$ only if
$$
                         |4(y-x)-d|<6M .
$$
Indeed the alignment equation is $4(y-x)-d=(2r-1)h+2lq-2l'v$. Each pair of shift and copy choices determines at most one height. Define $J$ as the number of such ordered block pairs summed over $r$, and $K=\sum_r|\mathcal A_{r,k}|$. For the distinct-start row cover, (465) yields
$$
 F\le\frac{\sum_{r,x,d} w_{r,k}(x,d)}M+
 \frac{\sum_{\rm paired} w_{r,a}(x,d)w_{1-r,b}(y,d)}{M^3}
 \le \frac{RK}{M}+\frac{R^2J}{M^3}.                             \tag{467}
$$
For the first inequality count all row words before row deletion. For the mixed term expand the union by steps and restore deleted starts, then apply uniqueness of the height. The last bound loses the savings from coincident payments. It retains the location and step requirements on the original source.

#### CR.3 · A quantitative alternative

Under the exceptional hypothesis $F\ge(3/2-o(1))\delta g$. At least one term on the far right of (467) is at least $F/2$. Since $R\le2r_k(M)$ and $gM/r_k(M)\ge n/L^{o(1)}$ by CQ.2, for each fixed $\varepsilon>0$ eventually
$$
 K\ge\frac{\delta n}{L^\varepsilon}
 \quad\text{or}\quad
 J\ge\frac{\delta n^2 M}{g L^\varepsilon}.                       \tag{468}
$$
This is uniform over the preliminary deletions. For $k\ge9$ the first member of each ordered pair counted by $J$ has at least three sites, and for $k\ge10$ both do. Even when $a=b$ the two starting rows are counted separately.

A possible contradiction requires simultaneous control of both costs. In particular a small $K$ forces a lower bound on nearby pairs across the parity classes, but freeness alone has supplied no conflicting upper bound here. The construction changes the lift and does not prove (259).

[Check](../erdos142-row-alignment/check.py) · [Results](../erdos142-row-alignment/checks.log). On 175 seeded free sources for $6\le k\le10$ the script checks (466) against direct enumeration, then compares the predicted set of mixed starts with all actual starts after row deletion. In 4,725 tests it found 20,961 mixed words and 19,972 distinct starts, with no word surviving the payments. This checks the identities on finite examples only.

### DD. A period-three obstruction to (510)

Use DB with $k\ge7$, $5\le r\le k$ and $3\nmid q$. Let $J_r$ count windows in $B_r$ outside $I_r$ containing five successive sites whose second differences are
$$
                         (w,0,-w),\qquad w\ne0.                 \tag{513}
$$
Neither lift can use one. Indeed zero middle second difference makes the three middle binary labels equal. The two outside second differences then cannot have opposite nonzero signs. Hence one can subtract $J_r$ as well as $W_r,I_r$ in (510).

Take $T\ge1$ with $2qT<n$ and $a$ sites of $A$ in one class modulo three below $n-2qT$. Then
$$
 J_r\ge(T-\lfloor T/3\rfloor)(3a-g)_+.                          \tag{514}
$$
For each $1\le t\le T$ prime to three form the three copies shifted by $0,qt,2qt$. They occupy distinct classes modulo three, so every physical length-$k$ progression has step nonzero modulo three by freeness of each copy. The labels repeat a permutation of $0,1,2$. Every four consecutive labels have second differences
$$
              \pm(3,0),\quad\pm(0,3),\quad\pm(3,-3).
$$
These six possibilities distinguish the six permutations and all lie on lines in (509). Among the first three starting positions one starts a five-block $20120$ or $02102$. Its second differences are $(3,0,-3)$ up to sign. This is where seven terms matter. For example $012012$ becomes affine on adding three to the last three entries.

Extend the five-block to any length-$r$ window inside the word. Source second differences are $-qt$ times label second differences, so the window passes (513) but lies outside $I_r$. Its modular step is nonzero by injectivity. The first four source entries determine $t$ and the entire periodic label order, even if the physical progression is read backwards. Thus distinct physical windows up to reversal, including across tests, use distinct source windows. Paying one site per selected window must cost at least $3a-g$ per test by rank. This proves (514).

Take BF.3 with common deletion at most $g/m$ as in DC and $s=O(g/L)$, $L=\log\log N$. If the right side of (510) can be made strictly less than $ms$, then the original maximum satisfies
$$
 \max_j\left|3|A^*\cap(j+3\mathbb Z)|/g-1\right|
                      \le L^{-1-\zeta/2+o(1)}.                 \tag{515}
$$
Indeed suppose the positive excess is at least $L^{-1-\zeta/2+\epsilon}$ with fixed small $\epsilon>0$. Set $T=\lfloor mL^{\zeta/2}\rfloor$. AZ.4 copying gives suffix loss at most $gL^{-1-\zeta/2+o(1)}$ since $n/(2qT)\asymp L^{1+\zeta/2}$. Thus (514) alone contributes $\gg mgL^{-1+\epsilon}$ to the numerator of (510), impossible. Negative excess forces positive excess elsewhere. This limits that counting test, not B1. 

[Check](../erdos142-unsigned-recovery/longer.py) · [Output](../erdos142-unsigned-recovery/longer.log). All six permutations and 2,880 physical windows are checked. 
