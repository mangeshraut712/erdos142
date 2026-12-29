### Full boxes with common roots and missing completions

Fix any integer $r\ge2$ in the density-qualified failure setting of the cube lemma below. By choosing its mesh exponent sufficiently small depending also on $r$, one obtains distinct moduli
$$
 q_\omega=q_*+\sum_{j=1}^r\omega_j d_j,\qquad \omega\in\{0,1\}^r,
$$
a common signed vector $t$ and at least $\gg_{k,\eta,r} g/D^{2^r}$ distinct roots $x$ in the genuine maximum $A$ with the following property. At each root and vertex there is a selected tuple
$$
 x_0(\omega)=x,\ x_1(\omega),\ldots,x_{k-1}(\omega),\qquad
 \nabla^2 x_i(\omega)=q_\omega t_i .
$$
Within one root all nonroot entries are distinct across all slots and vertices. We may take the configurations at different roots disjoint. Moreover
$$
 x-q_\omega t_0=2x_1(\omega)-x_2(\omega)\notin A.
$$
These missing completions are distinct over roots and vertices, and all lie in the ambient interval. The box is formed by switching whole blocks of binary coordinates, not necessarily by varying individual bits.

**Parameter margin.** With $p=2^r$, take $\beta$ so small that $(p+2)\beta<c/(16r)$ and $(6(k+6)+2+p)\beta<c/2$, in addition to the earlier restrictions. The cube proof then has $r2^{-\lfloor M/r\rfloor}=o(D^{-p})$. Also its common collision deletion before trimming has size $o(gD^{-p})$ by the displayed mean bound there. Denote the set after collision deletion but before trimming by $A'$. The exclusions apply to all of $A'$. Before forming any physical matchings trim both ends by $4QB$ positions instead of the previous final trim. This costs $o(g)$ by the same separated product estimate and keeps every completion in the interval since $|q_\omega t_0|\le4QB$.

**Box selection.** Use the physically disjoint, globally pair-disjoint words before coloring in the cube proof. Some single modular label sequence contributes at least $\lambda g/D$ words on average over vertices, by summing over the at most $D^2$ sequences. Fix it. For each $x\in A$ let $f_x(v)$ indicate the presence of one of its words starting at $x$ at vertex $v$. There is at most one such word by the fixed first row and physical disjointness. Hence $\mathbb E_{x,v}f_x(v)\ge\lambda/D$.

Split the $M$ binary coordinates into $r$ blocks of sizes differing by at most one. Choose two independent uniform strings for each block and form the $2^r$ vertices by choosing one string per block. For a nonnegative function $f$ on this product, the expectation of the product over these vertices is at least $(\mathbb E f)^{2^r}$. Indeed conditioning on the first $r-1$ pairs makes the expectation over the final pair the square of the single-string average of the product. Jensen bounds its average below by the square of the mean, and induction on the first $r-1$ blocks followed by Jensen in the last string gives the claim. Apply this to $f_x$ and average over roots by Jensen. Equal strings in any block have probability at most $r2^{-\lfloor M/r\rfloor}$ in total. Thus a nondegenerate box has at least $(\lambda/D)^p g/2$ common roots. Its vertices have the asserted affine moduli by the subset sum formula. All words use the fixed sequence, hence a common vector.

**Distinctness and holes.** At one root two words sharing any other site would reuse a source pair. For different roots a site occurs at most $kp$ times since each fixed slot and vertex uses distinct sites in the physical matching. Greedy disjoint extraction therefore loses at most a factor $(kp)^2$. The first defect gives the displayed completion identity. The common exclusions on $A'$ forbid $x-q_\omega t_0\in A'$ and equality of two such completions from different vertices, using coefficients of magnitude at most $2B$. For the same vertex translation is injective. Discard roots whose completions hit $A\setminus A'$; their number is $o(gD^{-p})$. This proves the assertion for the original maximum.

**Relations between tuples.** On any two-dimensional face, the alternating sum of the four entries at slot $l$ equals $l$ times the alternating sum at slot one. Indeed the alternating sum of $q_\omega$ vanishes, leaving zero consecutive second differences in the slot variable, with initial value zero. This forces relations between different tuples despite their individual rigidity. The moduli here are deliberately additively dependent, so this does not contradict the separate star selection. No upper bound excluding these configurations on genuine maxima follows yet.

[Box check](../erdos142-binary-join/rooted_cube.py) · [Output](../erdos142-binary-join/rooted_cube.log) verify the product inequality for all 272 Boolean functions on two and three bits.
