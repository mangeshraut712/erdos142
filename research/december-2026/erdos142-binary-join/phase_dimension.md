### Preserving rank with many equations sharing centers

Keep the triple setting of the exact phase switch below. Write $l=\min A$, $b=\max A$, $H=jq$, and assume $n-1-(b-l)\ge\delta H$ for $0<\delta\le1$. Fix a preferred sign for defect $H$. Form a set $F$ modulo $q$ containing

* the centers of all relevant equations of either sign, where relevant means $x+z-2y=\pm H$ and $x\not\equiv y\bmod q$,
* the sites within distance $H$ of either end $l,b$ if $\delta<1$.

Choose a reference residue $v$ and let $D$ consist of all differences $f-v$ for $f\in F$, together with $x-y$ for each relevant equation of the nonpreferred sign (one endpoint suffices). Drop zero and identify opposite residues. Set $d=|D|$, $K=\lceil 16/\delta\rceil$. If
$$
 K^d\le L^{1/2},
$$
then a genuine maximum in the same interval has at least $g/(83200K^d)$ disjoint witnesses at defect $H$. In particular these exceed $3s$ for $s=O(g/L)$. With full slack and only one sign, $h\ge1$ distinct center residues suffice with $d\le h-1$, regardless of how many pairs occur at each center.

**Proof.** Consider all $q$ vectors $(at/q\bmod 1)_{t\in D}$ indexed by multipliers $a$, partitioned into $K^d$ equal boxes. At least $q^2/K^d$ ordered pairs lie in common boxes by Cauchy–Schwarz. Each difference of multipliers occurs at most $q$ times. Hence after excluding $j^{-1}$ the probability that $\|at/q\|<1/K$ simultaneously for all $t\in D$ is at least $1/(2K^d)$ for large $n$.

Conditional on such a multiplier require $r_v$ in $[5/8,3/4)$ for preferred positive sign, or its reflection for negative sign. This has probability $1/8$. All relevant centers then have phases strictly between $1/2$ and $13/16$ in the positive case, or between $3/16$ and $1/2$ in the negative case. The preferred carry cannot occur. Opposite carries are also impossible because their increments have norm below $1/K$. The full image is free by the exact phase argument. When $\delta<1$, the image minimum and maximum must come from the indicated end regions since displacement differences are less than $H$. Their phases differ by at most $2/K$, so the span increases by at most $2H/K\le\delta H$. Translation therefore suffices in either slack regime.

On a separated subset, deleting sites with relevant center residues costs at most $2d+1$ sites and clears defect $H$. The matching of size at least $g/13$ at $2H$ from the exact phase proof is available. Use the common phase tail with $u=1/(6400K^d)\ge L^{-3}$ eventually. Failure probability is at most $1/(32K^d)$, less than the probability of the joint phase event. This proves the claim.

The end condition can be costly for densely occupied boundaries. No assertion here guarantees these hypotheses at a rank jump or controls the combined cost over the full list.
