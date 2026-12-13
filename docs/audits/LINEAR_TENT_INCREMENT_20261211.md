# A density increment from a low completion mean on linear interval hosts

11 December 2026. The original tent can be removed exactly on each signed triple by averaging translations of a short interval. A three-term almost-periodicity theorem on an auxiliary cyclic group then produces a density increment on an actual linear interval intersection in the original field.

Let $p$ be prime and $\Omega$ a single linear interval of size $N=wp$ in $\mathbb F_p$, including the whole field with its rank-one presentation. Let $A\subseteq\Omega$ have relative density $\epsilon/(2\log N)\le a\le4/5$ for fixed $\epsilon>0$. Assume (T5) for the host. Write $H=\lfloor a^2N/(48\log p)\rfloor$, $F(h)=(1-|h|/(H+1))_+$ in the linear generator coordinate, and $\mu=(H+1)/p$. Let $T$ and $m$ be the original weighted four-host count and off-diagonal completion mean. For every sufficiently large such prime, if $m\le2a^3T/w$, there is a subhost $C\subseteq\Omega$ of intersected linear intervals satisfying, with an absolute $c>0$ and $l=\log(2/a)$,

$$\frac{|A\cap C|}{|C|}\ge(1+c)a,\qquad
\operatorname{rank}(C)\le O(l^8),\qquad
\log\frac{N}{|C|}\le O(l^{10}+\log\log p). \tag{1}$$

The conclusion uses the three-term estimates of Bloom and Sisask. Section 5 extends this to growing rank when the lifted multipliers satisfy (5). The input can contain four-term progressions. For rank-one hosts with $\log(1/w)=o(\sqrt{\log p})$, the child satisfies both rank and log inverse mass $o(\sqrt{\log p})$, and hence (T5). At an arbitrary T5 host near its budget limit (1) still gives the size and rank costs, but the increased rank can exceed the remaining budget. The child can have several generators, so (1) alone does not iterate on the whole linear-host class. [Host domain and ledger](DIRECT_INCREMENT_TRADEOFF_20261016.md) · [Original weighted quantities](LOW_MEAN_MOMENT_CONE_20261023.md)

## 1. The signed deficit at the original radius

Make an affine change of coordinates so $\Omega=[0,N)$ cyclically. Put $P=1_\Omega$, $B=1_A$, $u=B-aP$. Early exit is possible if any translated window $W$ of length $2(H+1)$ or $3(H+1)$ contains more than $(1+\kappa)a|W|$ occupied points, where $\kappa>0$ is a small absolute constant fixed below. Then $C=W\cap\Omega$ has that relative density gain and retains at least $a|W|$ points of the host, meeting (1). Assume from now on that every such window obeys this density cap. Under T5 one has $N\ge p^{0.99}$, so $H\to\infty$, $a^2H\to\infty$, and $H/N\le a^2/(48\log p)$ uniformly at the stated floor.

For each choice $S$ of three of the slots $\{0,1,2,3\}$ let $Y_S=\mathbb E_{x,h}F(h)\prod_{i\in S}u(x+ih)$. Then for large $p$,

$$\sum_S Y_S\le -a^3w\mu. \tag{2}$$

Here are the boundary details. The part of $\Omega$ within $3H$ of either end contains $O(H)$ points and $O(aH)$ occupied points by the window cap. On the full field the boundary is empty. If a slot in $\Omega$ has a neighbor outside $\Omega$ at step $|h|\le H$, that slot lies in the boundary. The anchored $h$-average of $F$ is exactly $\mu$ at every $x$. Removing the fourth host indicator in the sum of the four three-occupied counts thus costs at most $O(\mu aH/p)$, by bounding at any one occupied slot. Restoring $h=0$ adds $4aw/p$. Since $T\le w\mu$, the sum of the four resulting triple counts is at most $2a^3w\mu+4aw/p+O(\mu aH/p)=(2+o(1))a^3w\mu$.

Expand each triple using $B=aP+u$. Its constant term is $a^3(w\mu+O(\mu H/p))$, by keeping any one of the three host slots. For a term with one or two $u$ factors, dropping the remaining host factors costs at most $O(\mu aH/p)$ before the powers of $a$, because the boundary sum of $|u|$ is $O(aH)$. The unrestricted linear terms vanish. For each pair of distinct slots the unrestricted pair count is nonnegative: averaging in $x$ gives $\sum_t |\widehat u(t)|^2\widehat F((i-j)t)$, and the tent is the normalized autocorrelation of an interval. This proves (2) including the diagonal error, which after division by $a^3w\mu$ is $4/[a^2(H+1)]$.

## 2. Exact window localization and selection of an interval

One triple $S$ has $-Y_S\ge a^3w\mu/4$. Write $D=\max S-\min S\in\{2,3\}$, $L=D(H+1)$, and let $W_y=y+[0,L)$ modulo $p$. For each $x,h$ the exact probability of all selected slots lying in a uniform window is

$$\Pr_y[x+ih\in W_y\ \forall i\in S]=\frac Lp F(h). \tag{3}$$

Indeed all such triples include adjacent slots. If a window contains them, the centered lift of $h$ has magnitude below $L$. Since $6L<p$ for large $p$, all differences to the other slots agree with their ordinary integer lifts within the window. The number of window starts containing the triple is therefore $(L-D|h|)_+$. The same argument will preserve this triple under a change of cyclic modulus larger than $6L$.

Let $V_y=L^{-2}\sum_{x,h}\prod_{i\in S}(u1_{W_y})(x+ih)$. Formula (3) gives $\mathbb E_y(-V_y)\ge a^3w/(4D)\ge a^3w/12$. For every window, $-V_y\le13a^3$. Indeed a negative product must involve either three negative factors of magnitude at most $a$, or two positive factors bounded by occupied indicators and one factor of magnitude at most $a$. A pair of distinct slots determines $x,h$ uniquely; at most $L^2$ triples fit the window, and for each chosen occupied pair the count is at most $(2aL)^2$ by the cap.

For any fixed sufficiently small $\eta>0$ one can find an interior window $W\subseteq\Omega$ satisfying

$$ |a_W-a|\le\eta a,\qquad -V_W\ge a^3/24,\qquad a_W=|A\cap W|/L. \tag{4}$$

At most $2L$ windows meet $\Omega$ without being contained in it. The average over all starts of $a_W$ is $aw$, with $a_W\le(1+\kappa)a$. Interior starts where $a_W<(1-\eta)a$ have probability at most $(4L/p+\kappa w)/\eta$: the total deficit of $a_W$ from $a$ on the interior is at most $4aL/p$, and the total surplus is at most $\kappa aw$. Choose $\kappa\ll\eta$ so $13\kappa/\eta<1/100$, and take $p$ large. Since $L/(pw)\to0$, these discarded windows together contribute less than $a^3w/24$ to the negative average. Windows disjoint from $\Omega$ contribute zero and the remaining starts have probability at most $w$. This proves (4).

## 3. A cyclic three-linear-form increment

The following consequence of Bloom–Sisask applies in any prime-order group $G$ of order greater than 3. Suppose an indicator $X$ has mean $b>0$, $v=X-b$, and for one of the slot triples

$$|\mathbb E_{x,h\in G}\prod_{i\in S}v(x+ih)|\ge c_0 b^3$$

for fixed $c_0>0$. Then some translate $J$ of a regular Bohr set has $\mathbb E_J X\ge(1+c_1)b$, rank $R=O_{c_0}(\log^8(2/b))$, and mass $|J|/|G|\ge\exp(-O_{c_0}(\log^{10}(2/b)))$. Here $c_1>0$ depends only on $c_0$.

To verify the deduction, write the triple as a nonzero-coefficient equation on its coordinates. After invertible dilations its centered count is the pairing of the convolution of two dilates of $v$ with a third dilate. For even $k\asymp\log(2/b)$, Hölder and $\|v\|_{k/(k-1)}=O(b)$ give convolution $L^k$ norm $\gg_{c_0}b^2$. For real functions $g,h$, $\|g*h\|_k\le(\|g\circ g\|_k\|h\circ h\|_k)^{1/2}$, where $\circ$ is normalized correlation. Indeed expand the even moment using $k$ independent integration variables in the convolution, translate them all by the first variable, and use Cauchy–Schwarz on the remaining $k-1$ differences. The two square integrals produced are exactly $\|g\circ g\|_k^k$ and $\|h\circ h\|_k^k$. Dilations preserve the autocorrelation norm, so $\|v\circ v\|_k\gg_{c_0}b^2$. By Lemma 7 of Bloom–Sisask on Haar measure, with $f=(v\circ v)/b^2$ of nonnegative spectrum, one gets $\|X\circ X/b^2\|_{k'}\ge1+\theta$ for $k'=O_{c_0}(k)$ and $\theta\gg_{c_0}1$. Here $1+f=X\circ X/b^2$. Proposition 15 with its three input Bohr sets all $G$ (presented by the trivial character), original rank 1, and dilation 1 now gives the stated regular Bohr set. Its rank cost is $O(\log^4(2/b)(k')^4)$, and its log size loss is $O(k'\log(2/b)+\log^5(2/b)(k')^5)$. Rounding $k'$ up to an integer only increases the norm. [Bloom and Sisask, Lemma 7 and Proposition 15](https://arxiv.org/pdf/2302.07211)

## 4. Padding the window and transferring the increment back

Translate $W$ to $[0,L)$ and take a prime $8L<q<16L$. On $\mathbb Z/q\mathbb Z$, set $X=1_A$ on $W$ and use independent Bernoulli bits of mean $a$ on the complement. Write $v_0=(1_A-a)1_W$. By (3)'s lift argument and (4), the full $q$-normalized triple of $v_0$ is at most $-a^3/(24\cdot16^2)$. For the random $X-a$, the expectation differs by at most $2/q$, since all indices are distinct for $h\ne0$. Changing a single bit affects at most $3q$ products, by at most 3 per product (including the coincident slots), and therefore changes the normalized statistic by at most $9/q$. The bounded-differences inequality gives error less than $a^3/30000$ with probability tending to one. Also $b=\mathbb E_G X$ differs from $a$ by at most $2\eta a$ with probability tending to one by (4) and Hoeffding. Centering at $b$ subtracts exactly $(b-a)^3$ from the triple of $X-a$, by pairwise independence of distinct slots under uniform $x,h$. Thus for $\eta$ sufficiently small, §3 applies with an absolute $c_0$, for instance $10^{-5}$. Choose $\eta$ smaller still in terms of the resulting $c_1$; both are absolute. These choices precede the choice of $\kappa$ in §2.

We can arrange simultaneously that on every translate $J$ meeting §3's rank and size bounds, the centered fill outside $W$ has sum of magnitude at most $\eta a|J|$. There are $q^{O(R+1)}$ possible translated Bohr sets of rank at most $R$ (specify the frequencies, one of finitely many width cutoffs, and the translate). Hoeffding gives failure probability at most $2\exp(-c\eta^2a^2|J|)$ for each. Here $q\asymp L\gg a^2 N/\log p\ge p^{0.98}$ for all sufficiently large $p$, $l=O_\epsilon(\log\log p)$, and $\beta=\exp(-O(l^{10}))=p^{-o(1)}$. Thus $a^2\beta q\gg (R+1)\log q$ and $a^6 q\to\infty$. Use the lower size bound $\beta q$ and upper rank bound $R$ uniformly over $b\in[(1-2\eta)a,(1+2\eta)a]$. Some realization has all three properties. The fill is only an existence device. Equivalently, choose the first bit string satisfying the three conditions after fixing an order of the positions and Bohr sets. Its increment on $J$ yields

$$\sum_{n\in W\cap J}(1_A(n)-a)\ge c_2 a |J|$$

for an absolute $c_2>0$. The auxiliary fill has now been eliminated.

Write $J$ using conditions $|1-e(\xi_i n/q+\theta_i)|\le\nu$ in the lifted coordinate. Let $d$ be its rank. There is at least one nontrivial frequency since the mean on all of $G$ cannot exceed $b$. Thus $|J|\le 1+q\nu/2$ by comparing to the preimage of one chordal arc, and $\nu\ge\beta$ for large $q$. Set $\zeta=c_2a/(1000d)$, reducing $c_2$ if necessary. Regularity gives $|J\setminus J_{1-\zeta}|\le 100d\zeta |J|$, with the same translate used for both widths. Replace each $\xi_i/q$ by a nearest multiple of $1/p$. Split $W$ into $K=O(1+Ld/(pa\nu))$ consecutive charts of lengths at most $\zeta\nu p/(4\pi)$, enlarging the implied constant for integer rounding. This length bound tends to infinity. Correct each phase's constant to agree at the first point of its chart. The chordal error on that chart is at most $\zeta\nu/2$. Using cutoff $(1-\zeta/2)\nu$ for these field phases, the union of the selected cells inside the charts lies between $J_{1-\zeta}\cap W$ and $J\cap W$. Each cell is described by one chart constraint and at most $d$ field-linear circular interval constraints, together with the original host. The union retains discrepancy at least $c_2a|J|/2$ since $|1_A-a|\le1$. Its total mass in points is at most $|J|$. Cells of discrepancy less than $c_2a/4$ times their size contribute at most $c_2a |J|/4$, so some remaining cell has discrepancy at least $c_2 a|J|/(4K)$ and density increase at least $c_2a/4$.

This gives $|C|\gg a\beta q/K$ and $\log K=O(l^{10})$ because $L\le p$, $d=O(l^8)$ and $\nu\ge\beta$. Together with $N/q\ll \log p/a^2$ this proves (1). The rank-one parent gives room in the original iteration budget when it is reachable. A result on all ranks would still require control of the later hosts and of the complementary completion branch.

## 5. Higher rank when the multipliers do not wrap on the original tent

Normalize one linear generator to $q_1=1$ by a field dilation, and let the other generators have nonzero centered integer representatives $q_i$. Write $r$ for their number including $q_1$, $Q=\max_i|q_i|$, $\sigma=\sum_i |q_i|$, $N=|\Omega|$, and now use the **original rank-$r$ radius** $H=\lfloor a^2N/(48r\log p)\rfloor$. Assume the same density floor, upper bound $a\le4/5$, and (T5), and suppose

$$QH\le(p-1)/2. \tag{5}$$

Then whenever $m\le2a^3 T/w$ there exists an actual subhost with

$$a_C\ge(1+c)a,\qquad \operatorname{rank}(C)=O(l^8),\qquad
\log(N/|C|)=O\big(l^{10}+\log(2rQ)+\log\log p\big). \tag{6}$$

The constants in the gain and the two costs are absolute, uniformly over presentations satisfying (5) for all sufficiently large $p$ at the fixed density floor. In particular this covers bounded $r,Q$, and permits both to grow. The $Q$ in (6) measures the simultaneous integer lifts of the multipliers in this coordinate. T5 alone does not imply (5).

**A positive mixture at the prescribed scale.** The identity generator restricts nonzero tent weight to $|h|\le H$. On that interval (5) prevents wraparound in all the multipliers. Thus the original product weight is $F(h)=G(|h|)$, where

$$G(t)=\prod_i (1-|q_i|t/(H+1))_+,\qquad K=\lfloor H/Q\rfloor.$$

It vanishes on integer distances greater than $K$. The function is nonincreasing and convex: before the first zero, every term of the second derivative is a product of two negative slopes and the remaining nonnegative factors; at the first zero the derivative can only increase to zero. Discrete second differences are therefore nonnegative. With $f_R(h)=(1-|h|/(R+1))_+$, put

$$\lambda_R=(R+1)(G(R)-2G(R+1)+G(R+2)),\quad 0\le R\le K.$$

Summation by parts, or two successive telescoping sums, gives $F=\sum_R\lambda_R f_R$, $\sum_R\lambda_R=F(0)=1$. The mass is $\mu=\mathbb E_h F(h)=\sum_R\lambda_R(R+1)/p$. In particular $p\mu\ge H/(4\sigma)$: for $0\le h\le\lfloor(H+1)/(2\sigma)\rfloor$, the product is at least $1-\sigma h/(H+1)\ge1/2$. T5 gives $N\ge p^{0.99}$, $r\le\log p$, and the floor gives $H\ge p^{0.98}$ for large $p$. Then $Q\le p^{0.02}$ by (5), $K\to\infty$, and $a^2p\mu\to\infty$ uniformly. Keeping the mixture exact avoids a multiplicative loss depending on rank.

**Boundary and early increments.** In the normalized coordinate the host is a union of $J\le\sigma$ circular intervals, counting the full field as one. The indicator of one constraint can change on at most $2|q_i|$ adjacent edges because its value-coordinate interval differs from its translate by $q_i$ on at most that many residues. The intersection can change only on the union of these edges. Crucially,

$$J K\le (rQ)(H/Q)=rH\le a^2N/(48\log p). \tag{7}$$

Use a window cap $(1+\kappa)a|W|$ on the occupied count, with the same small absolute $\kappa$ as in §2 (decreased by an absolute factor where needed). Test windows of length $K+1$ and windows of lengths $2(R+1),3(R+1)$ whenever $\lambda_R>0$ and $R+1\ge a^2p\mu/32$. Every tested window has length $\gg a^2H/\sigma$: the mixture lengths obey this from the lower bound on $\mu$, and $K+1>H/Q$. If the cap fails, $W\cap\Omega$ splits into at most $J+1$ intervals. Components of density below $(1+\kappa/2)a$ contain at most $(1+\kappa/2)a|W|$ points of $A$ in total. One of the remaining components has at least $\kappa a|W|/(2(J+1))$ occupied points, and hence at least that length. It is a rank-one child contained in $\Omega$, and $H\gg a^2N/(r\log p)$ gives the log size cost in (6).

Otherwise the width-$3K$ boundary has size $O(JK)$ and contains $O(aJK)$ occupied vertices by covering it with $O(J)$ tested windows of length $K+1$. The calculation in §1 now holds with $F$, its true mass $\mu$, and $JK$ in place of the boundary length $H$. The unrestricted pair term is nonnegative because each $f_R$ is positive definite and the mixture is positive. The error in discarding the fourth host indicator is $O(\mu aJK/p)$, which is $o(a^3 w\mu)$ by (7). The restored diagonal is also $o(a^3 w\mu)$ since $a^2p\mu\to\infty$. It follows that $-\sum_S Y_S\ge a^3w\mu$.

**Choice of radius and return to the original field.** Write $Y_{S,R}$ for the signed statistic with $f_R$ instead of $F$. Since $|u|\le1$ and $\mathbb E|u|\le2aw$, one has $|Y_{S,R}|\le2aw(R+1)/p$. Removing the mixture terms with $R+1<a^2p\mu/32$ costs at most $a^3w\mu/4$ over the four placements, using $\sum\lambda_R=1$. Comparison with $\sum_{R,S}\lambda_R (R+1)/p=4\mu$ now gives a surviving scale and a triple with

$$-Y_{S,R}\ge \tfrac18 a^3w(R+1)/p.$$

Use $L=D(R+1)$ in (3). Then $\mathbb E_y(-V_y)\ge a^3w/24$. At most $2JL$ windows are partial; $JL/N=O(JK/N)=o(1)$ by (7). Their contribution and that of the interior windows of density below $(1-\eta)a$ can be discarded as in (4): the deficit of mean density integrated over interior starts is at most $4aJL/p$, and the positive surplus at most $\kappa aw$. The negative cubic bound $-V_y\le13a^3$ is unchanged. This yields an interior window with $|a_W-a|\le\eta a$ and $-V_W\ge a^3/48$. This absolute constant still gives $c_0=10^{-5}$ in §4 after padding. Its margin before padding is at least $1/(48\cdot16^2)$ times $a^3$.

Since $L\gg a^2H/\sigma$, the auxiliary modulus remains at least $p^{0.94}$ for sufficiently large $p$, and $N/L\ll r\sigma\log p/a^4$. The concentration, Bohr set extraction, and chart rounding in §§3–4 apply unchanged. The chart lies in the interior window $W\subseteq\Omega$, so a presentation of the selected child needs only its single chart interval and the new Bohr inequalities. The parent's old $r$ constraints need not be charged. These estimates give (6). Under (5), $\log Q\le\log(1/w)+O(\log(2r)+l+\log\log p)$, so a reachable parent with $r,\log(1/w)=o(\sqrt{\log p})$ again has a reachable child. For $Q$ at most a fixed power of $\log p$, (6) already has the same order of log size cost as (1). Subsequent increments require estimates on their own generators.

## Reproduction

Run `python3 verification/scripts/verify_linear_tent_increment_20261211.py`. It checks 1,344 window multiplicities, 16 original-radius signed count identities, 1,344 transports between cyclic moduli, 64 padding and recentering cases, and 300 convolution moment comparisons with exact arithmetic. For the higher-rank extension it checks 762 exact product-tent values, 40 component-window bounds, and 64 signed mixture identities. It also checks 345 chordal comparisons in the rounded charts using a tolerance of $10^{-10}$. The asymptotic density increment uses the published almost-periodicity theorem and the arguments above. [Verifier](../../verification/scripts/verify_linear_tent_increment_20261211.py)
