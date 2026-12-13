# Selecting a global phase from a local quadratic on an interval

11 December 2026. A real quadratic phase on an integer interval need not be the restriction of a quadratic character of the ambient prime field. The first result gives a sufficient approximation condition for transferring its correlation. The second permits direct refinement when different phases work on different parts of a host. The last gives a sparse progression-free example in which one genuine local quadratic has large correlation while every global quadratic has small correlation.

Write $e(t)=\exp(2\pi i t)$ and $e_p(y)=e(y/p)$. On a nonempty host $\Omega\subset\mathbb F_p$, use relative averages, $a=|A|/|\Omega|$, and $f=1_A-a$. Denote by $D$ the maximum of $|\mathbb E_\Omega f e_p(cx^2+tx)|$ over $(c,t)\ne(0,0)$. All of the following arguments are independent of any four-term extremal upper bound.

## 1. Transfer at rational approximations to the curvature

Suppose $\Omega$ lies in an interval of $N\le p/2$ consecutive residues, and write $n\in[0,N)$ for its lifted coordinate. For $\alpha,\beta\in\mathbb R$, suppose

$$\delta=|\mathbb E_\Omega f e(\alpha n^2+\beta n)|>0,\qquad
\alpha=c/p+b/q+\varepsilon\pmod 1$$

with $q\ge1$ integral and $b,c$ integers. Then

$$D\ \ge\ \frac{\delta-4\pi a(1-a)N^2|\varepsilon|}{3\sqrt q}. \tag{1}$$

A nonzero affine change of coordinate in $\mathbb F_p$ is also allowed, since it preserves the degree of ambient chirps. Thus the result applies throughout refinements that retain the original embedded interval. If $4\pi a N^2|\varepsilon|\le\delta/2$, a local bias $\delta\ge c_0 a$ supplies $D\ge c_0a/(6\sqrt q)$. In particular $aq\to0$ gives $D/a^{3/2}\to\infty$ along such a family. For a uniform version, $q\le 1/[a F(a)^2]$ gives $D\ge(c_0/6)a^{3/2}F(a)$. On a short coordinate interval, nearest-integer rounding of $p\alpha$ always gives $q=1$ and $|\varepsilon|\le1/(2p)$. In particular $N^2\le p\delta/(4\pi a)$ guarantees $D\ge\delta/6$ for arbitrary real curvature.

**A bounded-cost rounding lemma.** For every real $\gamma$, the restriction of $e(\gamma n)$ to $[0,N)$ is a combination of ambient linear characters with sum of absolute coefficients less than 3. Write $p\gamma=v+r$ with $v$ integral and $|r|\le1/2$. On $\mathbb R/\mathbb Z$ set $T(t)=\min(t,1-t)$ for $0\le t\le1$. It is 1-Lipschitz for circular distance and equals $t$ on the first half. On the ambient field put $g(x)=e(rT(x/p))$. Then $e(\gamma n)=e_p(vn)g(n)$ on the interval and $\|g(\cdot+1)-g\|_2\le\pi/p$ in normalized norm. Write $\widehat g$ for the normalized Fourier transform. By Parseval and Cauchy–Schwarz,

$$\sum_k|\widehat g(k)|\le1+\frac{\pi}{p}\left(\sum_{k\ne0}|e_p(k)-1|^{-2}\right)^{1/2}
\le1+\frac{\pi^2}{\sqrt{48}}<3.$$

Indeed $|e_p(k)-1|\ge4|k|/p$ on the centered residue lifts. Fourier inversion gives the claimed combination, including the harmless translation of the frequency by $v$.

**Proof of (1).** On $\mathbb Z/q\mathbb Z$ the function $z(n)=e(bn^2/q)$ has normalized squared Fourier coefficients summing to 1. Their absolute values sum to at most $\sqrt q$, also for composite $q$ and $q=1$. Multiplying the Fourier expansion of $z$ by $e(\beta n)$ creates real linear frequencies $\beta+k/q$. Apply the rounding lemma to each and multiply by $e_p(cn^2)$. The resulting field chirps have total absolute coefficient at most $3\sqrt q$. The constant chirp pairs to zero with $f$. Finally $|e(\varepsilon n^2)-1|\le2\pi |\varepsilon|N^2$, and $\mathbb E_\Omega |f|=2a(1-a)$. The triangle inequality proves (1). This proof also works with $e(bn^2/q)$ replaced by any $q$-periodic unit-modulus factor.

## 2. A refinement using different chirps on different charts

Partition $\Omega$ into $M$ nonempty charts $E_j$. Suppose each chart is obtained within $\Omega$ by adding at most $s$ allowed polynomial interval constraints. For each chart choose a unit phase $z_j=e_p(P_j)$ with $\deg P_j\le 2$; constants are allowed. The score

$$\delta_* = \sum_{j=1}^M |\mathbb E_\Omega f1_{E_j}z_j|$$

uses the same residual $f$ on every chart. Rotating each phase by a constant can align all summands. There is a single refined host $C$ using at most $s+1$ new constraints, with mass $\mu=|C|/|\Omega|$ and density increment $\Delta=|A\cap C|/|C|-a$, such that whenever $\delta_*>0$,

$$\mu\Delta\ \ge\ \frac{\delta_*}{4}\left(\frac1M+\mu\right),\qquad
\Delta\ge\frac{\delta_*}{4},\qquad
\log(1/\mu)\le\log M+\log(4\Delta/\delta_*). \tag{2}$$

To select $C$, compute on chart $j$ its largest positive discrepancy $D_j=\max(0,\max_I\mathbb E_\Omega f1_{E_j}1_{z_j\in I})$ over semicircles. Write $d_j=\mathbb E_\Omega f1_{E_j}$. For each rotation, the two semicircle midpoints are $u$ and $-u$, and their discrepancies $d_+,d_-$ sum to $d_j$. Thus $|d_+-d_-|\le 2D_j-d_j$. After aligning the phase on the chart, the real part of the quantized pairing is at most $(2D_j-d_j)|\operatorname{Re}u|$. Averaging the uniform rotation gives a factor $2/\pi$ on both sides, just as in the [sharp semicircle lemma](GEOMETRY_20261211.md). Therefore $|\mathbb E_\Omega f1_{E_j}z_j|\le2D_j-d_j$. Summing and using $\sum d_j=0$ gives $\sum D_j\ge\delta_*/2$.

Use the empty cell when $D_j=0$ and otherwise take an attaining semicircle cell $C_j$ of mass $\mu_j$. These cells are disjoint, hence $\sum_j(1/M+\mu_j)\le2$. Choose a chart maximizing $D_j/(1/M+\mu_j)$. Its ratio is at least $\delta_*/4$, which gives all of (2). The phase rotations only change interval endpoints. For a constant chart phase, a nonempty selected cell is the whole chart. The same proof permits any positive prior weights summing to one in place of $1/M$ separately on the right for each chart.

For bounded $M,s$ this branch preserves the divergent-gain threshold of the single-phase iteration. Indeed (2) yields both $\mu\Delta\ge\delta_* /(4M)$ and a bounded number of new constraints. In the [gain and size ledger](DIRECT_INCREMENT_TRADEOFF_20261016.md) one may use $\eta=\delta_* /(4Ma)$ before clipping, multiplying its rank bound by at most $s+1$. The stronger logarithmic bound in (2) also describes the price of a growing collection of charts. For a concrete application, a $q$-periodic phase on a lifted interval is constant on its $q$ residue classes. For $1\le q<p$ each nonempty class $n\equiv r\pmod q$ consists of the points $r+qh$ in the interval with $0\le h\le\lfloor(N-1-r)/q\rfloor$, so it is one additional *linear* interval on $q^{-1}(n-r)$ in the field. This allows direct selection even when the periodic factor is supplied without a short Fourier expansion.

## 3. A genuine local quadratic can escape all global chirps

For all sufficiently large primes $p$ let $N=\lfloor p/4\rfloor$, $\Omega=[0,N)$, and choose an odd prime $Q$ with $\sqrt p/2\le Q\le 2\sqrt p$ and $Q\ne p$, by Bertrand's theorem. There exist cyclically four-term-progression-free sets $A\subset\Omega$ with

$$a=(1+o(1))p^{-9/20},\qquad
|\mathbb E_\Omega (1_A-a)e(-n^2/Q)|\ge (1/2-o(1))a,\qquad
D=o(a^{3/2}). \tag{3}$$

Here $e(n^2/Q)$ is a genuine local quadratic. Every affine three-dimensional cube in $\mathbb F_p$ whose vertices lie in the interval lifts to an affine integer cube. Each parallelogram relation holds over the integers since its two sums lie in $[0,2N)$ and are equal modulo $p$. Therefore the third additive derivative of $n^2/Q$ vanishes on every such cube. The interval is a rank-one host satisfying (T5) for large $p$. The constructed density is below the logarithmic threshold required of $A$ in DIRECT-Q-GAIN.

**The incomplete sums.** Write $z=e(n^2/Q)$. Uniformly in $c,t\in\mathbb F_p$,

$$|\mathbb E_\Omega z^{\pm1}e_p(cn^2+tn)|=O(p^{-1/4}\log p),\qquad
|\mathbb E_\Omega z^{\pm2}|=O(p^{-1/4}\log p). \tag{4}$$

For $c\ne0$ the leading numerator of the phase modulo $pQ$ is $\pm p+cQ$, coprime to the odd modulus $pQ$. Every full Fourier coefficient sum has magnitude $\sqrt{pQ}$, uniformly in the linear term. For any odd modulus $L$ and leading numerator coprime to $L$, squaring the Gauss sum leaves only the zero difference by character orthogonality, proving the assertion also for composite $L$. An incomplete interval of at most $L$ residues therefore contributes $O(\sqrt L(1+\log L))$, by Fourier inversion of the interval indicator and the geometric-series bound for its Fourier coefficient sum. Dividing by $N$ gives (4) for $c\ne0$.

For $c=0$ the linear phase $e_p(tn)$ can still oscillate arbitrarily. Expand the $Q$-periodic chirp $z^{\pm1}$ in its $Q$ Fourier modes, each of magnitude $1/\sqrt Q$. The linear sum at frequency $k/Q+t/p$ has absolute value at most $\min(N,1/(2\|k/Q+t/p\|))$, interpreted as $N$ at an integer. The $Q$ frequencies are evenly spaced. At most two lie within $1/(2Q)$ of an integer, and summing reciprocal distances for the others costs $O(Q(1+\log Q))$. The normalized bound is $O(Q^{-1/2}+\sqrt Q(1+\log Q)/N)$. The same estimate applies to $z^{\pm2}$ with $t=0$ because $Q$ is odd. This proves (4).

**Construction.** Put $\rho=p^{-9/20}$ and sample each $n\in\Omega$ independently into $B$ with probability $b_n=\rho(1+\operatorname{Re} z(n))$. For each fixed unit phase $\chi$, the centered sum $\mathbb E_\Omega(1_B-b_n)\chi(n)$ has magnitude at most

$$O\!\left(\sqrt{\rho\log p/N}+(\log p)/N\right)=:O(E)$$

simultaneously for the $p^2$ field chirps (including the constant) and $\bar z$, with probability $1-o(1)$. For details, use the real and imaginary parts, each a sum of independent centered variables bounded by 1 with total variance at most $2N\rho$. The scalar Bernstein bound $2\exp(-t^2/[2(2N\rho+t/3)])$ at $t=C(\sqrt{N\rho\log p}+\log p)$ and a union bound suffice. The expected number of nonzero cyclic four-term progressions in $B$ is at most $p(p-1)(2\rho)^4$, since the vertices are distinct. Markov's inequality gives an outcome also having $O(p^2\rho^4)$ such progressions. Delete one vertex of each originally present progression, taking the union of the chosen vertices. This produces a progression-free $A$ and alters each normalized pairing by $O(p\rho^4)$.

By the constant-character estimate and (4), $a=\rho+O(\rho p^{-1/4}\log p+E+p\rho^4)$. The bias of a field chirp against $1_A-a$ is bounded by the same error, since $b_n-\rho=\rho(z+\bar z)/2$. This total error is $o(\rho^{3/2})$; the powers before logarithms are $p^{-7/10}$, $p^{-29/40}$, and $p^{-4/5}$, compared with $\rho^{3/2}=p^{-27/40}$. On the local phase the expectation is instead $\mathbb E_\Omega(b_n-\rho)\bar z=\rho(1+\mathbb E_\Omega \bar z^2)/2$. Sampling, deletion, and recentering cost $o(\rho)$. This proves (3). It complements the earlier [sparse alteration examples](BOOLEAN_TYPICAL_ALTERATION_20261018.md) by prescribing a large genuinely local quadratic bias on the same AP-free set.

The example does not test (1) in its small-denominator regime. Its displayed local modulus has size $Q\asymp\sqrt p$, with $aQ\to\infty$. On the other hand (2) applied to its residue charts does recover a positive density increment, at a possible logarithmic size cost of order $\log Q$. A local quadratic inverse statement strong enough for (1), or a sufficiently inexpensive chart certificate in (2), is still needed at logarithmic density.

## Verification

Run `python3 verification/scripts/verify_local_phase_selection_20261211.py`. It checks 780 reconstructions of real linear frequencies, 1,260 transfer inequalities on a proper host, both chart selection inequalities for all 510 nontrivial Boolean subsets of a nine-point host, 1,385 exact residue-chart descriptions and 18 complete Fourier expansions of incomplete quadratic sums. A seeded sample contains a four-term progression before deletion and is checked against every cyclic difference afterward. Mask counts, chart masses and progression enumeration use integer arithmetic. Numerical Fourier comparisons use tolerances of at most $10^{-9}$. The sampling check tests the construction in one finite case. The asymptotic separation in (3) follows from the estimates above. [Verifier](../../verification/scripts/verify_local_phase_selection_20261211.py)
