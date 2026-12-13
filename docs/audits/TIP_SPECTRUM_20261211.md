# Entropy and resampling of the actual completion-tip law

Let $\nu$ be a probability law on a nonempty host $\Omega\subset\mathbb F_p$, $p$ an odd prime, $n=|\Omega|$, $w=n/p$, $\Phi(x)=(x^2,x)$, and $v(\alpha)=\mathbb E_\nu e_p(-\alpha\cdot\Phi)$. Define $D=\log(n\sum_x\nu(x)^2)$, $K=D+\log(1/w)$ and $\Sigma_t=\{\alpha:|v(\alpha)|\ge t\}$ for $0<t\le1$. On the original T5 high-mean branch at the fixed logarithmic floor, the [collision estimate for actual missing vertices](COMPLETION_TIPS_20261211.md) gives $e^D\le(2+o(1))/a^3$. All logarithms are natural. The ambient entropy $K$ and the relative entropy bound $D$ give different dimension estimates.

## A finite entropy inequality

Let $U$ be uniform on the ambient field or uniform on the host. Write $D_U=\log(|\operatorname{supp}U|\sum\nu^2)$, assuming $\nu$ is supported there. Suppose that $\alpha_1,\ldots,\alpha_d\in\Sigma_t$ have every nonempty signed sum (coefficients in $\{-1,0,1\}$, not all zero) in a region where $|\mathbb E_U e_p(\alpha\cdot\Phi)|\le\kappa$. For $0<\lambda\le1/2$,
$$
 d(\lambda t-\lambda^2)\le D_U+\log(1+\kappa[(1+\lambda)^d-1]).            \tag{1}
$$
Choose unit scalars so the corresponding real parts $h_j$ of the chirps have $\nu$-means at least $t$. The strictly positive product $P=\prod_j(1+\lambda h_j)$ satisfies $\mathbb E_\nu\log P\ge d(\lambda t-\lambda^2)$ by $\log(1+z)\ge z-z^2$ for $|z|\le1/2$. Jensen applied to $P/(d\nu/dU)$ on the support of $\nu$ gives $\mathbb E_\nu\log P\le\mathbb E_\nu\log(d\nu/dU)+\log\mathbb E_U P\le D_U+\log\mathbb E_U P$. In the expansion of $P$, the all-zero term is one, and the sum of the absolute coefficients of the other words is at most $(1+\lambda)^d-1$. This proves (1), including when different words yield the same vector.

For full-field $U$, every nonzero chirp has ambient mean of magnitude at most $p^{-1/2}$, by linear orthogonality or the complete quadratic Gauss sum. Take $\lambda=t/2$, $d_*=\lceil8(K+1)/t^2\rceil$. If $\lambda d_*\le(\log p)/2$, an independently dissociated list of length $d_*$ violates (1), since its right side is at most $K+\log2$ and its left side at least $2(K+1)$. A maximal dissociated subset therefore spans $\Sigma_t$ by signed sums and has fewer than $d_*$ elements. The zero vector is covered by the empty sum. The [earlier full-group estimate](TARGET_SCALE_ENERGY_BUDGET_20260914.md) is for linear frequencies of a uniform occupied set. Here the chirps are restricted to the parabola, and the input is the weighted tip law.

## Relative dimension after accounting for the defining host coordinates

Write the host as the intersection of $r$ interval conditions on nonconstant polynomials with coefficient vectors $u_j$ and absorbed constant terms. Set $V_B=\{\sum_{j=1}^r m_j u_j:|m_j|\le B\}$ for an integer $1\le B<p/2$. For $\alpha\notin V_B$,
$$
 |\mathbb E_\Omega e_p(\alpha\cdot\Phi)|
 \le \kappa_B=\frac{C r\log(2p)/B+p^{-1/2}(2+\log p)^r}{w}.               \tag{2}
$$
To prove this, convolve each interval indicator in its scalar value coordinate with the normalized finite Fejér kernel $B^{-1}|\sum_{j=0}^{B-1}e_p(jx)|^2$, using normalized convolution. The mean of $|x|_p/p$ under this kernel is $O(\log(2p)/B)$ by the bound $\min(B,p^2/(4B|x|_p^2))$ away from zero. Translating a circular interval by $x$ changes at most $2|x|_p$ residues. Substitution of a nonconstant quadratic or linear polynomial costs at most a factor of two by its fiber bound. The smoothed indicators are in $[0,1]$, hence telescoping bounds the ambient $L^1$ product error by $Cr\log(2p)/B$. Each scalar Fourier series has bandwidth less than $B$ and coefficient $\ell^1$ norm at most $2+\log p$ by the interval geometric sum. No mode of the smoothed product cancels $\alpha$ outside $V_B$. The Gauss bound and division by $w$ give (2).

Now put $d_*=\lceil8(D+1)/t^2\rceil$ and $\lambda=t/2$. Whenever $\kappa_B\le e^{-\lambda d_*}$, there are $d<d_*$ vectors $\alpha_j\in\Sigma_t$ such that
$$
 \Sigma_t\subset V_B+\operatorname{Span}_{\{-1,0,1\}}(\alpha_1,\ldots,\alpha_d).       \tag{3}
$$
Greedily adjoin a frequency outside the displayed right side. Every nonempty signed sum of the current list lies outside $V_B$ by induction and symmetry of $V_B$. If $d_*$ were reached, (1) with $U$ uniform on $\Omega$ would give $2(D+1)\le D+\log2$. On T5, $p^{-1/2}(2+\log p)^r/w\le p^{-0.48}$ for large $p$, directly from $r[\log(1/w)+\log(48r)+\log\log p]\le(\log p)/100$. Taking $B=\lceil C' r\log(2p)e^{\lambda d_*}/w\rceil$ supplies the finite condition and $B<p/2$ whenever $D+1\le c t\log p$ for a sufficiently small absolute $c$ and large $p$. Thus on the high-mean branch the **additional** dimension is $O(\log(2/a)/t^2)$, while the logarithm of the permitted coefficient bound on the original host directions is $O(\log(1/w)+\log(2r\log p)+\log(2/a)/t)$. Outside these parameter conditions use the finite test itself. For all-linear parents one can also greedily select curvature coordinates alone. Every signed sum with nonzero curvature has host mean at most $p^{-1/2}(2+\log p)^r/w$ by exact interval expansions. The curvatures of the entire spectrum consequently lie in a signed span of fewer than $d_*$ selected curvatures under the same small-entropy condition. This last claim does not constrain their linear slopes.

## When the spectrum yields an occupied phase and a denser cell

For a genuine tip law of a four-term-progression-free $A$, its relative density $g=n\nu$ is zero on $A$. For each curvature $c$ define a measurable tail and head size
$$
 E_c=w\sum_{s:|v(c,s)|<t}|v(c,s)|^2,\qquad
 W_c=w\sum_{s:|v(c,s)|\ge t}|v(c,s)|\le e^D/t .                            \tag{4}
$$
If $E_c\le a/16$ for any $c$, there is a nonconstant vector $\alpha=(c,s)$ in the large tip spectrum with
$$
 |\mathbb E_\Omega(1_A-a)e_p(-\alpha\cdot\Phi)|\ge 3a/(4W_c)\ge 3at/(4e^D). \tag{5}
$$
Indeed the fixed-curvature chirps form an orthonormal basis on the ambient field. The function $g=n\nu$, extended by zero, has coefficients $w v(c,s)$. Parseval gives $w\sum_s|v(c,s)|^2=e^D$. The partial expansion $H$ on the head has $\|g-H\|_{L^2(\Omega)}\le\sqrt{E_c}$ after division of the ambient squared error by $w$. Since $\mathbb E_\Omega(1_A-a)g=-a$, the head contributes at least $a-\sqrt{a(1-a)E_c}\ge3a/4$. The constant phase contributes zero. This proves (5).

The [fourth-moment list estimate](COMPLETION_TIPS_20261211.md) also limits the number of possible such curvatures. Summing the head energy over all curvatures costs at most $2e^{2D}/(wt^2)$, and each qualifying curvature uses at least $e^D-a/16$. Thus at most $2e^{2D}/[wt^2(e^D-a/16)]$ curvatures can pass this test. The opposite-curvature estimate below restricts this test to the linear basis on sufficiently large high-mean T5 hosts when the cutoff is at least an inverse fixed power of $\log p$.

The same condition with (3) gives a phase-cell resampling bound. Divide the $r$ original phase circles into $M_o$ arcs each and the $d$ additional ones into $M_n$ arcs, intersecting the joint cells with $\Omega$. The variation in every head chirp on a cell is at most $\Delta=2\pi(rB/M_o+d/M_n)$, since its integer coefficients obey (3). Choose mesh sizes so $\Delta W_c\le\sqrt a/4$. For example it suffices to take $M_o\ge16\pi r B W_c/\sqrt a$, $M_n\ge16\pi d W_c/\sqrt a$, with at least one arc in either case. Approximate $H$ by its value at one member of each nonempty cell. The conditional expectation $g_{\mathcal P}$ has at most this approximation's $L^2(\Omega)$ error, hence $\|g-g_{\mathcal P}\|_2\le\sqrt{E_c}+\Delta W_c\le\sqrt a/2$. The resampled occupied probability is at most $a/2$, by $g=0$ on $A$ and Cauchy–Schwarz. With $M\le M_o^r M_n^d$ nonempty cells, the [completion-cell lemma](COMPLETION_CELL_INCREMENT_20261211.md) gives an actual cell with gain $b_j-a\ge a/(8C_{\mathcal P})$ and occupied discrepancy $\lambda_j(b_j-a)\ge a/(8M C_{\mathcal P})$, on the same cell, where $C_{\mathcal P}=\mathbb E_\Omega g_{\mathcal P}^2\le e^D$. Each cell uses at most $r+d$ new interval tests before intersecting with the parent. The head approximation and the factor resolution have separate costs. At logarithmic density, (1)–(3) alone do not provide the tail bound in (4), a lower bound for (5) of the desired size, or a small $C_{\mathcal P}$.

## Energy shared by the large coefficients at different curvatures

Write $V=e^D=n\sum_x\nu(x)^2$, $S_c=\{s:|v(c,s)|\ge t\}$, $H_c=w\sum_{s\in S_c}|v(c,s)|^2=V-E_c$, and $N_t=\sum_c|S_c|$. For any probability law on the host,
$$
 \sum_c H_c\le V\left(1+\frac{N_t-1}{\sqrt p}\right),\qquad
 E_c\ge \frac{V}{2}\left(1-\frac{|S_c|}{\sqrt p}\right)\quad(c\ne0).       \tag{6}
$$
Both bounds use the ambient normalized inner product $\langle f,h\rangle=p^{-1}\sum_x f(x)\overline{h(x)}$. For $\psi_{c,s}(x)=e_p(cx^2+sx)$, the columns at a fixed curvature are orthonormal, and columns of distinct curvatures have inner product of absolute value $p^{-1/2}$ by the complete quadratic Gauss sum. For any $N_t$ selected columns the squared norm of their linear combination with coefficients $z_\alpha$ is at most $[1+(N_t-1)/\sqrt p]\sum_\alpha|z_\alpha|^2$, by $2|z_\alpha z_\beta|\le |z_\alpha|^2+|z_\beta|^2$. The same bound applies to the squared norm of the adjoint acting on $g=n\nu$, extended by zero. Here $\|g\|_2^2=wV$ and $\langle g,\psi_{c,s}\rangle=w v(c,s)$. Dividing by $w$ gives the first bound. In particular, if $H_c\ge (1-\eta)V$, all other heads together carry at most $[\eta+(N_t-1)/\sqrt p]V$.

For $c\ne0$ take only the columns at $(c,S_c)$ and $(-c,S_{-c})$. Realness gives $v(-c,-s)=\overline{v(c,s)}$, so the two disjoint lists have the same size $m_c=|S_c|$ and the same head energy. Every column is orthogonal to the other columns in its own list and has at most $m_c$ cross terms. The same norm argument gives $2H_c\le V(1+m_c/\sqrt p)$, including empty lists. Subtracting from $V$ gives the second bound in (6).

At the fixed logarithmic floor on the high-mean T5 branch, $V\le(2+o(1))/a^3$ and $w\ge p^{-1/100}$. Parseval gives $|S_c|\le V/(wt^2)$, and the [fourth-moment identity](COMPLETION_TIPS_20261211.md) gives $N_t\le2V^2/(w^2t^4)$. For $t\ge(\log p)^{-B}$ with any fixed $B\ge0$, these bounds are $p^{1/100+o(1)}$ and $p^{1/50+o(1)}$, respectively. Thus the combined energy of all heads is at most $(1+o(1))V$. **Every nonzero curvature has tail at least $(1/2-o(1))V$.** Since $V\ge1$ and $a\le1$, (4)–(5)'s sufficient test $E_c\le a/16$ can only hold at $c=0$ for sufficiently large $p$. Existence even there remains open. A test based on a signed combination or an individual aligned coefficient has a different hypothesis.

## Actual diffuse tips at a sparse density

The following example concerns the full field with **one full-interval linear constraint of frequency 1**. It lies below every fixed logarithmic density floor for all sufficiently large $p$. Take $M=\lfloor p^{3/5}/\log p\rfloor$ independent uniform centers $T_i$ and put three seeds $T_i,T_i+1,T_i+2$ at each center. Put $H_{\max}=\lceil9M^2/(48p\log p)\rceil$. Delete every center involved in an overlap, a nonconstant four-term progression in the seed union, or any three distinct slots of a progression of step $0<|h|_p\le H_{\max}$ coming from more than one center. Use all possible center assignments to the vertices in these tests.

The expected number of deleted centers is $O(M^2/p+M^3/p^2+M^4/p^2+M^3 H_{\max}/p^2)=O(M^4/p^2)$. For overlaps the cost is $O(M^2/p)$. If the three or four specified vertices use $j\ge2$ centers with a repeated center, two distinct slot values from that center fix $h$ from a bounded list using their seed offsets. For each of the $O(M^j)$ assignments there are only $O(p)$ compatible center tuples, at probability $O(p^{1-j})$. Four distinct centers cost $O(M^4/p^2)$ by counting all $p(p-1)$ choices of start and step. Three distinct centers on a short triple cost $O(M^3 H_{\max}/p^2)$. Four distinct vertices cannot all use one center. There are boundedly many slot and offset choices in each case, and each configuration removes at most four centers. Markov ensures at most $O(M^4/p^2)$ deletions with probability at least $3/4$. Simultaneously the empirical chirp means at the points $T_i+j$, $-1\le j\le3$ differ from their ambient means by $O(\sqrt{\log p/M})$ uniformly over all $p^2$ vectors and all five shifts, with probability tending to one, by bounded independent summands and a union bound. Fix a realization with both properties.

The surviving $M'=(1-O(M^3/p^2))M$ clusters are disjoint. The set $A$ of all surviving seeds is four-term-progression-free, with $a=3M'/p$. Its actual prescribed $H=\lfloor a^2p/(48\log p)\rfloor$ tends to infinity and is at most $H_{\max}$. Thus all nonzero-weight triples are single clusters. For large $p$, if three distinct slots have values $\{T,T+1,T+2\}$ and $0<|h|_p\le H$, an occupied pair differing by 1 gives an integer relation $jh=\pm1$ with $1\le|j|\le3$, since $3H<p/2$. Hence $h=\pm1$ and the three slots are consecutive. Each cluster contributes exactly four oriented completions, two at each extrapolation, all of weight $f_H(1)$. Thus $m=4M'f_H(1)/p^2$, while $T=(H+1)/p$ and $m/(a^3T)\to\infty$. The probability law of the original missing vertex is exactly the average of the empirical laws of $T_i-1,T_i+3$ over the surviving centers. Deletion changes any chirp mean by $O(M^3/p^2)$ uniformly. Nonzero ambient chirps average to at most $p^{-1/2}$ in magnitude. Hence
$$
 \max_{\alpha\ne0}|v(\alpha)|\ll M^3/p^2+\sqrt{\log p/M}+p^{-1/2}=o(1).
$$
The uniform occupied law is the average on the three surviving seed shifts. Centering subtracts the actual ambient chirp mean, yielding $\max_{\alpha\ne0}|\mathbb E(1_A-a)e_p(\alpha\cdot\Phi)|\ll a[M^3/p^2+\sqrt{\log p/M}]=o(a^{3/2})$, since $M^3/(p^2\sqrt a)=O((\log p)^{-5/2})$. At any fixed positive threshold only the constant remains. Resampling on the partition supplied by these nonconstant large coefficients alone gives the one-cell partition and occupied probability exactly $a$. The example has genuine high mean and exclusion. Its sparse density leaves open the logarithmic-density case.

[Finite entropy, Fourier-tail, factor and planted-tip checks](../../verification/scripts/TIP_SPECTRUM_20261211.py)
