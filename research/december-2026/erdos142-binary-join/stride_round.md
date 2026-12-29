### Direct deletion by sampling physical midpoints

In the ordinary lifts below let $\tau$ be the sum over heights of the minimum numbers of physical deletions. Put $I=\{a\ge1:a\text{ odd},\,2a<k\}$, $A=|I|$, $S=\sum_{a\in I}(k-2a)$. Let $V$ count distinct physical triples (height included) sampled at index gaps in $I$ inside actual physical $k$-term progressions. Let $U$ count those obtained with gap one, and $C$ count maximal physical runs of length at least $k$ across all heights and positive strides. Then
$$
 C\le U/(k-2),\qquad U\le V\le\sum_T R_T,\qquad
 \tau\le\min\{C,\ \lambda V/S+4e^{-3/4}e^{-\lambda}C\}
 \quad(\lambda\ge0).
$$
In particular, putting $c=4e^{-3/4}$ and $\lambda=\log(cS/(k-2))$ gives the B1 necessary condition
$$
 V\ \ge\ \frac{(2-o(1))M\delta g\,S}{1+\log(cS/(k-2))}.
$$
Here $S\sim k^2/8$ as $k$ grows. This replaces the divisor $k$ in the disjoint selection bound below by a logarithmic factor. These are finite deletion estimates before applying the fixed-$k$ B1 lower bound.

**Proof.** Each physical triple determines its outer source pair, which recovers the entire triple by the uniqueness argument below. A consecutive physical triple belongs to one maximal run at its own stride. Each run of length $k+t$ contributes $k+t-2$ consecutive triples. Its two rows are ordinary source progressions, so $0\le t\le k-2$. One central deletion hits all its windows.

Mark each of the $V$ triples independently with probability $1-e^{-\lambda/S}$ and delete each marked midpoint once. Pay one additional central deletion for each run still containing an unhit window. Fix one run, numbered from zero. For this run use only triples with index gap $a\in I$ contained in the run. Every such triple fits some length-$k$ window since its span is at most $k-1$. All triples used within the run are distinct across choices of center and gap.

For the window starting at $j$ the number of these triples with midpoint in the window is
$$
 S+\sum_{a\in I}\big(\min(j,a)+\min(t-j,a)\big)\ \ge\ S+E,
 \qquad E=\sum_{a\in I}\min(t,a).
$$
This follows by intersecting the center interval $[a,k+t-1-a]$ with the window. The first window misses all marks with probability at most $e^{-\lambda(1+E/S)}$. For $j>0$ to be the first miss, a mark must occur at center $j-1$ in addition to the absence of marks in the window. These involve disjoint triples, and there are at most $A$ choices at that center. Hence the chance of any miss is at most
$$
 e^{-\lambda}(1+u)e^{-\lambda E/S},\qquad u=\lambda tA/S .
$$
Since $k-2\le4A$ and $a\le k-2$, we have $E\ge t\sum_{a\in I}a/(k-2)=tA^2/(k-2)\ge tA/4$. Maximizing $(1+u)e^{-u/4}$ at $u=3$ gives the stated constant. Linearity of expectation needs no independence between runs. The expected mark count is at most $\lambda V/S$, proving the bound.

[Run survival check](../erdos142-binary-join/stride_round.py) · [Output](../erdos142-binary-join/stride_round.log) compares the probability estimate with a recurrence for the trailing number of unhit sites in 450 cases. The argument still needs an upper bound on distinct extendible triples for a genuine optimizer. It gives no such asymptotic estimate by itself.

