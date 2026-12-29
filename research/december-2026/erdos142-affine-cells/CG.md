### CG. Bounded groups for all pair payments

Here is a uniform way to include the same-parity options of CF and, for every fixed $k$, pairs at **all** index distances. It gives a relative-error estimate on the combined objective even when the optimal preliminary payments are unknown. The estimate keeps local site payments and height caps shared across the groups.

#### CG.1 · Coordinates of a word

Work on an injective source as in BF, with $q$ coprime to $(k-1)!$. Orient each labelled support once using an actual witnessing word. Its residues are $x+id$ for $0\le i<k$, with $d\ne0$ modulo $q$. The state $(x,d)$ determines the ordered sites by injectivity and then the height by the first absolute second difference. Thus no two different rows have the same state. Each pair occurs on at most $K=\binom k2$ rows by BI.3.

If two rows share a pair at positions $i,j$ and $u,v$ respectively, in corresponding order, then their states satisfy
$$
 d'=\lambda d,\qquad x'=x+i d-u d',\qquad
 \lambda=(j-i)/(v-u).                                         \tag{406}
$$
Only the small index differences have been inverted. The modular steps themselves need not be units.

#### CG.2 · A common random partition

Write $\mathcal P$ for the primes below $k$, $R\ge1$ an integer and
$$
 D=\Bigl(\prod_{p\in\mathcal P}p\Bigr)^R,\quad W=kD^3,\quad
 Z=2(2R+1)^{|\mathcal P|} W,\quad
 \eta=\frac{\sum_{p\in\mathcal P}\lfloor\log_p(k-1)\rfloor}{2R+1}
        +\frac{2}{D}.                                          \tag{407}
$$
For a row take the multiset of $Z$ centers
$$
 (x+\ell rd/D, rd),\qquad
 r=\pm\prod_{p\in\mathcal P}p^{e_p},\quad
 -R\le e_p\le R,\quad 0\le\ell<W,                              \tag{408}
$$
with integer indices. Compute the centers modulo $q$. A center belongs to at most $Z$ rows, since each parameter choice gives an invertible transformation of states.

Two rows sharing a pair have multiset intersection of size at least $(1-\eta)Z$. To see this match $r$ with $r'=r/\lambda$ as rationals. Leaving the exponent box costs at most the first fraction in (407) by the union bound over coordinates, since each exponent changes by at most $\lfloor\log_p(k-1)\rfloor$. Both signs are available. For matched scales take
$$
                  \ell'=\ell-D(i/r-u/r').
$$
This is integral since $D/r$ and $D/r'$ are integers. Its displacement is at most $2kD^2$ since $|1/r|,|1/r'|\le D$. Thus at most a $2/D$ fraction is lost at the ends. The matched parameters give identical centers by (406) and the matching is one-to-one. Collisions modulo $q$ only increase multiset overlap.

Replace each center of multiplicity $a$ by tickets numbered $1,\ldots,a$ for that center. Use one random ordering of all tickets and assign each row to its earliest ticket. The groups have size at most $Z$. Two rows sharing a pair go to the same group if the earliest ticket in their union belongs to the intersection. Their separation probability is at most $2\eta$, since the symmetric difference has size at most $2\eta Z$ and the union has size at least $Z$.

#### CG.3 · A relative upper bound for (259)

For a partition $\Pi$ let $U_s^\Pi$ be the same optimization as (260), except that a global pair must be bought separately in each group using it. Keep each local site and each height cap available across all groups at its original cost. Then
$$
 U_s\le U_s^\Pi,\qquad
 \mathbb E U_s^\Pi\le(1+2(K-1)\eta)U_s.                        \tag{409}
$$
Fix one optimal original cover before drawing the partition. Use its caps and local payments unchanged. For each paid pair, assign to it the rows it must pay for, breaking ties once. Ignore unused pairs. At most $K$ rows are assigned to a pair. Its number of copies is at most one plus the number of assigned rows separated from the first. Linearity of expectation proves (409). The first inequality follows by merging copies. In particular some partition attains the upper estimate. No simultaneous claim over different optimal sources is needed.

Here is a version using a lower certificate on small groups. For a residual list $F$ after preliminary payments let $p(F)$ be its pair-only cost. Define $L_Z(F)$ as the maximum sum of exact pair costs of sublists of at most $Z$ rows such that no pair occurs in two different sublists. Then
$$
       L_Z(F)\le p(F)\le L_Z(F)/(1-2K^2(K-1)\eta)
                                                               \tag{410}
$$
when $2K^2(K-1)\eta<1$. The first inequality holds because the sublists cannot share payments. For the upper bound draw the partition and erase each row sharing any pair with a row in another group. Each row has at most $K(K-1)$ neighbors, so the expected number erased is at most $2K(K-1)\eta |F|$. The remaining groups qualify for $L_Z$. Each erased row can be paid for individually and $|F|\le K p(F)$ by BI.3. Take expectations and rearrange to obtain (410).

Let $L$ be the minimum of preliminary cost plus $L_Z(F)$ over all cap and local site choices, with $F$ the unpaid rows. Thus
$$
           (1-2K^2(K-1)\eta)U_s\le L\le U_s.                   \tag{411}
$$
For fixed $k$ one may make the error arbitrarily small with group size depending only on $k$ and the tolerance. On a BF family with the B1 gap, $U_s=ms$. Consequently for **every** preliminary choice of cost $c$ there are pair-disjoint sublists of bounded size with summed pair cost at least $(1-2K^2(K-1)\eta)ms-c$. In fact applying (410) directly gives $(1-2K^2(K-1)\eta)(ms-c)$ when $c\le ms$. Conversely, if for some preliminary choice the maximum such sum is strictly below this last threshold, (410) gives the strict upper bound (259) with $\theta=1$. The statement concerns disjoint payment options across sublists. Inside each sublist a payment can cover multiple rows.

The outer minimization and the arithmetic estimate needed to beat the threshold remain open. A relative approximation alone cannot detect a saving of one when $ms$ grows. In particular the partition argument does not permit paying for a local site separately in each group at negligible cost.
