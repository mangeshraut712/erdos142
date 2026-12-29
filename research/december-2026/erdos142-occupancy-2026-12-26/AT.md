### AT. All affine restrictions and zero qualifying weight

**A second separation result.** AP used only complete residue rows, with gradual density changes and the sphere order as a rank lower bound. Here we impose closure under **arbitrary affine restrictions and embeddings**, including all shorter consecutive intervals. We obtain zero qualifying weight at the selected lengths. The rank lower bound has an additional $\sqrt{\log\log n}$ in the exponent and the halving gains can now be bounded away from zero.

For each fixed $k\ge3$ there is a single sequence of hereditary families $\mathcal A_n$ of subsets of $[n]$ with these properties.

* If $Y\in\mathcal A_n$, $Y'\subseteq Y$, and $x\mapsto ux+v$ is a rational affine map with $u\ne0$ taking $Y'$ into $[l]$, its image belongs to $\mathcal A_l$. Thus arbitrary arithmetic windows, not only a particular partition, are allowed.
* Ordinary increasing progressions are counted without editing any edge. The restricted free rank $R$ is subadditive, has increments zero or one and can agree with the ordinary rank on any prescribed finite initial range. For large $n$ it satisfies
$$
             R(n)\ge n\exp(-O_k(\sqrt{\log n\log\log n})).
$$
* The score maxima $S_v$ and ranks $R$ satisfy the first comparison of B1, including along all intermediate lengths. B1 selects infinitely many of the starting lengths themselves. There, $S_H/R\to k/(k-1)$, yet no prime satisfies (166) at **any** $t,\eta$.

The families do not contain every subset of every interval. In particular they do not allow all one-site additions. We give the construction to identify where the full optimization hypothesis must be used.

#### AT.1 · A supply of separated clusters

Write $f(n)=\sqrt{\log n\log\log n}$ for large $n$, $D=\lceil(\log n)^4\rceil$, and $P=4k(D+1)$. For $L\in\{1,k\}$ one can place at least $n\exp(-C f(n))$ disjoint length-$L$ intervals in $[n/4]$ (meaning the first $\lfloor n/4\rfloor$ sites), with the following properties. Every ordinary $k$-term progression in the union is inside one interval. Every arithmetic progression window of at most $D$ terms meets the union in at most $k$ sites.

**Proof.** Use starts $Pa$ for labels $a$ in $[M]$ with $M=\lfloor n/(8P)\rfloor$. For positive integers $i,j$ with $i+j\le D$ require that
$$
                   ia+jc=(i+j)b\quad\Longrightarrow\quad a=b=c
                                                                   \tag{205}
$$
among these labels. To obtain them, take $d=\lceil\sqrt{\log M/\log(2D)}\rceil$ digits in base $B=\lfloor M^{1/d}\rfloor$ from $[u]$ with $u=\lfloor B/(2D)\rfloor$. Take a largest level of the sum of digit squares. There are no carries in (205). A strict convex combination of two distinct equal-norm vectors has smaller squared norm. This proves (205). The level has at least $u^d/(1+du^2)$ members, whose logarithm is at least
$$
       \log M-O(d\log(2D)+(\log M)/d+\log(2d))
                  \ge\log n-C f(n)
$$
for a constant $C=C(k)$, since eventually $u\ge M^{1/d}/(8D)$.

Three occupied terms of a window of length at most $D$ satisfy a relation of the form (205) with positive coefficients of sum at most $D$, by their indices in the window. The within-block offsets give an error of absolute value at most $D(k-1)<P$. The label discrepancy is a multiple of $P$ after scaling, so is zero. All three labels therefore agree. If there are more than three occupied terms, use overlapping triples of them. The same reasoning applies to each consecutive triple of an ordinary $k$-term progression. This proves both properties, also when $L=1$.

#### AT.2 · Simultaneous protection of the earlier lengths

Choose $C$ as above, $A>4(C+1)$ and $B_0>A+C+2$. Fix a sufficiently large integer $N_1$ and put $N_{i+1}=N_i^{16}$. At $n=N_i$ we will take
$$
          J_i=\lfloor n\exp(-A f(n))\rfloor,\qquad R_i=(k-1)J_i
$$
and use $J_i$ clusters of length $k$ as a generator $B_i$. Thus $R_i$ is its internal free rank. The $kJ_i$ total sizes are less than $R_{i+1}$ for large enough $N_1$. At every $n\ge N_1$ also take a free generator $F_n$ of $\lfloor n\exp(-B_0 f(n))\rfloor$ singletons. This size increases weakly with $n$ eventually, and at $N_i$ it is at most $R_i$.

For either generator at length $n$, we can ensure that for each earlier $N_j<n$ every arithmetic progression window in $[n]$ of **at most** $N_j$ terms meets the generator in at most $R_j$ points. If $N_j\le D$ this follows from AT.1 and $R_j\ge k$. For the others sample the required number $J$ of clusters uniformly without replacement from the $M'$ available in AT.1. At any earlier protected length, for all large $N_1$,
$$
                    J/M' \le R_j/(100k N_j).                    \tag{206}
$$
Indeed for $B_i$, $N_j\le n^{1/16}$, so $f(N_j)\le f(n)/4$ and $A-C>A/4$. For $F_n$, use $f(N_j)\le f(n)$ and $B_0-C>A$. These margins absorb all fixed factors and rounding.

A fixed window touches at most $N_j$ of the available clusters. To contain more than $R_j$ selected sites it must touch at least $l=\lfloor R_j/k\rfloor+1$ selected clusters. A specified $l$-tuple of distinct clusters is included with probability at most $(J/M')^l$ by sequential sampling. Thus the probability of a violation is at most
$$
                 \binom{N_j}{l}(J/M')^l\le(\mathrm e/100)^l .
$$
Here $\mathrm e$ is the base of natural logs. Since $R_j\ge\sqrt{N_j}$ eventually, when $N_j>D$ one has $l>(\log n)^2/k$. There are at most $n^3$ windows (allow the singleton case separately if needed) and at most $n$ earlier lengths. The union bound is less than one for all large $n$. Choose a successful sample at every length, for instance the first in a fixed order. This argument requires no probabilistic independence across lengths.

#### AT.3 · Full affine closure and ranks

Take as sources the generators just constructed and all subsets of intervals in the prescribed finite initial range. Choose $N_1$ large enough that the sizes of the initial sources are below $R_1$. Let $\mathcal A_l$ consist of all rational affine images of subsets of individual sources that land in $[l]$, using nonzero slope. The family has the stated closure by composition and taking preimages of subsets. Since affine injections preserve and reflect progressions, the rank is nondecreasing by inclusion into a larger interval and has increments at most one by removing the last site. Splitting an interval shows subadditivity. The sets $F_n$ give the lower bound at every large length.

A later source cannot put more than $R_i$ sites into $[N_i]$. Indeed the integers in the source interval whose images are integral in $[N_i]$ form a single finite arithmetic progression, possibly empty or a singleton. Integrality is a single linear congruence after clearing denominators, and the interval condition is a real interval even for negative slope. Injectivity bounds the number of terms by $N_i$. Apply AT.2. Every source at a smaller length has size at most $R_i$ by the size choices. These arguments include maps that expand gaps as well as maps that compress them.

At $N_i$ only $B_i$ can contribute more than $R_i$ sites, and its induced progressions are exactly $J_i$ disjoint $k$-tuples. A maximum free subset omits one site per tuple. Within one tuple the best score is $\max(k-1,k-1/v)$. Consequently
$$
             R(N_i)=R_i,\qquad S_v(N_i)=J_i\max(k-1,k-1/v).
                                                                  \tag{207}
$$
This uses the genuine optimization over all allowed images and subsets.

#### AT.4 · B1 holds and every candidate prime fails

For large $n$, a score winner can be chosen either free or from the cluster sources. Indeed the finitely many initial sources are eventually smaller than $R(n)$. Every progression of a nonfree image then has the **same** step $s<n$, since all source progressions have step one. Choose a prime $p\le(\log n)^2$ not dividing $s$, possible since $\vartheta((\log n)^2)>\log n$ eventually. For a free winner take $p=2$. Its $p$ rows are all free. Partition them into pieces of length at most $l$ and rescale. By closure,
$$
                  S_v(n)\le(n/l+p)R(l).
$$
For $l\le n/((21/13)H(n)\log n)$ this is the mixed-prime comparison of B1 with relative error $o(1)$, uniformly in price.

Now set $N=N_i$, $m=kJ_i$ and $a$ any fixed number strictly between one and $k/(k-1)$. By (207) the starting score exceeds $aR_i$ eventually. For every $q\ge2$ the $q$ rows of $B_i$ itself are free, since no edge has step divisible by $q$. Thus $qR(\lceil N/q\rceil)\ge m$. For $l\le N/K$, $K\to\infty$, take $q=\lceil N/l\rceil$ to get
$$
       \frac{R(l)/l}{R_i/N}\ge\frac{k}{k-1}\frac{N}{ql}
                       \ge \frac{k}{k-1}(1+1/K)^{-1}.
$$
For the other eligible rivals $l=\lceil N/q\rceil>N/T$, $q\ge2$, use $q=O(T)$ to obtain the same lower limit uniformly. These bounds exceed $a$ eventually. With $B=a$ in B1, the competing power factor is at most $T^\sigma=\sqrt a$. Therefore $N$ is the strict minimizer, and all required shorter-density gains hold. Finally, for every prime $p\le N$,
$$
         \sum_j S_{v/t}(n_{pj})\ge \sum_j R(n_{pj})\ge m\ge S_v(N)
$$
at every $v,t>0$. Hence $W=0$.

**What the example proves.** Exact sites, every arithmetic window, subadditivity, unit rank increments and the numerical B1 comparisons still do not force even one prime in this restricted optimization problem. It does not satisfy arbitrary insertions. For example $B_i$ is inside the first quarter, and appending $N_i-1$ creates no progression since two earlier terms of any progression ending there would force its last site below $N_i/2$. This gives an immediate unrestricted score improvement. In particular (207) is not an interval optimum among all subsets. One should not apply AT as a counterexample to A1.
