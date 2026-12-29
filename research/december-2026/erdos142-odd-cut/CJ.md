### CJ. Odd defects as crossings of interval cuts

For triples one can dispense with the even-defect alternative of BC.1 when characterizing the odd cover. The comparison below uses the free rank at the intermediate length $n+h$. The rank bound and the upper test point in different directions.

#### CJ.1 · A family of cuts representing all the rows

Take a free $A\subseteq[0,n)$ and an odd $1\le h\le n$. Write $D_h$ for its supports of $|x+z-2y|=h$, including repeats. For an integer $h\le b\le n$ form
$$
 T_b=(A\cap[0,b))\cup((A+h)\cap[b,n+h)),\quad
 |T_b|=|A|+|A\cap[b-h,b)|.                                    \tag{421}
$$
Map sites to their sources by subtracting $h$ on the right only. Both parts are free, hence every triple crosses the cut. Its endpoints lie on opposite sides, so undoing the translation gives defect $h$ in absolute value, regardless of the side of the center.

Take $r=(h+1)/2$ and any cuts including $h,n$ with successive gaps at most $r$. The union of the projected triple families is **exactly** $D_h$. Indeed orient the endpoints so $x<z$, possible by oddness. Use target endpoints $x,z+h$. For positive signed defect the center is $y+h$ and the admissible cuts are $x<b\le y+h$. For negative signed defect the center is $y$ and the cuts are $y<b\le z+h$. Each range has $(z+h-x)/2\ge r$ integer choices. For the positive sign the upper endpoint is at least $h$ and the lower open endpoint is less than $n$. The negative sign has the same property. Hence clipping either range to $[h,n]$ retains a boundary cut or the full range. This proves the assertion. One may use $1+\lceil(n-h)/r\rceil$ cuts, including just one if $h=n$.

#### CJ.2 · Two-sided bounds and a sufficient test

Let $c_b$ be the minimum number of physical sites hitting the triples of $T_b$, and $\tau_h$ the source cover cost of $D_h$. For any such grid $G$,
$$
 \max_{b\in G}\frac{|T_b|-r_3(n+h)}2
 \le \frac12\max_{b\in G}c_b\le\tau_h
 \le\sum_{b\in G}c_b .                                         \tag{422}
$$
Indeed a source payment removes at most two copies per cut. Conversely projecting all physical covers clears every source support by CJ.1. Each $c_b$ equals the minimum matching number over projections of each triple to one pair straddling the cut. A graph cover suffices, and any optimal physical cover gives such a projection by including one of its paid sites and a site on the opposite side. Apply BD.1. The sum can be reduced to the size of the union of the projected payments.

More explicitly if $P$ is any source cover then every length-$h$ window $I$ satisfies
$$
 |P|+|P\cap I|\ge |A|+|A\cap I|-r_3(n+h).                     \tag{423}
$$
Use the cut at its right endpoint and count the extra deleted copies exactly. For $j$ disjoint windows, summing gives
$$
 (j+1)|P|\ge j(|A|-r_3(n+h))+\sum_I |A\cap I|.                 \tag{424}
$$
Also $(A\setminus P)\cap I$ is triple-free modulo $h$ since an integer second difference on $I$ is strictly smaller than $2h$ in absolute value, and $0,\pm h$ are all excluded for distinct endpoints. Thus disjoint windows give the additional lower bound $\sum_I (|A\cap I|-r_3^{\rm cyc}(h))_+$, where the cyclic rank excludes nonconstant modular triples.

On a BF source after the common deletion, actual clipped mixed supports at height $h$ are contained in $D_h$. Thus a grid with projected union cost below $s$ gives (259) for $\theta=1$ by paying the cap elsewhere. More generally, before enlarging the common deletion, a union cost at most $\delta g/8-|S_q|$ allows adding that union to the common deletion and emptying this height. These tests do not need a suffix deletion. In the reverse direction, if all lifts fit, the families coincide by BC.2, so (423) and (424) apply directly to the mixed cover.

The grid eliminates even defects from the representation but the sum in (422) can overpay. In particular a uniform bound on the projected union for a suitable maximum is still missing. The finite test enumerates all free subsets at lengths three through nine and all odd heights up to the length. It checks the union identity for the stated regular grid and for all cuts, the sizes in (421) and the cyclic conclusion when the defect family is empty.

### DF. Exact expected local cost for triples

Use $k=3$ on the injective BF source. Fix retained heights $J$ and global payments $P$. After dropping every row containing a pair in $P$, keep the actual residual source triples at each height. Give each site an independent uniform priority and pay the earliest site on each triple once per height. This uses individual triples, not the common positions in (518).

For $x,h$ join $y,z$ whenever $\{x,y,z\}$ is residual at $h$. Write $i_j$ for the number of independent $j$-sets of this graph on its $l$ active vertices. The exact probability that $x$ is paid here is
$$
 p_{xh}=1-\frac1{l+1}\sum_{j=0}^l i_j/\binom lj,\qquad
 U_s\le s(m-|J|)+|P|+\left\lfloor\sum_{h\in J,x}p_{xh}\right\rfloor. \tag{520}
$$
Indeed the sites later than $x$ must be independent for it to escape payment. Their number is uniform and given that number the subset is uniform. An empty graph costs zero. The bound follows by averaging. It improves or ties (519) applied to individual triples by the same positive correlation argument.

#### DF.1 · Evaluating the probabilities

The graph has a special form. The nonzero differences $a=y-x,b=z-x$ modulo $q$ on any edge satisfy
$$
                 b=-a,\quad b=2a,\quad\text{or}\quad a=2b
                 \pmod q.                                      \tag{521}
$$
These are the three midpoint roles. Group differences by the unordered classes $\{\pm a\}$. Each class has at most two sites by injectivity. Doubling permutes classes since $q$ is odd. Edges stay within a class or go to a neighboring class of this permutation. Keep just the occupied classes, so gaps in an orbit split it into paths, with a cycle if all are present.

For each path store a polynomial for each independent subset $S$ of the current class, counting independent sets so far by size with final subset $S$. Start with $z^{|S|}$. For each next subset $T$, sum the preceding polynomials over compatible $S$ (no joining edge), then multiply by $z^{|T|}$. Sum final states. For a cycle fix the first subset in turn and require final compatibility with it. Single classes and two-class cycles can use the path rule. Multiply component polynomials to obtain the $i_j$. Each update counts each admissible extension once. This takes polynomial work, including composite moduli without enumerating empty classes.

#### DF.2 · Choosing pair payments

Assign each row one authorized pair. For a subset $Q$ of authorized pairs left unpaid, compute (520) on precisely the rows assigned to $Q$. The sum of probabilities plus the number of paid pairs is submodular in $Q$. Indeed for fixed priorities each local payment contributes an indicator that $Q$ intersects the set of pairs assigned to rows won by that site. Such an indicator has decreasing marginal increments, averaging preserves this and the pair cost is affine. This gives a computable objective for fixed assignments. Allowing all assignments recovers the best expected bound over unrestricted pair choices, since each hit row may designate one of its paid pairs. This does not make the expectation equal the optimum.

[Check](check.py) · [Output](checks.log). On 493 nonempty instances from exact maxima through length 16 the check verifies (521) and compares (520) by subset enumeration with inclusion-exclusion. Trying subsets of pairs occurring more than once improves the expected cost in 259 instances. Its floor equals the exact uncapped minimum in 438. These computations take all heights uncapped and do not establish an asymptotic saving.
