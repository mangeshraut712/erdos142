### What near equality in the triple count across moduli would require

Use one fixed trimmed triple-free source $A\subset[0,n)$, a fixed positive index $t$, and $J$ distinct positive moduli. At each modulus $q$ suppose there are $b$ disjoint triples with $x-2y+z=\pm tq$. Count all distinct three-site supports of this absolute defect in $A$ before modulus-dependent separation, and suppose the count is at most $N_0$ at each modulus. The disjoint lists may depend on the modulus. Under the triple B1 gap the lists of DV permit $b=n^{1-o(1)}$.

Here is an inverse conclusion when $J=n^{1-o(1)}$ and $N_0\le n^{3/2+\epsilon}$, for fixed $0\le\epsilon<1/12$. For at least $n^{1-o(1)}$ different first endpoints $x$, there are partner sets $Y_x,Z_x\subset A$ of sizes at most $n^{1/2+2\epsilon+o(1)}$ such that

* at least $n^{1-o(1)}$ distinct values in $Z_x-2Y_x$ occur on the retained lists at this $x$,
* every one of these values has at most $n^{1/2+\epsilon+o(1)}$ representations in **all** of $A\times A$, and
* the sets can be chosen so each $y\in Y_x$ and each $z\in Z_x$ occurs with $x$ on at least $n^{1/2-\epsilon-o(1)}$ different lists.

In particular, at exponent equality each such box uses a fraction $n^{-o(1)}$ of its possible pairs to realize distinct values. This is a statement about the original source, not separate partner sets chosen afresh at each modulus.

**Finite proof.** Orient each listed triple once and give the slots coefficients $1,-2,1$. For each of the three slot pairs call its value the sum with these coefficients. Count representations by ordered pairs from $A^2$, including repetitions. Put
$$
 M=100(6N_0+3n)/b,\qquad T=Jb/(1000 nM).
$$
At one modulus, fixing the complementary slot of any listed triple and substituting any representation of its pair value gives another ordered solution of the same signed equation. For that slot and sign, outputs from different entries are disjoint by the matching property. At most $6N_0$ outputs have distinct sites and at most $3n$ have a repeated site, by choosing the repeated position pair and its value. Summing over signs and slot choices discards at most $6(6N_0+3n)/M$ entries per modulus if all three values must have multiplicity at most $M$.

For each slot pair there are at most $4nM$ possible ordered site pairs left since its value ranges over fewer than $4n$ integers. Remove every entry using a slot pair occurring fewer than $T$ times in the current lists, repeating until stable. Each ordered pair in its slots is charged at most once, losing at most $12nMT$ entries overall. At least $0.92Jb$ entries remain. Each surviving pair occurs at distinct moduli by disjointness.

At least $0.42b$ first endpoints occur at least $Jb/(2n)$ times, since each occurs at most $J$ times. For each such $x$ take its remaining partners in slots two and three. Both sizes are at most $J/T=1000nM/b$. Moreover $z-2y=\pm tq-x$ distinguishes the entries there since the moduli are positive and distinct. This proves all claims by substitution.

**A further exclusion test.** For any fixed $x$ among these endpoints, put $D_x$ equal to the realized values. The sets $D_x$ lie in the same rare-value set. If some subfamily of $r$ such endpoints has disjoint ordered partner rectangles $Y_x\times Z_x$, then
$$
 rJb/(2n)\le 4nM .
$$
Indeed each realized pair belongs to the global list of at most $4nM$ rare pairs. Hence a maximal disjoint family has size at most $8n^2M/(Jb)$. Every other rectangle intersects a representative in both coordinates. The proof does not exclude such overlapping rectangles. Nor does it bound the number of supports from above when the count is far larger than $n^{3/2}$. The argument therefore narrows the near-equality case of DV, without proving (259).
