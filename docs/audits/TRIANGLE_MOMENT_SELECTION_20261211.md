# Large phases from higher moments of the negatively aligned frequencies

11 December 2026. A cubic deficit in the original tent selects a single large phase when the participating frequencies have bounded additive representation counts and bounded participation in negative triangles. On a reachable family with a bounded number of such frequency classes, the resulting correlation is at least a constant times $a^{1+1/k}$ for any fixed integer $k>2$ for which the bounds hold. At $k=6$ the estimate on the curvature error holds uniformly even on the full T5 domain. This gives a quantitative alternative involving genuine additive relations when phase selection fails.

## A weighted degree for negative triangles

Use the [signed cubic sum and its tent expansion](CUBIC_SELECTION_20261211.md). Write $Q(\alpha)=\mathbb E_p u(x)e_p(-cx^2-zx)$ for $\alpha=(c,z)$, $u=1_A-a1_\Omega$, $w=|\Omega|/p$, $U=wa(1-a)$, and $\delta=\max |Q|/w$. Let the measured deficit satisfy $-Y\ge D=a^3w\mu$, where $\mu$ is the persistent tent mass. The earlier proof supplies this deficit on the reachable low-mean, small-boundary branch. The finite theorem below also works whenever the displayed inequality is independently known.

Put $\tau=D/(24U)$. Keep the ordered triples $(\alpha,\beta,\gamma)$ with $\alpha+\beta+\gamma=0$, whose three magnitudes are at least $\tau$ and whose product has negative real part. For each ordered triple, the preceding paper gives its weight $W$ as the sum of four nonnegative tent-mode coefficients, each at most $\mu$. Let $K$ be the average of $W/(4\mu)$ over its six orderings, counting permutations with multiplicity. Put $K=0$ on all other triples. Thus $0\le K\le1$. For each participating frequency define
$$
 b(\alpha)=\sum_{\beta} K(\alpha,\beta,-\alpha-\beta).
$$
This weighted degree discounts triangles suppressed by the original tent. The cutoff discards at most $D/2$ in absolute mass. The product of the three magnitudes is bounded by $w\delta$ times the mean of their squares, by applying $2xy\le x^2+y^2$ after bounding each of the three factors in turn. Summing, with symmetry of $K$, gives
$$
 D/2\le 4\mu w\delta\sum_\alpha b(\alpha)|Q(\alpha)|^2,
 \qquad
 \delta\ge \frac{a^3}{8\sum_\alpha b(\alpha)|Q(\alpha)|^2}.                 \tag{1}
$$
An actual maximizing frequency in the first inequality can be chosen from the positive-degree list. The left side excludes zero because $Q(0)=0$.

## A restriction estimate using the occupied mass

For a finite nonempty set $E\subset\mathbb F_p^2$ and an integer $k\ge2$, let $m=|E|$ and let $R_k(E)$ be the maximum, over all vector sums, of the number of *unordered* $k$-element multisets from $E$ with that sum. Repetitions are allowed. Put $\sigma=p^{-1/2}$, or put $\sigma_E=0$ when all members of $E$ have the same curvature. Otherwise put $\sigma_E=\sigma$. Then
$$
 \sum_{\alpha\in E}|Q(\alpha)|^2
 \ \le\ [2aw(1-a)]^{2-1/k}
           (k! R_k(E)+\sigma_E m^k)^{1/k}.                                 \tag{2}
$$

To prove it, take arbitrary complex coefficients $v_\alpha$ with $\sum |v_\alpha|^2=1$ and $g(x)=\sum_{\alpha=(c,z)\in E}v_\alpha e_p(cx^2+zx)$. In $g^k$, group the products by their vector sum. A sum has at most $k!R_k(E)$ ordered representations. Cauchy–Schwarz within each sum, followed by summation, bounds the sum of squared grouped coefficients by $k!R_k(E)$, since the ungrouped squared products sum to one. In $\mathbb E_p|g|^{2k}$, distinct vector sums have inner product of magnitude at most $\sigma$. This follows from the complete quadratic Gauss sum, and for equal curvature and different linear frequencies the inner product vanishes. The total absolute contribution of unequal sums is at most $\sigma_E(\sum|v_\alpha|)^{2k}\le\sigma_E m^k$. Hölder now gives
$$
 |\mathbb E_p u\overline g|\le\|u\|_{2k/(2k-1)}\|g\|_{2k},
 \qquad
 \|u\|_{2k/(2k-1)}\le[2aw(1-a)]^{1-1/(2k)}.
$$
Here $|u|\le1$ and $\mathbb E|u|=2aw(1-a)$. Taking the supremum over the coefficients and squaring proves (2). The small absolute first moment of the centered indicator is important. A real field with only the same mean and variance can lack this bound.

Partition the positive-degree list into nonempty classes $E_j$ and put $b_j=\max_{\alpha\in E_j} b(\alpha)$. Substitution into (1) selects a participating phase with
$$
 \boxed{\displaystyle
 \delta\ \ge\
 \frac{a^{1+1/k}}{8[2w(1-a)]^{2-1/k}
       \sum_j b_j\,[k!R_k(E_j)+\sigma_{E_j}|E_j|^k]^{1/k}} .}             \tag{3}
$$
The classes may separate opposite frequencies or different curvatures. This matters because even an otherwise unstructured symmetric list contains the cancelling pairs $\alpha,-\alpha$. Both the classes and $b_j$ are determined from the actual frequencies. No independent distribution assumption on them enters (3).

## Size of the Gauss error on the host domain

Write $L=\log p$, $S=\log(1/w)$ and assume T5 with fixed $\epsilon>0$, $a\ge\epsilon/(2\log|\Omega|)$. The original tent has at most $2r$ factors, each of zero coefficient $(H+1)/p\ge a^2w/(48rL)$. Positivity in the persistent class gives
$$
 \log(1/\mu)\le 2r[S+\log(48r)+\log L]+4r\log(1/a).
$$
The first term is at most $L/50$. Moreover $r\log L\le(1/200+o(1))L$. If $r\le L/(\log L)^2$ this is immediate, and otherwise $\log(48r)\ge\log L-2\log\log L$. Apply T5 to $r[\log(48r)+\log L]$ in the latter case. Since $\log(1/a)\le\log L+O_\epsilon(1)$, this proves $\log(1/\tau)\le(1/25+o_\epsilon(1))L$. By the cross-curvature Gram bound, the entire cutoff list has at most $(1-\sigma)U/(\tau^2-\sigma U)\le p^{2/25+o_\epsilon(1)}$ members. Hence
$$
 \sigma |E_j|^6\le p^{-1/50+o_\epsilon(1)}.
$$
On reachable sequences $r,S=o(\sqrt L)$ one has $\tau=p^{-o(1)}$ in the sense $\log(1/\tau)=o(L)$, so the same error tends to zero for every fixed $k$. The estimates on list size require T5 and the cutoff, not progression-freeness. Obtaining the starting deficit is a separate hypothesis.

In particular, with $k=6$ a bounded number of classes with bounded $b_j$ and bounded $R_6(E_j)$ gives $\delta\gg a^{7/6}$. More generally fix a gain function $F(a)\to\infty$. A sufficient condition is
$$
 w^{11/6}\sum_j b_j R_6(E_j)^{1/6}
       \ \le\ \frac{a^{-1/3}}{F(a)} .
$$
For sufficiently large T5 inputs this yields $\delta\ge c a^{3/2}F(a)$ with an absolute $c>0$. Failure of this phase bound therefore forces a quantitative weighted-degree or six-sum multiplicity excess in **every** proposed partition of the active list on the deficit branch. Bounds on the *total number* of triangles alone can be less informative when many frequency classes each have small local participation. A uniform way to convert the excess into a cheap density increment on the current host remains open.

[Finite restriction and signed-degree checks](../../verification/scripts/verify_triangle_moment_selection_20261211.py)
