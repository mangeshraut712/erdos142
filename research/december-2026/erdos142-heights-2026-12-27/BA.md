### BA. Removing repeated sites and extra linear relations at every fixed length

**27 December 2026.** The [OpenAI research summary, §§31 and 38](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf) motivates keeping the exact equations separate from the estimates used to discard exceptional cases. Here a single deletion pays for all the relevant equations at a given height. The finite lemma below is elementary. The asymptotic applications use the quantitative hypothesis of AG.2, as [stated in the manuscript](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/09-consequences.tex). The [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) covers the reciprocal-sum conclusion only.

#### BA.1 · One deletion for all bounded rational differences

Let $Y$ be a finite set of integers with maximum degree at most $w$ in its hypergraph of increasing $k$-term progressions. This holds for every optimizer of $C_w$ by deleting one site. Let $\mathcal A$ be an arithmetic progression of $M$ distinct positive heights. For integer $R\ge1$ put
$$
 \mathcal R_R=\{a/b:1\le |a|\le R,\ 1\le b\le R,\ a,b\in\mathbb Z\}.
$$
For each $h$ remove all $x\in Y$ for which $x+rh\in Y$ for some $r\in\mathcal R_R$. Call the removed set $Z_h$. Then
$$
 \boxed{\displaystyle
 \frac1M\sum_{h\in\mathcal A}|Z_h|
 \le 2R^2(1+(k-1)w)|Y|\,\frac{r_k(M)}M .}                      \tag{239}
$$
For fixed $x$ and nonzero $r$, the integral values of $x+rh$ form an arithmetic progression of at most $M$ terms, possibly empty. Indeed integrality restricts the index to a single congruence class if solvable. The map is injective. In the intersection with $Y$, repeatedly select a site and discard it and all partners on its incident edges in the induced hypergraph. Each round costs at most $1+(k-1)w$ sites and the selected set is free. By rescaling it has size at most $r_k(M)$. Summing over $x$ and at most $2R^2$ rational numbers proves (239). Both signs are included, so this already removes both ends of every offending pair.

#### BA.2 · Which relations can survive

Consider any ordered word on $Y\setminus Z_h$ with
$$
 y_j+y_{j+2}-2y_{j+1}=h c_j,\qquad 0<|c_0|,\quad
 c_j\in\mathbb Z,\quad |c_j|\le C.
$$
Write $d=y_1-y_0$, $u_0=u_1=0$, $u_{j+2}=2u_{j+1}-u_j+c_j$. Then
$$
 y_i=y_0+i d+h u_i,\qquad
 u_i=\sum_{j=0}^{i-2}(i-1-j)c_j,\qquad
 |u_i|\le C\binom{k-1}{2}.
$$
Take $B\ge1$ integral and $R\ge kB\max\{k,C\binom{k-1}{2}\}$. First $d\ne0$, since otherwise $y_2-y_0=h c_0$ would have been removed. For every integer vector $\lambda$ with $\sum_i\lambda_i=0$ and $|\lambda_i|\le B$,
$$
 \boxed{\displaystyle
 \sum_i\lambda_i y_i=0
 \quad\Longleftrightarrow\quad
 \sum_i i\lambda_i=\sum_i u_i\lambda_i=0 .}                     \tag{240}
$$
Indeed, writing the two sums as $a,b$, the equation is $ad+bh=0$. If $a\ne0$ this requires $d/h=-b/a\ne0$, a forbidden ratio by the bounds on $a,b$. When $a=0$, $h>0$ forces $b=0$. The converse is immediate. Applying (240) to a difference of two coordinate vectors proves that all $k$ entries are distinct.

For $k\ge4$ the qualification about forced relations matters. For instance alternating second differences $h,-h$ imply $y_0-y_1-y_2+y_3=0$ identically. The deletion cannot eliminate that relation while keeping a word. Equations (239)–(240) cover every allowed coefficient vector and defect pattern simultaneously without a factor for the number of patterns.

#### BA.3 · Application to the one-optimizer prime test

Assume the hypotheses of AY.3 and $r_k(M)/M\le C_k\exp(-c_k(\log M)^{\varepsilon_k})$ from AG.2. Fix $D>0$, $\gamma>1/\varepsilon_k$, put $B=\lceil(\log N)^D\rceil$ and take any progression of
$$
                         M\ge\exp((\log\log N)^\gamma)
$$
positive heights satisfying the clipping bound in AY.3. Use the coprimality convention of AY.4. Take $C=26P^2$ and the least allowed integer $R$ in BA.2. For each fixed shorter optimizer $Y$ the same greedy argument gives $|Y|\le(1+(k-1)w)r_k(n)\le(1+(k-1)w)F$. Consequently
$$
 \frac{P}{MF}\sum_h |Z_h|
 \le 2PR^2(1+(k-1)w)^2 C_k\exp(-c_k(\log M)^{\varepsilon_k})
 =o((\log N)^{-J})
$$
for every fixed $J>0$. Indeed $P,w,R$ are polylogarithmic and $\gamma\varepsilon_k>1$. For all but $o(M)$ heights we have $|Z_h|\le\tau F/(16P)$ by Markov's inequality. The exceptional heights may depend on $Y$ and the progression. For every remaining admissible height and every $S\subseteq Y$ with $|S|\le\tau F/(16P)$, (229) applied to $S\cup Z_h$ implies
$$
 \boxed{\displaystyle
 D_h(Y\setminus(S\cup Z_h))\ge\tau w F/8 .}                     \tag{241}
$$
Every word counted uses $k$ distinct sites and satisfies (240) for its label pattern. In particular there is a site-disjoint family of at least $\tau F/(16kP)$ such words before the additional deletion $S$. Otherwise remove the sites of a maximal disjoint family as $S$ and contradict (241). This extends the distinct-site part of AY.4 to all fixed $k$ under the stated input.

#### BA.4 · Application at the first free halving

Take the original B1 sequence, $n=\lceil N/2\rceil$, $g=r_k(n)$, $\delta=1-2^{-\sigma}$, and any maximum free $A\subseteq[n]$. Fix $\zeta>0$. Use any progression of $M$ odd positive heights in the range (234) with the size condition of BA.3. Apply (239) to $A$ with degree zero, $C=1$ and $B$ as above. Since $\delta\gg1/\log\log N$, all but $o(M)$ heights satisfy $|Z_h|\le\delta g/8$.

For such a height, even after deleting any further $\delta g/8$ source sites, there are at least
$$
                       \frac{\delta g}{4k}                       \tag{242}
$$
source-disjoint words on the surviving sites with alternating signed second differences $\pm h$ and (240). Indeed, work with the mixed progressions of the two copies in the clipped parent interval and take a maximal family with disjoint source supports. If there were fewer than $\delta g/(4k)$ words, deleting their sources would bring total source deletions below $\delta g/2$, including $Z_h$ and the extra deletion. By maximality no mixed progression survives, and the two individual rows are free. Removing each source from both copies costs fewer than $\delta g$ sites in total. Clipping costs $o(\delta g)$ by AZ.4 on the original set. The remaining free set would exceed $r_k(N)$ since $2g-r_k(N)\ge2\delta g$. Every mixed progression used here satisfies BA.2 because its first second difference is $\pm h$.

#### BA.5 · Many heights with no pair of sites used twice

One can couple the packings in (242) across heights. With the same $A$ and height progression there are
$$
                  \gg_k M/r_k(M)                                \tag{243}
$$
different heights, each with $\lceil\delta g/(16k)\rceil$ site-disjoint words as above, such that **no unordered pair of source sites occurs in two chosen words anywhere**. A common deletion of at most $\delta g/8$ sites may be prescribed before choosing the heights. Under AG.2 the number of heights grows faster than every fixed power of $\log N$. Sites individually can recur in different rounds.

**Proof of the pair bound.** Fix two distinct sites $x,z$, their ordered positions $i\ne j$ and one of the two signs of the alternating pattern. With $y_i=x,y_j=z$, the identity in BA.2 gives
$$
 y_l=x+\frac{l-i}{j-i}(z-x)
       +h\left(u_l-u_i-\frac{l-i}{j-i}(u_j-u_i)\right).
$$
Some $l$ has nonzero coefficient of $h$, since the graph of $u$ cannot be a line when its first second difference is nonzero. Over the height progression the integral values of this coordinate form an injectively indexed arithmetic progression of at most $M$ terms. At most $r_k(M)$ of them belong to $A$ by freeness. Each height fixes the entire ordered word. Allowing all positions of $x,z$ and both signs, at most
$$
                         D_2=2k(k-1)r_k(M)
$$
word occurrences can use this pair, even before enforcing (240).

**Selection.** Put $s=\lceil\delta g/(16k)\rceil$. For each good height retain $2s$ disjoint words. This is possible by (242) since $\delta g\to\infty$. There are at least $M/2$ good heights. After $r$ rounds discard the used heights and mark every remaining word sharing a pair with any selected word. At most $rs\binom{k}{2}D_2$ words are marked. If $r<M/(8\binom{k}{2}D_2)$ there are at least $M/4$ unused good heights, with fewer than $s$ marked words per height on average. Some height supplies the next $s$ unmarked words. This proves (243).

For comparison, counting available pairs only gives an upper bound $\binom{g}{2}/(s\binom{k}{2})$ on the number of rounds. There is no contradiction from these bounds alone.

**Version independent of AG.2.** The lower bound (243) itself needs no quantitative density input if repetitions within individual words are allowed. Use any progression of $M$ odd heights in (234). Take $Z_h$ empty and run the same argument from the two-copy gap at every height. The proof of the pair bound fixes two distinct sites in two positions and works with all other repetitions allowed. Even a repeated-entry word uses at least two distinct sites since its first second difference is nonzero. Supports within a height remain disjoint, and no pair of distinct sites is repeated across heights. No assertion of (240) is needed in this version.

**Remaining step.** This rules out explanations of the necessary incidence counts that rely entirely on repeated sites or additional bounded translation-invariant relations. It does not bound the remaining words from above. A failure sequence is still possible under these tests unless one can contradict a required packing, obtain the small loss in (238) for triples, or otherwise settle A1.
