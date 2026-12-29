### Joint constraints across physical strides from odd subdivisions

Use the ordinary two-copy lifts of the common trimmed source $Y$ below, with height list $H$ of size $M$. For positive odd $T$ put
$$
 R_T=\#\{x:x,x+T\in Y,\ \exists y\in Y,\ |2x+T-2y|\in H\}.
$$
In each height independently take a maximal family of physically disjoint $k$-term progressions. Let $p_D$ count selected progressions of physical stride $D$ over all heights. For every fixed $k\ge3$,
$$
 \sum_D p_D\ge(2-o(1))M\delta g/k,\qquad
 \sum_{\substack{a\mid T\\2a<k}}(k-2a)p_{T/a}\le R_T .
$$
Only the first bound assumes the B1 gap. The second couples different strides beginning at $k=7$. It applies even when selected words at different heights share sources.

**Proof.** All physical strides are odd. Deleting the selected physical sites kills every progression by maximality, giving the first inequality. In a selected word of step $D$, sample indices $i,i+a,i+2a$ for odd $a$ with $aD=T$. The outer sites have the same row and give sources $x,x+T$. The middle site in the opposite row gives $2x+T-2y=\pm h$. The source $y$ is unique since its residue is fixed modulo the odd separating modulus. The absolute defect recovers the height and its sign recovers the outer row. Thus a repeated charge to $x$ at $T$ would share a physical site at the same height. Disjointness forces the same selected word, and the step and starting position then force the same sample. This proves the joint inequality. The same argument permits nonnegative weights on words of total weight at most one at each physical site per height, for the second inequality.

**A sufficient weighted test.** Let $w_T\ge0$ and require
$$
 \sum_{a\ {\rm odd},\,2a<k}(k-2a)w_{aD}\ge1
$$
for each stride occurring in any lift. Then $\sum_T w_T R_T$ bounds the selection size from above. A bound below $(2-\epsilon)M\delta g/k$ for fixed positive $\epsilon$ would contradict B1. Uniform weights give the necessary total
$$
 \sum_T R_T\ge \left(\sum_{a\ {\rm odd},\,2a<k}(k-2a)\right)(2-o(1))M\delta g/k .
$$
The elementary upper bound by the product of the even and odd source counts remains too large. The weighted criterion is sufficient only. In particular, when $k\le6$ it gives no coupling between different strides.

[Direct checks](../erdos142-binary-join/stride.py) · [Output](../erdos142-binary-join/stride.log) test the counting inequality on 420 small inputs without requiring source freeness for the odd-stride selections. A separate seven-free source realizes equality at $T=3$ with one word of stride one and one of stride three. Consequently replacing the sum by an independently smaller capacity at that stride needs additional hypotheses.

