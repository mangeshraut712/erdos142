### A one-site deficit can force a linear replacement for triples

For unbounded $m$ there is an allowed set $U\subset[0,N)$ of $4m+1=N^{1-o(1)}$ sites with a unique largest triple-free subset $A$ of size $3m+1$. Another triple-free subset $S$ has size $3m$ but $|S\setminus A|=m$. Consequently every strict improvement of $S$ within $U$ deletes at least $m$ of its original sites. This persists even if all the fixed sites of the internal graph may be dropped. The restriction to $U$ is essential to the conclusion proved here.

**Permutation construction.** For $d\ge3$ order the $d!$ permutations of $0,\dots,d-1$ so consecutive permutations exchange adjacent positions. Start with the one-symbol order. In each successive smaller permutation insert the largest symbol in every position, scanning right to left and left to right alternately. Between blocks the new symbol stays at the same end, so the inductive property is preserved. Take the inverse permutation vectors and omit the last one, obtaining $x_0,\ldots,x_{2m}$ with $2m+1=d!-1$. All have the same squared norm $R$, and adjacent vectors have squared distance two, since two position coordinates change by one.

For $B=4d+1$ write $L(x)=\sum_{j=0}^{d-1}x_jB^j$. Use variable sites and fixed sites
$$
 v_i=4L(x_i)+1+2(i\bmod2),\qquad
 f_i=(v_i+v_{i+1})/2,\qquad U=\{v_i\}\cup\{f_i\}.
$$
All $v_i$ are odd. All $f_i$ are $2\bmod4$ since $B$ is odd and the coordinate sum is constant.

**No unintended triples.** A midpoint equation on variable sites implies a vector midpoint equation. Indeed writing the offsets as $1+2\epsilon_i$, the carry after dividing by four could only be zero or $\pm1$. The combination of three $L$ values in a midpoint equation is even, ruling out $\pm1$. The base then prevents carries. A sphere has no nonconstant midpoint triple. The sums $x_i+x_{i+1}$ have squared norm $4R-2$, so the same sphere argument applies to the fixed sites using base $B$ and the doubled digit range. These sums also determine their unordered endpoints uniquely: the two odd coordinates of the sum must be split with difference one, and all even coordinates split equally because the squared endpoint distance must be two. The two unit differences have opposite signs by equal coordinate sums. This proves distinctness of all fixed sites.

Even endpoints cannot have an odd midpoint since both would be $2\bmod4$. For two odd endpoints to have midpoint $f_i$ their offsets must differ, and the vector sum must be $x_i+x_{i+1}$ by the base choice. Thus the only triples are precisely $\{v_i,f_i,v_{i+1}\}$.

**Exact exchange cost.** Each site hits at most two of the $2m$ triples. To hit all with $m$ deletions each deletion must hit two, and the hit pairs must be disjoint. The first triple forces $v_1$, then the next uncovered triple forces $v_3$, and so on. Thus $A$ omits exactly the odd-indexed variables. Omitting all even-indexed variables instead gives $S$. In the internal graph of the next section the fixed sites leave exactly a path on $2m+1$ vertices. The variable part of $S$ has deficit one and conversion cost $m$, attaining the component bound. Since $S$ itself is feasible and $A$ is unique, the best size with fewer than $m$ deletions from $S$ is exactly $3m$.

**Scale limitation.** Take $N=4B^d$. Then $\log|U|=\log N-O(d)$ by the factorial estimate. Nevertheless $|U|/N\le 4^{-d}$ by $d!\le d^d$, while the digit lower bound gives $r_3(N)/N\ge\exp(-O(\sqrt{\log N}))$. In particular $|U|=o(r_3(N)/\log\log N)$. This rules out a bound on conversion cost by the site deficit alone for general arithmetic pools, even with maximum degree two. It does not rule out a small loss for near-maximum rows on the full interval.

[Enumeration](../erdos142-binary-join/path_distance.py) · [Output](../erdos142-binary-join/path_distance.log) checks the full triple list in dimensions three through six, including 1,437 allowed sites and 718 triples in the largest case.

