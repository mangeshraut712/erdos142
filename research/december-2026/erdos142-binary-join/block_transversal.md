### A fixed block drop forces linearly many disjoint approximate progressions

Use the sparse mesh below. Put $n=2^{j_l}$, $D=2^{j_{l+1}-j_l}$, $g=r_k(n)$ and $\eta=1-r_k(Dn)/(Dg)=1-\exp(-E_l)$. There is an integer $B=\exp(O(\sqrt{\log D}))$ with the following property for every maximum $A\subset[0,n)$ and **every odd positive** $q$. Form the family of ordered tuples of $k$ source sites from $A$, allowing repeated entries, with
$$
 x_{i+2}-2x_{i+1}+x_i=q t_i,\qquad 1\le |t_i|\le 2B
 \quad(0\le i<k-2).
$$
Let $\tau_q$ be its minimum source cover size and $\nu_q$ its maximum number of disjoint supports. Then
$$
 \eta g\le r_k(qB)+\tau_q\le r_k(qB)+k\nu_q.
$$
In particular if A1 fails there is a fixed $c>0$ and infinitely many mesh starts where **every** maximum has at least $cg$ disjoint supports at each odd $q\le n/(B\log\log n)$. The matchings need not be disjoint between different moduli. Here $B=\exp(O_k(\sqrt{\log\log n}))=(\log n)^{o(1)}$. This replaces a vanishing one-step demand by a fixed fraction at the cost of allowing a range of defects.

**Small representatives.** Color $[0,D)$ with $C=\exp(O(\sqrt{\log D}))$ colors whose classes are triple-free. To see this, take a triple-free set of size $r_3(D/2)$ inside $[0,D/2)$ and translate it cyclically modulo $D$. Each color class is even cyclically triple-free since the original integer second differences have magnitude below $D$. Greedily cover the remaining sites by translates, catching at least a fraction $r_3(D/2)/D$ each time by averaging. The digit lower bound gives the stated color count including the logarithmic factor. Assign the colors distinct values $z$ from a triple-free set of nonnegative integers below $C^3+1$, possible by base-three digits zero and one. For site $i$ use
$$
 b_i=i+4D z(i),\qquad 0\le b_i<DB,\qquad B=4(C^3+1)+1.
$$
These representatives are triple-free: a vanishing second difference forces that of the indices to vanish by magnitude, hence the three color values are equal by palette freeness. The color class then forces equal indices.

**Joining.** From $A$ remove a minimum cover and the last $qB$ positions, losing at most $\tau_q+r_k(qB)$ sites. From each remaining $x$ take every $Dx+qb_i$. These all fit in $[0,Dn)$ and are distinct by reduction modulo $D$, since $D$ is a power of two and $q$ is odd. In a physical progression the row indices are affine modulo $D$. Constant indices give a forbidden progression in the source. Otherwise consecutive indices differ, so every consecutive second difference of the representatives is nonzero by triple freeness. It is divisible by $D$ and smaller than $2DB$ in absolute value. The source tuple therefore belongs to the removed family. The joined set is free, proving the first inequality. The union of a maximal disjoint family covers, proving the second.

The trim is uniformly $o(g)$ in the stated range by the separated product $g\ge r_k(qB)r_3(\lfloor n/(2qB)\rfloor)$, whose second factor tends to infinity. The score conclusion follows from the sparse test below. Conversely it suffices for A1 to find at each mesh start one maximum and one such modulus with $\nu_q=o(g)$. This sparsity statement is unproved.

**A restriction on the converse test.** For triples the broad family contains both defects $q$ and $2q$. On a source injective modulo $q$, deleting their common cover leaves two disjoint free translates at spacing $q$ (a mixed triple would give one of the two defects). Hence the cover there is at least $|A|-r_3(n+q)/2$, even without any block loss. The broad test can therefore be too strong. For a sharper test one may retain only tuples with the **exact** coefficient vector $t_i=-(b_{u_{i+2}}-2b_{u_{i+1}}+b_{u_i})/D$ from a nonconstant affine label sequence modulo $D$ and require the resulting physical progression to be increasing. The same joining proof applies. It is this smaller family that needs further control.

**Excluding the two smallest coefficients.** The cyclic coloring and spacing four used above give more. For any three successive indices in a nonconstant modular progression, their colors cannot all coincide. The palette second difference is therefore nonzero. The index second difference divided by $D$ belongs to $\{-1,0,1\}$, so the actual coefficient has magnitude at least three and is never two modulo four. Thus the result still holds after restricting every $t_i$ to $3\le|t_i|\le 2B$ and $t_i\not\equiv2\pmod4$. This excludes the specific automatic pair $1,2$, but need not exclude all doubled pairs. In particular the broad restriction is not known to imply a useful upper bound.

[Arithmetic check](../erdos142-binary-join/block_transversal.py) · [Output](../erdos142-binary-join/block_transversal.log) use singleton cyclic colors to test coefficient restrictions, not the asymptotic color count.
