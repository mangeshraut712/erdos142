### Both maximum rows can be incompatible with every optimal join

There are arbitrarily large $a$ and corresponding lengths $k$ for which each parity row has a unique maximum, the true joining loss is exactly two, and **keeping either row maximum forces loss at least $a-1$**. Moreover every optimum restores at least $2a-5$ sites missing from the pair of row maxima. This strengthens the one-row example below. It concerns varying $k$.

**Parameters.** Take a prime $p=2a-1\ge7$ and $k>4a$ divisible by $p$, with
$$
 \gcd(k,a!)=1,\qquad \gcd(k-2,(2a)!)=1.
$$
Infinitely many such $k$ exist for each $p$ by taking $k\equiv1$ modulo every prime at most $2a$ except $p$, and zero modulo $p$. Set $n=ak-1$ and $N=2n$. All coordinates start at zero.

**Row rank.** A length-$n$ row needs $a-1$ holes just for stride one. Equality forces every occupied run to have length $k-1$, giving exactly the holes $jk-1$ for $1\le j<a$. All possible strides are at most $a$ and are units modulo $k$, so these holes suffice. Thus $g=r_k(n)=n-a+1$ with a unique maximum.

**Full rank.** At length $N$, each residue modulo $p$ has at least $k$ sites because $N=pk+k-2$. Consequently each residue must contain a hole to block stride $p$. With exactly $p=2a-1$ holes the $2a$ occupied runs have total length $2a(k-1)-1$. They each have length at most $k-1$, so exactly one is shorter by one. Hole $j$ must therefore be $jk-1$ or $jk-2$. As $p\mid k$ these occupy at most two residues, impossible. Fewer holes are already excluded by stride $p$.

Conversely remove all sites congruent to $-1$ modulo $k-2$. There are exactly $2a$ of them since $N=2a(k-2)+4a-2$ and $4a-2<k-2$. Every possible stride is at most $2a$ and hence a unit modulo $k-2$, so every progression is hit. Thus $r_k(N)=N-2a=2g-2$.

**Forced changes.** If one row is maximum its $a-1$ holes in physical coordinates are either $2jk-2$ or $2jk-1$ throughout, all in a single residue modulo $p$. At least $p-1$ additional holes are necessary in the other row. The total is at least $3a-3$, giving loss at least $a-1$ relative to $2g$. Since $a\ge4$, every optimal join has exactly $g-1$ sites in each row. Of its $p+1$ holes only one can repeat a residue already used. The old pair of maxima has $2a-2$ holes in just two residues, so at most three of those holes persist. In particular at least $2a-5$ old holes must be filled, with at least $a-3$ filled in each row. A net deficit of one per row does not bound the number of changes independently of $k$.

**Fixed-length checks.** At $k=3,n=14$ the row rank is eight with a unique maximum. Keeping that maximum permits only one site in the other row, whereas $r_3(28)=11$. At $k=3,n=18$ there are 97 maximum rows of size eight. The best completion of any one of them uses five other sites, whereas $r_3(36)=14$. Reflection interchanges the physical parities. These are finite examples only.

[Family checks](../erdos142-binary-join/two_rows.py) · [Output](../erdos142-binary-join/two_rows.log) test 215 parameter pairs, starting at $k=49,a=4,n=195$. [Fixed-row completion search](../erdos142-binary-join/anchor.py) · [Output](../erdos142-binary-join/anchor.log) uses the maximum-row enumeration below. For each fixed even row it forbids the odd part of every mixed progression whose even part is already present, then maximizes the odd row under these constraints and its own freeness. The log lists strict failures as $k,n,g$, number of row maxima, worst and best completion sizes, and full rank.

