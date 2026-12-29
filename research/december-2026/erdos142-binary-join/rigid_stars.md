### Simultaneous short-relation exclusion around a common site

Use the density-qualified block drop, parameters $n,g,D,B,Q,\eta$ and successful representatives of the rigid rounds argument below. Write $\rho=g/n$. Fix an integer $R\ge2$ with $(k-1)R\le\lfloor D/k^2\rfloor$, and let
$$
 M=\left\lfloor\frac{\log(1/\rho)}{4(k-1)\log(2R+1)}\right\rfloor .
$$
For fixed $R$ this tends to infinity. One can select $M$ distinct good moduli with **one** source matching of size $\gg_{k,\eta}g$ per modulus so that at every site $x$ all differences $y-x$ to other sites in all incident tuples, indexed with multiplicity, have no nonzero integer relation with coefficients of magnitude at most $R$. This controls relations among different tuples, not just within each tuple. In particular no pair repeats. The tuples can additionally be restricted to a nonempty subfamily of minimum positive site degree $\gg_{k,\eta}M$.

**Counting one proposed relation.** Fix a root $x$, a slot $r$ for it, a nonconstant modular label sequence $u_l$, and coefficients $a_l$ for $l\ne r$ bounded by $R$, not all zero. Prescribe
$$
 \sum_{l\ne r}a_l(x_l-x)=C
$$
for any fixed integer $C$. A physical progression with step $p$ has
$$
 D(x_l-x)=(l-r)p-q(b_{u_l}-b_{u_r}).
$$
Consequently $A p-Fq=DC$ where $A=\sum a_l(l-r)$ and $F=\sum a_l(b_{u_l}-b_{u_r})$. If both vanished the proposed left side would vanish identically on this label sequence. Such a sequence cannot contribute a tuple on any good remainder, by the single-tuple rigidity below with root coefficient $-\sum a_l$. If $A=0$ and $F\ne0$, at most one modulus is possible. Otherwise choose $l\ne r$ with
$$
 (l-r)F-A(b_{u_l}-b_{u_r})\ne0.
$$
Such a slot exists because the label offsets are not affine. The two equations determine $q$ from $x_l$, giving at most $g$ possibilities. Summing over slots for the root and over label sequences costs at most $kD^2g$ possible moduli per prescribed coefficient pattern and target. For each modulus fix in advance a single matching of size at least $\lambda g$ from the rigid rounds construction, where $\lambda>0$ depends only on $k,\eta$. At most one of its tuples uses the given root.

**Induction.** After $s<M$ choices, each root has at most $(k-1)s$ old indexed differences. A new relation must involve the new tuple. Thus there are at most $(2R+1)^{(k-1)(s+1)}\le\rho^{-1/4}$ choices of coefficients, including those determining the old target $C$. Over all $g$ roots, the total number of spoiled matching entries across the remaining moduli is at most $kD^2g^2\rho^{-1/4}$. There are still $\gg Q/D$ candidates since $M=O(\log n)$ and $Q=n^{1-o(1)}$. The mean number spoiled divided by $g$ is therefore
$$
 O_k(D^3 B^2\rho^{3/4})=o(1)
$$
by the parameter choice below. Select a modulus losing at most this mean and discard all spoiled entries. Within its matching the tuples are disjoint, so no further relation through a common root is introduced. This proves the assertion with at least $\lambda g/2$ tuples per modulus.

**A core and a counting limit.** Iteratively discard all tuples through any site of positive degree below $\lambda M/4$. At most $g$ sites are processed, so at least $\lambda Mg/4$ tuples survive. At a remaining root of degree $h$ there are $(k-1)h$ distinct neighbors. All sums of their differences with coefficients in $\{0,\ldots,R\}$ are distinct, giving
$$
 (R+1)^{(k-1)h}\le 1+2nR(k-1)h.
$$
This elementary bound allows degree of order $\log n$ for fixed $R$, whereas the construction forces only order $\log(n/g)$. It does not contradict the drop. The selection here is separate from the larger collection below and does not assert simultaneous exclusion through roots in that entire collection.

[Elimination check](../erdos142-binary-join/rigid_stars.py) · [Output](../erdos142-binary-join/rigid_stars.log) cover 882,740 nonzero-slope cases of the determinant identity.
