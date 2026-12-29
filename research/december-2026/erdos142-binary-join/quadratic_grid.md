### Full projected flow at every BF height on one large triple-free source

For triples there are sources of size $G=n^{1-o(1)}$ satisfying BF separation at a chosen modulus, with **$(1/3-o(1))G$ disjoint words per height simultaneously, no source pair used twice anywhere**. Thus every projection below has full flow through that demand. This does not assert maximality or saturation at most moduli.

Take a large odd $q$, $L_0=\log\log q$, fixed $\gamma>1$, $m=\lceil\exp(L_0^\gamma)\rceil$, $n=\lceil4qmL_0^2\rceil$. Use heights $q(2t+1)$ for $0\le t<m$. These have the BF.3 order with $\zeta=1$ and are $o(n/\log\log n)$. Put $d=\lceil\log_2 m\rceil$, $C=\lceil\sqrt{L_0}\rceil$, $B_j=C(d-j)^2$ for $0\le j<d$, $P=\prod_j(2B_j)$, $R=\lceil\exp(L_0^2)\rceil$ and $w=\lfloor q/(12RP)\rfloor$. Since $\log(RP)=o(\log q)$ we have $w=q^{1-o(1)}$. Take a genuine triple-free maximum $T$ in $[0,w)$.

For $u\in T$, $i=0,1,2$ and $0\le x_j<B_j$, start with $5u+i$ and append digits $x_j$ by multiplying by $2B_j$ then adding $x_j$ in increasing index order. Write $r(u,i,x)$ for the result. Use sites
$$
 a(u,i,x)=r(u,i,x)+q\left(\sum_{j=0}^{d-1}2^j x_j^2+{\bf1}_{i=2}\right).
$$
Translate by one if indexing from one. The residues before translation are distinct and below $5wP<q/(2R)$, giving BF.1 separation through $R$. The lift coefficient is at most $1+2^d C^2\sum_{\ell\ge1}\ell^4/2^\ell=O(mL_0)$. Thus the sites and both physical rows fit without clipping eventually. The size is $G=3r_3(w)\prod B_j=n^{1-o(1)}$ by the digit lower bound.

An ordinary midpoint equation forces an exact residue midpoint by the narrow range. Reading digits backwards gives a midpoint equation in each coordinate since each absolute digit defect is smaller than its radix. At the leading coordinate the tag defect has magnitude at most four, so divisibility by five forces zero, and the $u$ values coincide by freeness. On a tag progression the indicator of tag two has second difference zero for constant tags and one otherwise. The quadratic part contributes twice the weighted sum of squared coordinate steps. Hence zero defect forces all three sites identical.

For each $t$ let $v$ be its binary vector, low bit first. For every $u$ and every $x$ with $1\le x_j<B_j-1$ take the sites with tags $0,1,2$ and vectors $x-v,x,x+v$. Their residue defect is zero and their source defect is $q(2t+1)=h$. Doubling the outer sites and doubling the middle site then adding $h$ gives a physical triple in one order or its reverse. At fixed $t$ the words are disjoint by the tags and translation. Any two sites recover the vector step by dividing the coordinate difference by the tag difference, so no pair repeats across heights. The count at each height is
$$
 r_3(w)\prod_j(B_j-2)=\frac G3\left(1-O(1/C)\right)
$$
by $\sum_j2/B_j=O(1/C)$. Arbitrary common deletions of $o(G)$ and further local deletions of $o(G)$ per height preserve the asymptotic count. Each paid local vertex or global pair hits at most one packed word, proving full cost for every cap up to the surviving minimum.

**Size limitation.** In fact $G=o(r_3(n))$. Separated products give $r_3(n)\ge r_3(w)r_3(b)$ for $b=\lfloor n/(2w)\rfloor$. The sphere bound gives $r_3(b)\ge b\exp(-O(\sqrt{\log b}))$. Here $b\gg mRP$ and $\sqrt{\log b}=o(\log(mR))$, so $r_3(b)/P\to\infty$. Thus separation, freeness and the exponent of the size alone cannot force a strict saving.

[Finite check](../erdos142-binary-join/quadratic_grid.py) · [Output](../erdos142-binary-join/quadratic_grid.log) tests two small boxes with one leading value zero, checking freeness, physical triples, disjointness and all pair collisions.
