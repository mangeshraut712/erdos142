### AH. The exact cost of joining two free pieces

**Status.** The requested rate holds uniformly over every length in most dyadic blocks, with a bound on the exceptional blocks in each window. The selected lengths of B1 could all lie in those exceptions. This section gives the precise distinction.

#### AH.1 · Exact finite minimum

Fix $k\ge3$, $N\ge2$, $n=\lceil N/2\rceil$, $u=r_k(n)$, $r=r_k(N)$. Let $A\subset[0,n)$ and $B\subset[n,N)$ each be free. Let $\tau(A,B)$ be the minimum number of sites of $A\cup B$ meeting all increasing $k$-term progressions in the union that use both halves. Define
$$
 J_k(N)=\min_{A,B}\{(u-|A|)+(u-|B|)+\tau(A,B)\}.
$$
Both deficits are nonnegative, including when the right half has length $n-1$. Then
$$
 \boxed{J_k(N)=2u-r.}                                             \tag{148}
$$

**Proof.** Any progression surviving a crossing cover would be internal to a free half. Thus $|A|+|B|-\tau(A,B)\le r$. Conversely, split a maximum free set of $[N]$ at $n$. Its two pieces incur total deficit $2u-r$ and no crossing cost. This attains the lower bound. If the right deficit is measured against $r_k(N-n)$ instead, the answer decreases by $u-r_k(N-n)\in\{0,1\}$, since adding a site changes rank by at most one.

Write $\rho_k(s)=r_k(s)/s$. The exact density relation is
$$
 \log(1+J_k(N)/r)
 =\log\frac{\rho_k(n)}{\rho_k(N)}+\log(2n/N).                     \tag{149}
$$
The last term belongs to $[0,1/N]$. For $0\le x=J_k(N)/r\le1$, $x/2\le\log(1+x)\le x$. Thus along any unbounded sequence the proposed $J_k(N)=o(r/\log\log N)$ is **equivalent** to the rounded halving estimate with logarithm $o(1/\log\log N)$. Here a signed upper bound suffices because the logarithm is at least $-1/N$. At B1 selected lengths arising from fixed $a>1$,
$$
 \liminf (\log\log N)J_k(N)/r
 \ \ge\ \frac{\log a\,\log 2}{2(4k-3)}.                         \tag{150}
$$
This is conditional on the B1 failure sequence. It does not establish that such a sequence exists. Invoking a maximum free set in the reverse half of (148) cannot by itself prove the needed estimate.

#### AH.2 · Maximum pieces can cost strictly more

At $k=5,N=15$, the two half ranks are 7 and 6. Each interval of length 8 or 7 has a run of five, and deleting a common site of its length-five runs suffices since a step-two progression needs span eight. The full rank is 12. The three disjoint consecutive blocks of five give the upper bound. Deleting $4,9,14$ attains it, since every possible step is 1, 2 or 3 and every five-term progression visits all residues modulo 5.

Consequently (148) gives cost 2. If both pieces are maximum in their own halves the omitted sites are $x\in\{3,4\}$ and $y\in\{10,11,12\}$ by intersecting the length-five runs. Suppose one further deletion $z$ sufficed. The three consecutive blocks force $5\le z\le9$, and the step-one runs force $z-x\le5$ and $y-z\le5$. The three step-three progressions require three different residues modulo 3. The remaining cases each miss a step-two progression, as shown below.

| $(x,z,y)$ | Start of an unhit step-two progression |
|---|---:|
| $(3,5,10)$ | 0 |
| $(3,8,10)$ | 5 |
| $(3,7,11)$ | 0 |
| $(4,6,11)$ | 1 |
| $(4,9,11)$ | 6 |
| $(4,8,12)$ | 1 |

Thus the restricted cost is at least $1+2=3$. Omitting $4,10$ and then deleting $9,14$ leaves a subset of the free set above, giving equality. This counterexample concerns the finite restriction to maximum halves. Its one-site gap says nothing about an asymptotic gap.

#### AH.3 · A construction uniform over whole blocks of lengths

For integers $j>h\ge2$, let $d_i=\rho_k(2^i)$, $a=2^{j-h}$ and $b=2^{j+h}$. Choose **one** maximum free set $F$ in $[b]$. For each $2^j\le N<2^{j+1}$ partition $[b]$ into consecutive intervals of length $N$ and possibly a final shorter interval. Take the interval containing the most points of $F$, translate its left endpoint to zero and pad the right end by empty sites. Split the resulting set at $n$. These pieces have no crossings. If their total deficit is $D_N$, then
$$
 0\le J_k(N)/r\le D_N/r\le
 (1+1/N+2^{1-h})(1+2^{1-h})\,d_{j-h}/d_{j+h}-1.                 \tag{151}
$$

**Proof.** The translated set has size $s\ge b d_{j+h}/\lceil b/N\rceil\ge N d_{j+h}/(1+N/b)$. Partitioning $[n]$ into lengths at most $a$ gives $u\le\lceil n/a\rceil r_k(a)\le(n+a)d_{j-h}$. Now $D_N=2u-s$, $r\ge s$, $2n\le N+1$, $2a/N\le2^{1-h}$ and $N/b\le2^{1-h}$. Substitution proves (151). The construction requires the large free set at $b$ and is an existence proof, with no efficient search claim.

**Controlling the scale change.** The sequence $d_i$ is nonincreasing by halving. For integers $l\ge0$ and $m\ge1$,
$$
                   \log(d_l/d_{l+m})\le C\sqrt m .                \tag{152}
$$
Here is a self-contained verification. Set $Q=2^m$. For $m\ge4$ let $s=\lfloor\sqrt m\rfloor$, $b_0=\lfloor 2^{(m-1)/s}/2\rfloor$. Use $s$ digits from $[0,b_0)$ in base $2b_0$. The resulting numbers lie below $Q/2$. Take one most frequent value of the sum of squared digits. Its class has at least $b_0^s/(1+s b_0^2)$ elements. A modular midpoint equation in the class is an integer equation by the range, and is digitwise by absence of carries. Equal squared norms force the three digit vectors equal by strict convexity. The class size is at least $Q\exp(-C\sqrt m)$ since $b_0\ge2^{(m-1)/s}/4$, $s=O(\sqrt m)$ and $\log b_0=O(\sqrt m)$. Enlarge $C$ for $m<4$ using a singleton. For each chosen residue $c$ place $Qx+c$ for every $x$ in a maximum free set of length $2^l$. The first three residues of an ordinary progression must agree, so its step is divisible by $Q$ and it would be internal to a free copy. Counting the copies proves (152).

**Local count of exceptions.** For $J>h\ge2$, $M\ge1$, $\epsilon>0$, at most
$$
 \frac{2Ch\sqrt{M+2h}}{\epsilon}                                  \tag{153}
$$
indices $J\le j<J+M$ have $\log(d_{j-h}/d_{j+h})>\epsilon$. Indeed write each logarithm as the sum of the nonnegative consecutive drops $\log(d_i/d_{i+1})$. Each drop occurs at most $2h$ times. Their sum over the union telescopes and is bounded by (152). This also proves (153) when the bound exceeds the window length.

**Rate.** For $J\to\infty$ take $h=\lceil3\log_2\log J\rceil$ and $\epsilon=(\log J)^{-2}$. In $J\le j<2J$, all but
$$
             O(\sqrt J\,(\log J)^2\log\log J)=o(J)
$$
indices satisfy, simultaneously for every integer $2^j\le N<2^{j+1}$,
$$
  D_N=O\!\left(\frac{r_k(N)}{(\log\log N)^2}\right)
        =o\!\left(\frac{r_k(N)}{\log\log N}\right).                \tag{154}
$$
Indeed $2^{-h}\le(\log J)^{-3}$, $\exp(\epsilon)=1+O(\epsilon)$ and $\log\log N=\log J+O(1)$ throughout. The two individual deficits are bounded by their sum. No crossing deletions are needed.

#### AH.4 · What remains at selected lengths

For the **weaker task of locating B1 exceptions**, use (150) with $c_a=\log a\,\log 2/(2(4k-3))$. In (153) keep the same $h$ but take $\epsilon=c_a/(4\log J)$. At a good index (151) then gives $(\log\log N)J_k(N)/r\le c_a/4+o(1)$ uniformly. Every sufficiently late B1 selected length therefore lies in one of at most $O_a(\sqrt J\,\log J\log\log J)$ blocks among $J\le j<2J$.

This is a bound on the number of blocks, not on the existence of an exceptional sequence. One selected length per widely separated window can evade it. To finish by this route one must rule out the concentration of fixed score excess at those exceptional blocks or give a direct joining construction there. Moving to a nearby good block without retaining the B1 hypothesis loses the contradiction.
