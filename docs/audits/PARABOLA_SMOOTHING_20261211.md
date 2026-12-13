# A density increment by smoothing the negatively aligned quadratic phases

11 December 2026. A positive convolution on the two-dimensional field controls all curvatures at once. When it preserves enough of the negative cubic mass, it produces a multiplicative density increment on an actual mixed subhost. The conclusion does not require one individually large coefficient or an upper bound on the number of triangles touching a frequency.

## The finite certificate

Write $\Phi(x)=(x^2,x)$, $P=1_\Omega$, $u=1_A-aP$, $w=|\Omega|/p$, $U=\mathbb E_p u^2=wa(1-a)$ and $\sigma=p^{-1/2}$. Let $Y(u)$ denote the sum of the four signed cubic terms for the original tent with the fourth host indicator removed, and let $\mu$ be its persistent mass. Assume $Y(u)\le-D$ for $D=a^3w\mu$. The [boundary and cubic argument](CUBIC_SELECTION_20261211.md) gives this on the reachable low-mean branch unless a boundary sliver already gives a density increment.

Take a nonempty centered Bohr set $V\subset G=\mathbb F_p^2$ defined by $d$ linear circular interval conditions. Write $\beta=|V|/p^2$, $K=(1_V/\beta)*(1_{-V}/\beta)$, with convolution and Fourier coefficients normalized by the uniform measure on $G$. Thus $K\ge0$, $\mathbb E_G K=1$, $0\le\widehat K(\alpha)=|\mathbb E_V e_p(-\alpha\cdot s)|^2\le1$, and $\sum_\alpha\widehat K(\alpha)=K(0)=1/\beta$. For every negative ordered cubic product $Z=Q(\alpha_1)Q(\alpha_2)Q(\alpha_3)$ in the original signed expansion, use its original nonnegative weight $\lambda$ (the expansion sums over the four slot triples, tent modes and their frequency lines). Define
$$
 L_K=\sum \lambda\,(-\operatorname{Re}Z)_+
                  [1-\widehat K(\alpha_1)\widehat K(\alpha_2)\widehat K(\alpha_3)] .
$$
Put $g=\sigma/\beta$, $e=\min\{2aw g,\ \sigma\sqrt{(1+g)U/\beta}\}$, and $\kappa=1/1000$. The following explicit conditions suffice:
$$
 \begin{aligned}
 &g\le1,\quad L_K+12e(1+g)^2U\le D/2,\\
 &16a^2\big[(6\kappa aw+e)(\mu+\sigma)+2a/p\big]<D/2.           \tag{1}
 \end{aligned}
$$
There is a child $C\subseteq\Omega$ obtained by adding at most $d$ quadratic or linear interval conditions, satisfying simultaneously
$$
 \frac{|A\cap C|}{|C|}>(1+\kappa)a,\qquad
 \frac{|C|}{|\Omega|}>\kappa a\beta.                                    \tag{2}
$$
For $\beta\ge p^{-1/2}$ the last inequality of (1) holds eventually throughout T5 at fixed $\epsilon$ and the stated density floor. Indeed $w\ge p^{-1/100}$ and $\mu\ge p^{-1/25-o_\epsilon(1)}$ as shown in the [list-size estimate](TRIANGLE_MOMENT_SELECTION_20261211.md). In particular $\sigma/\mu$ and $1/(pw\mu)$ tend to zero. Here $g\le1$ and $e\le\sqrt{2U}p^{-1/4}$, hence $e=o(aw)$ and $12e(1+g)^2 U=o(D)$ uniformly. Thus $L_K\le D/4$ suffices. A child satisfying (2) can be used in the iteration when its extra rank and size costs fit the ledger.

## Fourier control and the physical increment

Define
$$
 (Sf)(x)=\mathbb E_{y\in\mathbb F_p}f(y)K(\Phi(x)-\Phi(y)),\qquad v=Su .
$$
Each row sum of this nonnegative symmetric operator lies in $[1-g,1+g]$. Indeed the constant Fourier mode of $K$ contributes 1. All the other complete chirp averages have magnitude at most $\sigma$, and the absolute sum of the coefficients is $1/\beta$. The column sums have the same bounds. Cauchy–Schwarz in each row and the column-sum bound give $\|Sf\|_2\le(1+g)\|f\|_2$. Also $0\le SP\le1+g$, $\mathbb E SP\le(1+g)w$, and the total squared norm of the smoothed field is at most $(1+g)^2U$.

For $Q_f(\alpha)=\mathbb E_x f(x)e_p(-\alpha\cdot\Phi(x))$ the expansion on $G$ gives
$$
 |Q_v(\alpha)-\widehat K(\alpha)Q_u(\alpha)|\le e
$$
uniformly, since each term at a different frequency has a complete cross-chirp average of size at most $\sigma$, and $|Q_u|\le2aw$. For the second bound, $\sum_\eta\widehat K(\eta)|Q_u(\eta)|^2=\langle u,Su\rangle\le(1+g)U$. Weighted Cauchy–Schwarz gives $\sigma\sum_\eta\widehat K(\eta)|Q_u(\eta)|\le\sigma\sqrt{(1+g)U/\beta}$. In particular $|\mathbb E v|\le e$ since $Q_u(0)=0$. Let $Y_K$ be obtained by multiplying the three factors in each cubic Fourier product by their respective $\widehat K$. Positive real products decrease and negative ones have total upward change at most $L_K$. Hence $Y_K\le Y(u)+L_K$. In the difference between $Y(v)$ and $Y_K$, expand the product difference into three terms, bounding the differing factor by $e$. In a single tent mode and triple, the other two factors are evaluated along fixed-curvature lines, bijectively in the linear frequency. Their squared sums are at most $(1+g)^2U$ and $U$ respectively for coefficients of $v$ and attenuated coefficients of $u$, by Parseval. Cauchy–Schwarz and the total tent weight one give
$$
 |Y(v)-Y_K|\le12e(1+g)^2U .
$$
It follows that $Y(v)\le-D/2$.

Suppose $v(x)\le\kappa a[(SP)(x)+w]$ everywhere. Positivity gives $v\ge-aSP$, so $\|v\|_\infty\le2a$. Also
$$
 \mathbb E |v|=2\mathbb E v_+-\mathbb E v
 \le 2\kappa a[(1+g)w+w]+e\le6\kappa aw+e .
$$
For the original tent, its anchored weight at slot $i$ is at most $\mu+\sigma+R_i(x)$ with $R_i\ge0$ and $\mathbb E R_i\le1/p$. Bounding two of the three factors by their maximum gives
$$
 |Y(v)|\le16a^2\big[(\mu+\sigma)(6\kappa aw+e)+2a/p\big].
$$
This contradicts (1). [Original anchored estimate (M6)](MIXED_QUADRATIC_TERMINAL_20261016.md)

Choose $x$ with $v(x)>\kappa a[(SP)(x)+w]$. Since $K(z)=\beta^{-1}\mathbb E_{t\in V}1_V(t+z)$, averaging over $t$ gives one translate of $V$ whose preimage under $\Phi$ intersects $\Omega$ in a cell $C$ satisfying
$$
 \mathbb E_p (1_A-(1+\kappa)aP)1_C>\kappa aw\beta.
$$
Each translated defining interval pulls back to one allowed polynomial interval. Dividing by $|C|/p$ proves the density gain, and bounding the integrand above by $1_C$ supplies the mass bound on the same cell. The added $w$ in the pointwise threshold ensures that this mass cannot disappear during selection.

For a purely linear tent, taking $V$ to depend only on the second coordinate gives ordinary convolution on $\mathbb F_p$. Its row sums are one and every cubic frequency has curvature zero, so the alias error on all participating frequencies vanishes for any $\beta$. In (1) one may use $g=e=0$ in this case. The child mass in (2) still depends on $\beta$.

## A sufficient arithmetic condition for the smoothing

Let $M_-$ be the total negative real mass before attenuation. Suppose a collection of negative triples accounts for all except at most $D/8$ of that mass. Assume every frequency in this collection is an integer combination of $d$ specified vectors with sum of absolute coefficients at most $B\ge1$. Choose $V$ by requiring each of these $d$ phases to be within $\eta$ turns of zero, where
$$
 0<\eta\le \min\{1/4,\sqrt{D/(24M_-)}/(2\pi B)\}.
$$
For a captured frequency, $1-\widehat K(\alpha)\le(2\pi B\eta)^2$, by $1-|z|^2\le2(1-\operatorname{Re}z)$ for a mean of unit phases. The three-factor loss is at most three times this value. Consequently $L_K\le D/4$. Put $J=\lceil1/\eta\rceil$. The $d$ phase coordinates partition $G$ into at most $J^d$ grid cells. The differences from a single point in a largest cell all belong to $V$, giving $\beta\ge J^{-d}$. This certificate is useful even when the individual spectrum is large and has many additive relations. In particular, bounded $d$, polynomial $B$ in $1/a$ and polynomial $M_-/D$ in $1/a$ give an increment of order $a$ at a cost of $O(\log(2/a))$ in log host size and bounded additional rank. Each such step is inexpensive in the logarithmic-density iteration.

The remaining question is whether every difficult progression-free host either has a sufficiently large phase or admits an inexpensive set $V$ preserving this much signed deficit. The proof permits checking $L_K$ directly even if the integer-combination condition fails. A cutoff or triangle count by itself does not establish the required preservation. [Numerical and exact smoothing checks](../../verification/scripts/verify_parabola_smoothing_20261211.py)
