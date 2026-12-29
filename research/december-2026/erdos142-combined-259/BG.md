### BG. Simultaneous saturation on a whole arithmetic progression

We can improve the order $M/r_k(M)$ of (243) to every height of a suitably chosen shorter progression. This is a statement about choosing the progression. It does not say that an arbitrary prescribed progression has this property.

#### BG.1 · A finite selection lemma

Index $M$ distinct heights in arithmetic progression by $1,\ldots,M$. Suppose each height already has $b$ disjoint supports of sizes at most $k$ and each unordered pair of distinct sites occurs in supports at at most $D$ heights. Let $K=\binom k2$. For any $2\le u\le M/4$ there is a subprogression of $u$ heights on which removing at most
$$
                8K b (D-1)u^3/M                               \tag{270}
$$
supports **in total** leaves no repeated pair. Take $D\ge1$. If only $e$ exceptional heights have empty lists instead of $b$ supports, a subprogression avoiding them with fewer than $b-s+1$ removals exists whenever
$$
 \frac{8K b(D-1)u^3}{M(b-s+1)}+\frac{8eu}{M}<1,
 \qquad 1\le s\le b.                                         \tag{271}
$$

**Proof.** Join two chosen supports at different heights if they share a pair. A support has at most $K(D-1)$ neighbors since the lists are disjoint within each height. There are at most $MbK(D-1)/2$ edges. Use candidate index progressions with start at most $\lfloor M/2\rfloor$ and positive step at most $\lfloor M/(2u)\rfloor$. They fit and there are at least $M^2/(16u)$ candidates. Two different indices occur together in at most $\binom u2$ candidates, since assigning their positions determines the start and step. Thus the expected number of induced edges is at most (270), even with empty lists. Remove one endpoint per induced edge. For the second statement a fixed exceptional index lies in at most $u\lfloor M/(2u)\rfloor\le M/2$ candidates. The probability of including any exceptional height is at most $8eu/M$. Apply the union bound and Markov's inequality. This proof allows all lists to depend on a common deletion.

#### BG.2 · Application to the actual cost

On the moduli of BF.3 take $M=m$, $D=k$ and $u=\lfloor M^{1/4}\rfloor$. At every height under the B1 gap there are at least $2s$ disjoint words by the cover bound in BF.4, since the union of a maximal disjoint family covers the words. Keep $b=2s$ of them. Equation (270) is $o(s)$, so there is an entire arithmetic progression of $u$ heights, **each** supporting $s$ disjoint words, with no pair reused anywhere. Taking $\gamma$ strictly above the required exponent in BF.3 ensures that $u$ still meets the size condition of BA.3 with a slightly smaller exponent. On these heights $R_s=u$ and $U_s=us$ by (255) and the trivial cap. Here $U_s$ is recomputed on the subprogression.

There is a useful alternative without BF's injectivity construction. Start with the first $M$ odd heights in (234) taking $M$ as large as possible. For the version allowing repeated entries take no exceptional heights. BA.5 gives $D\le2k(k-1)r_k(M)$. If $r_k(M)/M\to0$, (271) with $b=2s$ works for any $u\to\infty$ with $u^3r_k(M)/M\to0$. For the strengthened version take the deletions in BA.4. At most
$$
 e\le 16R^2M\,\frac{r_k(M)}{\delta M}
$$
heights violate the deletion budget, by (239). Under AG.2 and $R$ polylogarithmic we may take $u=\lfloor\exp(c'(\log M)^{\varepsilon_k})\rfloor$ for any sufficiently small fixed $c'>0$ with $3c'<c_k$ and $u\le M/4$. Both terms of (271) tend to zero. This conclusion uses the quantitative estimate at the original large length $M$. The common deletion and local lists are fixed before selecting the progression.

**Scope.** The proof establishes a stronger necessary packing condition. It uses the B1 gap to supply the local lists. It therefore cannot serve as an independent proof that (259) fails for any actual infinite sequence. A proof that every such large progression has a height with a cheap cover would contradict this condition.
