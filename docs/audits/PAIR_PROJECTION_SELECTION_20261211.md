# Selecting a phase from concentrated pair sums

11 December 2026. A small set capturing many projected sums of occupied pairs yields a computable large phase. The bounds below keep the ambient host in the centering. The weighted version applies to the notebook's original tent, including mixed and repeated generators. No four-term progression density theorem enters these results.

## Unweighted projected sums on an arbitrary host

Let $p>3$ be prime, $n=|\Omega|$, $w=n/p$, $B=1_A$, $a=|A|/n>0$ and $u=B-a1_\Omega$. Fix nonconstant polynomials $P,Q$ of degrees $d,e\le2$ on the field. For independent uniform $X,Y\in A$ and $X_0\in\Omega$, let $S\ne\varnothing$ be any subset of the field and put
$$
 s=|S|/n,\qquad \theta=\Pr(P(X)+Q(Y)\in S),\qquad
 \theta_0=\Pr(P(X_0)+Q(Y)\in S).
$$
There is a nonzero scalar $t$ such that
$$
 |\mathbb E_\Omega [(B-a)e_p(-tP)]|
 \ \ge\ \frac{a^{3/2}}{\sqrt{es}}\,|\theta-\theta_0|
 \ \ge\ \frac{a^{3/2}}{\sqrt{es}}\,(\theta-ds)_+.                    \tag{1}
$$
It suffices to maximize over the $p-1$ multiples of the specified $P$. The test allows a restricted set of pairs, since any lower bound on the fraction mapping into $S$ lower-bounds $\theta$.

**Proof.** Let $\nu,\nu_0,\sigma$ be the probability masses of $P(X),P(X_0),Q(Y)$. Use counting convolution and $\widehat v(t)=\sum_x v(x)e_p(-tx)$. Cauchy–Schwarz and Parseval give
$$
 |\theta-\theta_0| \le \sqrt{|S|}\|(\nu-\nu_0)*\sigma\|_2
 \le \sqrt{|S|}\max_{t\ne0}|\widehat\nu(t)-\widehat\nu_0(t)|\,\|\sigma\|_2.
$$
The zero coefficient cancels. Each fiber of $Q$ has size at most $e$, whence $\|\sigma\|_2^2\le e/|A|$. The corresponding bound for $P$ gives $\theta_0\le d|S|/n$ by conditioning on $Y$. Finally $\mathbb E_\Omega[(B-a)e_p(-tP)]=a(\widehat\nu(t)-\widehat\nu_0(t))$.

In particular, if $S=P(A)+Q(A)$, then $\theta=1$. A sumset of size $o(n)$ forces $\delta/a^{3/2}\to\infty$ along that family. For a uniform hypothesis, fix any prescribed $R(a)\ge1$ tending to infinity. The sufficient condition $s\le\min\{\theta/(2d),\theta^2/(4eR(a)^2)\}$ gives $\delta\ge a^{3/2}R(a)$. The estimate is useful even when $A$ has a large ordinary sumset, provided a quadratic projection gives the required concentration.

## Pair projections with the original mixed-host tent

Let $i,j,k$ be distinct members of $\{0,1,2,3\}$. For $r=x+ih,\ v=x+jh$ put $y=x+kh$, which is a linear combination of $r,v$ with both coefficients nonzero. With independent uniform $r,v\in A$ form the measurable mass
$$
 \theta_F=\mathbb E_{r,v\in A} F(x,h)1_S(y).
$$
Replacing the first occupied point by a uniform host point gives $\theta_{F,0}=\mathbb E_{r\in\Omega,v\in A}F(x,h)1_S(y)$. The following bound is uniform in the mixed presentation and all its arithmetic relations:
$$
 \delta\ \ge\ a^{3/2}|\theta_F-\theta_{F,0}|/\sqrt s
 \ \ge\ a^{3/2}(\theta_F-s)_+/\sqrt s.                              \tag{2}
$$
Here $\delta$ is the largest relative correlation with a nonconstant polynomial of degree at most two. A lower bound for $\theta_F$ may count only positive steps, or require the fourth point to lie in the host. This is a one-sided use of the filtered mass. Both expectations defining the *difference* in (2) use all field steps, including zero.

To prove (2), use the positive Fourier expansion
$F(x,h)=\sum_\omega\lambda_\omega e_p(2Cxh+Nh^2+\beta h)$, $\sum\lambda_\omega=1$, with $\omega=(C,N,\beta)$. For each such mode there are unique $\gamma_l$ for $l\in\{i,j,k\}$ with $\sum\gamma_l=0$, $\sum l\gamma_l=C$, $\sum l^2\gamma_l=N$; in particular
$$
 \gamma_i=\frac{N-(j+k)C}{(i-j)(i-k)}.
$$
The quadratic part of the mode is $\sum_l\gamma_l(x+lh)^2$. Assign the linear term $\beta h=\beta(v-r)/(j-i)$ to the first two slots. Thus each mode separates into a chirp on each of the three slots. [Original tent expansion (P4)](WEIGHTED_PAIR_REDUCTION_20261016.md)

For an arbitrary field test $\psi$, apply linear Fourier inversion to $\psi(y)$ after absorbing its chirp. For each mode the resulting trilinear sum is bounded by the largest normalized Fourier coefficient of the first chirp times $u$, multiplied by $\|B\|_{L^2(p)}\|\psi\|_{L^2(p)}$. Indeed the other two Fourier factors are sampled along bijections of the frequency variable, so Cauchy–Schwarz and Parseval give these two norms. The first coefficient is at most $w\delta$, including a possible constant mode where $\mathbb E_p u=0$. Averaging the modes gives
$$
 |\mathbb E_{x,h} F(x,h)u(r)B(v)\psi(y)|
 \le w\delta\sqrt{aw}\,\|\psi\|_{L^2(p)}.                             \tag{3}
$$
For $\psi=1_S$ the left side is $(aw)^2|\theta_F-\theta_{F,0}|$, and $\|\psi\|_{L^2(p)}=\sqrt{ws}$. Given $v$, the map $r\mapsto y$ is bijective, so $\theta_{F,0}\le s$. This proves (2). A maximizing phase can be chosen with curvature $-\gamma_i$ from a mode of positive weight; all possible linear frequencies can be scanned. In particular on a linear host these curvatures are zero. Equivalently, maximizing (3) over unit-norm tests allows use of the complete squared discrepancy of the projected pair counts, with no need to choose $S$ first.

For example $\theta_F\ge2s$ and $\theta_F\ge 2R(a)\sqrt{s}$ suffice for the target gain. The measured fraction is relative to **all** occupied pairs. Conditioning it on the tent being positive would silently lose its mass. General low completion mean does not currently imply either sufficient concentration inequality.

## An explicit eligible zero-completion set and a selected phase

Take $p=2^{3217}-1$, $d_0=459$, $n=127^{459}$ and the single linear host $\Omega=[0,n)$. Use base-127 integers whose 459 digits comprise fifteen occurrences of each digit $0,\ldots,10$ and fourteen of each digit $11,\ldots,31$. All orderings are included. This defines $A$ exactly, with
$$
 k=|A|=\frac{459!}{(15!)^{11}(14!)^{21}},\qquad a=k/n .
$$
Three occupied slots of a four-term progression would give $mY=lX+(m-l)Z$ modulo $p$, where $1\le l<m\le3$. Since $3n<p$, this congruence is an integer equality. Because $3\cdot31<127$, base-127 carries are absent on both sides. Each digit vector has squared norm $146209$, so strict convexity of the squared Euclidean norm forces the two endpoint vectors to coincide. All three slots would coincide, which is impossible for a nonzero step. Thus $A$ is cyclically four-progression-free and every nonzero-step completion triple is absent, giving exact completion mean zero for the prescribed tent.

Choose $\epsilon=2^{-1024}$. The integer comparisons $128n<p<1024n$, $a>2^{-1012}$, $a<1/4$, and $k^2>48\cdot2300\,n$ are checked by the verifier. Since $2100<\log p<2300$, T5 holds at rank one ($\log1024+\log48+\log2300<20<21$), $a\ge\epsilon/(2\log n)$, and $H=\lfloor k^2/(48n\log p)\rfloor\ge1$. These are the explicit host and density inequalities. The eventual prime threshold $p_\epsilon$ in the conjectured uniform statement is unknown.

The ordinary sumset has at most $63^{459}$ values because each digit sum lies in $[0,62]$. Thus (1) with $P=Q=x$ already gives a supercritical factor at least $(1-s)/\sqrt{s}$ with $s\le(63/127)^{459}$. More directly, take the named frequency
$$
                       t=\left\lfloor \frac{p}{127}+\tfrac12\right\rfloor .
$$
All occupied unit digits lie in $[0,31]$. After rotation their phases $e(-x/127)$ have real part at least $\cos(31\pi/127)>1/\sqrt2$. The mean on $\Omega$ is zero because $127\mid n$. Replacing $e(-x/127)$ by $e_p(-tx)$ changes either probability mean by at most $\pi n/p$. Hence
$$
 |\mathbb E_\Omega (B-a)e_p(-tx)|\ge a(1/\sqrt2-2\pi n/p)>a/2 .
$$
This witnesses the strong form $\delta\ge \tfrac12a^{3/2}a^{-1/2}$ on an actual finite eligible zero-mean input. It uses linear bias. The [second construction](PHASE_WITNESS_20261211.md) treats a separate case where every linear coefficient is small and names a quadratic phase. Neither finite construction gives a uniform theorem for unstructured progression-free sets at logarithmic density.

[Projection and integer checks](../../verification/scripts/verify_pair_projection_selection_20261211.py)
