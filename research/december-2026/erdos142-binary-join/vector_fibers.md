### Independent offsets without separation or a quantitative density hypothesis

Fix $k\ge3$, a maximum $A\subset[0,n)$, $g=r_k(n)$ and $\Delta=2g-r_k(2n)\gg g/L$, $L=\log\log(2n)$. Use the polynomial rows below with prime $P>k$. Now allow **any positive integer** $q$ coprime to $P$, including $1$, and any $m\to\infty$ with $r_k(C_k m q)=o(\Delta)$, increasing the fixed constant as necessary. For instance $q=1$ and $m=\lfloor n/L^3\rfloor$ work by the separated product estimate below. Write $d=k-2$.

Among the $m^d$ vectors one can select
$$
 \gg_k (m/r_k(m))^d
$$
vectors each supporting $\lfloor\Delta/(8k)\rfloor$ source words. Within each vector their supports are disjoint and across the selection no unordered pair of distinct source sites repeats. This number of vectors tends to infinity by qualitative Szemerédi. Individual words may repeat a site. If $(r_k(m)/m)^d=o(\Delta/g)$, all selected words can additionally be required to have $k$ distinct sites.

**Proof.** The physical rank comparison, nonvanishing second differences and vector recovery below use no separation. In particular every word has at least two distinct sites. Even with repetitions, taking a maximal matching of source supports and removing all copies of its sites costs at most $Pk$ per member. Fix $b=\lfloor3\Delta/(10k)\rfloor$ words from this matching for each vector.

Fix two slots $i<j$ and their source values $x_i,x_j$, possibly equal. At any other slot $l$, the expression
$$
 (j-i)x_l-(j-l)x_i-(l-i)x_j
$$
is a multiple of $q$ of absolute value $O_k(mq)$. Indeed multiplying by $P$ replaces the source entries by physical entries minus $q$ times the row offsets, and the physical linear combination vanishes. Coprimality gives divisibility. Consequently $x_l$ lies in an interval of length $O_k(mq)$ in a single class modulo $q/\gcd(q,j-i)$, if solutions exist. This is a progression of $O_k(m)$ terms since $j-i<k$. Its intersection with $A$ has size at most $C'_k r_k(m)$ by partition into blocks of $m$ terms. This also works at $q=1$.

The remaining $d$ slots therefore give at most $(C'_k r_k(m))^d$ words for the fixed data. Each word determines its vector, and occurs at most once in its fixed matching. Summing over slot choices and orders, a distinct pair occurs at most $F=C''_k r_k(m)^d$ times over the entire array. The same bound applies to occurrences of a specified site repeated in a word, counting each such word once.

After selecting $s$ vectors with $b'=\lfloor\Delta/(8k)\rfloor$ retained words each, at most $s b'\binom k2 F$ entries have a previously used pair. For $s\le c_k m^d/F$ with $c_k$ sufficiently small, this is at most $m^d b/8$. Under the optional hypothesis the total number of repeated-site entries is at most $gF=o(m^d b)$, so they too may be discarded. At least half the vectors remain unselected for small $c_k$. Some remaining vector loses at most half its entries, leaving at least $b'$. Iteration proves both assertions.

The same argument applies to the first $m$ odd heights $h=q(1+2z)$ of the doubled lift when $q$ is odd, using $d=1$ for that family alone. Indeed the labels alternate and every source second difference has absolute value $h$, so a word recovers $z$. The rank comparison gives at least $\Delta-o(\Delta)$ physical deletions. The fixed-slot argument uses offsets bounded by $2m$ exactly as above. This gives $\gg_k m/r_k(m)$ selected heights on the original maximum, allowing repeated sites unless $r_k(m)/m=o(\Delta/g)$. It does not give every height at the original demand and does not imply (259).

[Slot calculation](../erdos142-binary-join/vector_fibers.py) · [Results](../erdos142-binary-join/vector_fibers.log) include composite moduli sharing factors with the slot distance.
