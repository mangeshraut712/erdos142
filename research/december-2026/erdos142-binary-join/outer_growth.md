### A fourth triple limits repeated use of distant pairs

Let $A\subset[0,n)$ be injective modulo $q$ with $\gcd(q,6)=1$. Use all source triples with absolute defect an odd positive multiple of $q$ at most $H$, with designated center and unordered endpoints. These are the full families before clipping or height-specific exclusions. A pair occurs in at most three rows, one per center role. For a pair $p$ put
$$
 w_p=(|x-y|-3H)_+^3,\qquad p=\{x,y\}.
$$
Call a pair interior if it occurs three times and the outer triple defined below also belongs to the list. All three-use pairs whose heights are at most $H/3$ are interior.

For any feasible fractional payments in (579) denote pair prices by $P_p$ and write $L_W=c_h+\sum_{x\in W}x_{hx}$ for the local contribution to row $W$ at height $h$. Write $W(p)$ for the outer row. With $I$ the interior pairs one has
$$
 \frac38\sum_{p\in I} w_pP_p
 \le 3\sum_{p\notin I} w_pP_p+
 \frac{27}{8}\sum_{p\in I} w_pP_p L_{W(p)}
$$
when prices are truncated to at most one. In particular, for a pair-only cover, at least $1/9$ of the total cubically weighted payment lies on pairs used at most twice or with outer height beyond the list. This does not assert an unweighted fraction.

**Outer row.** Write $x<y$. Three uses give sites
$$
 u=2x-y+a,\qquad v=2y-x+b,\qquad z=(x+y-c)/2
$$
for signed defects $a,b,c$. Then $u+v-2z=a+b+c$ is an odd multiple of $q$ and cannot be zero. The residues of $u,v,z$ are distinct since $3$ is invertible modulo $q$. The outer row has endpoints $u,v$ and center $z$. Its unordered endpoints recover the original unordered pair modulo $q$ by inverting the matrix with rows $(2,-1),(-1,2)$, of determinant three. Injectivity on $A$ now shows that distinct interior pairs give distinct rows.

**Growth and charging.** For $d=y-x>3H$ the identities
$$
 z-u=3d/2-a-c/2,\qquad v-z=3d/2+b+c/2
$$
give $z-u,v-z\ge 3(d-H)/2$. Thus every pair $e$ in $W(p)$ has $w_e\ge(27/8)w_p$, also trivially true for $d\le3H$. Multiply the covering inequality on $W(p)$ by $(27/8)w_pP_p$. Each pair term is at most $w_eP_e$ since $P_p\le1$. Summing charges each $e$ at most three times by outer-row injectivity, giving the displayed inequality after rearrangement.

**Unweighted consequence for pair-only payments.** Write $F$ for the number of rows, $P=\sum_p P_p$, and $Z$ for the sum of prices of three-use pairs whose outer height exceeds $H$. If a fraction $\lambda$ of payment lies on pairs at distance at least $3H+\theta n$ with $0<\theta<1$, then
$$
 3P-F\ge \lambda\theta^3 P/9-Z.
$$
Indeed $3P-F$ dominates the payment on pairs used at most twice by summing the row inequalities. The total weighted payment is at least $\lambda\theta^3 n^3P$, and each weight is at most $n^3$. This proves the claim. For example equality $3P=F$ and $Z=0$ force every paid pair to have distance at most $3H$.

**Limit.** Height-specific exclusions can remove the outer row, in which case classify the pair as noninterior. A common deletion before constructing all rows poses no problem. No estimate for the boundary term or the local bill on outer rows is supplied for genuine maximizers. This restricts efficient covers and does not prove the upper bound (259).

The [finite check](../erdos142-binary-join/outer_growth.py) tests the row identities and distance growth on five-site inputs with signed defects drawn from six choices each. It found [146 interior rows](../erdos142-binary-join/outer_growth.log). It does not test optimizer structure.
