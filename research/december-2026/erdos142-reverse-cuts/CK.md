### CK. Reverse cuts, cyclic windows and the second rank difference

For triples put $r(l)=r_3(l)$, including $r(0)=0$. Use the free source $A$ and odd height $1\le h\le n$ of CJ. For $h\le b\le n$ write $I_b=[b-h,b)$ and form the reverse cut
$$
 R_b=((A+h)\cap[0,b))\cup(A\cap[b,n+h)).
$$
It lies in $[h,n)$ and has $|A|-|A\cap I_b|$ sites. Unlike (421), this cut uses each surviving source exactly once.

#### CK.1 · An exact separation by span

The projected triples of all $R_b$ are exactly the odd-defect rows whose ordered endpoints $x<z$ satisfy $z-x>h$. Indeed their target endpoints must be $x+h,z$, in that order. For signed defect $x+z-2y=h$ their center is $y+h$ and the cuts are $y+h<b\le z$. For sign $-h$ their center is $y$ and the cuts are $x+h<b\le y$. In each case all $(z-x-h)/2$ cuts lie in $[h,n]$. The converse follows since the two parts separately are free.

For $z-x=h$ the center in source coordinates equals an endpoint, giving the pair $\{x,x+h\}$. If $z-x<h$, all three sites fit in an interval of length $h$ because their span is $(z-x+h)/2<h$. Conversely in such a window a nonconstant modular triple modulo $h$ has distinct endpoints and an integer second difference of absolute value below $2h$. Zero is excluded by freeness. Consequently
$$
 D_h=\bigcup_b \operatorname{proj}\mathcal A_3(R_b)
       \ \cup\ \{\{x,x+h\}:x,x+h\in A\}
       \ \cup\ \bigcup_b\mathcal A^{\rm cyc}_3(A\cap I_b;h),     \tag{425}
$$
where the two progression families record supports. The three families have distinct span ranges, though windows within the cyclic term can overlap. This formulation permits an upper test by taking a union of payments for the three families. The reverse term can use CJ's crossing matching formula without duplicated sites inside a cut. On a BF source with $q\mid h$ the middle family is empty by injectivity.

#### CK.2 · A two-sided rank test

Let $P$ hit $D_h$, $E=A\setminus P$, $w_b=|E\cap I_b|$ and $e=|E|$. Apply both cuts to $E$. The forward cut in length $n+h$ and the reverse cut in length $n-h$ are free, hence
$$
          e-r(n-h)\le w_b\le r(n+h)-e.                         \tag{426}
$$
Thus with $\operatorname{osc}(w)=\max_b w_b-\min_b w_b$,
$$
             2|P|\ge 2|A|-r(n-h)-r(n+h)+\operatorname{osc}(w).
                                                                    \tag{427}
$$
In particular for disjoint or overlapping windows $I_b,I_c$ we can use the original occupancies directly:
$$
 2|P|+|P\cap(I_b\setminus I_c)|
 \ge 2|A|-r(n-h)-r(n+h)+|A\cap I_b|-|A\cap I_c|.                \tag{428}
$$
Indeed insert $w_b-w_c$ in (427) and drop the nonnegative payment on $I_c\setminus I_b$ from the resulting right side. For a list of ordered window pairs whose positive differences $I_b\setminus I_c$ are disjoint, the extra payment on the left sums to at most $|P|$ over the entire list.

There is an integer improvement even if the retained window oscillation is unknown. No two sites of $E$ differ by $h$ by (425). Therefore
$$
 \sum_{b=h}^{n-1}|w_{b+1}-w_b|
     =|E\cap[0,n-h)|+|E\cap[h,n)|.                              \tag{429}
$$
The two indicators entering the difference cannot both equal one. For $2h\le n$ and $e>0$ the right side is positive, so the oscillation in (427) is at least one. In particular a nonempty genuine maximum avoiding the defect at such a height requires $r(n-h)+r(n+h)\ge2r(n)+1$.

#### CK.3 · Consequence for the combined test

For a common filtered maximum $A$ with both lifts fitting, set $j=r(n)-|A|$. Every local cover at height $h$ has cost at least
$$
 \max\left(0,\frac{2r(n)-r(n-h)-r(n+h)-2j+
          \operatorname{osc}((|A\cap I_b|)_b)}{3}\right).       \tag{430}
$$
Use maximizing and minimizing windows in (428). With a common pair multiplicity bound $D$ the sum of these lower bounds divided by $D$, each capped separately at $s$, is a lower bound on $U_s$ by the conversion in BF.4. When only clipped rows are available one must first charge the missing sites, for example by including a common suffix in $j$ and restricting to the remaining rows. This is a necessary rank and occupancy test. It cannot yield the required strict upper bound by itself. In particular (425) still needs small covers of both the cyclic windows and the reverse crossings.

The finite check covers 1,758 source-height cases and 11,941 source covers in lengths three through nine. It compares (425) to direct signed defects, checks reverse crossings separately and verifies (426), (427) and (429) using exact interval ranks.

### DG. Choosing pair payments after local orders

Fix uncapped heights $J$ in (260). Write $W_h$ for the distinct mixed supports at height $h$ and $B(J)$ for their combined minimum cost. Independently order sites uniformly at each height. Group rows by height and earliest site. For a pair set $P$, let $g(P)$ count groups containing a row avoiding all of $P$. Write $W_h(P)$ for the avoiding rows and $E(W)$ for the expected number of groups at one height. Then
$$
 B(J)\le\left\lfloor\mathbb E\min_P(|P|+g(P))\right\rfloor
 \le\left\lfloor\min_P\left(|P|+\sum_h E(W_h(P))\right)\right\rfloor. \tag{522}
$$
Pay the earliest site of each surviving group locally. Deleting hit rows preserves every remaining winner, proving the second inequality by fixing $P$ before averaging. A pair hitting only one labelled row can always be replaced by its winner.

Here is an explicit saving from the first bound. Fix initial pairs $P_0$, write $V_h=W_h(P_0)$ and assign each remaining row to one contained pair $p$, forming parts $D_{hp}$. Let
$$
 a_{hp}=E(V_h)-E(V_h\setminus D_{hp}).
$$
This counts in expectation the groups wholly assigned to $p$. In each realization pay $p$ if it has at least two such groups across heights, replacing their local payments. These groups are disjoint across pairs. If the count is $r$, the saving is $r-1_{r>0}$. By independence across heights and the first moment bound, the middle term of (522) is at most
$$
 \left\lfloor |P_0|+\sum_h E(V_h)-
 \sum_p\left[\sum_h a_{hp}-1+\prod_h(1-a_{hp})_+\right]\right\rfloor. \tag{523}
$$
Each bracket is nonnegative and strictly positive for two positive entries. For distinct triples every nonempty part gives a positive entry. Put the two other sites of a chosen triple last and its third site immediately before them. Only that triple can have this third site as winner. Thus DF computes a guaranteed discount for any fixed assignment on injective triples.

For nonempty $W$ let $W_x$ delete rows containing $x$. Conditioning on the first active site gives
$$
 E(W)=1+\operatorname{mean}_{x\in\cup W} E(W_x),\quad E(\varnothing)=0. \tag{524}
$$
Recursively paying a minimizer of $E(W_x)$ costs at most $\lfloor E(W)\rfloor$ by induction. It can miss the local optimum even with favorable ties. At $n=23$, take $A=\{0,1,3,9,12,13,19,20,22\}$, $q=h=15$, clip at 46. With no prepaid pairs the residual expectations in site order are
$$
 (11/3,418/105,47/15,103/30,16/5,49/15,52/15,3,163/42).
$$
Choosing 20 leaves all triples of $\{0,3,9,12\}$ and the disjoint triple $\{13,19,22\}$, requiring three more payments. Yet $\{3,12,13\}$ covers everything and the residual lower bound proves optimality. The check below verifies maximal size by excluding all ten-subsets. This example concerns the local rule alone.

[Check](check.py) · [Output](checks.log). On DF's 493 instances the middle floor in (522) is exact 471 times versus 438 on the right. The unrounded value improves 87 times. Minimizing over repeated pairs prepaid and breaking local ties favorably gives 493 matches. The check enumerates group laws by (524), recording the rows removed at each step.

Quantitatively, if a chosen site belongs to $d$ triples, condition on its priority $1-u$ and on beating its two partners. By (521) each partner appears with it in at most three triples, so at most four competitors share a partner. The chance of winning another row is at most $4u+du^2$. Integrating $u^2/2$ up to $1/(16\sqrt d)$ gives $a_{hp}\ge d^{-3/2}/24576$.
