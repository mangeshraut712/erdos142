# A rank-uniform low-mean increment on linear hosts

Let the parent, original tent and off-diagonal completion mean have the definitions in the [linear-host audit](LINEAR_BOX_INCREMENT_20261211.md). Thus the parent is an intersection of $r$ field-linear circular intervals of mass $w=N/p$, the occupied set $A$ has relative density $a$, and $H=\lfloor a^2 N/(48r\log p)\rfloor$. Assume T5 and $\epsilon/(2\log N)\le a\le4/5$, with $\epsilon>0$ fixed and $p$ sufficiently large. Write $l=\log(2/a)$. If $m\le2a^3T/w$, there is an actual subhost $J\subseteq\Omega$ which is a translate of a linear Bohr set and satisfies, with absolute constants,
$$
 |A\cap J|/|J|\ge(1+c)a,\qquad
 \operatorname{rk}J\le r+O(l^8),\qquad
 \log(p/|J|)\le O\big(r[\log(1/w)+\log\log p+l(l+\log(2r))]+l^{10}\big).            \tag{1}
$$
There is also the sharper bound $\log(p/|J|)\le\log(1/\mu)+O(rl(l+\log(2r))+l^{10})$ in terms of the measured tent mass $\mu=\mathbb E F$. The bounds hold for increasing rank. The proof uses the original nonnegative deficit on adjacent pairs, before a single translated window is selected. It establishes a one-step result for this branch. The term $r\log(1/w)$ still matters in successive steps. The [Bloom–Sisask paper](https://arxiv.org/pdf/2302.07211) supplies the inverse theorem for autocorrelations.

## Stability of the original weight

Write $L=H+1$, $f(t)=(1-|t|_p/L)_+$, $F(h)=\prod_i f(\xi_i h)$, and $\mu=\mathbb E F$. For $H\ge8$, $4L<p$ and any $v$ with $\max_i|\xi_i v|_p\le s\le L/8$,
$$
 \mathbb E_h |F(h+v)-F(h)|\le 6rs\mu/L.                                  \tag{2}
$$
Indeed the difference between $f(t+u)$ and $f(t)$ is at most $s/L$, supported on $|t|_p\le L+s$. The indicator of this interval is bounded by twice the sum of the three tents centered at $0,\pm\lfloor3L/4\rfloor$. Every such residue is within $L/2$ of a center. Telescope the product difference, majorizing only its differing factor. For every choice of independent centers $v_i$, the mass of $\prod_i f(\xi_i h+v_i)$ is at most $\mu$. Expanding in Fourier series, the surviving terms have $\sum_i k_i\xi_i=0$ and carry absolute values $\prod_i\widehat f(k_i)\ge0$, whose sum is exactly $\mu$. This proves (2) with no doubling loss.

## Localize the adjacent pair at two radii

Let $I=1_A$ and $P=1_\Omega$. Restoring the diagonal to the four nonnegative triple counts with the remaining host test gives sum $wm+4aw/p\le2a^3w\mu+4aw/p$. On T5, $a^2p\mu\to\infty$ by the [tent mass estimate](TRIANGLE_MOMENT_SELECTION_20261211.md). Choose a triple with restored count at most $0.51a^3w\mu$. Choose adjacent slots in it, call their values $x,y$, put $h=y-x$ and $z=ux+vy$, where $v\in\{-2,-1,2,3\}$, $u=1-v$. Both coefficients have integer magnitude at most 3. Write $q(x,y)$ for the point in the fourth slot.

Draw $x_0$ uniformly in the field and independently draw $h_0$ with probability $F(h_0)/(p\mu)$. Set $y_0=x_0+h_0$, $z_0=ux_0+vy_0$. All three centers have uniform marginal law. Choose a regular Bohr set $B_0$ on the parent frequencies with chordal width between $c_0 a^2 L/(2rp)$ and $c_0 a^2L/(rp)$, for a sufficiently small absolute $c_0>0$. Regular widths in each such dyadic interval exist by Bloom–Sisask Lemma 25. Set $B=uv\cdot B_0$, a scalar image, and let $D=B_\rho$ be regular with $\rho\asymp c_1a/r$, choosing the absolute $c_1>0$ sufficiently small as below. Independently take $s\in B,t\in D$ uniformly and put
$$
 x=x_0+s/u,\qquad y=y_0+t/v,\qquad z=z_0+s+t.
$$
In particular $z=ux+vy$. The coordinate shifts of $x,y,z$ are at most $9c_0a^2 L/r$ in each parent frequency, since $|n|_p/p\le |1-e_p(n)|/4$. For fixed $s,t$ change variables to $x,y$ in the restored count. The new tent on $y-x$ is shifted by $t/v-s/u$. The change of its count before dividing by $\mu$ is bounded by $aw\,\mathbb E|F(\cdot+t/v-s/u)-F|$, since one can retain just the occupied anchor $I(x)$ and integrate in $x$ for every difference. Choose $c_0$ so (2) bounds this error by $0.01a^3w\mu$. Hence
$$
 \mathbb E_{x_0,h_0,s,t} I(x)I(y)I(z)P(q(x,y))\le0.52 a^3 w.              \tag{3}
$$

Let $E$ be the event that $x_0\in\Omega$ is farther than $20L$ from the ends of every non-full defining interval in its corresponding coordinate. Its probability is $w-O(rL/p)$. Any center lies at most $3H$ per coordinate from $x_0$. Every perturbed fourth slot lies within $10L$ per coordinate of $x_0$ for small $c_0$. In particular the fourth host test is one on $E$. Define local occupied colors
$$
 A_1=\{s\in B:x_0+s/u\in A\},\quad A_3=\{s\in B:z_0+s\in A\},\quad
 C=\{t\in D:y_0+t/v\in A\}.
$$
Write their relative densities as $a_1,a_3,b$. Each has expectation $aw$ by its uniform marginal. If $E$ fails and any one of these colors is occupied, some parent coordinate of $x_0$ is within $24L$ of an interval endpoint. For $x_0\in\Omega$ this follows from the definition of $E$. For $x_0\notin\Omega$ an occupied point has displaced it across a violated interval boundary. This event has probability $O(rL/p)=O(a^2w/\log p)$, uniformly under T5. On $E$ all three color domains in the original field are subhosts. If any has density above $(1+\kappa)a$, take that translated Bohr set as child, with its full size.

Fix a small constant $0<\eta\le0.01$ below, and choose $\kappa\ll\eta$. In the other case, for $d\in\{a_1,a_3,b\}$,
$$
 \mathbb E[(a-d)_+1_E]\le \kappa aw+O(rL/p).
$$
Indeed the signed shortfall on $E$ is at most $\mathbb E[d1_{E^c}]$, and the positive surplus there is at most $\kappa aw$. Consequently the event where $E$ holds and all three densities exceed or equal $(1-\eta)a$ has probability at least $0.95w$ for sufficiently large $p$. Restrict (3) to this event, and further require $s+t\in B$, which only lowers its nonnegative integrand. There are centers with all three densities in $[(1-\eta)a,(1+\kappa)a]$ and
$$
 T_*:=\mathbb E_{s\in B,t\in D}1_{A_1}(s)1_C(t)1_{A_3}(s+t)
 \le (0.52/0.95)a^3 .                                                      \tag{4}
$$

## Two different colors on the same large Bohr set

Use normalized Haar measure, with $\mu_S=1_S/(|S|/p)$, $(f\circ g)(t)=\mathbb E_x f(x)g(x+t)$ for real functions, and $\beta=|B|/p$. Exactly
$$
 T_*=a_1a_3 b\,\beta\langle \mu_{A_1}\circ\mu_{A_3},\mu_C\rangle .
$$
By (4) the pairing is at most $0.60/\beta$. Put $f_i=\mu_{A_i}-\mu_B$. On $D$, regularity gives $\|\mu_B(\cdot+t)-\mu_B\|_1\le O(r\rho)$ by enclosing the symmetric difference in the two dilated boundary shells. Thus each mixed reference correlation $\mu_{A_1}\circ\mu_B,\mu_B\circ\mu_{A_3},\mu_B\circ\mu_B$ differs there from its value $1/\beta$ at zero by at most $O(r\rho/(a\beta))$. Choose $c_1$ to make each error at most $0.01/\beta$. Expanding the centered correlation gives
$$
 |\langle f_1\circ f_3,\mu_C\rangle|\ge 0.36/\beta .
$$
For an even $k\ge \log(2/b)$ with $k=O(l)$, Hölder on $D$ gives $\|f_1\circ f_3\|_{L^k(\mu_D)}\ge b^{1/k}0.36/\beta\ge 0.36/(e\beta)$.

Select successive regular shrinks $D_1=D_{\rho_1},D_2=(D_1)_{\rho_2}$, each $\rho_i\asymp c_2/r$, where $c_2$ is an absolute small constant. Let $\nu=(\mu_{D_1}\circ\mu_{D_1})*(\mu_{D_2}\circ\mu_{D_2})$, meaning the convolution of the two autocorrelations. The mixed version of the moment comparison is
$$
 \|f_1\circ f_3\|_{L^k(\mu_D)}
 \le 2^{1/k}\big(\|f_1\circ f_1\|_{L^k(\nu)}
                  \|f_3\circ f_3\|_{L^k(\nu)}\big)^{1/2}.                \tag{5}
$$
To check it, let $D^+=D_{1+4\rho_1}$. It has size at most $2|D|$ by regularity and $D-\operatorname{supp}\nu\subset D^+$, so $\mu_D\le2\mu_{D^+}*\nu$ pointwise. The even moment under any translate of $\nu$ is bounded by expanding in $k$ frequencies, then taking absolute values and applying Cauchy–Schwarz with weights $\widehat\nu(\gamma_1+\cdots+\gamma_k)\ge0$. The squared products on its two sides are $\prod_i|\widehat f_j(\gamma_i)|^2$ for $j=1,3$. Their weighted sums are precisely the two $k$-th autocorrelation moments under $\nu$, with no translate. Integrate over the translating variable and take roots. This is the two-color form of the argument in Bloom–Sisask Proposition 19.

For one of $i=1,3$, (5) gives $\|f_i\circ f_i\|_{L^k(\nu)}\ge0.04/\beta$. Shrink the absolute $c_1,c_2$ sufficiently that the support of $\nu$ lies in $B_{c(0.04)a_i/r}$, as required by Bloom–Sisask Proposition 18. That proposition gives a moment $k'=O(k)$ with $\|\mu_{A_i}\circ\mu_{A_i}\|_{L^{k'}(\nu)}\ge (1+0.01)/\beta$. Raise $k'$ to the next integer if needed. Proposition 15 with its dilation integer equal to 1, base host $B$ and two small Bohr sets $D_1,D_2$, gives a regular $J_0\subseteq D_2$, of rank $\le r+O(l^8)$ and size
$$
 |J_0|\ge |D_2|\exp[-O(rl(l+\log(2r))+l^{10})],
$$
and a translate of $J_0$ with $A_i$-density at least $(1+g)a_i$ for an absolute $g>0$. These propositions are applied to a single autocorrelation with the same colored set on both sides. They supply constants independent of the original rank. [Bloom and Sisask, Propositions 15 and 18–20](https://arxiv.org/pdf/2302.07211)

Choose $\eta\le g/[2(1+g)]$, in addition to its earlier bound. This choice follows from the fixed $0.04$ threshold, which works for all $\eta\le0.01$. Return the translate in its color coordinates, namely via $s\mapsto x_0+s/u$ for $i=1$ or $s\mapsto z_0+s$ for $i=3$. The image $J$ has density at least $(1+g/2)a$. It meets the corresponding color section. Every point of $J$ differs from that point by an element of the image of $J_0-J_0\subseteq D_2-D_2\subseteq B-B$. In each parent coordinate the difference is therefore smaller than $L$ for our choice of $c_0$. The color section itself lies within $4L$ of $x_0$, so $E$ places the whole translate inside $\Omega$. The earlier cap alternatives have gain $\kappa$ and are full translates of $B/u,B,D/v$, each at least as large as $D_2$.

Finally the scalar preimage of $D_2$ on the original frequencies has chordal width $\gg a^3L/(r^4p)$. Partition the unit circle for each frequency into $O(1/\text{width})$ intervals so differences within one cell are in the Bohr set. Pigeonholing a largest joint cell and translating off one point gives $|D_2|/p\ge(ca^3L/(r^4p))^r$. Since $L>a^2wp/(48r\log p)$, this proves (1). For the sharper form restrict the partition to the coordinate cube $[-H,H]^r$, containing the support of $F$. Divide each coordinate into intervals of integer diameter at most $ca^3L/r^4$, small enough for differences to lie in the scalar preimage of $D_2$. This cutoff tends to infinity uniformly under T5. There are at most $(Cr^4/a^3)^r$ joint cells. The support has at least $p\mu$ points, and subtracting one member of the largest cell maps the whole cell injectively into that preimage. Thus $|D_2|\ge p\mu\,(ca^3/r^4)^r$. Constants in the gain can be taken as $\min(\kappa,g/2)$.

[Finite checks of the weight, localization and mixed moments](../../verification/scripts/LOCAL_INVERSE_NESTED_20261211.py)
