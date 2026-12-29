## Testing inequality (259) on genuine optimizers

**Partial result.** [BE, equations (260)–(264)](ERDOS_142.md#be-testing-259-by-residue-classes) separates the exact cost from the estimate still needed. Let $m$ count the heights and $\theta=\min(1,(12k-\epsilon)/D)$. On any subset $J$ of the heights let $B(J)$ be the least cost of covering every word by paying once for a global pair or once for a site at a specific height. By (253) the minimum left side of (259) is exactly
$$
 \min_{J\subseteq H}\{s(m-|J|)+B(J)\}.
$$
This follows by deciding at each height whether to pay the cap $s$ or cover all residual words. Pairs active at just one height can be replaced by one endpoint there.

At heights $h=qt$ for fixed odd $q$, the source coordinates of each word form a progression modulo $q$. Constant-residue words are shorter instances at the same $t$ in each column, with the exact clipping in BE.2. If their costs are $B_i(J)$ and the cost of the remaining words is $B_*(J)$, then
$$
 \sum_i B_i(J)\le B(J)\le \sum_i B_i(J)+B_*(J).
$$
Thus the upper sum below $s(|J|-(1-\theta)m)$ proves (259). Separate solutions can overcharge shared sites, as the example at $N=19$ shows.

**A restriction on every B1 exception.** Let $e_q(A)$ be the fewest sites one must delete from a maximum half-set $A$ to leave occupied residues containing no modular $k$-term progression of nonzero step. Write $L=\log\log N$. In any $W$ consecutive dyadic levels within $[L^6,n/L^6]$, choose a level uniformly and then an odd modulus uniformly in that level. For fixed $0<\eta<1$,
$$
 \Pr_q\{\exists\text{ maximum }A:\ e_q(A)<(1-\eta)\delta g\}
 \ll_{k,\eta}\frac{1}{\delta\sqrt W}.
$$
This tends to zero if $W/L^2\to\infty$. At each good modulus every maximum half-set therefore supports at least $(1-\eta)\delta g/k$ disjoint modular witnesses.

**Proof outline.** Each retained class contributes at most $r_k(\lceil n/q\rceil)$ sites. Populate those same classes independently in the parent with $r_k(\lfloor N/q\rfloor)$ sites each. Modular freeness prevents crossings. A small $e_q(A)$ would force a proportional rank loss at this shorter scale by B1. The transitions $q\mapsto2q\pm1$ preserve the uniform distribution on odd integers in successive levels. The rank losses telescope along these paths, with summable rounding errors. The density estimate (152) bounds their total by $O(\sqrt W)$, giving (264).

**Remaining gap.** Modular witnesses need not lift to actual mixed progressions at a prescribed odd height. The argument excludes cheap restriction to modular free residues on most of these moduli. It does not prove the required upper bound on the combined cost, so (259) and the general B1 exclusion remain open.
