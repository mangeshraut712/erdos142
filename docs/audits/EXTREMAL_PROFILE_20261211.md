# Scale inequalities for progression-free extremizers

11 December 2026. Write $r(N)=r_k(N)$ for the maximum size of a subset of $[0,N)\cap\mathbb Z$ avoiding nonconstant $k$-term arithmetic progressions. Set $r(0)=0$. This note gives an unconditional finite lower envelope for $k\ge4$ and a statistical shape theorem for every $k\ge3$. The only asymptotic input is the classical Behrend sphere construction, proved in the form needed below. The digit product and the deductions are given directly, without a claim of priority. The asymptotic equivalent in official Erdős #142 remains undetermined. [Project's statement of the target](LOCAL_TARGET_20261211.md)

## A sharp gap for gluing two full intervals

For $n\ge m\ge1$, leave $g\ge0$ unoccupied integers between $[0,n)$ and $[n+g,n+g+m)$. There is no four-term progression meeting both intervals and lying in their union if and only if

$$
g\ge g_*(n,m)=\max\{m-1,\lfloor(n-1)/2\rfloor\}.
$$

Indeed, the step $d$ of a crossing progression is at least $g+1$. If the split between the intervals is $3+1$, then $2d\le n-1$. A $2+2$ split gives $d\le m-1$, and a $1+3$ split gives $2d\le m-1$. Conversely, set $d=g+1$ and use the consecutive progression points $n-1,n+g$. If $d\le\lfloor(n-1)/2\rfloor$, prepend two points. If $d\le m-1$, prepend one and append one. These are precisely the two ways for $g<g_*$ to hold.

Every crossing progression of length $k\ge4$ contains a crossing consecutive subprogression of length four. Gluing extremizers from the two intervals therefore gives the finite envelope

$$
r(n+m+g_*(n,m))\ge r(n)+r(m)\qquad(k\ge4).
$$

For $m=\lceil n/2\rceil$ the host length is at most $2n$. Splitting an interval of size $n$ into two pieces of size at most $m$ gives $r(m)\ge r(n)/2$. Consequently

$$
r(2n)\ge r(n)+r(\lceil n/2\rceil)\ge\tfrac32r(n).
$$

The universal factor $3/2$ is attained for $k=4,n=2$, since $r_4(2)=2$ and $r_4(4)=3$. At dyadic scales $R_j=r(2^j)$, the first inequality gives $R_{j+1}\ge R_j+R_{j-1}$ for $j\ge1$. The gap threshold concerns crossing progressions in the two **full intervals**. Chosen subsets can permit shorter gaps.

## An oscillation bound uniform in the starting scale

For every $k\ge3$ and positive $m,n$,

$$
r(2mn)\ge r(m)r(n).
$$

Choose corresponding extremizers $A\subset[0,m)$ and $B\subset[0,n)$ and use the distinct integers $a+2mb$. In a progression of these integers each second difference of the low digits is a multiple of $2m$ with absolute value at most $2(m-1)$, hence zero. The low digits form an integer progression. Its step must be zero by the choice of $A$. Dividing the remaining differences by $2m$ would give a nonconstant progression in $B$. The same argument can be iterated with varying digit sizes.

Put $D_j=R_j/2^j$, $b_j=-\log_2 D_j$, and $u(L)=1+b_{L-1}$ for $L\ge1$. Partition into halves for the upper bound on $D_{j+1}$, and apply the product with $m=2^j,n=2^{L-1}$ for the other side. This gives

$$
0\le b_{j+L}-b_j\le u(L)\qquad(j\ge0).
$$

For $h,L\ge1$, $J\ge0$, and $\eta>0$, telescoping in two orders now yields

$$
\begin{aligned}
\eta\,\#\{J\le j<J+L:\ b_{j+h}-b_j\ge\eta\}
&\le\sum_{j=J}^{J+L-1}(b_{j+h}-b_j)\\
&=\sum_{i=0}^{h-1}(b_{J+i+L}-b_{J+i})\le h\,u(L).
\end{aligned}
$$

The right side can be evaluated using any certified lower bound for $r(2^{L-1})$. In particular $b_t\le6\sqrt t$ for integer $t\ge1$, with $b_0=0$. To see this, set $q=\lfloor\sqrt t\rfloor$ and use $q$ base-$2^q$ digits from $[0,2^{q-1})$. The digit vectors have at most $q2^{2(q-1)}$ distinct integer squared norms. A largest common-norm class has size at least $2^{q(q-1)}/(q2^{2(q-1)})$. A three-term progression of the resulting integers would give a midpoint relation in each digit, since adding two permitted digits produces no carry. Strict convexity of squared norm forces all three vectors to coincide. These numbers lie below $2^{q^2}\le2^t$. Since $t-q^2\le2q$, the base-two logarithmic density loss is at most $5q+\log_2 q-2\le6\sqrt t$.

Thus for every fixed $h,\eta>0$ with $h$ integral, the exceptional fraction in **every** length-$L$ interval of dyadic exponents is at most $h(1+6\sqrt{L-1})/(\eta L)$. In particular the exceptional set has upper Banach density zero, meaning that the supremum of these fractions over all starting indices tends to zero.

## A constraint on concentration at every scale

For every $1\le s\le N$, the same product gives a necessary bound even at exceptional exponents,

$$
\frac{r(s)}{r(N)}
\le 4\,\frac{s}{N}\,2^{6\sqrt{\log_2(N/s)}}.
$$

If $N/s\ge2$, take $t=\lfloor\log_2(N/s)\rfloor-1$. Then $2s2^t\le N$ and $2^t>N/(4s)$. The product inequality gives $r(s)/r(N)\le1/r(2^t)=2^{b_t-t}$, implying the bound. For $N/s<2$ the bound follows from monotonicity. The sharper finite expression $1/r(2^t)$ can use exact values or a certified construction.

In particular, for every $0<\alpha<1$ there is a uniform estimate $r(s)/r(N)\le C_\alpha(s/N)^\alpha$ with $C_\alpha=4\cdot 2^{9/(1-\alpha)}$. This follows by maximizing $6\sqrt v-(1-\alpha)v$ for $v\ge0$. Interval subadditivity also gives $0\le r(b)-r(a)\le r(b-a)$ for $0\le a\le b\le N$, so this estimate controls changes of the normalized profile on every grid segment.

Give each rescaled point $a/N$ of any extremizer in $[0,N)$ mass $1/r(N)$. An interval $I$ of length $\ell>0$ captures at most $r(\min(N,\lfloor N\ell\rfloor+1))$ points, so its mass is at most $C_\alpha(\ell+1/N)^\alpha$. Along any sequence $N\to\infty$, every subsequential weak limit $\mu$ satisfies $\mu(I)\le C_\alpha\ell^\alpha$ for open intervals, by the open-set inequality for weak convergence. Summing this inequality over countable interval covers shows that $\mu$ gives zero mass to every set of Hausdorff dimension less than one. This rules out lower-dimensional concentration for **every** limiting extremizer measure, including limits along the exceptional dyadic intervals.

## The shape of all extremizers at a typical scale

Take $N=2^{j+h}$, $M=2^j$, $K=2^h$, and

$$
p=\frac{r(N)}{K r(M)}=2^{-(b_{j+h}-b_j)},\qquad
E=\frac{1-p+1/K}{p}.
$$

Uniformly over every integer $0\le s\le N$,

$$
\left|\frac{r(s)}{r(N)}-\frac{s}{N}\right|\le E.
$$

Cover an interval of length $s$ by at most $s/M+1$ pieces of size at most $M$. This bounds $r(s)\le(s/M+1)r(M)$. Partition an extremizer in $[0,N)$ at $s$ and use the same bound for the complementary interval. This bounds $r(s)\ge r(N)-((N-s)/M+1)r(M)$. Division by $r(N)=Kp\,r(M)$ gives the assertion.

Let $A\subset[0,N)$ be **any** extremizer. For every nonempty arithmetic progression $P\subset[0,N)$, including singletons,

$$
\left|\frac{|A\cap P|}{r(N)}-\frac{|P|}{N}\right|
\le \sqrt E+E+\frac1N.
$$

In fact the upper error is at most $E$, since the elements of $A\cap P$ pulled back to their integer indices avoid $k$-term progressions. For the lower error let $d\ge1$ be the step of $P$, taking $d=1$ for a singleton. The complement splits into at most $d+1$ progressions by residue class modulo $d$, with up to two pieces in the class containing $P$. Summing the upper bound gives lower error at most $(d+1)E$. Nonnegativity also bounds it by $|P|/N\le1/d+1/N$. For $d\le E^{-1/2}$ apply the first bound, and otherwise apply the second.

For any fixed tolerance, first choose $h$ large, then $\eta>0$ small. Whenever $b_{j+h}-b_j<\eta$, the bounds above use $E\le 2^{\eta}(1+2^{-h})-1$. All sufficiently large $N=2^{j+h}$ at these exponents meet the requested tolerance. Thus the set of dyadic exponents where either shape estimate has error above **any fixed positive tolerance** has upper Banach density zero. The profile statement also gives $r(\lfloor xN\rfloor)/r(N)\to x$ in this statistical sense, uniformly over $0\le x\le1$, with a rounding error at most $1/N$.

The same conclusion holds simultaneously for every integer $T\in[N/2,N]$ in a good dyadic interval. If $E<1/2$, then $r(T)/r(N)\ge1/2-E$. For $s\le T$, both $r(s)/r(N)$ and $r(T)/r(N)$ have additive error at most $E$ from their respective length fractions. Subtracting $(s/T)r(T)/r(N)$ from $r(s)/r(N)$ and dividing by $r(T)/r(N)$ bounds the profile error at $T$ by $2E/(1/2-E)$. The same residue-class proof then bounds the discrepancy of every extremizer in $[0,T)$ on every arithmetic progression there, with this enlarged error parameter and $1/T$ in the bound.

The inequalities still allow sparse exceptional scales. For example, the real-valued model $b_j=\tfrac14\lceil\sqrt j\rceil$ is nondecreasing and subadditive, and satisfies $b_{j+h}-b_j\le1+b_{h-1}$. Its modeled counts $2^{j-b_j}$ grow by a factor at least $2^{3/4}>(1+\sqrt5)/2$ at each step, hence also satisfy the dyadic Fibonacci inequality. Yet the consecutive density ratio equals $2^{-1/4}$ immediately after every square. This tests the dyadic inequalities alone. A pointwise asymptotic for the actual integer extremal function would require additional input.

[Exact finite checks](../../verification/scripts/EXTREMAL_PROFILE_20261211.py)
