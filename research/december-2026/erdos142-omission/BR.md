### BR. Using ordinary progressions to pay for mixed words

Here is an upper bound for (259) using a **shorter** optimizer. Instead of requiring independent changes to a free maximum, we start with a set that may contain ordinary progressions. The choice of which site to omit can cover a group of mixed words across several heights at no additional cost. The matching below assigns whole groups to omissions. It differs from the within-height matching of (253).

#### BR.1 · A finite upper bound and an exact version

Fix $N=2n$ or $2n-1$, $g=r_k(n)$, and a source $Y\subseteq[n]$. Partition its ordinary $k$-term progressions into $p$ nonempty classes with nonempty site intersections $I_1,\ldots,I_p$. Allow $p=0$ when there are no progressions. Choose one $x_i\in I_i$ per class and put $A=Y\setminus\{x_i:1\le i\le p\}$. Every such $A$ is free and has at least $g-d$ sites, where
$$
                    d=g-|Y|+p\ge0 .                             \tag{317}
$$
If $d=0$, all these choices give genuine maxima and the $I_i$ are pairwise disjoint, since repeating an omission would exceed $g$. More generally the smallest possible $p$ is $|Y|-r_k(Y)$ where $r_k(Y)$ denotes the largest free size inside $Y$. Indeed a minimum ordinary cover gives the classes by assigning each progression to a covering site. The reverse follows by choosing the omissions.

Use the actual clipped mixed supports of $Y$ at the $m$ odd heights of $H$, with any fixed preliminary site deletions for the mixed problem only. Keep height labels and allow repeated entries within words. On removing sites from $Y$, the mixed rows remaining are exactly those whose supports avoid the removals. Ordinary progressions within either copy disappear after the omissions.

Pick retained heights $J\subseteq H$ and partition their mixed rows into nonempty groups $G$, each with a nonempty common site set $T_G$. Give group $G$ cost $c_G=1$ if $|T_G|\ge2$, and otherwise cost equal to the number of distinct heights in $G$. These are valid fallback payments. Use one common global pair in the first case and one local payment of the common site at each represented height in the second. Join $G$ to index $i$ when $T_G\cap I_i\ne\varnothing$. Write $\nu_c$ for the maximum sum of $c_G$ over matched groups in a matching to distinct indices. Then
$$
 \boxed{\displaystyle
 \min_{x_i\in I_i} U_s(A)
 \ \le\ s(m-|J|)+\sum_G c_G-\nu_c .}                           \tag{318}
$$
Here $U_s$ is the same capped functional (260), also defined for a smaller free source. For each matched group choose the omission at the intersection witnessing its edge. Complete the choices arbitrarily. Every matched group disappears. Pay for the other groups as specified, ignoring any unused resources. If $d=0$, a right side strictly below $ms\theta$ proves (259) for a genuine maximum, with the multiplicity bound underlying $\theta$ valid for that outcome.

For fixed ordinary classes, minimizing the right side over $J$ and the mixed grouping gives **equality**. Take optimal omissions and an optimal cover on its retained heights. Assign each absent row to one omission that kills it and group by omission. These groups match to distinct indices. Group surviving rows by a paying resource. Each resulting group has cost one, since a local payment fixes a height and a global pair fixes two sites. This gives the reverse bound. A useful sufficient certificate needs only a single grouping, with no claim that finding the best grouping is easy.

#### BR.2 · A necessary obstruction on a near-maximum source

For unit costs write $\Gamma(\mathcal F)$ for all indices adjacent to a set of groups $\mathcal F$. The unpaid count after maximum matching is
$$
 \sum_G c_G-\nu_c=\max_{\mathcal F}(|\mathcal F|-|\Gamma(\mathcal F)|)
 \qquad(c_G=1\text{ for every }G).                              \tag{319}
$$
Every matching misses at least this many groups. Starting from unmatched groups of a maximum matching and following alternating paths reaches only matched indices, since otherwise one could augment. All neighbors of the reached groups are reached, and every reached index is paired to a reached group. This realizes the deficit including the case of a perfect matching on the group side.

Let $\ell=1-r_k(N)/(2g)$. Suppose clipping loses at most $b_h$ target sites at height $h$ and the preliminary source deletions there cost at most $a_h$ sites. These bounds may be taken on $Y$ itself. Let $D\ge1$ bound the number of heights using any pair after the omissions, uniformly for the outcomes considered. Then
$$
 \ell g\ \ge\ d+\max_h(a_h+b_h/2)+Ds
 \quad\Longrightarrow\quad
 \sum_G c_G-\nu_c\ge s|J|\quad\text{for every grouping}.         \tag{320}
$$
Indeed every local cover must cost at least $\ell g-d-a_h-b_h/2$ since deleting it from both copies leaves a free set in $[N]$. Apply (256) at demand $s$ and offset zero to get $U_s(A)=ms$ for every outcome, then apply (318). Thus even with $d>0$ a grouping beating this bound refutes the assumed halving loss under the displayed budgets. It need not supply a maximum of size $g$.

**A price with an explicit deficit allowance.** Choose any optimizer $Y$ of $C_t(n)$ for $1\le t<2$. Every degree is at most $t$ by one-site deletion, so ordinary edges are disjoint. Use one class per edge, $p=e_k(Y)$. Removing one site per edge leaves exactly $|Y|-p$ free sites, and $|Y|\ge kp$. Consequently
$$
 0\le d=(1-1/t)p-(C_t(n)-g)\le (1-1/t)g/(k-1).                 \tag{321}
$$
At $t=1$ this gives the exact maximum family of V. At $t=(1-(k-1)\delta_c/4)^{-1}$, eventually below two, we have $d\le\delta_c g/4$ on BQ lengths. Take $s=\lceil\delta_c g/(16k)\rceil$. If $D\le k$ and $\max_h(a_h+b_h/2)\le(1/4+o(1))\delta_c g$, (320) holds since $\ell\ge\delta_c$ and $\delta_c g\to\infty$. In particular the test (319) now requires a deficient subfamily of size excess at least $s|J|$ for **every** unit-cost grouping. The hypothesis on $D$ must be checked. For instance the injective projection of BF.2 suffices after its preliminary deletion. No abundance of ordinary edges at the chosen price follows from BQ.

Under the density assumption of BF.3 the required bounds are attainable for this $Y$. Indeed $|Y|\le kg/(k-1)$, so (265) applied before any omissions gives (267) up to a fixed factor. Choose a modulus with $|S_q|=o(\delta_c g)$ and apply BF.2 to $Y\setminus S_q$. Its proof of the pair bound uses only injectivity and the index units. For clipping, $Y$ is the union of two free sets, the remainder after one omission per edge and the omitted sites themselves, since the only edges of $Y$ are the disjoint listed ones. The suffix bound in AZ.4 applies to each set separately by the interval rank bound there. Thus $b_h=o(\delta_c g)$ uniformly and the same modulus works for all choices of omissions.

#### BR.3 · A finite example requiring joint payments for a specified outcome

Let $k=3$, $n=8$, $N=16$, $Y=\{0,1,3,4,6,7\}$. Its only ordinary triples are $(0,3,6)$ and $(1,4,7)$. Here $g=4$. To see the upper bound, a free five-set would have at least two sites in each parity since $[4]$ has rank three. By reflection assume three even sites. Their indices after division by two must be $\{0,1,3\}$ or $\{0,2,3\}$. In the first case even endpoints forbid odd sites 1 and 3. The remaining odd pair 5,7 has midpoint 6. In the second case even endpoints forbid 3 and 5 and the remaining odd pair 1,7 has midpoint 4. This rules out five. The ordinary omissions attain four, hence $Y$ is optimal at price one.

Take $H=J=\{1,3\}$ and demand two, with clipping and no preliminary deletions. Group all rows containing 0 together, then all remaining rows containing 7 together. Match these two groups to the first and second ordinary triples respectively. Omit 0 and 7, giving $A=\{1,3,4,6\}$. The surviving supports, with repeated coordinates collapsed, are
$$
 \begin{array}{c|l}
 1 & 134,\ 136,\ 146,\ 34,\ 346\\
 3 & 14,\ 36 .
 \end{array}
$$
Here $134$ denotes $\{1,3,4\}$ and similarly for the others. Assign these rows to the first contained pair in the list $14,36,34$. These three groups cost one each. Formula (318) gives a strict bound $3<4$. Both individual covers cost two, since the first list has empty intersection and is hit by 3 and 4, and the second consists of disjoint pairs. Two payments covering the latter would have to be the global pairs 14 and 36 to cover any first-height rows with both payments, and they miss 34. If only one payment serves the first height it already fails. Thus $U_2(A)=3$. The pair multiplicity is at most two, so the strict target with $\epsilon=1$ is four.

This example concerns the specified omissions. Other choices can give cheaper outcomes. The demand is a finite test value, not the asymptotic demand in (243). The [enumeration](../erdos142-omission/checks.log) includes all nine choices and verifies both the matching upper bound and exact cost on smaller instances. The remaining problem is to construct a grouping with sufficiently small deficit for the genuine interval sources on the BQ sequence, or to find another contradiction.
