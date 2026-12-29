### CF. Opposite-parity pairs form a pseudoforest for triples

Use the injective modulus of BF with $k=3$. Retain any heights and make any local site payments, dropping all rows already covered. Write $F$ for the remaining labelled supports. Only global pairs are still to be paid for. Unlike the within-row pairs of CE, the pairs below include adjacent positions of a mixed word.

#### CF.1 · A graph with outdegree at most one

For each surviving word $(x,y,z)$ the endpoints have opposite parity, and exactly one of the adjacent pairs has opposite parity. Draw an arrow from the endpoint pair to that adjacent pair, using unordered pairs as vertices. Record the third pair as the same-parity option of the arrow. If orientations are repeated keep just one copy of the same labelled support.

Each endpoint pair has at most one outgoing arrow. Its midpoint residue fixes $y$ by injectivity, and $|x+z-2y|$ fixes the height. Even if a support admits several orders one may fix any one. Every adjacent pair occurs in at most two words in that role by the two possible extending residues. In particular each same-parity option is used by at most two arrows. The graph has at most as many edges as vertices in each connected component. Thus each component is a tree or contains just one cycle, which must be directed since every cycle edge requires a different tail. Parallel edges may give a cycle of length two.

Let $P$ be any selection of same-parity pairs and $G_P$ the graph after dropping the arrows they pay for. With $\tau$ denoting vertex cover number, the exact remaining pair cost is
$$
                    \min_P (|P|+\tau(G_P)).                    \tag{402}
$$
Indeed each remaining word offers exactly its two opposite-parity vertices. It suffices to consider same-parity payments serving two arrows since one use can be replaced by either endpoint vertex. For a tree or even cycle component use the matching number by BD.1. In an odd cycle component choose a cycle edge $uv$ and take the smaller of $1+\nu(G-u)$ and $1+\nu(G-v)$ on that component. Any cover includes at least one endpoint and removing either endpoint leaves a forest. This computes the inner cost exactly without a general vertex-cover search.

#### CF.2 · Short cycles and the approximation error

For a vertex with nonzero residue difference $a$ the next difference is $\pm a/2$ modulo $q$. Thus a directed cycle of length $l$ implies
$$
                         (2^l\pm1)a=0\pmod q.                  \tag{403}
$$
With BF.1 separation through $R$, no such cycle exists for $2^l+1\le R$. This applies to composite moduli since the deletion excludes the indicated multiples of actual differences. Put $D=\lfloor\log_2(R-1)\rfloor$ for $R\ge3$.

For each set $J$ of retained heights, local payments $C_h$ and same-parity payments $P$, put
$$
    b=s(m-|J|)+\sum_{h\in J}|C_h|+|P|,\qquad
    L_* =\min_{J,C_h,P}\{b+\nu(G_P)\}.                         \tag{404}
$$
Here the graph is rebuilt after the first two kinds of payments. Then
$$
                 L_*\le U_s\le (1+2/D)L_* .                    \tag{405}
$$
The first inequality follows from (402). For the second use a minimizing choice in (404). One extra vertex per odd cycle suffices beyond the matching number, since deleting a cycle vertex cannot increase the matching number. Each such cycle contributes at least $\lfloor l/2\rfloor\ge D/2$ disjoint matching edges, independently across components. This proves (405). The outer minimization is still required.

One can even make the error polynomially small under the BF.3 density assumption. Use a prime modulus $Q<q\le 2Q$ in BF.3. By the prime number theorem there are $\gg Q/\log Q$ candidates. The mean deletion bound (267) loses at most a factor $O(\log Q)$ by restricting the sum, which still leaves $o(\delta g)$ deletions on almost all these primes. For $D=\lfloor Q^{1/3}\rfloor$, the integer
$$
                     \prod_{l=1}^{D}(2^{2l}-1)
$$
has logarithm $O(D^2)$, hence at most $O(D^2/\log Q)$ distinct prime factors exceeding $Q$. Avoid them. Then (403) cannot hold for $l\le D$ since every nonzero difference is invertible. Thus (405) holds with this larger $D$ for the chosen modulus. The separation parameter in (267) need only be the original polylogarithmic one.

Under B1 failure BF.4 gives $U_s=ms$, so necessarily $L_*\ge ms/(1+2/D)$ on this family. Conversely, finding even one set of preliminary payments with $b+\nu(G_P)<ms/(1+2/D)$ would give (259) with $\theta=1$. For smaller savings one can use the exact cycle calculation instead. This supplies no uniform saving in the outer optimization.

#### CF.3 · The same-parity options matter

Take $q=7$ and the source $\{i+14\cdot3^i:0\le i\le6\}$. It is injective modulo seven and free because each successive entry exceeds twice its predecessor. Use every positive odd multiple of seven through twice the largest site and enough target length to avoid clipping. Then every opposite-parity endpoint pair gives a word with the unique midpoint residue, since the signed defect determines which copy contains the endpoints. The absolute defect is odd and at most twice the largest site. The source residues are all distinct, and three distinct residues cannot have two different designated midpoints modulo seven. This gives twelve rows. With no local payments the opposite-parity cover costs six and the unrestricted pair cover costs five. The finite check branches on one uncovered row, tries each permitted pair and removes every row containing it. This is a pair-cost example, not a maximum source or a lower bound on the full capped cost.
