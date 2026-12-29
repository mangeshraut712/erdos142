### A1 failure forces high minimum degree at many nonzero defects

Fix $k\ge3$, $0<\epsilon<1$ and $0<\beta<1$. If A1 fails, there are a constant $0<\eta<1$ and arbitrarily large $n$ with $D\sim(\log n)^\beta$, $D\equiv1\pmod{k!}$ and a price $v\ge H(n)/2$ such that, writing $C=C_v(n)$ and $w=vD^{1-\epsilon}$,
$$
 C\ge(1+\eta)r_k(n),\qquad C_w(Dn)\le(1-\eta)DC.
$$
Here the maximizing sets are for the penalized score. They need not be progression-free.

**Choosing both scales.** Take $C_{H(N)}(N)\ge(1+\delta)r_k(N)$ along a sequence with fixed $\delta>0$. Choose a fixed integer $J$ with $J\beta\epsilon>4k$, round $(\log N)^\beta$ upwards to $D\equiv1\pmod{k!}$, and put $n_i=ND^i$, $v_i=H(N)D^{i(1-\epsilon)}$. The prime-power comparison in the sparse test, with block size $N$, gives
$$
 C_{v_J}(n_J)/n_J\le (1+O_k(v_J\log(n_J)/D^J))r_k(N)/N
 =(1+o(1))r_k(N)/N.
$$
Stop at the first density at most $(1+\delta/2)r_k(N)/N$. Some successive density ratio up to that point is at most $((1+\delta/2)/(1+\delta))^{1/J}$. Take its left endpoint. Subdivision gives $r_k(n_i)\le D^i r_k(N)$, and $H(n_i)\sim H(N)$ uniformly. This proves both inequalities for sufficiently small fixed $\eta$.

**A necessary condition on every winner.** Let $A$ maximize the score at $(n,v)$, $d=k-2$, $B=D^{d+5}$ and $1\le q\le n/(B\log\log n)$ with $(q,D)=1$. For each $t\in[-2B,2B]^d\cap\mathbb Z^d$ take the hypergraph of ordered tuples in $A^k$ with consecutive second differences $qt_s$. Its vertices are the distinct source sites, even when a tuple repeats a site. Count different ordered tuples separately. Repeatedly strip vertices of degree less than
$$
 L=\eta w/(8D)
$$
and their incident tuples. Write $\tau_L(t)$ for the minimum number of sites meeting all remaining tuples. Uniformly for every excluded family $|F|\le\eta B^d/(8D)$,
$$
 \sum_{t\notin F,\ t\ \mathrm{admissible}}\tau_L(t)
 \ge \frac{\eta C B^d}{2kD},
$$
where admissibility excludes every nonzero integer relation of coefficient size at most $D$ in absolute value. Thus the cover lower bound survives stripping to a degree threshold tending to infinity.

**Proof.** Every site of $A$ has degree at most $v$ by deletion, so $|A|\le kC/(k-1)$. The last $m=qB$ positions contain at most $kC_v(m)/(k-1)$ sites by the same degree bound on the restriction. This is $o(C)$ since copies of a score winner of length $m$ translated by $2m\cdot 2^j$ for $j\ge0$ fitting in $[0,n)$ give an unbounded number of copies without cross progressions. Indeed each consecutive second difference of the low digits has magnitude less than $2m$, so the high digits would form a progression among powers of two and hence be constant.

Use the random rows of the vector argument below, $Dx+qb_i$ for $x\in A\cap[0,n-m)$ and $b_i=i+Dz_i$ with independent uniform $0\le z_i<B$. Even after deleting $h$ physical sites, the score at price $w$ counting only constant-row edges is at least $DC-o(DC)-h$, since $w\ge v$. Consequently at least
$$
 w(\eta DC-o(DC)-h)
$$
mixed progressions must survive.

Each of the $D(D-1)$ nonconstant modular label sequences determines a vector $t$ as below. Within one sequence each ordered source tuple gives at most one physical progression. Stripping costs at most $L|A|$ tuples per sequence, hence less than $\eta wDC/4$ in total. Delete one entire row per sequence with inadmissible or excluded vector. For each other sequence delete copies of a minimum surviving cover in its $k$ rows. Only stripped tuples can remain, so $h\ge(3\eta/4-o(1))DC$ for every realization.

By the independent representative calculation below, the expected number of bad sequences is at most $o(1)+\eta D/8$, and each vector has probability at most $B^{-d}$ per sequence. Thus
$$
 (3\eta/4-o(1))DC\le (o(1)+\eta D/8)|A|
 + kD^2 B^{-d}\sum_{t\notin F,\ t\ \mathrm{admissible}}\tau_L(t).
$$
Using $|A|\le3C/2$ proves the claim.

**Limit.** For $k=3$ a fixed source pair lies in at most six ordered tuples per defect, so each surviving site has at least $L/6$ distinct partners for that defect. The argument gives no upper bound on such simultaneous cores. In particular the degree ceiling $v$ applies at zero defect, while $L/v$ tends to zero. This does not prove A1 or (259).
