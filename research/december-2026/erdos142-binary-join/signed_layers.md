### Opposite defects at the same site do not force an exact triple

For arbitrarily large $m$ there are triple-free sets $A$ in intervals of length $\exp(O(m))$ with the following properties. Put $h=\lfloor\exp(\sqrt m)\rfloor$. Every site belongs to at least $h$ different signed defect families, each with at least $2^{\lfloor\sqrt m\rfloor-1}$ triples through it. A fixed positive fraction of all sites are midpoints in this sense for **both signs of every defect** $2t$ with $t$ odd and $1\le t\le h$. Here a midpoint with defect $u$ means $a+c-2b=u$ at site $b$. For each fixed defect the displayed families can be chosen with high minimum degree on their incident sites.

**Construction.** Use ternary vectors in $\{-1,0,1\}^m$ of support sizes $s=\lfloor2m/3\rfloor$ and $s+j$ where $j=\lfloor\sqrt m\rfloor$. Color each lower support independently by a uniform even integer in $[-2h,2h]$ and each upper support independently by a uniform odd integer in that interval. Write $f(S)$ for the color. Require every lower support to have at least two upper supersets of every upper color and every upper support to contain at least $2^j$ lower supports of every lower color.

Such a coloring exists. For each requirement the count is binomial with mean at least
$$
 \min\{\binom{m-s}{j},\binom{s+j}{j}\}/(2h+1)
 =\exp((1/2+o(1))\sqrt m\log m).
$$
The probability of falling below half the mean is at most $\exp(-\mathrm{mean}/8)$, enough to union bound over $2^{m+1}(2h+1)$ tests. Also require at least a quarter of lower supports to have color in $[-h,h]$, which holds with probability tending to one by binomial concentration.

Encode a vector $x$ with support $S$ by
$$
 (8h+1)\sum_{i=0}^{m-1}5^i x_i+f(S).
$$
Translate to positive integers. This map is injective. In an exact midpoint equation the color discrepancy has magnitude at most $8h$, so it vanishes and the digit equation holds coordinatewise by reduction modulo five successively. The endpoints must have identical support, since each coordinate sum is even. The middle support is their agreement set within that support. Distinct endpoints therefore have upper support and the middle has lower support. Their colors cannot agree by parity, contradicting the equation.

**Incidences.** For each nested support pair $S\subset T$ take all upper endpoints agreeing on $S$ and opposite on $T\setminus S$, with the lower vector on $S$ as middle. Their defect is $2(f(T)-f(S))$. Each lower vector gets $2^{j-1}$ unordered pairs per chosen superset. Each upper vector gets a distinct triple per chosen lower subset. Thus after grouping these triples by defect every incident site has the asserted degree. At a lower site of color in $[-h,h]$ all the stated opposite signs occur. Lower sites form a positive fraction since the upper to lower size ratio is
$$
 \prod_{i=1}^j\frac{2(m-s-i+1)}{s+i}=\exp(O(1)).
$$

**Scope.** This rules out using opposite signs and large local degrees alone. These sets are sparse, have no established score optimality and need not meet the full range of scales in the joint stripping lemma. In particular this is no counterexample to A1 or (259). A [finite variant](../erdos142-binary-join/signed_layers.py) uses constant lower color zero and four nonzero upper colors, testing only the midpoint assertion and absence of exact triples. See [output](../erdos142-binary-join/signed_layers.log).
