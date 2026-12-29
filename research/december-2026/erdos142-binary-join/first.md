### A dyadic obstruction with upper bounds at every shorter scale

For every fixed $k$, if the B2 joining rate fails (in particular if A1 fails), there are a constant $c>0$ and unbounded $j$ with $n=2^j$, $g=r_k(n)$, $L=\log j$ such that
$$
 2g/r_k(2n)-1\ge c/L,\qquad
 \frac{r_k(2^{j-d})}{2^{j-d}}\le\frac gn(1+c/L)^d
 \quad(0\le d\le j).
$$
Thus the large next loss occurs with **all** preceding cumulative density increases controlled at the threshold rate. These lengths are selected for rank. The score excess at $2n$ is not asserted.

**Selection.** By the powers-of-two criterion choose $a>0$ and arbitrarily large $p$ with $e_p\log p\ge 3a$, where $e_i=2r_k(2^i)/r_k(2^{i+1})-1$. In $[\lceil p/2\rceil,p]$ there are $O_a(\sqrt p\log p)$ indices with $e_i\log i\ge a/2$ by (152). For each such index exclude from $[a,2a]$ the interval of radius $p^{-2/3}$ around $e_i\log i$. Total excluded length is $O_a(p^{-1/6}\log p)$. Pass to a rapidly increasing sequence of $p$ for which these totals sum to less than $a$, and fix one surviving $c$.

In each interval mark the indices with $e_i\log i\ge c$. Since $p$ is marked and there are $O_a(\sqrt p\log p)$ marks, some run of $w=\lceil(\log p)^3\rceil$ consecutive unmarked indices immediately precedes a mark $j$. On this run $e_i\log i\le c-p^{-2/3}$, hence $e_i\log j\le c$ since $\log(j)/\log(i)=1+O(w/(p\log p))$. Multiply the successive density ratios for $d\le w$. For larger $d$, (152) gives a log ratio at most $C\sqrt d\le d\log(1+c/L)$ eventually. This proves the selection.

**Occupancy of every maximum.** Put $\alpha=\log_2(1+c/L)$. For any maximum $A$ at length $n$ and any nonempty arithmetic progression $I$ in that interval,
$$
 \frac{|A\cap I|}{g}\le (1+O(\alpha))(|I|/n)^{1-\alpha}.
$$
Indeed split the progression in its own order according to the binary expansion of $t=|I|$. Each piece of length $b=2^{j-d}$ costs at most $g(b/n)^{1-\alpha}$. The normalized lengths $x=b/t$ sum to one and each interval $(2^{-h-1},2^{-h}]$ contains at most one. Thus $\sum x^{1-\alpha}=1+O(\alpha)$ by bounding the derivative by $\sum_{h\ge0}(h+1)(\log 2)2^{-h/2}$ for $\alpha\le1/2$.

For a partition into $s$ arithmetic progressions the total variation distance between the occupied fractions and the length fractions is at most $(1+O(\alpha))s^\alpha-1$, by summing positive deviations and using concavity. In particular this is $o(1)$ simultaneously for every partition with $\log s=o(L)$. For $s=2^d$ equal parts the sharper pointwise bound is $(1+c/L)^d/s$ by the original dyadic comparison. These statements include all interval and residue partitions of those sizes and require no exceptional primes.

**Triple packings at these same losses.** For $k=3$ choose any fixed $b>1$, $B=2^{\lceil b\log_2 L\rceil}$, $H=n/B$, $m=g/B$. Then $r_3(H/16)=(1+o(1))m/16$ by the selected upper bound and subdivision. This is precisely the cell estimate needed in the mixed-energy argument below. Its overlap and selection proofs only require that estimate, $B\to\infty$, $H=n^{1-o(1)}$ and the DS energy input. Therefore that argument with $T=P$ applies to every maximum at these parent lengths. In particular $q/m\gg\min(P,B)\to\infty$ and all but $o(q)$ packed heights group into disjoint three-term progressions. The separate common-step theorem uses an additional long-window estimate which is not claimed here.

In fact for every fixed $k$ and every positive odd $h\le2H$, clipping $2A+h$ to $[0,2n)$ removes at most $r_k(H)=O(g/B)=o(g/L)$ sites. Any source cover of mixed progressions in the two rows $2A,2A+h$ after clipping must therefore have size at least
$$
 g-r_k(2n)/2-o(g/L)\ge(c-o(1))g/L,
$$
by deleting it from both rows. To contradict the selected gap it suffices to beat this cost at one such height using the simultaneous occupancy bounds. Those bounds have not yet supplied that upper estimate.
