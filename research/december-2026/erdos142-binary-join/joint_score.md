### Many defects per site on a common subset of a score maximizer

Use the A1 failure scales $n,D,v,w,C,\eta$ of the next argument and any winner $A$. Put $d=k-2$. There is a fixed $c>0$ depending only on $k,\eta$. For every integer $D^{d+5}\le M\le cn$ and every positive $q$ coprime to $D$ with $qM\le cn$, one can find $U\subset A$ with
$$
 |U|\ge\eta C/4
$$
and families of ordered tuples in $U^k$ indexed by admissible $t\in[-2M,2M]^d\cap\mathbb Z^d$, with consecutive second differences $qt_s$. Each site occurs in at least
$$
 R=\frac{\eta M^d}{16kD}
$$
different families, and in each family containing it the site occurs in at least $L=\eta w/(8D)$ tuples. Occurrences count tuples once per site. The same $U$ works for all the retained families at the chosen $(M,q)$.

One may forbid in advance any graph on $A$ with at most
$$
 \frac{\eta wCM}{32 k^2 D |A|}
$$
unordered pairs of distinct sites. No retained tuple contains any forbidden pair. The subset may depend on the graph.

**Proof.** Take $c=2^{-a-2}$ with integer $a>24/\eta$. As in the next argument, the last $qM$ positions cost at most $3C/(2a)\le\eta C/16$ sites by packing $a$ copies using powers of two. Work on the trimmed winner. Start with all admissible tuple families avoiding forbidden pairs. Alternate two deletions until neither applies.

* At a site incident to fewer than $L$ but at least one tuple in a family, erase those tuples from that family.
* Remove a site incident to fewer than $R$ families, erasing its remaining tuples.

Let $U$ be the final sites. Suppose $|U|<\eta C/4$. Form the random rows below with $B=M$. Delete all copies of $U$. For each nonconstant modular sequence with an inadmissible vector delete its first row. For each site removed by the second rule, and each sequence whose vector belonged to its fewer than $R$ families at removal, delete the site's copies in those $k$ rows. These prescriptions are fixed by the stripping history and the sampled labels. Since the probability of any specified vector is at most $M^{-d}$, the expected number $h$ of physical deletions satisfies
$$
 \mathbb E h\le D|U|+o(DC)+ k D^2 M^{-d}|A|R
 \le (11\eta/32+o(1))DC.
$$
Here $|A|\le3C/2$ and $D^2(2D+1)^d/M=o(1)$ bounds the expected number of inadmissible sequences.

Any remaining mixed progression either contains a forbidden source pair or was erased by the first rule. The latter cost at most $D^2 L|A|\le3\eta wDC/16$ progressions, since for each sequence the first rule charges each site at most once for its vector. For a given forbidden pair, choose its two ordered slots in at most $k^2$ ways and a third slot deterministically. After fixing the representatives in the pair's rows, the physical progression is determined if it exists. The third row is distinct and independent, and the required physical point belongs to that row with probability at most $|A|/M$. Summing over sequences and pairs gives at most $\eta wDC/32$ further progressions in expectation. This count uses the rows before any adaptive physical deletions.

But the score inequality forces at least $w(\eta DC-\eta DC/16-\mathbb E h)$ mixed progressions in expectation, which exceeds the two upper bounds combined. This proves the assertion.

**Simultaneous scales.** For any finite nonempty list of allowed $(M,q)$, choose one such subset per entry. At least $\eta C/8$ sites belong to a fraction at least $\eta/12$ of these subsets, by summing membership and using $|A|\le3C/2$. For triples take $q=1$ and $M$ in a geometric sequence of ratio two. At each successful scale for a site at least $R/2$ of its signed defects have magnitude between $R/4$ and $2M$ (zero is inadmissible). One can instead use ratio greater than $128kD/\eta$ for disjoint magnitude ranges. This still gives order $\log n/\log D$ scales. No single subset is asserted to meet the degree conditions at every scale.

The conclusion strengthens an aggregate cover estimate in a different direction. It does not control how tuples at different defects combine into exact progressions. That implication remains missing for A1 and no claim about (259) follows.
