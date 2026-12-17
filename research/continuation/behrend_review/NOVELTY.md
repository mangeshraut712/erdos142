# Private publication assessment

This follow-up to [the audit](AUDIT.md) is an internal deduction. It has no external review or priority determination. The [working log](../audit/geometry/LOG.md) records optimization against our previous construction. The [public comparison](PUBLIC_COMPARISON.md) rules out an integer record. [Donahue's dossier](https://github.com/0thernes/erdos-142-frontier-dossier) also reports comparisons dated 12 December 2026 at rates above 0.58. Document and commit dates do not establish when search engines could first find them.

## A different question worth checking

Let \(r_3(G)\) forbid three distinct terms. The original [geometric proof](../audit/geometry/geometry_rim.tex), lines 24–38, 509–510 and 1081–1120, gives bounded potentials on \(F_d\) and Haar probability at least \(10^{-28}R\mu^d\), with \(R=802533767\) and \(\mu=0.562123001\), for \(d\ge11\). This argument needs no decimal endpoint correction from the integer audit.

For each fixed integer \(m\ge2\) these inputs imply
\[
\liminf_{n\to\infty}\frac{r_3((\mathbb Z/m\mathbb Z)^n)^{1/n}}m\ge\mu.
\]
Indeed fix \(0<c<\mu\), and then fix \(d\) large enough that \(|F_d|>c^d\). Embed the grid by \(u\mapsto 4u/m+t\) modulo four. Averaging over the common translation gives some preimage \(B\) of size greater than \((cm)^d\). A modular midpoint relation survives this affine map. For the pulled-back potential, its endpoint sum minus twice its middle value is nonnegative on every such relation, including coincident endpoints, and at least \(\delta=(4/m)^2\) on distinct endpoints.

Write \(n=qd+s\) with \(0\le s<d\). Take \(B^q\) padded by \(s\) zeros and sum the block potentials. The sum lies in an interval of length at most \(q\) times the original oscillation. Partition into half-open intervals of width \(\delta/4\). In one interval a midpoint defect is less than \(\delta/2\), while any distinct endpoints would force at least \(\delta\) from one block and no losses from the rest. The largest class has size at least \(|B|^q/O_{m,d}(q+1)\). Taking roots and then letting \(c\) increase to \(\mu\) proves the assertion. This is a standard transfer. The potentially interesting quantity is the common rate over moduli, especially large multiples of four.

## Why Lewis's higher integer rate does not immediately answer this question

[Lewis, Sections 2 and 4](https://github.com/ZachL111/erdos-142/blob/dc667f61a2e989ef78614d9cdd39870755c26dce/signed-tower/manuscript.md) measures separation after multiplication by \(2^d\). Here is a direct obstruction to the original-distance condition on his full depth-four set, in his unit-torus coordinates. Take
\[
x_j=(9/20,274333/487800,58973/60975,5/24+j/4),\quad 0\le j<4.
\]
Substitution in (2)–(3) gives a direct step from zero to \((4607/12000,0)\), then two active reflected steps, each ending at \((12737/30000,-2)\). In each reflected step \(y=p+51/100\), strictly inside the window since \(s\ge1/4+p\). The last angle becomes \(4(5/24+j/4)-1/2=1/3\) modulo one. I checked these substitutions with exact rational arithmetic. Thus every point is the midpoint of its two distinct cyclic neighbors. At a maximizer of any real potential on these four points the defect is nonpositive. This excludes strict original separation on this whole block. It neither contradicts Lewis's theorem nor rules out modifications or other transfers.

## Scope of the comparison

[Elsholtz–Roth](https://arxiv.org/abs/2611.40206) give 0.554993 for every fixed modulus. [The cone-tower project, Theorem 1.4](https://github.com/dhrstrijker/roth-cone-tower-diamond) reports 0.559340 for all moduli and separately 0.58002 for odd moduli. These comparisons do not establish the strongest implied all-moduli rate. In particular, constructions phrased only for integers may preserve the same strict potential. For small moduli stronger specific bounds exist, for example the familiar base 3 up to polynomial losses at modulus 4 already beats 2.248492. To see that example take words in 0,1,2 of one fixed number of ones. Every endpoint pair has the same parity pattern, so the middle word contains all their ones, hence exactly those ones. A 0/2 endpoint mismatch would force an additional one.

Before considering publication, compare other towers under this same midpoint test, especially at large powers of two, and obtain independent proof review. The two recurrent input sets and seven lifts on a common region are candidates for a method contribution. Neither originality of that combination nor a new best theorem has been established.
