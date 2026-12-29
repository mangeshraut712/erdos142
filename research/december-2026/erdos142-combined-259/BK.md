### BK. Identical joint residues can give opposite combined costs

Here is a limitation on proving (259) from the projection in BF. It uses actual sets of integers and the prescribed odd heights. The two sets have identical occupancies even modulo $2q$, including the parity of the unique site above each occupied residue. On one set the combined cost is zero. On the other the cap is attained at **all** the heights, with no interaction from shared pairs. The construction uses a genuine maximum as a seed. We quantify its loss at the final length in BK.4.

#### BK.1 · Integer construction

Take any triple-free $F\subseteq[W]$. Let $m\ge2$, $d=\lceil\log_2 m\rceil$, and choose digit lengths $b_j\ge3$ for $0\le j<d$. Write
$$
 D_j=\prod_{\ell<j}2b_\ell,\quad D=D_d,\quad R=4WD,
 \qquad E(f,u)=fD+\sum_{j<d}u_jD_j,\qquad
 P(u)=\sum_{j<d}2^j u_j^2,
$$
where $f\in F$ and $0\le u_j<b_j$. Thus $0\le E<WD$. Take odd $q>18WD$ and use the three blocks $a=0,1,2$. Define
$$
 X_\lambda(a,f,u)=aR+E(f,u)+q\big(P(u)+\lambda{\bf1}_{a=2}\big),
 \qquad A_\lambda=\{X_\lambda(a,f,u)\}.                         \tag{282}
$$
Use the two values $\lambda=1$ and $2m+1$. Let $n>\max A_{2m+1}+mq$ and $N=2n$, so neither row clips at heights $h_t=q(2t+1)$ for $0\le t<m$. Both sets have size $G=3|F|\prod_j b_j$. The residues $aR+E(f,u)$ are distinct in $[0,9WD)$, and corresponding sites differ by a multiple of $2q$.

#### BK.2 · Which words lift?

If $x+z-2y$ is a multiple of $q$, the three projected residues have ordinary second difference zero, since its absolute value is less than $18WD<q$. The block labels themselves form an arithmetic progression because the contribution of the three $E$ terms has absolute value less than $2WD<R$. Reducing the equation for the $E$ terms successively modulo $2b_j$ shows that every coordinate has second difference zero. There is no carry since $2(b_j-1)<2b_j$. The final equation in $f$ forces the three $f$ values equal by freeness. Write the digit vectors as $u-v,u,u+v$. Either all block labels are equal, or the endpoints have labels 0 and 2 with center 1. We obtain
$$
 \frac{x+z-2y}{q}=2P(v)+
 \begin{cases}0&\text{equal labels},\\
               \lambda&\text{three different labels}.
 \end{cases}                                                   \tag{283}
$$
This also covers negative digit differences by the same polynomial formula for $P$. Zero forces coincident sites, so both sources are triple-free. Odd defects require three different labels. Thus $A_{2m+1}$ has no mixed word at any tested height.

For $A_1$ choose $v_j$ to be bit $j$ of $t$, so $P(v)=t$. Use labels $0,1,2$ in that order and vary $f,u$ subject to $v_j\le u_j<b_j-v_j$. This gives a mixed triple with endpoints $2x,2z$ and center $2y+h_t$. The endpoints may be reordered. At this height all the displayed supports are disjoint because the map to each individual block is injective. Furthermore, any pair in **any** mixed word fixes the third site. Its two block labels determine the two roles, and the missing residue follows from the modular midpoint equation since two is invertible. Injectivity gives the actual site, which determines the height.

Consequently with common test demand $s$ satisfying
$$
 1\le s\le |F|\prod_{j<d}(b_j-2)
$$
the exact costs are
$$
                 U_s(A_1)=ms,\qquad U_s(A_{2m+1})=0.           \tag{284}
$$
The first equality follows by selecting $s$ of the displayed words at every height. No global pair can be used twice, so $sR_s\le U_s$ is tight. The second follows from the absence of mixed words. A common deletion of $b$ sites reduces each displayed packing by at most $b$.

#### BK.3 · Matching the height and clipping scales

Fix $\gamma>1$ and $\zeta>0$. Take $W\to\infty$, $L_0=\log\log W$, $m_0=\lceil\exp(L_0^\gamma)\rceil$, $m=2m_0$, and
$$
 b_j=\lceil L_0^{1/4}(d-j)^2\rceil+3 .
$$
Then $\sum_j 1/b_j=o(1)$ and the upper demand in (284) is $(1-o(1))G/3$. Moreover
$$
 \max_u P(u)\ll L_0^{1/2}2^d\sum_{i\ge1} i^4/2^i
             \ll L_0^{1/2}m_0 .
$$
Choose a prime $32WD<q<64WD$ by Bertrand's postulate, and take $n=\lceil3qm_0L_0^{1+\zeta}\rceil$. This more than suffices for the no-clipping condition eventually. Since $\log D=O(d\log(d+L_0))$, we have
$$
 \log N=\log W+O(L_0^\gamma\log L_0),\qquad
 (\log\log N)^\gamma=L_0^\gamma+o(1).
$$
Retain just the first $m'=\lceil\exp((\log\log N)^\gamma)\rceil=(1+o(1))m_0$ heights. The equalities in (284) remain valid with $m'$ replacing $m$. The parameter $Q$ of BF.3 computed with $m'$ is $(3/4+o(1))q$, so this prime belongs to the required interval. All tested heights obey (234). No rational-difference deletion of BF.1 with a polylogarithmic denominator bound removes a site, since $q$ is prime, larger than the bound, and the projection is injective.

#### BK.4 · Why this does not decide (259) for genuine maxima

Take $|F|=r_3(W)$. The digit estimate in AH.3 implies $G=n^{1-o(1)}$. Nevertheless, put $B=\lfloor n/W\rfloor$. We can copy $F$ into modular midpoint-free residues modulo $B$ as in AH.3. Thus $r_3(n)\ge |F| B\exp(-O(\sqrt{\log B}))$, and
$$
 \frac{G}{r_3(n)}
 \le \frac{3D}{2^d B}\exp(O(\sqrt{\log B}))
 \le m_0^{-2+o(1)}.                                          \tag{285}
$$
Indeed $B\asymp Dm_0 L_0^{1+\zeta}$ and $\sqrt{\log B}=o(\log m_0)$. The final sources are **strictly suboptimal** for large $W$. In particular the test demand based on $G$ cannot be substituted for the original demand based on $r_3(n)$. This distinguishes a limitation of residue-only arguments from a counterexample to the requested theorem. Any use of (284) to settle B1 would need an additional argument involving full interval optimality.
