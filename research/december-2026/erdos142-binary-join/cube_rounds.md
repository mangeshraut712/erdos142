### A common remainder for a cube of moduli

Use the density-qualified rigid rounds hypotheses and parameters below. Put $\rho=g/n$ and $M=\lfloor\log_2(1/\rho)/8\rfloor$. For each maximum there is **one** subset $Y$ of size $g-o(g)$ and a family
$$
 q_v=q_0+\sum_{i=1}^M v_i h_i,\qquad v\in\{0,1\}^M,
$$
of $2^M$ distinct moduli in $[Q,2Q]$, all congruent to one modulo $D$. At each modulus there are $\gg_{k,\eta}D$ matchings of $\gg_{k,\eta}g$ source tuples on $Y$ with the rigidity properties below. No pair repeats across this entire selection. In fact before extraction a pair belongs to at most $2k(k-1)$ physical progressions across **all** these lifts together. The advantage over the longer greedy list is additive structure, not cardinality.

**Common exclusions.** Write $e_v=(1,v)$ and $H=(q_0,h_1,\ldots,h_M)$. Choose $q_0$ uniformly among integers congruent to one modulo $D$ in $[Q,5Q/4]$, and independently choose the $h_i$ uniformly among positive multiples of $D$ in $[Q/(4M),Q/(2M)]$. Put $T=10k^2 B^2$. Forbid
$$
 b(x-y)=(a e_v+a'e_w)\cdot H,\quad
 1\le b\le D,\quad |a|,|a'|\le T,\quad a e_v+a'e_w\ne0
$$
for all $x,y\in Y$, including equal sites. For any prescribed right-hand coefficient vector and target, conditioning on all but one variable with nonzero coefficient gives probability $O(MD/Q)$. For equal sites the target is always zero, so only one test per vector is needed. The probability of any zero target hit is $O_k(4^M B^4 MD/Q)=o(1)$. The expected number of violations for distinct sites divided by $g$ is
$$
 O_k(4^M B^4 M D^2 g/Q)
 =O_k(\rho^{3/4}M D^2 B^6)=o(1).
$$
Here $B=D^{k+6}$, $D\le(\log n)^\beta$ with $\beta<c/(10k+100)$ and $\rho\le(\log n)^{-c+o(1)}$. The logarithmic factor $M=O(\log(1/\rho))$ is absorbed by the strict exponent margin. Choose a realization avoiding zero and with $o(g)$ violations. Remove one site per violation and trim the final $2QB$ positions as below. The zero exclusion gives distinct moduli. For $x\ne y$ it is impossible that $q_v\mid b(x-y)$ for $1\le b\le D$, since the quotient has magnitude at most $Dn/Q\le 2DB^2$. Hence all the individual separation conclusions hold.

**Global interpolation.** Suppose two physical progressions at $q_v,q_w$ have the same source pair in the same ordered slots $i<j$. For any other slot $l$ write
$$
 (j-i)x_l-(j-l)x_i-(l-i)x_j=q_v a_l.
$$
Here $a_l$ is an integer of magnitude at most $3kB$ by substituting the row offsets and dividing their affine combination by $D$, using coprimality. Some $a_l$ is nonzero since the source sequence is not affine. Subtract the corresponding equation of the second word. If $v\ne w$, the vector $a_l e_v-a'_l e_w$ at that slot is nonzero, contradicting the exclusion even if the two third sites coincide. If $v=w$, individual separation gives identical source tuples and the first defect fixes the modular label triple up to reversal as below. This proves the multiplicity bound.

**Selection across all indices.** Take maximal disjoint physical matchings independently, each of size at least $(\eta-o(1))Dg/k$. Connect words that share a source pair, even between moduli. The degree is bounded in terms of $k$ by global interpolation. Keep the first in each closed neighborhood under independent uniform priorities. The expected count at each modulus is $\gg_{k,\eta}Dg$, and variance is $O_k(Dg)$ since only pairs at distance at most two can interact. Chebyshev and $2^M=n^{o(1)}$ give simultaneous counts of that order. Coloring by shared sites separately at each modulus gives the asserted rounds as below.

**A common row sequence on affinely independent vertices.** Before coloring, each modulus retains at least $\lambda Dg$ physical words for some fixed $\lambda>0$. Each modular label sequence contributes at most $g$ by physical disjointness in its first row. Since there are at most $D^2$ sequences, at least $\lambda D/2$ of them contribute at least $\lambda g/(2D)$ each. Thus one sequence meets this threshold at $\ge\lambda 2^M/(2D)$ vertices. A real affine subspace of dimension $r$ contains at most $2^r$ cube vertices by projecting injectively onto $r$ coordinates. Hence the successful vertices span dimension at least $M-\log_2 D-O_{k,\eta}(1)$, larger than $M/2$ eventually by the chosen exponent. At each such vertex the selected words for this sequence have site degree at most $k$ since each slot has a fixed row. Greedy disjoint extraction retains $\gg_{k,\eta}g/D$ words with the **same** normalized vector. Affine independence concerns the binary index vectors, not their scalar moduli. This does not ensure a full subcube or an upper bound excluding these configurations.

[Finite check](../erdos142-binary-join/cube_rounds.py) · [Output](../erdos142-binary-join/cube_rounds.log) check nonvanishing of the mixed coefficient vector for distinct vertices through dimension six.
