# Erdős #142 · Solution and proof status

**29 December 2026 · Open.** No complete asymptotic formula has been established here. This file collects the claims that can currently be defended and the precise steps still missing.

[Research plan](RESEARCH_PLAN.md) · [Full proofs and evidence](ERDOS_142.md) · [Combined cover checks](../erdos142-combined-259/README.md) · [Column checks](../erdos142-columns-259/checks.log) · [Odd heights](../erdos142-odd-2026-12-27/checks.log) · [Pair cover checks](../erdos142-paircover-2026-12-27/checks.log) · [December 26 log](../erdos142-occupancy-2026-12-26/v23.log)

### A five-thirds bound for pair covers

For the residual families defined in the next section, the pair-only estimate improves to
$$
v(F)\le p(F)\le (5/3+o(1))v(F).
$$
Here $p$ counts pairs needed to cover every triple by containment and $v$ counts a largest collection of triples sharing no pair. For globally rational progressions the error is zero.

**Proof.** Form the graph $G$ on distinct triples with adjacency for sharing a pair. Thus $v(F)=\alpha(G)$, its independence number. Scale the rational labels to integers. Color a row with center $m$ and positive step $d$ by
$$
\lfloor m/3^{v_3(d)}\rfloor\pmod 3,
$$
where $v_3$ denotes the exponent of three. Rows through $a<b$ have possible centers $a,b,(a+b)/2$. Their steps have the same exponent as $b-a$. After division by this power of three the centers differ by integers prime to three, so their floors are distinct modulo three. Hence $G$ is three-colorable.

Every triangle shares a common pair. Otherwise its three rows are three distinct triples on four sites, since the third row must meet the first two in different pairs. Normalize the first row to $0,1,2$. The possible fourth sites completing its three pairs $01,12,02$ are respectively $\{-1,1/2\},\{3/2,3\},\{-2,4\}$, which are disjoint.

Remove a maximal collection of $t$ vertex-disjoint triangles, paying one pair each. The remaining graph $H$ is triangle-free with $r$ vertices. A maximum matching of size $q$ saves one payment per matched edge, giving $p(F)\le t+r-q$. By the [Tutte–Berge formula](https://courses.grainger.illinois.edu/cs598csc/sp2010/Lectures/Lecture7.pdf), some $S\subseteq V(H)$ satisfies
$$
r-q=\sum_{C\text{ component of }H-S}\lceil |C|/2\rceil.
$$
For each such component of order $n$,
$$
\lceil n/2\rceil\le n/3+2\alpha(C)/3.
$$
Indeed this requires $\alpha(C)\ge n/4$ for even orders and $(n+3)/4$ for odd orders. Three-colorability suffices by rounding up $n/3$ except at $n=3$, where triangle-freeness gives two independent vertices. Independent sets from distinct components combine. Thus
$$
p(F)\le t+r/3+2\alpha(G)/3\le 5\alpha(G)/3,
$$
using $3t+r\le3\alpha(G)$. This proves the global case.

In the local transfer below, pay for the removed rows as before and use maximum packings in the remaining rational pieces. They combine because no pair crosses pieces after removal. This gives $p(F)\le(5/3+84\eta)v(F)$ under exactly the stated realization and rotation assumptions. Letting $R$ grow sufficiently slowly gives the claim.

This changes the cost per packed row. Inequality (259) still needs control of the packing size together with the preliminary payments for genuine optimizers.

### Pair payments from shortest rational progressions

For a residual family $F$ of distinct three-site supports let $p(F)$ be the least number of source pairs meeting all supports by containment, and $v(F)$ the maximum number of supports no two sharing a pair. With the common rotation deletion below, uniformly over all subfamilies of the selected triple heights,
$$
 v(F)\le p(F)\le (2+o(1))v(F).
$$
The error tends to zero as the guaranteed local rational realization size $s_0$ tends to infinity. This comparison uses **only global pairs** after preliminary payments. A pair packing can reuse sites within a height.

**Global rational case.** In any finite family of three-term progressions with distinct rational site labels choose a progression $(x,x+d,x+2d)$ of least positive step, breaking ties by least start. Its first pair can belong to no other remaining progression. The alternatives have step $d/2$ or start $x-d$ at step $d$. Pay its other two pairs, select this progression for the packing and remove all progressions sharing a pair with it, including itself. Iteration gives a cover using twice the selected packing size. The lower bound is immediate. [Finite check](../erdos142-intersection/short.py) · [Output](../erdos142-intersection/short.log) verifies the greedy construction on all 4,096 subfamilies on eight consecutive sites.

**Local transfer.** Join two rows when they share a pair. Merge identical supports. The graph has degree at most six since a pair has only three rational completions, and a violation would already occur on six sites. Fix $R$ and take $D=2^R$, $W=3D^3$, $Z=2(2R+1)W$, $\eta=1/(2R+1)+2/D$. Assume $s_0\ge 3\sum_{j=0}^{Z+2}6^j$. Then every graph ball of radius $Z+2$ admits one injective rational labeling realizing its rows. This holds for every induced subgraph too. Orient each row permanently by its source order, allowing signed rational step. Labelings on a connected collection agree up to a common invertible affine map: the first row fixes the map and two common sites propagate it, since the designated center of each row is fixed by its source word.

In a rationally labeled ball apply the ticket partition of CG.2 over the rationals. Specifically a row of start $x$ and signed step $d$ has tickets
$$
 (x+\ell rd/D,rd),\qquad r=\pm2^j,\quad |j|\le R,\quad 0\le\ell<W.
$$
A ticket determines at most $Z$ rows by inverting the parameters. Two adjacent rows have step ratio $\lambda\in\{\pm1,\pm2,\pm1/2\}$. If a shared site has indices $i,u$ in the two rows, matching $r'=r/\lambda$ and $\ell'=\ell-D(i/r-u/r')$ loses at most an $\eta$ fraction of tickets by the exponent and interval boundaries. Assign each row its earliest ticket under a uniform random ordering. Adjacent rows separate with probability at most $2\eta$. Split each group into connected components, which preserves this bound on edges.

For each vertex $x$ let $\mu_x$ be the law of its component, a probability on actual vertex subsets of size at most $Z$ computed in its radius-$Z$ ball. This is local because a component of equal assignments has at most $Z$ vertices, all reachable within $Z-1$ steps, and restricting a random ticket ordering preserves its uniform law. Affine changes of labels only rename tickets. Consequently for neighbors $x,y$ one can compute both laws in a single larger ball, obtaining total variation at most $2\eta$. No global rational labeling is assumed.

In any nonempty remaining induced graph, sum $|\mu_x(S)-\mu_y(S)|$ over subsets $S$ and edges $xy$. This is at most $4\eta$ times the edge count, hence at most $12\eta$ times the vertex count. For each $S$, integrate the edge boundary sizes of $\{x:\mu_x(S)>t\}$ over $0<t<1$. This gives exactly the corresponding absolute differences. The integrated set sizes sum to the vertex count. Hence some nonempty set of size at most $Z$ has boundary at most $12\eta$ times its size, since $\mu_x(S)>0$ implies $x\in S$. Peel it off and repeat with fresh laws. The partition has at most $12\eta|F|$ crossing edges.

Remove one row per crossing edge, paying any one of its pairs. The remaining pieces have no common pairs, so their greedy rational packings combine. Since $|F|\le7v(F)$ by maximum degree,
$$
 p(F)\le 2v(F)+12\eta|F|\le(2+84\eta)v(F).
$$
Take $R$ tending to infinity sufficiently slowly for the ball condition. The same argument works on all residual families with the same error.

**Combined cost.** Let $J$ range over all preliminary choices of caps and local sites, of cost $c_J$, and $F_J$ be the remaining supports. Then
$$
 \min_J(c_J+v(F_J))\le U_s\le\min_J(c_J+(2+o(1))v(F_J)).
$$
On a list where B1 forces $U_s=ms$, every such choice therefore leaves $v(F_J)\ge(ms-c_J)/(2+o(1))$. This does not prove an upper bound below the target in (259). It separates the pair-only question from the choice of local payments.

### Full odd-multiple lists with simultaneous rational realizations

Use BF.3 and the rotation parameters below, with $H=\lfloor n/L^{1+\zeta}\rfloor$, $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$ and $\beta=1/(gL\log L)$. Under the BF.3 density input one rotation and one deletion of $o(g/L)$ sites give both of the following choices on the same source.

* There are $\gg_k Q\beta/m$ disjoint **prescribed** lists $q,3q,\ldots,(2m-1)q$, with $Q\le q<2Q$ and $q$ coprime to $(k-1)!$.
* As an alternative there are $\gg H\beta/m$ disjoint progressions of length $m$ with arbitrary odd starts and a common even step.

The two collections need not be disjoint from each other. Ordered-slot uniqueness and the bound of $k$ heights per pair apply throughout their union. Under B1 the packing argument below applies on the distinct heights of the union after truncating both collections to the indicated orders. The prescribed count is smaller than the separate energy-based packing bound. Its extra feature is joint separation.

**Reduced fractions.** Put $\eta=\beta/(2m-1)$. All odd multiples of $q$ in the prescribed list pass the rotation test exactly when $\|q\alpha\|\le\eta$. Indeed start with the signed representative $x$ of $q\alpha$ of magnitude at most $\beta$. If an odd multiple has representative $ux$ in this interval then $|(u+2)x|\le3\beta<1/2$, so the next successful test has no wrap. Induct through $2m-1$.

Use only returns with $p$ the nearest integer to $q\alpha$ and $\gcd(p,q)=1$. Two lists sharing a height $uq=u'q'$ have $up=u'p'$ by nearest-integer uniqueness at the shared height. Reduction gives $q=q'$. Also the fractions $p/q$ lie within $\eta/Q$ of $\alpha$ and are mutually separated by at least $1/(4Q^2)$. Thus the number of primitive returns is always at most $1+8Q\eta$.

For uniform $\alpha$ in $[0,1)$ the expected count is $2\eta\sum_q\varphi(q)/q$ on the eligible moduli. This is $\gg_k Q\eta$. Indeed restrict to $q\equiv1\pmod{(k-1)!}$, writing $F=(k-1)!$. Use $\varphi(q)/q\ge1-\sum_{p\mid q}1/p$ over prime divisors. Each prime not dividing $F$ occurs at most $Q/(Fp)+1$ times, and $\sum_{j\ge2}j^{-2}<1$ while $\sum_{j\le2Q}1/j=O(\log Q)$. Since $Q\eta\to\infty$ by BF.3, the deterministic upper bound gives a probability bounded below in terms of $k$ of obtaining $\gg_k Q\eta$ returns. This intersects any events of probability tending to one. The order is sharp for this primitive test only.

**Joint realization.** Let $s_0=\lfloor\log\log L/(2\log 6)\rfloor$ and $B=\lceil6^{s_0/2}\rceil$. In addition to the deletion below, remove both sites of each distinct pair $x,y$ with
$$
 \|D(x-y)\alpha\|\le s_0 B\beta\quad\text{for some }1\le D\le B.
$$
The expected combined deletion is $O_k((1+s_0B^2)\beta g^2)=o(g/L)$. By Markov it is $o(g/L)$ with probability tending to one, simultaneously with the arbitrary-start count below. Fix a rotation also achieving the primitive count.

On **any** set of at most $s_0$ surviving sites, label the sites by distinct rational numbers so every consecutive source triple from the selected mixed words lying in this set becomes an exact midpoint equation. To prove existence, put all those midpoint rows in a matrix $M$. On the original coordinates each row evaluates to a signed selected height. If a coordinate difference vanishes on the rational kernel, express it using $r\le s_0-1$ independent rows. Cramer's rule on independent columns and the row norms $\sqrt6$ give a common denominator $1\le D\le B$ and absolute numerators at most $B$. Applying this relation to the original coordinates yields $\|D(x-y)\alpha\|\le rB\beta$, excluded above. Hence no coordinate equality holds identically on the kernel. A finite union of proper hyperplanes cannot cover a rational vector space, giving the desired labeling. The labeling may depend on the small set.

**Triple consequence.** For $s_0\ge21$ every pairwise intersecting family of source triples across the entire union has a two-site cover. Otherwise use the three seed edges and at most 15 further edges from the rational-separation argument below to retain a counterexample on at most 21 sites, contradicting the rational two-site lemma. In particular two distinct triples sharing a pair in such a family need not come from the same height for this conclusion. A site used at multiple heights is still charged separately in (259). Rational realizability on small sets does not supply a global cheap payment.

[Exact checks](../erdos142-list-energy/primitive.py) · [Output](../erdos142-list-energy/primitive.log) verify 51,455 rotation equivalences and three samples of primitive-list disjointness and spacing. They do not establish the asymptotic conclusions independently.

### One rotation for many simultaneous height progressions

**Finite separation principle.** Let $A$ have $g$ integer sites, fix $k\ge3$, and put $0<\beta<1/(16k)$. Suppose $H\beta/\log(2H)\to\infty$ and $m^2=o(H\beta)$. There is one deletion of $O_k(\beta g^2)$ sites and a union of $\gg H\beta/m$ disjoint arithmetic progressions of $m$ positive odd heights at most $H$, all with the same even step, having these properties on the remaining source $Y$.

* Every mixed word of length $k$ in $2Y,2Y+h$ has distinct sources.
* Two source sites in specified ordered slots determine the full word and height throughout the union. Each unordered source pair occurs at at most $k$ distinct heights throughout the union.

**Choosing the rotation.** Write $\|\cdot\|$ for distance to the nearest integer and take $\alpha$ uniform modulo one. Delete both members of every distinct pair $x,y$ with $\|2d(x-y)\alpha\|\le 8k\beta$ for some $1\le d<k$. The expected cost is $O_k(\beta g^2)$ by uniformity. Use all odd $h\le H$ satisfying $\|h\alpha\|\le\beta$ as potential heights.

There are $\gg H\beta$ odd starts $a\le H/2$ with $\|a\alpha\|\le\beta/2$ with probability tending to one. Indeed for $a<b$ and $0<\eta<1/2$, conditional on $b\alpha$ modulo one, $a\alpha$ modulo one is uniform on a translate of the grid of size $b/\gcd(a,b)$. Thus the covariance of the two interval indicators at radius $\eta$ has magnitude at most $4\eta\gcd(a,b)/b$. Summing uses $\sum_{a<b}\gcd(a,b)/b\le\sum_{d\mid b}1$ for each $b$, and the divisor counts sum to $O(H\log(2H))$ by counting multiples. The variance is $O(\beta H\log(2H))$, negligible compared to the squared mean. Chebyshev and Markov jointly give the desired starts and deletion cost.

By pigeonholing multiples of $2\alpha$ choose $1\le j\le\lceil2m/\beta\rceil$ with $\|2j\alpha\|\le\beta/(2m)$. Each start generates $a+2ji$ for $0\le i<m$, within $H$ by $m^2=o(H\beta)$ and within radius $\beta$ by the triangle inequality. Each chosen progression rules out at most $2m-1$ starts by intersection, proving the count.

**Why uniqueness survives approximation.** Write $2x_i+e_i h$ for an oriented word with alternating bits. For $i<j$, $d=j-i$ and any slot $t$,
$$
 2d x_t-2(j-t)x_i-2(t-i)x_j
 =[(j-t)e_i+(t-i)e_j-d e_t]h.
$$
The bracket has absolute value at most $3k$. Equal sites in slots $i,j$ would therefore force all sites equal by separation, impossible. For two words agreeing at $i,j$, subtraction gives $\|2d(x_t-x'_t)\alpha\|\le6k\beta$, forcing equality throughout. Consecutive source second differences then recover $h$ and the bits. Orient a given pair in fixed order. At any distance $d\ge2$ the intervening segment is unique by the same calculation with relative slots, hence gives one height. At distance one the left and right single-slot extensions each give at most one height. This gives $k$ in total. Clipping only removes words.

**Application to B1.** Take $H=\lfloor n/L^{1+\zeta}\rfloor$ from (234), $\beta=1/(gL\log L)$ and $m$ from BF.3. The BF density assumption ensures both growth conditions since $n/g\ge\exp(c_k(\log n)^{\varepsilon_k})$ and $\log m=O(L^\gamma)$. The common loss is $o(\delta g)$. On every selected height the local cover demand is $(1-o(1))\delta g$ or larger, by the original clipping estimate. The anchored exclusion bound in the following section now holds **once over the entire union** for $k$-free $Y$, since its proof uses only ordered-slot uniqueness. For example a prescribed physical step used by at least $w$ words per chosen height can occur at most $g/w$ times across all lists together.

The EG packing argument also works on the whole union. Start with $b=\lfloor3\delta g/(4k)\rfloor$ disjoint supports at each height. The graph joining supports at different heights sharing a pair has maximum degree $D=\binom{k}{2}(k-1)$. Retain those first in their closed neighborhood under independent continuous priorities. Per height the mean is at least $b/(D+1)$ and variance at most $b(1+D^2)$ by independence beyond distance two. Keep exactly $\Theta(H\beta/m)$ lists from the construction. Since $H\beta=o(b)$ by $g=n^{1-o(1)}$, a union bound gives an outcome meeting $W=\lfloor\delta g/(2k(D+1))\rfloor$ at every height. No source pair repeats in these selected supports.

This gives $\gg n/(g m L^{2+\zeta}\log L)$ full arithmetic progressions with one common trim. Compared with the guaranteed count $Q/(g\log(2m))$ below this gains a factor of order $\log m/(L\log L)$, **allowing arbitrary starts**. These progressions need not start at half their step, so exact common-divisor conclusions do not automatically transfer. This does not prove (259).

[Exact checks](../erdos142-list-energy/rotation.py) · [Output](../erdos142-list-energy/rotation.log) cover 240 covariance inequalities and ordered-slot uniqueness on test sources for lengths three through seven. The test sources check separation only, without any extremality assumption.

### A per-list bound for adaptive difference and sum exclusions

Fix $k\ge3$, an odd $q$ coprime to $(k-1)!$, and a $k$-free source $Y$ injective modulo $q$. Consider increasing mixed words of length $k$ in $2Y,2Y+h$ over **all** positive odd multiples $h$ of $q$, allowing any clipping. Use the source slots $x_i$. Fix distinct slots $i,j$, constants $a,b$ with $b\ne0$, and a collection of finite arithmetic progressions $I_l$ of lengths $n_l$ and nonzero steps. Then the total number of words with $a x_i+b x_j\in\bigcup_l I_l$ is at most
$$
 |Y|\sum_l r_k(n_l).
$$
The progressions can be chosen after seeing the source and separately on every modulus list. No common choice across moduli or polynomial dependence on height is required.

**Proof.** Fix $x_i$. The label determines $x_j$. Modulo $q$ the source slots form a progression, and $j-i$ is invertible there. Hence both sites determine the entire residue sequence, and injectivity recovers every site. Its absolute second difference determines $h$, since physical parity alternates. The signed second difference determines the initial row, and this recovers the increasing physical word. Thus a given label occurs at most once at this anchor. The labels at this anchor form a subset of $a x_i+bY$, which is $k$-free. The indices of the labels lying on $I_l$ are therefore $k$-free as well. Sum over progressions and anchors.

**Use on a BF list.** Apply this to any fixed finite number of slot and coefficient choices and sum their costs, writing $C$ for the total of the ranks $r_k(n_l)$ across these choices. If $C=o(m/L)$, at all but $o(m)$ heights the union of the excluded words costs $o(g/L)$ sites. Indeed the total count is at most $gC$ and one site per word suffices. The total loss in the capped combined cost is at most $gC$ by adding back those local payments to any residual cover. Under B1 on a trimmed BF list the remaining local cover demand is still $(1-o(1))\delta g$ at these heights. On the BF.3 scale with its density hypothesis, $r_k(m)=o(m/L^J)$ for every fixed $J$. Thus even $L^J$ progressions of length $m$ per slot choice are allowed for fixed $J$. For example one can simultaneously discard all words using a physical step in the chosen progressions, since $D=x_2-x_0$. This works also for triples. By taking both signs and all slot pairs one may exclude every support using a source distance in the collection.

**Repetition versus mass.** For the seven labels in the four-term argument below, each type is a fixed two-slot linear form, so a single value accounts for at most $|Y|$ words per type over the whole list. For instance, if $u$ distinct heights each have at least $w$ words with one prescribed physical step at that height, then any one such step is prescribed at most $|Y|/w$ times and any progression of $n$ steps accounts for at most $|Y|r_k(n)/w$ of those heights. At $w\gg g/L$ this bounds repetition by $O(L)$ instead of the $m^{1/4}$ repetitions in the low-mass example below. It does not exclude dispersed labels or the same value reappearing on different moduli, so the global removal rule still needs separate control.

[Finite check](../erdos142-list-energy/anchors.py) · [Output](../erdos142-list-energy/anchors.log). For three small injective models with $k=3,4,5$ the check enumerates physical words, tests anchored uniqueness across heights, and compares label counts on eight-term progressions with exhaustive ranks.

### Repeated projections on an entire list of four-term heights

The repetition condition below can hold on actual free sources even with one prescribed step per height and injectivity modulo the common divisor. The construction also shows the quantitative limitation of this example.

Let $d\ge2$, $m=3d^4$, and choose $q\equiv1\pmod6$ sufficiently large. For $r=0,1,2$ and $0\le a,b,c,e<d$ put
$$
 j=a+db+d^2c+d^3e,\qquad h=q(2(r+3j)+1),
$$
$$
 t=1+q(10m-3a-2d^2c-6d^3e),\qquad
 D=2+q(20m+2r+1+6db+2d^2c-6d^3e).
$$
These heights run once through $q,3q,\ldots,(2m-1)q$. We have $D-2t=h$, $t>0$ and $D$ odd. The values $D,t,D+t,D-t$ are independent of $a,b,c,e$ respectively when all other indices are fixed. Thus each of the four difference labels occurs at least $d$ times. No record can be removed by the rule below with threshold less than $d$.

**Realization.** Put $v=\lfloor q/24\rfloor$. Choose a four-term-free subset of $[0,v)$ of size $r_4(v)$ and retain $mB$ of its elements, $B=\lfloor r_4(v)/m\rfloor\ge1$. Assign $B$ distinct elements $s$ to each height without reuse. For each such element put into $A$ the four sites
$$
 x=8s,\qquad x+t,\qquad x+D,\qquad x+t+D.
$$
All sites lie in $[0,40mq)$ by the formulas. Their residues modulo $q$ are $8s+i$ for $0\le i\le3$, distinct and below $q/2$. In any modular progression of four such residues the second differences must vanish as integers. The contributions of the low digits $i$ are at most six in magnitude, so the four $s$ values themselves form an arithmetic progression. They must coincide. A nonconstant residue progression therefore uses one block in forward or reverse order. The four source sites there have unequal successive gaps $t,D-t,t$ since $D-2t=h>0$. This proves ordinary four-term freeness.

At any tested height $h'$ a mixed physical progression in $2A\cup(2A+h')$ alternates rows. Its source residues are a modular progression since $q$ is odd and divides $h'$. Constant residues would give just one source and at most two physical sites. The reverse order is impossible since positions zero and two lie in the same row and must increase. The forward order requires $2t\pm h'=D$, forcing $h'=h$ and the plus sign. Conversely that choice works. All lifts fit in $[0,80mq)$ by the displayed formulas. Hence each height has **exactly** $B$ disjoint supports, all with its single prescribed step. No pair is shared across heights.

**Why this leaves B1 open.** With $g=r_4(40mq)$, the product of maxima at lengths $m,v$ in base $2v$ gives $g\ge r_4(m)r_4(v)$ by separating second differences. Consequently $|A|/g\le4/r_4(m)$ and $B/g\le1/(m r_4(m))$. The example cannot reach the original demand when $L=\log\log(80mq)=o(m)$ and $m\to\infty$. It tests the repetition condition alone, without the high occupancy or precise scale requirements of BF.3.

[Construction](../erdos142-list-energy/full.py) · [Results](../erdos142-list-energy/full.log). The check uses one ternary tag per height, verifies the four multiplicities, lifts and injectivity through 12,288 heights, and directly checks ordinary freeness at 48 and 243 heights.

### Height-dependent exclusions and repeated projections

Assume the BF.3 hypotheses used below, $k\ge4$. Write $E=E(A)$. At each positive odd height $h$ choose at most $P$ typed values of step $D$, offset $t$ or sum $S$ in the first four positions. The choices may depend arbitrarily on the height and the source. For each sign $H=\pm h$ make a record for each chosen value that occurs, merging identical $(H,D,t)$ records when $D$ and $t$ both specify the same row parameters. Keep sum records $(H,S)$ separate. Let $w$ count physical words in a record, and $N_h$ count distinct words covered by the choices at $h$.

Attach the following labels, keeping different representation functions separate but identifying equal arguments of the same function.
$$
\begin{array}{c|c}
 (H,D,t),\ H=D-2t & r_-(D),\ r_-(t),\ r_-(D+t),\ r_-(D-t)\\
 (H,S)& r_+(S),\ r_{1,-3}(H-S),\ r_{1,-3}(-H-S).
\end{array}
$$
A label consists of the function name and argument, not its numerical count. Every attached count bounds $w$. For the first row use respectively the ordered pairs $(x+D,x),(y,x),(y+D,x),(x+D,y)$ from $(x,y,x+D,y+D)$. Each pair recovers the whole word given the record. For the second row use $(x,y+D),(x,y),(y+D,x+D)$. Indeed $x-3y=H-S$ and $(y+D)-3(x+D)=-H-S$. Given the sum and signed height each of these pairs determines the other sites. This works with clipping and any extra restrictions.

**Removal rule.** Repeatedly pick any label on at most $d$ remaining records and remove all its incident records, for a positive integer $d$. Ignore labels with zero incidence. Let $N_h^*$ count the union of the words in removed records at height $h$. Then
$$
 \sum_h (N_h^*)^2\le 6PdE.
$$
Charge each removed record to the label removing it. Each label receives at most $d$ charges, and the squared counts over all labels sum to at most $3E$. Cauchy–Schwarz at each height costs at most $2P$ since both signs are allowed. This proof works for any assignment of records to incident labels of load at most $d$.

Consequently at most $6PdEL^4/g^2$ of the disjoint candidate lists have any height with $N_h^*\ge g/L^2$. If $Pd=o(Qg^2/(EL^4\log(2m)))$, the removed records can be excluded while preserving $(1-o(1))\delta g$ cover demand at every height of all but $o(Q/\log(2m))$ lists. This includes $P,d$ bounded by arbitrary fixed powers of $m$. In the remaining records **every attached label occurs more than $d$ times**. At a fixed signed height each of $D,t,D+t,D-t$ determines the others, and each sum label argument determines $S$. Hence every remaining label occurs at more than $d/8$ distinct positive heights. This conclusion concerns the chosen records only. It cannot be applied to the entire exceptional family without checking the per-height bound $P$.

**Moving values with no restriction on their combined range.** Suppose the exclusions are described by $P$ prescribed polynomial functions of positive height, each of degree at most $b\ge1$ and with a fixed type. For each sign and function, the corresponding $D,t$ are polynomials, at least one nonconstant since $D-2t=\pm h$. For a sum function at least one of $S,H-S$ is nonconstant. Charge every record to such a nonconstant argument, choosing a generating function once if duplicated. A label receives at most $2bP$ charges by the polynomial root bound. Thus $\sum_h N_h^2\le12bP^2 E$ even if no two heights use the same excluded value. This controls polynomially varying concentrations but leaves arbitrary families with many repeated projections.

[Slot check](../erdos142-list-energy/adaptive.py) · [Output](../erdos142-list-energy/adaptive.log). All seven representation bounds were tested over 38,194 nonempty signed groups from subsets of $[0,10)$, including repeated sites.

### Four-term pair recurrence and simultaneous exclusions

Assume the same BF.3 and energy hypotheses as below, including the density input for the chosen $k$. For four terms the ordered source sites of any alternating physical progression are
$$
 (x,y,x+D,y+D),\qquad t=y-x,\quad S=x+y+D,\quad H=D-2t=\pm h.
$$
Here $D$ is the positive physical step. Write $r_-(u),r_+(u),r_{1,-3}(u)$ for the ordered representation counts in $A^2$ of $a-b,a+b,a-3b$, respectively. Each has squared sum at most $E=E(A)$ by Cauchy–Schwarz on scaled difference counts.

**Three possibilities for a frequent pair.** The two pairs in slots $(0,2),(1,3)$ have common difference $D$, those in $(0,1),(2,3)$ have common difference $t$, and those in $(0,3),(1,2)$ have common sum $S$. Once two sites and their slots are fixed, the complementary pair is a representation of that same value. Each completion fixes the height. Discard words with any of
$$
 r_-(D)\ge T,\qquad r_-(t)\ge T,\qquad r_+(S)\ge T.
$$
There are at most $3E/T^2$ exceptional values counted with their types. Each unordered pair occurs on fewer than $12T$ heights among retained words, allowing both slot orders. For $T=g/m^a$ with fixed $a>0$, the exceptional count is $o(g/m^J)$ for every fixed $J$ by the energy estimate. The step alone does not account for all six pairs.

**A fixed collection of values.** For any $k\ge4$ take the first four physical positions. Fix an arbitrary collection of $P$ typed values of $D,t,S$ before choosing lists, possibly depending on the source. Let $N_h$ count increasing physical progressions at height $h$ using any of them. Then
$$
 \sum_{h>0,\ h\ \mathrm{odd}} N_h^2\le 2P^2 E.
$$
For fixed signed $H$ and prescribed $D$, the first pair has difference $(D-H)/2$. For prescribed $t$, the first and third sites have difference $2t+H$. For prescribed $S$, use $x-3y=H-S$. In each case a representation fixes all four positions and the remaining physical progression. For each prescribed value the argument of its representation function is injective in $H$ (omit nonintegral arguments). Summing squares over both signs costs a factor two, and summing the $P$ functions costs the stated $P^2$ by Cauchy–Schwarz.

On the mutually disjoint candidate lists below, at most $2P^2 E L^4/g^2$ lists contain any height with $N_h\ge g/L^2$. Hence for
$$
 P=o\left(\frac{g}{L^2}\sqrt{\frac{Q}{E\log(2m)}}\right)
$$
one may discard every word using the collection while retaining $(1-o(1))\delta g$ local cover demand at every height of all but $o(Q/\log(2m))$ lists. One site per discarded word suffices. This allowance includes $P=m^J$ for every fixed $J$ by (558) and BF.3. The excluded values must be common to the lists.

**Four-term alternative under B1.** Use the disjoint candidates below and first remove any such fixed collection. Either at least half the remaining lists allow $b=\lfloor3\delta g/16\rfloor$ disjoint supports at every height avoiding all three exceptional types, or on at least half there is a height where one exceptional type alone has cover number at least $(1/12-o(1))\delta g$. Indeed in the second case a maximal matching of ordinary remaining words covers them by at most $4b$ sites, and the union of the three exceptional subfamilies can be covered by summing their costs. In the first case the full-list energy argument below applies with sampling probability $c_4/T$ by the $12T$ bound, yielding $\gg m^a Q/(g\log(2m))$ full lists at EG's $W$. This does not claim the larger EH demand. The second case still permits many different exceptional values depending on the height. The energy upper bound $3E/T^2$ need not fit the fixed-collection allowance.

[Finite verification](../erdos142-list-energy/four.py) · [Output](../erdos142-list-energy/four.log) checked the slot and signed-height bounds on 7,424 ordered rows over subsets of $[0,10)$.

### Frequent pairs reduce to a sparse set of steps for five or more terms

Take $k\ge5$ and the BF.3 scale with its density assumption. Fix $A$ of size $g=r_k(n)$ as below. For any fixed $a>0$ put $T=g/m^a$. There are sets $X\subseteq A$ and $\Delta\subseteq[1,n]$ with
$$
 |X|+|\Delta|=o(g/m^J)\qquad\text{for every fixed }J>0
$$
such that the following holds simultaneously over **all positive odd heights**. Remove $X$ and consider mixed progressions in $2A,2A+h$ with distinct sources and with physical step outside $\Delta$. Any fixed source pair appears at only $O_k(T)$ heights. The step restriction is unnecessary for occurrences in opposite rows.

**Proof.** Use $E(A)=o(g^3/m^B)$ for every fixed $B$ as justified from DS below. For fixed nonzero integer coefficients $c,d$ let $R_{c,d}(w)$ count ordered solutions of $cu+dv=w$ in $A^2$. Cauchy–Schwarz on the two scaled difference counts gives $\sum_w R_{c,d}(w)^2\le E(A)$. Thus fewer than or equal to $E(A)/T^2$ values have at least $T$ solutions. Only finitely many coefficient choices depending on $k$ will be used.

Write the physical progression as $2x_i+e_i h=b+iD$, with $D>0$. Mixed parity forces alternating $e_i\in\{0,1\}$. Fix the ordered pair $x_i,x_j$ and its two slots $i<j$, and the initial bit.

* If the slots have opposite parity, at least two other slots $t<u$ have the same parity as one of the fixed slots $v\in\{i,j\}$. This is where $k\ge5$ is used. Then
$$
 (u-v)x_t+(v-t)x_u=(u-t)x_v.
$$
The coefficients are nonzero. The pair $x_t,x_u$ fixes $D$ and then $h$ by the original opposite-row pair. Put in $X$ every $x_v$ with at least $T$ solutions for any of these slot choices.
* If the slots have equal parity then $D=2(x_j-x_i)/(j-i)$ is fixed. Take any two slots $t<u$ of the opposite parity. Then $x_u-x_t=(u-t)D/2$. Again their values determine $h$ since $D$ is known. Put in $\Delta$ every possible step with at least $T$ solutions to this difference equation for some slot choice. Here $D\le n-1$ by the same-row spacing of two consecutive slots of that parity.

Both exceptional sets have the asserted bound by the second moment and injectivity of the target value in $x_v$ or $D$. Summing over slot choices proves the occurrence bound. [Exact slot check](../erdos142-list-energy/roles.py) · [Results](../erdos142-list-energy/roles.log) for $5\le k\le12$.

**Consequence under B1.** Use the disjoint candidate lists $\mathcal Q$ and $b=\lfloor3\delta g/(4k)\rfloor$ of the next argument. Remove $X$ before choosing any supports. At least one of these conclusions holds.

1. On $\gg_k m^a Q/(g\log(2m))$ complete lists we can retain the same $W$ per height without repeating any pair, using no step in $\Delta$.
2. On at least half the candidate lists there is a height at which the supports with steps in $\Delta$ alone require a site cover of size at least $(1/4-o(1))\delta g$ on the trimmed source.

Indeed if at least half the lists admit $b$ disjoint supports avoiding $\Delta$ at every height, fix them and apply the next proof to those lists. The first moment becomes $O_k(bT)$ by the occurrence bound and disjointness of heights. The large-collision square bound is unchanged. In particular the number of incompatible pairs is $o(|\mathcal Q|T)$ by using a sufficiently large fixed power in that bound. Use sampling probability $c_k/T$ and the same truncation. Otherwise each failing list has a height where a maximal matching outside $\Delta$ costs at most $kb$ sites to cover by its union. The full cover lower bound there is $(1-o(1))\delta g$ by BF and $|X|=o(\delta g)$, proving the second conclusion. At $k=5$ or larger the $W$ here is the EG demand, not necessarily the original cap. This dichotomy does not exclude the concentrated-step case or settle (259).

### Keeping every height by controlling collisions between lists

**Conditional strengthening of EG.** Use BF.3 and EG with the same fixed $k$, source $A$, original B1 gap, $m,Q,L,g,K=\binom{k}{2},D=K(k-1)$ and $W=\lfloor\delta g/(2k(D+1))\rfloor$. Use the density input of BF.3, in particular AG.2 where required. Then there are
$$
 \gg_k \frac{Q}{g\log(2m)}
$$
mutually disjoint **full** height lists $H_q$ with $W$ site-disjoint crossing supports per height on their BF remainders and no repeated source pair anywhere. This improves (613) by a factor of order $m^2 L/\log(2m)$ and exceeds the almost-full count below by order $L^3$. For triples $W\ge s$ eventually. The conclusion is a necessary consequence of failure, not an unconditional packing assertion.

**Disjoint candidate lists.** Write $z=2m$. There are $\gg Q/\log z$ integers $Q\le q<2Q$ with no prime factor at most $z$. Here are details to avoid any uniform sieve assumption. For $\sigma=1+1/\log z$,
$$
 \prod_{p\le z}(1-1/p)^{-1}\le
 \exp\left(2\sum_{p\le z}\frac{\log p}{p\log z}\right)
 \sum_{j\ge1}j^{-\sigma}\ll\log z .
$$
Compare each factor to $(1-p^{-\sigma})^{-1}$ using $1-e^{-x}\le x$. The sum of $\log p/p$ is at most $2\log z$ from $\sum_{p\le z}\lfloor z/p\rfloor\log p\le\log(z!)$ and $\lfloor z/p\rfloor\ge z/(2p)$. Truncate inclusion-exclusion after the first odd integer $r\ge10\log z$, a lower bound by the alternating binomial identity. Replacing counts by $Q$ divided by the squarefree product costs $O((r+1)z^r)=Q^{o(1)}$ in total since $(\log z)^2=o(\log Q)$. The discarded product tail is bounded in absolute value by $\sum_{j>r}(\sum_{p\le z}1/p)^j/j!=o(1/\log z)$ using $\sum_{p\le z}1/p\le\log z$. This proves the count. Equation (267) and Markov remove $o(Q/\log z)$ choices for the BF trim. For the remaining set $\mathcal Q$, equality $uq=u'q'$ with positive odd multipliers below $2m$ implies $q\mid q'$ and conversely, so lists are disjoint.

**Prepare before sampling.** At each height of every candidate list fix a site-disjoint family of
$b=\lfloor3\delta g/(4k)\rfloor$ crossing supports, possible by the cover lower bound in EG. Fix witnesses for these supports. No inter-height avoidance is imposed yet. For a fixed list $q$ and height $h$ therein let $w_{q,h}(q')$ count its fixed supports sharing a pair with any fixed support on list $q'\ne q$. Then
$$
 \sum_{q'\ne q}w_{q,h}(q')\ll_k bg.
$$
Indeed each pair has $O_k(g)$ possible heights by the nonzero slot identity of EG and each height lies in only one list.

**Large collisions are scarce.** Uniformly in $q,h$, for every fixed $J>0$,
$$
 \sum_{q'\ne q} w_{q,h}(q')^2=o(g^3m^{-J}).
$$
To see this form the pool of at most $Kb$ unordered pairs from the fixed family at $q,h$. For a competing support at $uq'$, specify the order and slots $i<j$ of a shared pair $x,y$, a third slot $t$, and a nonzero coefficient $c$ as in EG. There are $O_k(1)$ patterns. With $a=j-i$, define the **set**
$$
 P=\{(j-t)x+(t-i)y:(x,y)\text{ from the pool in the specified order}\}.
$$
The competing third site $v$ satisfies $av-p=cuq'$ for $p\in P$. For fixed pattern, multiplier and competing modulus the competing supports are disjoint, hence their third sites are distinct. Each competing support can account for at most $K$ old supports. Thus $w$ is bounded by $K$ times a sum of $O_k(m)$ counts $f(cuq')$, where $f(d)=\#\{(v,p)\in A\times P:av-p=d\}$ for that pattern. In particular repeated values in the pool do not require multiplicity weights. For fixed pattern and multiplier the arguments are distinct as $q'$ varies. By Cauchy–Schwarz,
$$
 \sum_d f(d)^2\le\sqrt{E(A)E(P)}\le\sqrt{E(A)|P|^3}.
$$
Here $E$ counts equal differences. Another Cauchy–Schwarz over patterns and multipliers costs $O_k(m^2)$ in total. Apply (558) with an arbitrarily large fixed power. For general $k$ the proof of DS works with AG.2 in place of the triple density estimate. The reduction modulo the chosen prime reflects each consecutive midpoint equation separately, so an increasing $k$-term progression among representatives would lift to a nonconstant progression in $A$ (reverse if decreasing). The density contradiction uses $\log m=O(L^\gamma)=o((\log n)^{\varepsilon_k})$. This explains exactly where the external density assumption is used.

**Random selection.** Mark a pair of lists incompatible if in either direction some $w>b/m$. Since $b\asymp_k g/L$, the square estimate, summed over $m$ heights per source list, gives $o(|\mathcal Q|g)$ incompatible pairs. Select each list independently with probability $p_0=c_k/g$ for a sufficiently small fixed positive constant. Expected selected incompatible pairs are $o(p_0|\mathcal Q|)$. For each height of a selected list sum the weights from selected compatible lists. Conditional on selection of this list, the mean is at most $b/100$ by the first moment. Each summand is bounded by $b/m$. Multiplying the sum by $m/b$ and using $e^x\le1+(e-1)x$ on $[0,1]$, the probability of exceeding $b/10$ is at most $\exp((-1/10+(e-1)/100)m)$. The union over its $m$ heights is $o(1)$. Discard lists failing this test and one endpoint of each selected incompatible pair. By expectation some outcome leaves $\gg_k |\mathcal Q|/g$ lists. Removing every fixed support with an outside pair conflict loses at most $b/10$ at each retained height.

**Finish.** Within each list apply EG's independent-priority argument to the survivors. The conflict degree is at most $D$ by (266), and $0.9b/(D+1)$ exceeds $W$ by a fixed positive fraction of $b$ for fixed $k$. The probability of any short height is $O_k(m/b)=o(1)$ per list, so choose a successful outcome separately on each. No cross-list conflict can reappear. This proves the claim.

[Finite checks](../erdos142-list-energy/verify.py) · [Results](../erdos142-list-energy/verify.log) test the distinct-completion count on 442 disjoint triple subfamilies, the correlation inequality on their pools and list disjointness on four small scales. They do not test the asymptotic inputs. At the guaranteed list count the total selected pair use is only $O_k(Qm\delta/\log(2m))=o(g^2)$. An independent obstruction beyond the raw pair budget is still needed for (259).

### More simultaneous BF lists forced by the original B1 gap

Use exactly BF.3 and EG, including their density hypothesis, $m,Q,g,L,K,D,W$ and the same common source at every modulus. Write
$$
 R_m=\sum_{u=1}^{2m}\frac1{r_k(\lceil u/2\rceil)},\qquad
 B_1'=\left\lfloor\frac{Q}{mgLR_m}\right\rfloor,\qquad
 B_2'=\left\lfloor\frac{Q}{gL^3\log(2m)}\right\rfloor .
$$
Under B1 failure one can select $B_1'$ **full** lists as in EG, or separately $B_2'$ lists with at most $O_k(m/L)$ heights omitted in each. All original height lists chosen within either construction are mutually disjoint. On every retained height there are $W$ site-disjoint supports, with no source pair used twice anywhere in the construction. For triples this fills the original cap $s$ since $W\ge s$ eventually. Relative to (613) the factors are $m^{1-o(1)}$ and $m^{2-o(1)}$ respectively. Indeed $R_m\le O_k(\log(2m)\exp(C_k\sqrt{\log(2m)}))$ by the digit lower bound, and the BF.3 scale makes all three list counts diverge.

**Full lists.** For a fixed source pair and multiplier $u$, use the nonzero identity in EG following (613),
$$
 (j-i)z-(j-t)x-(t-i)y=c u q,\qquad c\ne0.
$$
For each of the boundedly many slot and sign choices, $z$ belongs to at most $j-i$ classes modulo $u$ and determines $q$. Thus the number of incidences $(q,u)$ per pair, summed over the list multipliers, is at most
$$
 O_k\left(\sum_{u\le 2m} r_k(\lceil n/u\rceil)\right)=O_k(gR_m).
$$
For the last inequality use maxima of lengths $\lfloor n/u\rfloor$ and $\lceil u/2\rceil$ as high and low digits in base $u$. Low second differences are strictly smaller than $u$ in absolute value, and the high rank loses at most a factor two compared to $r_k(\lceil n/u\rceil)$. Here $2m<n$. This is the residue argument of (609) applied to the full lists.

Before each new stage there are at most $KB_1'mW$ previously used pairs. Averaging over the remaining $\gg_k Q$ good moduli gives $O_k(W/L)$ old pair incidences in the entire new list. As in EG, avoiding earlier heights removes at most $B_1'm^2=o(Q)$ choices. Choose a modulus meeting the average bound. Even concentrating every collision at one height costs only $O_k(W/L)$ members of its initial disjoint family. The truncation and independent-priority argument after (614) therefore apply unchanged.

**Almost full lists.** Count multiplicities $a_h$ of $h=uq$ over all integer $Q\le q<2Q$ and odd $1\le u<2m$. Then
$$
 \sum_h a_h^2=O(Qm\log(2m)).
$$
Indeed in $uq=u'q'$ write $u=da,u'=db$ with $a,b$ coprime, so $q=bz,q'=az$. For $l=\max(a,b)$ there are at most $2l$ choices of $(a,b)$, at most $2m/l$ choices of $d$ and at most $2Q/l$ choices of $z$. Summing proves the estimate. Discard heights with $a_h>L\log(2m)$. This loses $O(Qm/L)$ incidences. By choosing the implicit constant sufficiently large, $\gg_k Q$ good moduli each lose at most $O_k(m/L)$ heights, since BF supplies a fixed positive proportion before discarding.

For any pair there are $O_k(g)$ distinct possible heights by the same nonzero identity, since each third site determines $h$. The remaining incidences per pair are therefore $O_k(gL\log(2m))$. The $KB_2'mW$ old pairs cost on average $O_k(mW/L^2)$ incidences in a new list, even after excluding $B_2'm^2=o(Q)$ moduli overlapping earlier full lists. Here $m^2=o(g)$ by the digit bound. Choose a list meeting this estimate and additionally omit heights with more than $W/L$ old pair incidences, at most $O_k(m/L)$ heights. Apply EG on the retained heights as before.

**Consequence for (259).** On the retained triple heights these simultaneous selections certify full capped cost by themselves, even if payments are shared across the chosen moduli. Thus a purely local improvement of the upper comparison with the total packing number cannot settle this case. To exclude B1 by this route one needs an independent obstruction to the simultaneous configurations. The elementary pair budget is still insufficient, since even $KB_2'mW=O_k(Qm\delta/(L^3\log(2m)))=o(g^2)$. The larger second count cannot be claimed for full lists.

### A shared-payment bound at unchanged local caps

Use the three-site residual supports at each height, with duplicates at the same height merged. Write $U_s$ for the minimum combined cost on these families as in (260). Let $v$ be the maximum **total number of triples** selectable with at most $s$ per height, disjoint within a height and with no unordered source pair used twice anywhere. This differs from counting heights filled to demand. Let $f$ count filled heights in one such maximum selection. Let $B\ge1$ bound the number of labelled triples containing any fixed pair across the list. Then
$$
 v\le U_s\le 6v-2sf-\left\lceil\frac{v}{1+3(B-1)}\right\rceil.
$$
The lower bound follows since a pair or local site pays for at most one selected triple and a cap pays for at most $s$. For full odd-defect supports $B=6D$ suffices by the six completions per height. If all heights are multiples of a common odd modulus $q>1$ on which the source is injective, take $B=3$. Indeed each of the three center roles determines the missing residue modulo $q$, hence the missing site, then its absolute defect determines the height. This gives $U_s\le (41/7)v-2sf$ in that setting.

**Proof of the upper bound.** Pay the $f$ caps and the selected sites at every unfilled height, costing $3v-2sf$. Each remaining triple contains a selected pair, else it could be added. Call a selected triple an owner of a remaining triple if one of its pairs occurs there. For one owner $abc$, consider the remaining triples having only this owner. First put aside copies of $abc$ itself at other heights. Each other private triple contains exactly one pair of $abc$.

Group the other private triples by their pair in $abc$. Record each by its height and third site outside $abc$. For triples in different groups these records must agree in height or in third site. Otherwise removing the owner and inserting both increases the total by one. The two insertions are at different unfilled heights, avoid all selected local sites, share only one site, and use no pair of any other owner.

If at most two groups are nonempty, pay their pairs and if necessary one owner pair for the set-aside copies, at cost at most two. With three nonempty groups, two groups have a common constant coordinate throughout their union. To see this, if one group contains two records differing in both coordinates, each other group is confined to the two opposite corners of their rectangle. These corners disagree in both coordinates, forcing the two other groups to be the same singleton. Otherwise any nonsingleton group lies on one row or column, and every record of the other groups lies on that line too. For three singletons use any two. In the common-height case pay the shared site of the two group pairs locally at that height. In the common-third-site case pay the pair of that site with the shared site of the two group pairs globally. Pay the remaining group pair globally, covering the set-aside copies too. Thus two payments always suffice for one owner's private triples.

For each remaining triple with multiple owners, link two of them arbitrarily. The simple graph on the $v$ owners has maximum degree at most $3(B-1)$ since each owner uses three pairs and itself counts against each multiplicity. Greedily select an independent set of at least $\lceil v/(1+3(B-1))\rceil$ owners. Pay only the two private payments there and all three pairs for every other owner. Each multiply owned triple still has a fully paid owner. If extra local payments exceed a cap, take the cap instead. This proves the bound.

**Scope for (259).** With preliminary removals charge their costs separately. For example, on an injective list with $U_s=|H|s$ for the residual instance, $v\ge(7/41)(|H|+2f)s$. Conversely a strict upper estimate on the displayed combined bound below the target would suffice. This comparison alone supplies no such estimate. It requires neither the two-site lemma nor a change of demand. [Record check](../erdos142-intersection/shared.py) · [Output](../erdos142-intersection/shared.log) covers all 2,535 compatible ordered triples of nonempty groups in a three-by-three grid.

### A uniform improvement on the factor three for residual triples

**Theorem.** Let $F$ be a finite family of three-element sets with a two-coloring having no monochromatic edge. Assume each pair belongs to at most six edges and every pairwise intersecting subfamily has a cover of size at most two. Write $v=\nu(F)$ for the maximum number of disjoint edges and $\tau=\tau(F)$ for the minimum number of sites meeting every edge. Then
$$
 \tau\le(3-\epsilon_0)v,\qquad
 \epsilon_0=1/374755040.
$$
The assumptions pass to all subfamilies. For the odd-defect problem, two endpoints have opposite parity, and a fixed pair has at most six completions. The intersecting-family hypothesis is supplied by either of the arithmetic tests below. It is essential to impose a restriction of this kind, as the height-13 example shows.

**Proof.** Fix a maximum matching with site union $S$. A replacement is an edge meeting $S$ in just one site. By the disjoint replacement bound proved below, $r$, the matching number of the replacements, satisfies $r\le K(3v-\tau)$ for $K=4998$. The proof there uses only the codegree and intersecting-family assumptions. Let $C$ consist of all sites of $r$ disjoint replacements. It meets every replacement by maximality, with $|C|=3r$ and $|C\cap S|=r$. Every edge meets $S$.

First suppose every edge has exactly two sites of one fixed color $X$ and one of the other color. Paying $C$ and all $2v$ matched sites of color $X$ suffices, since every edge avoiding $C$ meets $S$ at least twice. With $d=3v-\tau$ this gives
$$
 v\le d+3r\le(1+3K)d,\qquad
 \tau\le(3-\alpha)v,\quad \alpha=1/14995.
$$

In the general case use the two colors $X,Y$. Let $F_X$ consist of edges avoiding $C$ whose intersection with $S$ consists of two $X$ sites. Their remaining site is in $Y$ outside $S$. Define $F_Y$ symmetrically. These families have **disjoint vertex sets**, because their possible sites are respectively
$$
 (S\cap X)\cup(Y\setminus S),\qquad
 (S\cap Y)\cup(X\setminus S).
$$
Thus $\nu(F_X)+\nu(F_Y)\le v$. One cover pays $C$, all sites of $(S\cap Y)\setminus C$ and a minimum cover of $F_X$. Indeed an uncovered edge would meet $S$ at least twice and only in $X$, hence exactly twice by the coloring. Interchanging colors gives another cover. Adding their costs and applying the first case to both subfamilies yields
$$
 2\tau\le 6r+(3v-r)+(3-\alpha)v.
$$
Therefore $\alpha v\le2d+5r\le(2+5K)d$, giving the claimed constant. This resolves the near-equality case left in the replacement argument below.

**Application at the original demand.** In BD.4 for $k=3$, write $v_h(P)$ for the residual matching number after exceptional-site removal $W_h$ and the payment $P$. For every $P$ the combined cost is bounded above by
$$
 |P|+\sum_h\min\{s, |W_h|+(3-\epsilon_0)v_h(P)\}.
$$
On any good height with $|W_h|=o(\delta g)$, B1 therefore forces
$$
 v_h(\varnothing)\ge
 \left(\frac14+\frac{\epsilon_0}{4(3-\epsilon_0)}-o(1)\right)\delta g.
$$
This follows by dividing the BD.4 lower bound after subtracting $|W_h|$. On the arithmetic lists below with $r_3(M)/M=o(\delta)$ the removal condition holds outside $o(M)$ heights by averaging. The matching lower bound still exceeds the cap $s\sim\delta g/48$. An upper estimate after shared payments is missing, so this does not establish (259).

[Exhaustive check](../erdos142-intersection/parity.py) · [Output](../erdos142-intersection/parity.log). For a fixed three-versus-three coloring, all 262,144 families were classified by the hereditary intersecting-family test. The 197,184 eligible families passed the replacement, disjointness and cost inequalities. This small check supplements the argument and does not verify the arithmetic classification by itself.

### A linear saving from disjoint replacements

Fix one residual family of three-site supports at an odd height, after pair payments and any preliminary deletions. Assume every intersecting subfamily has a two-site cover, as ensured by the removal below. Let $M_1,\ldots,M_v$ be a maximum matching, $U$ the sites outside it and $\tau$ the cover number. A replacement for $i$ is an edge consisting of one site of $M_i$ (its anchor) and two sites of $U$. Let $r$ be the maximum number of disjoint replacements. Then
$$
 \boxed{\tau\le 3v-\lceil r/4998\rceil.}
$$
This saving is independent of the total number of links. The constant is deliberately conservative.

**Anchored covers.** The family $F_i$ of edges meeting only $M_i$ among matched edges is intersecting, since otherwise two edges replace one. Call a replacement eligible if $F_i$ has a cover of size at most two including its anchor. Whenever $i$ admits a replacement it admits an eligible one. Indeed if a site has no replacement anchored there, the other two matched sites cover $F_i$, and every replacement is eligible. Otherwise every site is an anchor and a two-site cover must contain a site of $M_i$ to hit $M_i$ itself.

Take any $s$ disjoint eligible replacements $E_i$, necessarily on distinct indices. Choose corresponding covers $C_i$ containing their anchors. Start with all matched sites paid. We want to substitute $C_i$ for $M_i$ on many indices. Any edge meeting three distinct substituted blocks and avoiding all their anchors would allow those three matched edges to be replaced by their disjoint replacements plus this edge, impossible. For the same reason an edge meeting exactly two blocks $i,j$ of the entire matching and avoiding their anchors must meet $E_i$ or $E_j$ outside the matching. It therefore has exactly one site in each block and a third site in $U$ belonging to one of these replacements.

On the $s$ indices join such conflicting pairs. Charge a link to an index whose replacement contains that third site. At the charged index there are at most two choices of nonanchor matched site and two choices of external site. A fixed pair has at most six completions, by choosing which of three positions is the center and the sign of the defect. Hence at most $24s$ links occur. An independent set has size at least $s/49$ by the random-order bound. Substituting there is safe, since edges meeting just one matched block are covered locally, and every edge meets the maximum matching. Thus $3v-\tau\ge s/49$.

**Removing the eligibility restriction.** Take a maximal disjoint collection of eligible replacements of size $s$. Temporarily pay the $s$ corresponding matched blocks and their $2s$ external sites, and discard all incident edges. The remaining $v-s$ matched edges still form a maximum matching, since a larger one could be combined with the removed matched edges. Each remaining block now has at least one site without a replacement. Otherwise all its original sites were anchors and some originally eligible anchor still has a replacement avoiding the paid sites, contradicting maximality. So every surviving replacement is eligible in the reduced family.

From $r$ disjoint replacements at least $r-3s$ survive, losing at most $s$ indices and at most $2s$ further replacements through external sites. Applying the first step to the reduced family gives
$$
 3v-\tau\ge (r-3s)/49-2s=(r-101s)/49.
$$
Together with $3v-\tau\ge s/49$ this gives the stated bound by $r\le102\cdot49(3v-\tau)$ and integrality.

**Remaining structure.** If $3v-\tau=o(v)$ then $r=o(v)$. Pay the two external sites of each member of a maximal disjoint replacement family and all its matched blocks, costing at most $5r$. Every surviving edge now meets the remaining matched union in at least two sites by maximality. The residual cover number is still $3(v-r)-o(v)$. Thus the near-equality case addressed above reduces to supports with at least two matched sites. A linear saving in the other case alone does not prove (259).

### A sharp odd-defect example and simultaneous removal of exceptions

**The two-site lemma does not hold at every height on genuine maxima.** At $h=13$ take $A=\{0,2,3,8,9,11\}$ in $[0,12)$. The [finite check](../erdos142-intersection/sharp.py) verifies freeness and excludes all $\binom{12}{7}=792$ larger seven-site candidates. The full supports of $|x+z-2y|=13$ are
$$
  (0,2,11),\ (0,3,8),\ (0,9,11),\ (2,3,9),\ (2,8,9),\ (3,8,11)
$$
listed in increasing order irrespective of role. There are no repeated-site supports. Every two supports intersect. Each site appears three times, so two sites cover all six only if their incidence lists are disjoint. The only pairs never appearing together would give such a cover, and all fifteen pairs appear. Thus $\nu=1$ and $\tau=3$. The lift fits in $[0,36)$, outside the short-height regime at this source length.

**Persistence at short relative height.** For any free $B\subset[0,n)$ the set $A+36B$ is free, and its full defect-13 family is the disjoint union of $|B|$ copies of that example. A nonconstant high triple has absolute defect at least one before scaling, while the low contribution has magnitude at most 22, giving absolute defect at least 14. Thus $\tau=3\nu=3|B|$ exactly. For maximum $B$ this source has at least $r_3(36n)/6$ points by subadditivity. Scaling the set and height by any odd integer preserves the supports. The height can therefore have large prime divisors, though the sites then collide modulo those divisors. This does not produce near-maxima at the B1 accuracy. [Check output](../erdos142-intersection/sharp.log).

**A uniform replacement on long arithmetic lists.** Let $Y$ be any free source of size $t$ and $H$ an arithmetic progression of $M$ distinct positive odd heights. Put $K=6^{10}$ and discard at height $h$ all sites $a$ participating in any relation
$$
 D(a-b)=Jh,\quad b\in Y,\quad 1\le D\le K,\quad 1\le |J|\le20K.
$$
Call the discarded set $W_h$. Then
$$
 \sum_{h\in H}|W_h|\le 40K^2 t\,r_3(M).
$$
Indeed for fixed $a,D,J$ the admissible indices of the height progression are triple-free. A progression of indices gives a nonconstant progression of partners $b=a-Jh/D$ in $Y$. Sum over these choices. This also removes the repeated-site cases $D=1$, $|J|=1$.

The rational-separation certificate below now applies to every intersecting subfamily remaining at every height, simultaneously for all later pair payments and preliminary deletions. No injective reduction is required. For the local cost in (259) take a maximum matching of size $v_h$ after this removal and all payments, with $e_h$ links as below. An upper bound before removal, including the cap, is
$$
 \min\left(s,|W_h|+3v_h-\left\lceil v_h^2/(v_h+2e_h)\right\rceil\right),
$$
with zero saving when $v_h=0$. If $s\asymp t/L$ and $Lr_3(M)/M=o(1)$ the total cost of removal is $o(Ms)$. At a shrinking target fraction $\theta$ one instead needs $Lr_3(M)/M=o(\theta)$ for this error estimate to suffice. This transfers the local saving to the lists at the stated cost, without proving that the remaining matching and link counts meet (259).

### Two-site covers of intersecting arithmetic triples

**Computer-assisted lemma.** A pairwise intersecting family of nonconstant three-term arithmetic progressions in the rationals or in a prime field of characteristic greater than 31 has a vertex cover of size at most two. Edges are unordered supports. The bound on the characteristic cannot simply be dropped. The [finite evidence](../erdos142-intersection/README.md) includes counterexamples at 5, 7, 11, 13, 17, 19, 29 and 31. This lemma concerns intersecting families only.

**Reduction to the certificate.** Suppose no two vertices cover. Normalize an edge to $E=\{0,1,2\}$ by an affine map. There is a second edge $F$ meeting it in just one point $i$ since otherwise any two points of $E$ cover. Write $F=\{i,u,v\}$. Given any two distinct points $a,b$, the only possible completions are $2a-b,2b-a,(a+b)/2$. Thus $v$ has three choices as an affine function of $u$. A third edge $G$ avoids $i$ and contains one point each of $E-\{i\}$ and $F-\{i\}$ plus a completion. This gives $3\cdot3\cdot2\cdot2\cdot3=108$ seeds. Every edge meets the union of these three edges in at least two vertices, since they have no common vertex. Enumerate all completions of all pairs in the union. This includes edges with a new vertex outside the union.

[certify.py](../erdos142-intersection/certify.py) represents the resulting coordinates by integer pairs $(a,b)$ for $(au+b)/8$. There are at most three successive halvings. Only equality patterns matter. For each seed the program tests generic distinct forms and each rational collision value of $u$ separately. It rejects degenerate seeds, keeps distinct triples meeting the seed edges and searches for an intersecting extension without a two-site cover. At each recursive step any prospective cover pair of the current family must be avoided by some next edge. Both vertices of every such pair are already in the current union since there is no common vertex. Branch on the first avoiding edge in a fixed enumeration, dropping earlier avoiding candidates and retaining only candidates meeting the added edge. A branch with no available avoiding edge fails. A family with no cover pair triggers an assertion. The [run](../erdos142-intersection/certificate.log) exhausted 9,684 valid seed specializations, including generic cases, without this assertion.

**Transfer to primes.** For each seed include the point at infinity $(1,0)$ with the reduced homogeneous pairs representing the finite collision values. The largest coefficient difference is 192. Distinct collision values stay distinct modulo a prime exceeding 192 unless it divides a nonzero determinant of two reduced pairs. The certificate computes all such determinants, including those with infinity. None has a prime divisor larger than 113. For primes through 192 use [direct enumeration](../erdos142-intersection/primes.py) in the field. Reflection permits $i=0,1$ and the two remaining entries of $F$ are sorted. For each distinct pair consisting of the seed union and $F$, the program retries all eligible third edges on that union before the same extension search. The [output](../erdos142-intersection/primes.log) has no counterexample above 31.

**At any odd height.** Consider a pairwise intersecting family of three-site supports of $x+z-2y=\pm h$ on integers. If the sites are injective modulo a prime $p>31$ dividing $h$, the lemma applies immediately. Even without injectivity, failure of a two-site cover forces a pair of distinct sites $a,b$ with
$$
 D(a-b)=Jh,\qquad 1\le D\le6^{10},\qquad 1\le |J|\le20\cdot6^{10}.
$$
Indeed take three seed edges as above without normalizing. For each of at most 15 pairs in their union of at most six vertices choose an edge avoiding it. Each added edge adds at most one vertex. This subfamily still has no cover pair and has at most 21 vertices. Choose one signed equation per edge, with coefficient matrix $M$. The rational kernel of $M$ has no vector with all coordinates distinct by the rational lemma. Hence some coordinate difference vanishes on the entire kernel (a finite union of proper linear subspaces cannot cover a rational vector space, by taking the product of their nonzero defining linear forms). This difference belongs to the row span. Express it in a basis of $r\le20$ rows, since constants lie in the kernel. Restrict to $r$ independent columns. By Cramer's rule and the row norm bound $\sqrt6$, the common positive denominator and absolute numerators are at most $6^{10}$. Evaluating on the actual coordinates gives the claimed relation, with $J\ne0$ by distinctness.

**Saving on the local cost in (259).** Fix the paid pairs and discard their supports. Suppose only three-site supports remain. Take a maximum disjoint family of size $v$. For each matched edge collect the supports meeting that edge and no other matched edge. They intersect pairwise, since otherwise two could replace one. Call an index good when this local family admits a two-site cover. On the $b$ good indices put a graph by choosing one link between two matched indices for each support meeting at least two matched edges, retaining that link only if both indices are good. Let $e$ count distinct retained links. For any independent set of good indices replace each of their three payments by its two-site cover. Every support meeting several matched edges still meets a fully paid matched edge by its chosen link. Thus for $b>0$
$$
 \tau\le 3v-\left\lceil b^2/(b+2e)\right\rceil.
$$
The independent-set bound follows by taking vertices preceding all neighbors in a random ordering and applying Cauchy–Schwarz. On the injective prime lists above $b=v$. For arbitrary heights each bad local family contains a pair with the displayed rational separation. There is no claim that these witness pairs are distinct across indices. Dense links can reduce the guaranteed saving to one, and this does not prove (259).

### Removing mandatory pairs before the odd-defect cut

For triples take a free source $A$ after any preliminary deletions, a positive odd height $h$ with both rows fitting, and fixed paid pairs $P$. Let $F$ consist of the supports of $x,z,y\in A$ with $|x+z-2y|=h$ containing no paid pair. Write $L=\{x\in A:x+h\in A,\ \{x,x+h\}\notin P\}$, $R=L+h$, $U=A\setminus(L\cup R)$ and $d=|L|$. The two-site supports are exactly the unpaid distance-$h$ pairs. They form a matching because $A$ contains no triple of step $h$.

**Orientation rule.** No three-site support lies wholly in $L$ or wholly in $R$. For signed defect $+h$, a matched endpoint cannot be upper, since shifting it down gives a progression in $A$. If the shifted endpoint equals the center, the other endpoint must already equal the center, excluded here. Moreover if a matched endpoint and the center are both lower, shifting both up gives a progression. Its moved endpoint differs from its moved center, so it is nonconstant. Reflection gives the assertions for $-h$. In fact an all-matched support has two lower endpoints and an upper center or the reverse.

Let $F_U$ be the supports wholly in $U$. For $B=L,R$ define $G_B=\{e\cap U:e\in F,\ e\cap B=\varnothing\}$. No projected edge is empty by the rule. Then
$$
 d+\tau(F_U)\le \tau(F)\le d+\min(\tau(G_L),\tau(G_R)).
$$
The lower bound uses disjoint obligations. The upper deletes one whole side and then covers only unmatched sites. It applies directly to the local cost in (259) for this $P$.

**Independent choices.** Fix a minimum cover $X$ of $F_U$ and discard every support meeting $X$. Connect the mandatory pairs whenever one surviving support meets both. In each connected component $J$, group the remaining mixed supports (meeting matched and unmatched sites) that use only lower matched sites or only upper matched sites. Write $a_J,b_J$ for the minimum cover costs of their unmatched projections respectively. Deleting a uniform side in each component hits every all-matched support and every support using both sides. Hence
$$
 \tau(F)\le d+|X|+\sum_J\min(a_J,b_J).
$$
The same bound holds after minimizing over all covers $X$ of $F_U$. In particular if each component has at most one nonempty group for some minimum $X$, the lower bound is attained. This construction permits a different orientation in every component and height. It does not show that the summed costs fall below the target.

**Dense-bin consequence.** For a common $A,P$ and all positive odd heights up to $2q-3$ with $q\ge2$, each opposite-parity pair within one length-$q$ bin contributes once to a mandatory matching unless paid. Thus $|P|+\sum_h\tau(F_h)\ge\sum_i e_i o_i$ for the uncapped costs. With caps $s$ one still has $|P|+\sum_h\min(s,\tau(F_h))\ge\sum_h\min(s,d_h^{\rm full})$ where the full counts precede pair payments, since one paid pair removes at most one mandatory edge across this list. No parity balance is assumed, so the bound can vanish on a monochromatic source.

[Exact enumeration](../erdos142-mandatory-pairs/test.py) · [Counts](../erdos142-mandatory-pairs/test.log). For every maximum through length 15, odd height at most the length, and either no paid pair or one paid source pair, 7,783 tests verified the two uniform-side bounds. The lower bound was strict 1,172 times and the upper strict 291 times. The largest uniform-side excess observed was one. This does not bound that excess in general.

### Sparse blocks force cross-block progressions or pair costs

Fix $k\ge3$. Divide $[0,m)$ into consecutive bins of length $q$ with the last possibly short, $4\le q\le m$. Put $R=r_k(\lceil m/q\rceil)$ and $g=r_k(m)$. Take any surviving sites after common deletions. Write $T$ for their number, $a_i$ for their bin counts and $B=\sum_i\binom{a_i}{2}$. Fix any set $P$ of paid pairs. Count by $U$ increasing site tuples in $k$ distinct bins whose bin indices form an arithmetic progression and which contain no paid pair. Every consecutive second difference in a tuple has magnitude at most $2(q-1)$. For a free source at least one is nonzero.

For every $0\le p\le1$,
$$
 R\ge pT-p^2(B+|P|)-p^k U.
$$
Indeed sample sites independently with probability $p$. For every sampled same-bin pair, paid pair and unpaid tuple remove one member if still present. The survivors occupy different bins and their indices are free, proving the estimate by expectation. In particular if $T\ge 2R$, taking $p=2R/T$ yields
$$
 B+|P|+(2R/T)^{k-2}U\ge T^2/(4R).
$$
This is a lower bound on a shared payment, without any assumed factorization of the source.

**Scale for genuine maxima.** Write $v=\lfloor q/2\rfloor$. Then $g\ge Rr_k(v)/2$. Indeed $qX+Y$ fits for maxima of lengths $\lfloor m/q\rfloor,v$, and the low second differences have magnitude below $q$, forcing both coordinates affine separately. Increasing the quotient length by one at most doubles its rank. Thus for $q\to\infty$, $T\ge c g$ with fixed $c>0$, and $\max_i a_i\le q^{1-\epsilon}$ for fixed $\epsilon>0$, the digit lower bound gives $T/R\ge q^{1-o(1)}$ and $B=o(T^2/R)$. Either $|P|\ge T^2/(16R)$ or $U\ge 2^{-k-1}T(T/R)^{k-1}$ for all sufficiently large $q$. In particular a positive fraction of a maximum cannot occupy sparse bins whose occupied indices are free. This excludes the high-digit example below at its bin length $Q$ even if the low patterns vary independently from bin to bin.

**Odd defects with three distinct sites.** For triples instead match even to odd surviving sites disjointly inside each bin, using $a_i=\min(e_i,o_i)$ matched pairs there and $T=\sum a_i$. Use the same $B$ formula. Take as $U$ the number of unpaid triples in three bins in progression with odd defect $|x+z-2y|$. The displayed inequalities still hold. Sample the matched pairs as units. A paid pair between different units forbids their simultaneous selection, and payments within a unit are irrelevant. For any three retained units in bins in progression, choose the even left site, even middle site and odd right site. They have odd defect at most $2q-3$, and specify their three units uniquely. Hence the expected cost of deleting one unit for each sampled unpaid canonical triple is at most $p^3U$. This proves the assertion. These are actual mixed progressions in the doubled lift whenever both rows fit.

With $T\ge2R$, any subsequent height-dependent deletions covering those odd triples must satisfy
$$
 \sum_{h\le 2q-3,\ h\ \mathrm{odd}} |Z_h|
 \ge \frac{(T^2/(4R)-B-|P|)_+}{12R}.
$$
Indeed each fixed site at height $h$ belongs to at most $6T$ canonical triples. Choose its role, a unit for one specified other role and the sign. The last site is determined. Apply the sampling inequality to the canonical triples alone and divide their lower bound by $6T$. The resulting scale can be too small for (259), and parity mixing is an additional hypothesis. No bound for a single specified height follows.

**Stronger payment bound with local deletions.** In either version let $Z$ count all additional site payments with multiplicity covering the unpaid tuples, and put $T'=(T-Z)_+$. Then
$$
 |P|\ge \frac{(T')^2}{2R}-\frac{T'}{2}-B.
$$
Keep exactly $T'$ units untouched by the local payments. Join units sharing a bin or a paid pair. An independent set has at most $R$ members, since a progression in its indices would give an untouched unpaid tuple. In a uniform random ordering, the units preceding every neighbor are independent and have expected count $\sum_v(1+\deg v)^{-1}\ge (T')^2/(T'+2B+2|P|)$ for $T'>0$. Rearranging proves the bound. In particular with sparse bins, $T\ge cg$ and $|P|=o(T^2/R)$ one needs $Z\ge(1-o(1))T$. This aggregate bound may still fall below the sum of the individual caps.

### Almost complete phase matchings with no cycles

The third sites alone do not force a positive fraction of path endpoints in the three-rounding test below. There exist margin-three sets of size $t$ for which every phase requires $(1/3-o(1))t$ deletions to remove rounded triples. All projected edges are forced and the union is acyclic. These examples can have size $m^{1-o(1)}$ in $[0,2m-2]$. This exponent does not ensure proximity to a genuine maximum at the accuracy needed for joining.

**Construction.** Fix $n\ge2$. Starting with $W_0=0$, put
$$
 d_i=3W_{i-1}+3n+4,\qquad W_i=W_{i-1}+2d_i+3.
$$
Take all sums choosing one entry from $(0,d_i,2d_i+3)$ in each coordinate. The entries have residues $0,1,2$. The largest differing coordinate separates two sums by at least $d_i-W_{i-1}$. Thus all $3^n$ points are distinct with gaps at least three.

In an ordered triple of sums each coordinate is constant, runs through the three entries in either direction (defect $+3$ in both cases), or has absolute defect at least $d_i$. The last assertion follows by writing the entries as digit times $d_i$ plus three on digit two. A nonzero digit defect of magnitude one has correction zero or of the same sign, and larger magnitudes lose at most six. If $i$ is the highest coordinate of this last kind, the lower coordinates contribute at most $2W_{i-1}$ in magnitude and the higher ones at most $3n$. Hence the total absolute defect is at least four, in fact at least $W_{i-1}+3i+4$ using $3(n-i)$ above. Otherwise a nonconstant triple has defect three times the number of varying coordinates. Thus margin three holds and the only defects of magnitude three or four are single-coordinate lines.

**Cover bound.** Each line rounds to a progression in exactly the phase where its center has shifted residue zero. Its forced directed pair changes digit one to two, so the sum of digits increases strictly. Each phase has $n3^{n-2}$ lines by uniformity of the other digits modulo three. For a word $w$ with value $x$, the number of incident lines in phase $p$ equals the count of digit $(x+p+1)\bmod3$ in $w$. Each fixed digit count on uniform words has mean $n/3$ and variance $2n/9$. Thus the sum over all words of the positive excess of the incident count over $n/3$ is at most $3^n\sqrt{2n}$ by summing the three mean absolute deviation bounds. A cover of size $u$ must satisfy
$$
 n3^{n-2}\le nu/3+3^n\sqrt{2n},\qquad
 u\ge 3^n(1/3-3\sqrt{2/n}).
$$
One residue class of size $3^{n-1}$ covers. Every cover of the projected graph covers these lines, so the bipartite matching theorem gives the same lower bound on matching size. Taking all three matchings produces only $O(3^n/\sqrt n)$ paths and no cycles.

**Larger sources.** Let $W=W_n$, $Q=2W+5$, and add $Q B$ to this digit set for any ordinary triple-free $B$ in $[0,\lfloor m/Q\rfloor)$. A nonconstant high-coordinate triple has nonzero integer defect, even allowing repetitions, so its physical defect has magnitude at least $Q-2W=5$. The argument therefore applies separately in every copy, with phases permuted. Take $n=\lfloor\log\log m\rfloor$ and $B$ maximum. Since $W=O(n7^n)$ and $r_3(v)=v^{1-o(1)}$ by the digit bound, the total size is $m^{1-o(1)}$. However placing $\lfloor Q/3\rfloor$ as a potential low-digit length also gives
$$
 r_3(m)\ge |B|r_3(\lfloor Q/3\rfloor)
$$
by the same product argument. As $Q\asymp n7^n$, the ratio $3^n|B|/r_3(m)$ tends to zero. This explicitly separates the example from the near-maximum regime.

[Construction check](../erdos142-paired-span/cube.py) · [Output](../erdos142-paired-span/cube.log). Dimensions two through seven were checked for spacing, margin, rounded lines and exact incidence counts.

### Three simultaneous rounding tests for adjacent pairs

Let $C$ be $t$ increasing integers of margin three (gaps and absolute triple defects at least three), normalized to start at zero and end at $M$. For $p=0,1,2$ put
$$
 f_p(x)=\lfloor(x+p)/3\rfloor,\qquad
 R_p=r_3(1+f_p(M)),\qquad b_p=(t-R_p)_+.
$$
Count increasing triples in $C$ of absolute defect three with all residues distinct by $T_3$, and of absolute defect four with endpoints congruent modulo three by $T_4$. Then
$$
 T_3+T_4\ge\sum_p b_p.
$$
More precisely there is a selection of $\sum_p b_p$ distinct such triples, each represented by an ordered pair of its sites, forming disjoint directed paths and cycles on $C$ (including isolated vertices as paths). Every cycle has length divisible by three. The number of paths is $t-\sum_p b_p$.

**Proof.** Each $f_p$ is injective. For $x<y<z$ set $d=x+z-2y$ and take residues of $x+p,y+p,z+p$ in $\{0,1,2\}$. The images form a progression exactly when the residue defect equals $d$. For $d=3$ the center must have residue zero and the ends one and two. This occurs in exactly one phase if the residues are distinct, and never otherwise. For $d=4$ the center must be zero and both ends two. Congruent ends suffice since $d\equiv1\pmod3$ forces the required offset from the center. For negative defects complement the residues by $r\mapsto2-r$. Larger magnitudes cannot occur in the rounded progression. In particular no triple is used twice.

For every resulting progression choose arbitrarily one source pair directed from shifted residue zero to shifted residue two. Every vertex cover of this bipartite graph meets every rounded progression, so it costs at least $b_p$. The bipartite matching theorem gives $b_p$ disjoint edges, even if duplicate edges are merged. Choose one witnessing triple per edge. In the combined graph every residue is the tail class once and the head class once. Indegree and outdegree are at most one and each step decreases the original residue by one modulo three. This proves the decomposition and path count.

**Consequence at the joining scale.** For $M\le2m-2$ put $R=r_3(\lfloor2m/3\rfloor+1)$. Each residue class has at least $(t-R)_+$ sites and at most $t-2(t-R)_+$ sites. At least $t-2(t-\sum_p b_p)$ sites have both incoming and outgoing edges. Consequently if $R\le(2/3+o(1))t$, the three classes each have size $(1/3+o(1))t$ and all but $o(t)$ sites have both incidences, for every choice of projections. This is conditional on the displayed rank comparison. It does not assert that comparison on B1 lengths. For a first strict improvement $M<3S_1(t)$, at least $\min(3,3S_1(t)-M)$ phases have $b_p\ge1$ since $M+p<3S_1(t)$ on those phases.

[Finite check](../erdos142-paired-span/phases.py) · [Results](../erdos142-paired-span/phases.log). Across all normalized configurations of at least two points through span 24, the count rule and matching bounds passed for 387 configurations and 1,199 choices of phase and projection. Both residue qualifications matter. For example $(0,3,9)$ has defect three but contributes in no phase.

### An exact test for two residues in a shortest-span counterexample

For $t\ge2$, a margin-three configuration of span strictly below $3S_1(t)$ using at most two residues modulo three exists **if and only if** some shortest ordinary triple-free configuration $0=a_1<\cdots<a_t=S_1(t)$ has no directed path from $t$ to $1$ in the following graph.

* For a unit gap put $i+1\to i$.
* For $i<j<l$ with $a_i+a_l-2a_j=1$ put $i\to j$ and $l\to j$. For defect $-1$ reverse both arrows.

**Proof.** Normalize the margin-three configuration to start at zero. With residues in $\{0,1\}$ rounding down after division by three gives a shorter ordinary free configuration. Indeed rounded values increase strictly and a rounded progression would give original defect at most two in magnitude. This contradicts minimality. With residues in $\{0,2\}$ use ceilings instead. The same argument works because the entries have form $3a_i-b_i$ with $b_i\in\{0,1\}$. The rounded span must equal $S_1(t)$ and the original span must be exactly $3S_1(t)-1$, so $b_1=0,b_t=1$.

Conversely for any such shortest $a$, the unit gaps and unit defects retain margin three exactly when $b_u\le b_v$ on each arrow $u\to v$. For instance at defect $+1$ the inequality is $b_i+b_l\le2b_j$, equivalent for bits to both endpoint inequalities. Larger defects remain of magnitude at least four. Thus reachability forbids the required endpoint bits, and if the path is absent the indicator of the vertices reachable from $t$ works.

**Further constraint from genuine minimality.** For any working bits, the integers $a_i-b_i$ are strictly increasing by the gap arrows and have span $S_1(t)-1$. They must contain a progression. Unit defects retain their sign and absolute value at least one, so some defect $+2$ has endpoint bits both one and center bit zero, or some defect $-2$ has the complementary bits. In particular every successor-closed set containing $t$ and omitting $1$ must realize one of these two obstructions.

**Finite scope.** The [enumeration](../erdos142-paired-span/rigid.cpp) found the path on all shortest sources for $3\le t\le26$ ([counts](../erdos142-paired-span/rigid.log)). It uses the span search below with margin one and continues through all solutions at the first feasible span. Reflection reverses both vertex order and arrows, preserving the test. Counts include both orientations on equal outer gaps when distinct. The case $t=2$ follows directly. A [separate bit enumeration](../erdos142-paired-span/check_rigid.py) agreed on [2,162 configurations](../erdos142-paired-span/check_rigid.log) through span 16. The two-residue result does not extend the unrestricted span search beyond 20.

### A persistent gap when midpoint signs are fixed

In the adjacent-pair test below, fixing all midpoint signs changes the dilation question. For every $j\ge1$ there is a sign pattern on $5^j$ ordered points whose minimum integer spans with gaps and absolute defects at least $1$ and $3$ respectively are
$$
 9(17^j-1)/16\quad\text{and}\quad 25(17^j-1)/16.
$$
Thus tripling the first minimum overshoots the second by a fixed proportion, even for arbitrarily many points.

**Five points.** Use the signs of $0,1,4,6,9$. For odd margin $s\ge1$ the exact minimum is $8s+1$. Indeed for $0,b,c,d,e$ the signs and gap constraint give
$$
 b\ge s,\quad 2c\ge b+d+s,\quad e\ge2c+s,\quad 2d\ge b+e+s.
$$
Hence $e\ge b+d+2s\ge(3b+e+5s)/2$, so $e\ge8s$. Equality forces $b=s,d=5s,c=7s/2$, impossible for odd $s$. The witness
$$
 0,\ s,\ (7s+1)/2,\ 5s+1,\ 8s+1
$$
has signed defects in lexicographic index order
$((3s+1)/2,3s+1,6s+1,-2s,s,-2s-1,-s,2s,-s-1,(3s-1)/2)$.
In particular the two witnesses at margins one and three have spans 9 and 25.

**Iteration.** Start with a singleton. At each level use five consecutive copies of the preceding pattern. Triples from three distinct blocks have the five-point signs. For two points in an earlier block and one later require positive defect, and for one earlier and two later require negative defect. Fix the original margin $d_0\in\{1,3\}$ and let $W$ be the preceding minimum span. Every block has width at least $W$. Its five block starts must have gaps at least $2W+d_0$ by testing the first and last points of one block against the next start (use the ordinary gap for singletons). For positive cross-block signs take the two outer starts and the middle block's last point. For negative signs take the outer last points and the middle start. Thus every signed constraint on starts has margin at least $s=2W+d_0$. By the five-point calculation the total span is at least $8s+1+W$. Conversely use the displayed starts and five optimal blocks of width $W$. Within-block offsets change a defect by at most $2W$, and the start gaps ensure the required two-block signs with margin $d_0$. This attains $17W+8d_0+1$, proving the formulas by induction.

**Limits of rounding.** Even allowing independent floor or ceiling at every point after division by three fails on $(0,7,11,18)$ with margin three. The two interior points must round to $2$ or $3$ and $3$ or $4$. A $3$ gives a midpoint of $0,6$, and $2,4$ give a triple with $0$. This rules out a coordinatewise proof.

**Unrestricted comparison.** These patterns need not minimize span over all signs. Already $0,1,3,7,8$ has margin one and span eight. The [second exhaustive search](../erdos142-paired-span/search.cpp) finds $S_3(t)=3S_1(t)$ through $t=20$. It fixes both endpoints, reflects so the first gap is no larger than the last, and uses the smaller-size minimum span between each pair of chosen indices. Each placed pair excludes all third points violating the margin in any role. The first gap is at most half the span left after reserving the minimum width of the interior points. These prunings preserve a witness at the minimum. [Search output](../erdos142-paired-span/search.log) · [Rounding search](../erdos142-paired-span/rounding.py) · [Witness checks](../erdos142-paired-span/verify.py) · [Results](../erdos142-paired-span/verify.log). No asymptotic claim about unrestricted optimizers follows.

### Joining by adjacent pairs from two ordered configurations

For triples define $S_d(t)$ as the least span of $t$ increasing integers with all successive gaps and all absolute defects $|x_i+x_l-2x_j|$ for $i<j<l$ at least $d$. Thus $S_1(t)=a(t)-1$. The following three statements are equivalent.

1. A triple-free subset of $[0,2m)$ consists of $t$ disjoint pairs of consecutive integers.
2. $S_3(t)\le 2m-2$.
3. There are increasing triple-free configurations $A,B$ of size $t$ in $[0,m)$ with identical defect signs on every ordered index triple $i<j<l$, no such triple having absolute defect one in both, and no successive gap equal to one in both.

**Proof.** Write the pairs as $c_i+\{0,1\}$. Two starts at distance two give a progression, and distance one violates disjointness. With gaps at least three, a progression using two points from one pair is impossible, since its step would be one. For three different pairs the offsets contribute every integer in $[-2,2]$ to the defect. This proves the first equivalence by translating the least start to zero.

Given the configurations in 3, add corresponding entries to get starts. Each gap is at least three and like-signed defects add in magnitude to at least three. Conversely split each start into $\lfloor c_i/2\rfloor$ and $\lceil c_i/2\rceil$. Both lists are strictly increasing in $[0,m)$, and their gaps sum to the original gaps. Each defect differs from half the original defect by at most one, hence is nonzero with the original sign. The two defects sum to the original, proving the remaining conditions. In particular one may impose $B_i-A_i\in\{0,1\}$ without loss of existence.

**Quantitative use.** For two configurations with identical signs, mark all common unit triples and **all pairs of indices** at distance one in both configurations. Removing a hitting set of $u$ indices leaves a free construction of size $2(t-u)$ in $[0,2m)$. No new common unit pair can arise since distances of retained points do not change. Therefore any such hitting set costs at least $t-r_3(2m)/2$. With $g=r_3(m)$, finding configurations with $g-t+u=o(g/\log\log m)$ along the prescribed lengths below would suffice for the triple joining estimate there. For $A=B$ the conflicts reduce to those of the original height-one lift.

**Finite check.** [Search](../erdos142-paired-span/spans.py) and [output](../erdos142-paired-span/spans.log) give $S_3(t)=3S_1(t)$ for $2\le t\le16$. The upper bound follows by dilation. For the lower search, normalize the first point to zero and test spans from $S_d(t-1)+d$ upward. After appending $x$, exclude future points below $x+d$ and within distance $d-1$ of any $2x-y$ for earlier $y$. This checks every triple when its final point is chosen. With $j$ points already fixed, the next candidate must leave span $S_d(t-j)$ for the tail including itself. These exhaustive bounds use only previously determined smaller sizes. The computation gives no general equality. For example $m=7$ admits starts $0,3,9,12$, while four identical-source pairs would require even starts with gaps at least four, forcing $0,4,8,12$ and a progression.

### A shared budget for odd and even defects in triples

Let $A\subset[0,m)$ be triple-free of size $t$. Take a nonempty set $H$ of distinct positive odd heights at most $w$. For $h\in H$ consider source triples $x,z,y\in A$ with $|x+z-2y|=h$ or $2h$ respectively, allowing repeated sites. Use one common set $P$ of unordered distinct source pairs. At height $h$ let $U_h,V_h$ cover the odd and even families respectively after ignoring supports containing a paid pair. These are full families without clipping. The odd family is exactly the mixed obstruction for $2A,2A+h$ by alternating parity.

For each paid pair fix in turn its three roles (endpoints, or either site as center). Count possible third sites giving absolute defect in $H$ or $2H$ in that role. Let $D$ bound the total over roles per pair. Then
$$
 2\sum_{h\in H}(|U_h|+|V_h|)+2D|P|\ge |H|(2t-r_3(m+w)).
$$
If pairs are used **only** to excuse even supports and $U_h$ covers every odd support, the coefficient $2D$ improves to $D$.

**Proof.** A role and third site determine a unique height and defect type since $H$ and $2H$ are disjoint. Charge each paid odd triple to a witnessing pair and delete one source per such triple, in addition to $U_h\cup V_h$. The remaining set $B$ satisfies $B\cap(B+h)=\varnothing$ since a difference $h$ gives an odd defect with repeated site. In $B\cup(B+h)$ any mixed progression has source defect of absolute value $h$ or $2h$ by the second difference of its binary row labels. Only $2h$ remains. Its signed defect uniquely fixes the alternating labels, so a paid even triple with specified center and unordered endpoints yields at most one physical progression. Delete one physical site per such progression. The resulting free set has size at most $r_3(m+w)$. Each charged odd triple costs at most two physical sites and each even triple at most one. Sum over heights using the role count. This also proves the improved coefficient.

If all heights are multiples of an odd $q$ and $A$ is injective modulo $q$, take $D=3$ since every role determines the missing residue. More generally take three times the largest column occupancy. For $t=r_3(m)$ and $r_3(w)=o(t)$, subadditivity gives $2t-r_3(m+w)\ge(1-o(1))t$. Thus if the full odd covers cost $o(|H|t)$ in total, even covers of total cost $o(|H|t)$ require $D|P|\ge(1-o(1))|H|t$. This rules out a simultaneous cheap payment at scale $|H|t/(DL)$ for $L\to\infty$. It gives no contradiction for the odd family alone in (259). The injectivity condition is optional and is not asserted for a general optimizer.

### Intersections of competing residue covers

Use $A,t,L$ as below and fix $C>0$. From the primes up to $\exp(CL)$ one can remove $O_{k,C}(L^{11})$ primes depending only on $A$ so that the following holds simultaneously for **every** height, preliminary deletion, shared pair payment $P$ and residual family $F$ of nonempty supports of size at most $k$ on $A$. Write $c=\tau(F)$ and let $c(q)$ count whole classes as below.

If $q_1,\ldots,q_{k+1}$ are pairwise coprime products of at most $L$ distinct surviving primes each and $c(q_i)\le\alpha t$ for every $i$, then
$$
 c\le {k+1\choose2}t\big((\alpha+L^{-2})^2+L^{-2}\big).
$$

**Proof.** Write $e=L^{-2}$. Apply the single-law argument below to the uniform law on $A$, allowing products of up to $2L$ primes. Explicitly, for $u$ pairwise coprime products whose total variation errors exceed $e$, (88) gives $2ue^2\le O_{k,C}(1+L\sqrt u)$ while their product is at most the source length. The first $u$ past a sufficiently large constant times $L^{10}$ still has log product $O_C(L^{12})=o(\log m)$, so a maximal such collection uses $O_{k,C}(L^{11})$ prime factors. Remove them. This ensures error at most $e$ both for each $q_i$ and for $q_iq_j$ with $i\ne j$.

Take minimizing covers $B_i$ in $A$. The selected fraction of all residues modulo $q_i$ is at most $\alpha+e$. By the Chinese remainder theorem and the product error, $|B_i\cap B_j|/t\le(\alpha+e)^2+e$. Every support hits all $k+1$ covers. Since it has at most $k$ sites, some site lies in two covers. Hence the union of pairwise intersections covers $F$, proving the bound.

**Adaptive choices at the B1 scale.** Fix $s\asymp t/L$ and $K={k+1\choose2}((sL/t+1)^2+1)$. For each height and each $P$, either $c\le Kt/L^2$ or all products with $c(q)\le s$ meet a set of at most $kL$ primes. Indeed take the prime factors of a maximal pairwise coprime collection of cheap products. Modulus one cannot be cheap for a nonempty family when $s<t$. In particular at most $k$ single surviving primes are cheap at that height. The small hitting set may depend on both height and payment.

For (259), consider a proposed payment $P$ and heights on which there are $k+1$ such alternatives for the **same residual family**. Replace the local choices on all those heights by the intersection covers. Their total cost is at most $Kt/L^2$ times their number, with $P$ unchanged. This saves a factor of order $L$ against the cap there. It does not establish that competing covers exist, and if the right side of (259) is much smaller than $|H|t/L^2$, even that cost can be too large.

**Higher intersections.** For any fixed integer $a\ge2$ remove instead $O_{k,C,a}(L^{4a+3})$ primes by the same argument with error $L^{-a}$ and products of at most $aL$ primes. Given $k(a-1)+1$ pairwise coprime cheap alternatives at one height, each support has a site in at least $a$ covers. Taking the union of all $a$-fold intersections gives
$$
 c\le {k(a-1)+1\choose a}t\big((s/t+L^{-a})^a+L^{-a}\big)=O_{k,a}(t/L^a)
$$
for $s\le t/L$. Thus if $D\le L^d$ for fixed $d\ge0$, any fixed integer $a>d+1$ would suffice for (259) given these alternatives at every height with $P=\varnothing$ and $s\asymp t/L$, $s\le t/L$. The required existence remains unproved.

### Cost of residue covers after a fixed shared pair payment

Use the divisible lengths below, $L=\log\log N$, a maximum source $A$ of size $t$ and any nonempty finite height list $H$. Fix the shared pair set $P$ and all preliminary deletions. Write $F_h$ for the residual support family on $A$ after discarding words paid by $P$. Every support is nonempty of size at most $k$. Let $c_h=\tau(F_h)$ and let $c_h(q)$ be the least number of sites of $A$ paid by a cover that selects whole residue classes modulo $q$ within $A$. This counts even inactive sites in selected classes. For fixed $b,C>0$ and $\eta=L^{-b}$ the following holds.

From any list of distinct primes $p\le\exp(CL)$ remove $O_{k,b,C}(L^4\eta^{-5})$ primes. For **every** product $q$ of at most $L$ distinct remaining primes, all but at most $\eta |H|$ heights satisfy
$$
 c_h<\eta t\quad\text{or}\quad c_h(q)\ge (1/k-2\eta)t.
$$

**Proof.** On heights with $c_h\ge\eta t$ fix a maximal disjoint family of supports. Its union covers, hence it has at least $\eta t/k$ members. Pick one member uniformly and one of its sites uniformly. This law $\mu_h$ has atoms at most $k/(\eta t)$ and assigns every cover probability at least $1/k$. On other heights take $\mu_h$ uniform on $A$. Write $\nu$ for the uniform law on $A$. For any law $\lambda$ write $e_q(\lambda)$ for the total variation of its reduction modulo $q$ from uniform.

For each law $\lambda$ separately call a product bad if $e_q(\lambda)>\eta$. For $u$ pairwise coprime bad products with product $Q\le m$ (source length), (88) with constant label gives
$$
 2u\eta^2\le \log(k/\eta)+O_k(\sqrt{\log(2Q)})
 \le \log(k/\eta)+O_{k,C}(1+L\sqrt u).
$$
Thus $u=O_{k,b,C}(L^2\eta^{-4})$. The first integer beyond this bound would still have $\log Q=O_{k,b,C}(L^4\eta^{-4})=o(\log m)$, justifying the size restriction. Let $R_\lambda$ collect all prime factors of a maximal pairwise coprime collection of bad products. It has size $O_{k,b,C}(L^3\eta^{-4})$ and meets every bad product.

Remove $R_\nu$ and every prime occurring in more than $\eta |H|/L$ of the sets $R_{\mu_h}$, counting heights with multiplicity. Double counting gives $O_{k,b,C}(L^4\eta^{-5})$ removed primes. Each surviving product meets $R_{\mu_h}$ for at most $\eta |H|$ heights by the union bound. Elsewhere both errors are at most $\eta$. A residue cover there has $\nu$-mass at least its $\mu_h$-mass minus $2\eta$, proving the claim.

**Consequence for (259).** For example take $b=2$, $s\asymp t/L$ and write $J$ for any set of heights with $c_h\ge t/L^2$. On any one surviving product the restricted total cost is at least
$$
 |P|+s\max(0,|J|-|H|/L^2).
$$
Thus a restricted witness below $\theta s|H|$ needs more than $(1-\theta-L^{-2})|H|+|P|/s$ heights with small residual cover. This applies to a common modulus with separately chosen classes. The primes removed can depend on $P$, and exceptional heights can depend on $q$. The argument gives no lower bound of this size for unrestricted covers or for a modulus chosen separately at each height. In particular it does not prove (259).

### Prescribed divisible lengths preserve the full halving gap

Fix $k\ge3$, write $r=r_k$, and put
$$
 D(N)=\frac{2r(\lceil N/2\rceil)}{r(N)}-1,\qquad L_N=\log\log N.
$$
For large $j$ put $X=2^j$, $B=\lceil(\log j)\exp((\log\log j)^{2/3})\rceil$.
Choose any integer $1\le d_j\le X/B$ in advance. Let $s=d_j\lfloor X/(Bd_j)\rfloor$ and take $S_j$ to be all multiples of $s$ in $[X-2s,2X]$. Thus $X/(2B)\le s\le X/B$ and there are $O(B)$ lengths. No evaluation of $r$ enters this list. Then
$$
 \limsup_{N\to\infty} L_N D(N)
 =\limsup_{j\to\infty}\max_{m\in S_j} L_{2m}D(2m).
$$

**Proof.** For $n=\lceil N/2\rceil\in[X,2X)$ use $m=s(\lfloor n/s\rfloor-1)$. Thus $s\le n-m<2s$ and $2m\le N$. Set $q=\lfloor X/(4s)\rfloor\asymp B$. The product of free maxima of lengths $q,2s$, with high digit multiplied by $4s$, fits in $[0,X)$. In each consecutive triple of a progression the low second difference has absolute value below $4s$, hence vanishes, and the high second difference vanishes too. Both coordinates must be constant. Therefore $r(X)\ge r(q)r(2s)$. By subadditivity and the digit bound used below,
$$
 0\le r(n)-r(m)\le r(2s)\le r(X)/r(q),\qquad
 \frac{L_N}{r(q)}\le O_k(1)\exp\big(- (\log\log j)^{2/3}+O_k(\sqrt{\log\log j})\big)=o(1).
$$
Also $r(2m)\le r(N)$. Consequently $D(2m)\ge D(N)-2/r(q)$. Since $0\le D\le1$ and $L_{2m}-L_N=o(1)$ uniformly, this proves the forward inequality. The reverse follows by restriction.

**Arithmetic specialization.** For example, take $d_j=\lfloor j/(2\log j)\rfloor!$. Its logarithm is at most $j/2$, so it fits for large $j$. Every source length tested splits into equal residue classes for every modulus up to $\lfloor j/(2\log j)\rfloor$. This equalizes ambient capacities only. Occupied counts may differ. At the original parent the same transfer gives $r(m)-r(N)/2\ge r(n)-r(N)/2-o(r(n)/L_N)$ with at least $s$ spare source positions.

This is an equivalence for the uniform joining rate. It supplies neither that rate nor an asymptotic formula. The shortest-source condition below is a separate choice and cannot be assumed simultaneously.

### Halving at prescribed source sizes with both endpoints forced

The two-piece test can use a shortest source, even though the strict score-rise argument below gives a growing subdivision. Put $a(t)=\min\{m:r_k(m)\ge t\}$. The digit lower bound ensures existence and unit increments give $r_k(a(t))=t$. Every maximum in this interval contains both endpoints, since otherwise translating if needed places it in a shorter interval.

Suppose $n=\lceil N/2\rceil$, $g=r_k(n)$ and $2g-r_k(N)\ge2\delta g$ at the B1 scale $\delta\asymp1/L$, $L=\log\log N$. At $m=a(g)$ already $2g-r_k(2m)\ge2\delta g-1$. We give a version with a prescribed sparse set of sizes and room for shifts without clipping.

For each large integer $j$ take $b_j=\lceil\log j\log\log j\rceil$ and prescribe
$$
 \mathcal T_j=\{2^j+\lfloor i2^j/b_j\rfloor:0\le i\le b_j\}.
$$
There is $t$ in this union with $g-t\asymp g/(L\log L)$: take the mesh point immediately before the largest point at most $g$, using the preceding block if needed. Indeed $g=N^{1-o(1)}$ and $\log\lfloor\log_2 g\rfloor=L+O(1)$. For $m=a(t)$,
$$
 n/4<m<n,\qquad n-m\ge n/L^{1+o(1)},\qquad
 2t-r_k(2m)\ge 2(\delta g-(g-t)).
$$
The first lower bound follows from $2r_k(\lfloor n/4\rfloor)\le g$ by two separated copies. The last follows from $2m\le N$.

**Room for translations.** Write $w=n-m$. Subadditivity gives $r_k(w)\ge g-t$. If $w<n/4$, use $q=\lfloor n/(2w)\rfloor$ and the product $2w A+B$ of maxima of lengths $q,w$. The low second differences have magnitude less than $2w$, forcing both coordinates affine separately. Hence
$$
 r_k(q)\le g/r_k(w)\ll L\log L.
$$
By the digit sphere bound $r_k(q)\ge q\exp(-O_k(\sqrt{\log(2q)}))$, so $q\le L^{1+o(1)}$. This proves the room estimate, which is immediate for $w\ge n/4$.

**At the original parent.** For every maximum $A\subset[0,m)$ and every positive odd $h\le2w-1$, both $2A$ and $2A+h$ fit in $[0,N)$. Removing $u$ sources from both copies to destroy every mixed progression forces
$$
 u\ge t-r_k(N)/2\ge\delta g-(g-t)=(1-o(1))\delta g.
$$
For triples this preserves (258) at the original demand $s=\lceil\delta g/48\rceil$ on any such list after preliminary deletions of at most $\delta g/4$ sources per height. Indeed the residual cover costs at least $(3/4-o(1))\delta g$ and (256) applies with the actual residual pair activity. The new source is a genuine maximum at $m$, not necessarily at $n$. No B1 score hypothesis at $2m$ is needed.

**Sufficient test independent of the selected parent.** Fix the mesh above before seeing any failure sequence. For every fixed $k$ it suffices to prove
$$
 2t-r_k(2a(t))=o(t/\log\log t)
 \quad(t\to\infty,\ t\in\bigcup_j\mathcal T_j).
$$
Equivalently for this test one can seek free sets of size $2t-o(t/\log\log t)$ in the specified doubled interval. A cheap two-row construction there would suffice. A1 failure would violate the estimate by the transfer above. The mesh has $O(\log j\log\log j)$ sizes per dyadic rank block. The inverse lengths encode extremal information, so this is a reduction for proving A1, not an independent asymptotic formula. The joining estimate on the mesh remains open.

### A subdivision gap at a strict rise

Assume $C_{H(M)}(M)\ge a r_k(M)$ for fixed $a>1$ along unbounded $M$. As below freeze $v=H(M)$, write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$ and $L=\log\log M$. Set
$$
 q=2^{\lceil\log_2 L\rceil},\qquad
 \mathcal D=\{q\}\cup\{q+2^i:0\le i\le\log_2 q\}.
$$
For all sufficiently large such $M$, there are an integer $n$ with $\log(M/n)=O_k(L^3)$ and $d\in\mathcal D$ such that
$$
 Q(n)\ge\sqrt a,\qquad Q(n)>Q(n-1),\qquad
 \log\frac{d\,r(\lceil n/d\rceil)}{r(n)}
 \ge c_{k,a}\frac{\log d}{L}
$$
for a constant $c_{k,a}>0$. Thus at the **same** length $r(n)=r(n-1)$ and every frozen winner contains both endpoints. The original price gives a ratio at least $\sqrt a-o(1)$, and rounding changes the log density comparison by at most $d/n$. This gets the order of B1's slope for one growing subdivision at a rise. It does not give a halving gap there.

**Proof.** Take $D=4k+4$ and the window $[m,x]$ of the next section. In particular $m=\lceil xe^{-DL}\rceil$, $Q(x)\ge a$, and $Q\le e^{1/L}Q(x)$ throughout. Suppose the assertion fails. Passing to a subsequence, all the displayed gaps over $d\in\mathcal D$ and rises in the window with $Q\ge\sqrt a$ are at most $\epsilon=o(\log q/L)$, with an empty maximum taken as zero.

Begin by moving left from $x$ to the first rise $x_0$, stopping at $m$ if needed. The log ratio increases by at most $1/L$. On any such move from $y$ to $t$ through non-rises with $Q\ge\sqrt a$, we have
$$
 \log(r(y)/r(t))\le \frac{2}{1-1/\sqrt a}\log(Q(t)/Q(y)).
$$
Indeed a rank increment to $j$ permits score increment at most one, giving a log ratio loss at least $(1-1/\sqrt a)/j$. Sum and use $\log(j/(j-1))\le2/j$. Thus $r(x)/r(x_0)=1+o(1)$ and $\log(x/x_0)=O_k(1)$. For the latter, two free copies of length $x_0$ at offsets zero and $2x_0$ fit if $x\ge 4x_0$ and give rank at least $2r(x_0)$. The low digits have second differences of magnitude below $2x_0$, so no mixed progression is possible. In particular $x_0>m$ is a rise. We restart the density comparison at $x_0$ because the initial move has no preceding subdivision.

From a rise $n>2qm$ move to $y=\lceil n/q\rceil$, then left through non-rises to $t$, the next rise or $m$. Repeat with $n=t$ until $n\le2qm$. There are $O_k(L/\log q)$ subdivisions by iterated rounded division. Each costs at most $\epsilon$ in log ratio because $F(n)\le qF(y)$. Hence throughout the procedure $Q\ge a e^{-o(1)}>\sqrt a$. As the window caps the total net increase, all leftward moves together gain $o(1)$ in log ratio. In particular the sum of their log-rank drops $R=\log(r(y)/r(t))$ is $o(1)$.

**Controlling the lengths of the moves.** For a move after subdivision of $n$, every $d\in\mathcal D$ with $d\le n/t$ satisfies
$$
 r(t)\le r(\lceil n/d\rceil)\le e^\epsilon r(n)/d
 \le e^\epsilon q r(y)/d .
$$
Thus $\log(d/q)\le R+\epsilon$. In particular $n/t<2q$ eventually, since otherwise the last grid point would imply $\log 2\le R+\epsilon$. If $n/t<q+1$, rounding gives $\log(y/t)\le1/q+q/n$. Otherwise take the largest admissible offset $2^i$. The next offset doubles, so
$$
 \log(y/t)\le q/n+\log(1+2^{i+1}/q)
 \le q/n+2(R+\epsilon).
$$
Summing either bound gives $o(1)$ since $L/(q\log q)=o(1)$. Two nearby subdivision counts alone would not justify the second bound for a long move.

**Contradiction.** Each subdivision increases log density by at most $\epsilon$, and each subsequent leftward move by at most its log length. Consequently the final $z\in[m,2qm]$ satisfies $\log(\rho_k(z)/\rho_k(x_0))\le o(1)$. But the prime-power comparison with $P=2\lceil v\log M\rceil$ gives
$$
 F(x_0)\le(x_0/z+P)r(z),\qquad Pz/x_0=o(1),
$$
because $\log P=(4k-3)L+O_k(1)$ and $x/x_0<4$. The same log-density gain is at least $\log a-o(1)$. This proves the assertion. The endpoint and price claims follow by the increment and price comparisons below.

**Remaining target.** It would suffice to prove a joining loss $o((\log d)/L)$ in relative terms uniformly on this list at high-ratio rises. The list has only $O(\log L)$ choices, but its members grow and the two-row obstruction (259) does not automatically apply.

### A halving gap at an endpoint or a simultaneous flat interval

Suppose $C_{H(M)}(M)\ge a r_k(M)$ for fixed $a>1$ along unbounded $M$. Freeze $v=H(M)$, put $L=\log\log M$ and write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$. A rise means $Q(t)>Q(t-1)$. After passing to a subsequence, one of the following holds at lengths with $\log(M/n)=O_{k,a}(L^3)$.

* There are rises $t$ with $Q(t)\ge\sqrt a$ and $\log(2r(\lceil t/2\rceil)/r(t))\ge c/L$ for some fixed $c>0$. In this case every frozen winner uses both endpoints, $r(t)=r(t-1)$, and the halving gap has B1's order.
* For a fixed $b>0$ there are integer intervals $[u,n]$ with $\log(n/u)=b/L+o(1/L)$ throughout which $Q\ge\sqrt a$ and $Q$ is nonincreasing. They obey
$$
 0\le F(n)-F(u)\le r(n)-r(u)=o(r(n)/L).
$$
Every score increase there occurs at a rank increase. In particular one free maximum and one frozen score winner at $u$ can each be placed at **every** shift from zero through $n-u$ in the larger interval with loss $o(r(n)/L)$ from their respective optima. These placements are alternatives and need not be disjoint.

**A starting point with little room for ratio growth.** Fix $D=4k+4$. Starting at $M$, move from $y$ to an integer $l\in[y e^{-DL},y)$ whenever $Q(l)>e^{1/L}Q(y)$. For any winner $Y$ at price $v$, independent retention with probability $v^{-1/(k-1)}$ followed by one deletion per surviving progression gives $r\ge v^{-1/(k-1)}F$ at that length. Hence at most $L\log v/(k-1)=O_k(L^2)$ moves are possible. At termination $x$ satisfies
$$
 Q(x)\ge a,\qquad Q(l)\le e^{1/L}Q(x)\quad (m\le l\le x),
 \qquad m=\lceil xe^{-DL}\rceil .
$$
In particular $\log(M/m)=O_k(L^3)$, and $m$ tends to infinity. All ratios in this window transfer to the original price with relative error $O_k(L^3/\log M)$ by testing the frozen winner and using its penalty bound $F/(k-1)$. Exact rises refer only to the frozen price.

**Descending through the window.** If the first alternative does not occur, the maximum of $\log(2r(\lceil t/2\rceil)/r(t))$ over rises $m\le t\le x$ with $Q(t)\ge\sqrt a$ is $o(1/L)$, taking an empty maximum as zero. Start at $x$. At the current $y$, go left to the largest such rise in $(m,y]$, or to $m$ if none exists. Equivalently stop at the first rise encountered going left, since $Q$ cannot decrease while moving left across non-rises. Call this move a slide. If its endpoint $t$ exceeds $2m$, next move to $\lceil t/2\rceil$ and repeat. Otherwise finish at $t$. There are at most $DL/\log 2+O(1)$ halvings by repeated rounded division. Each loses $o(1/L)$ in log ratio at most, since $F(t)\le2F(\lceil t/2\rceil)$. Thus $Q\ge a e^{-o(1)}>\sqrt a$ throughout the visited slides, justifying the rule inductively.

By the starting bound, all slide gains in $\log Q$ sum to $o(1)$. For any slide $[t,y]$, a positive increment of $F$ requires a rank increment, since otherwise the ratio rises. Each increment of $F$ is at most one. More precisely when $r$ goes from $j-1$ to $j$ across a non-rise, $Q$ falls by at least $(Q_{\rm old}-1)/j$. Thus the log loss is at least $(1-1/\sqrt a)/j$, at least $(1-1/\sqrt a)/2$ times $\log(j/(j-1))$ for $j\ge2$. Consequently
$$
 \sum_{\rm slides}\log(r(y)/r(t))=o(1).
$$

**Why the slides must cover appreciable length.** At the finishing point $z\in[m,2m]$, the finite prime-power comparison below with $P=2\lceil v\log M\rceil$ gives
$$
 F(x)\le(x/z+P)r(z),\qquad Pz/x=o(1).
$$
Indeed its weight is at least $P\log2-\log(P+1)\ge v\log x$ eventually, and $\log P=(4k-3)L+O_k(1)$. Hence the log-density gain from $x$ to $z$ is at least $\log a-o(1)$. Each halving contributes at most its log halving gap by rounding. Each slide contributes at most $\log(y/t)$. It follows that the slide lengths $\log(y/t)$ sum to at least $\log a-o(1)$.

Choose $b>0$ small enough that $(D/\log2+2)b<(\log a)/4$. Within the slides take consecutive pieces of log length $b/L$, dropping at most one shorter tail per slide. Use real log coordinates and round all endpoints down to integers, with exact integer slide endpoints retained. Each length changes by $O(1/m)$. There are $\Omega_{k,a}(L)$ whole pieces and their total log-rank drop is $o(1)$. One has drop $o(1/L)$. This proves the second alternative.

**Scope.** A1 failure therefore requires either the endpoint condition with the stronger halving rate or an interval with many near-optimal placements at that same precision. The proof gives no exclusion of the second case and does not transfer the simultaneous B1 bounds for other subdivisions to a rise.

### A strict record for the score ratio inside an exceptional region

Assume A1 fails with $C_{H(M)}(M)\ge a r_k(M)$, $a>1$ fixed, on unbounded $M$. Freeze $v=H(M)$, set $L=\log\log M$ and write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$. For any fixed $b>0$ there is a constant $c>0$ depending only on $k,a,b$ and an integer $N$ with $\log(M/N)=O_{k,a,b}(L^2)$ such that
$$
 Q(N)\ge a^{3/4},\qquad
 Q(t)\le Q(N)(t/N)^\sigma
 \quad(Ne^{-bL}\le t<N),\qquad \sigma=c/L^2 .
$$
The comparison includes **every integer** in this range. The original-price excess at $N$ is at least $a^{3/4}-o(1)$ in ratio, though the strict comparisons use the frozen price.

**Finding an earlier interval of low ratios.** Put $j_*=\lfloor\log_2 M\rfloor$. Set $s=\lceil(4k+3)\log_2 j_*\rceil$, and use the two-score proof below at price $2^s\ge v$. On indices between $j_*/2$ and $j_*-1$ its finite comparison and summation work unchanged with $j_*$ as size parameter. In particular $h=O_k(L)$ and
$$
 \log Q(t)\le\log(d_{j-2h}/d_{j+h})+O(j_*^{-2})
 \quad(2^j\le t<2^{j+1}).
$$

Choose $w=\lceil bL/\log 2\rceil+2$. Split the last $\lceil A L^2\rceil$ indices before $j_*$ into disjoint consecutive groups of $w+3h$ indices, ignoring a possible incomplete group. The total log-density drop over the whole range is $O(\sqrt A L)$ by (152). There are $\gg_{k,b} A L$ groups for sufficiently large $M$. Choose the fixed $A$ sufficiently large so some group has drop at most $(\log a)/3$. Removing $2h$ indices at its left and $h$ at its right leaves $w$ consecutive blocks with $Q(t)\le a^{1/2}$ throughout. Call their first left endpoint $T$.

Maximize $Q(n)n^{-\sigma}$ over $T\le n\le M$. Since $\log(M/T)\le 2 A L^2$ eventually, choose $2Ac<(\log a)/4$. Comparison with $M$ gives $Q(N)\ge a^{3/4}$. Thus $N\ge 2^w T$, proving the asserted range and the power comparison. Finally $v/H(N)=1+O_{k,a,b}(L^2/\log M)$ and a frozen winner has penalty at most $F(N)/(k-1)$ by deletion. Testing it at $H(N)$ gives the original-price assertion.

**Endpoint obstruction.** At this same $N$ one has
$$
 r(N)=r(N-1),\qquad F(N)>F(N-1).
$$
Indeed both increments are between zero and one and the rank increment is integral. If it were one, $F(N-1)\ge F(N)-1>Q(N)(r(N)-1)$, contradicting the strict ratio record. With rank fixed, strict score growth follows. Thus a maximum free set can omit either prescribed endpoint by translating a shorter maximum. In contrast every frozen score winner contains both endpoints, each of induced degree at most $v-1$ by integrality and the same strict score growth.

More generally, for every winner discard $l$ sites of the ambient interval at the left and $N-t-l$ at the right, where $t$ is in the record range and $0\le l\le N-t$. Let $u$ count discarded winner sites and $z$ count progressions destroyed. The retained score is at most $F(t)$, so
$$
 u-z/v\ge Q(N)\left[r(N)-r(t)+r(t)(1-(t/N)^\sigma)\right].
$$
This holds for all cuts of every winner, even cuts with unequal boundary lengths. Also for $2\le q\le e^{bL}$ and $t=\lceil N/q\rceil$, subadditivity gives
$$
 \frac{q r(t)}{r(N)}\ge
 (N/t)^\sigma\,\frac{q F(t)}{F(N)}\ge (N/t)^\sigma .
$$
Here $T$ and $N$ are integers, and all comparisons concern a single frozen score function.

**Multiplicity of records.** In fact at least $(a^{3/4}-a^{2/3})r(T)$ distinct lengths satisfy the same conclusions with $a^{2/3}$ in place of $a^{3/4}$. Follow the running maximum of $Q(n)(T/n)^\sigma$ from $T$ to $M$. Its initial value is at most $a^{1/2}$ and its final value is at least $a^{3/4}$. Every positive jump is at most $1/r(T)$, since the rank is nondecreasing, the weight decreases and $F$ increases by at most one. Count the jumps ending above $a^{2/3}$. Each lies beyond the entire low interval and enjoys the same earlier-length comparison. By the digit lower bound and $\log(M/T)=O(L^2)$ their number is at least $M^{1-o(1)}$. They need not be consecutive.

**Scope.** The subdivision exponent is of order $1/L^2$, weaker than the $1/L$ in B1. The endpoint constraints have not been proved at the B1-selected length. A sufficient alternative to B1 would be to exclude simultaneous strict records with the displayed cut inequalities at this weaker slope.

### Two score values certify a whole interval of lengths

This addresses the extension test below on full intervals. Fix $k\ge3$, a large integer $J$ and an integer $s$ with $(4k+2)\log_2 J\le s\le J/10$. Set
$$
 v=2^s,\quad P=2^{s+\lceil3\log_2 J\rceil},\quad
 h=\log_2 P+\lceil2\log_2 J\rceil+1,\quad
 z_i=C_v(2^i)/2^i .
$$
Keep the **same** price $v$ throughout this window. For $J\le j<2J$ compute
$$
 U_j=(1+2^{-h})z_{j-h},\qquad
 L_j=z_{j+h}/(1+2^{1-h}P),\qquad
 E_j=\log(U_j/L_j).
$$
These numbers require no input ranks. No efficient evaluation of the two score optima is asserted. Every $2^j\le N<2^{j+1}$ satisfies
$$
 L_j\le r_k(N)/N\le C_v(N)/N\le U_j .
$$
In particular any $Y\subseteq[N]$ of size at least $(1+\gamma)r_k(N)$ satisfies the finite bound
$$
 e_k(Y)\ge v\,r_k(N)\big(1+\gamma-e^{E_j}\big)_+.
$$
The same certificate bounds $C_{H(N)}(N)/r_k(N)$ by $e^{E_j}$ since $v\ge H(N)$ eventually.

**Finite comparison.** For lengths $b\le 2^{3J}$ and any positive integer $a$,
$$
 C_v(b)\le (b/a+P)r_k(a).
$$
Use the prime powers $p^t\le P$ with weights $\log p$ from “Elementary selection with a variable slope”. Their total weight is at least $P\log2-\log(P+1)\ge v\log b$. For stride $p^t$, partition each residue row into blocks of $a$ sites and a possible tail. There are at most $b/a+p^t$ blocks. Delete one point per internal progression. Its step must be divisible by the stride, so any one progression is charged total weight at most the logarithm of its step, at most $\log b$. Averaging proves the comparison. Taking $b=2^{j+h}$ and $a=N$ gives the lower endpoint. For the upper endpoint simply split $[N]$ into intervals of length $2^{j-h}$ and a possible tail, dropping cross-interval penalties. The extension estimate follows by testing $Y$ at price $v$.

**How many blocks fail the certificate?** Uniformly for $J\le j_0<j_0+M\le2J$,
$$
 \sum_{j=j_0}^{j_0+M-1} E_j
 \ll_k h\sqrt{M+3h}+M/J^2 .
$$
Indeed $z_i$ is nonincreasing by halving at fixed price. The preceding finite comparison gives $z_i\le(1+P2^{-h})d_{i-h}$ for $i\ge h$ in range, where $d_i=r_k(2^i)/2^i$, and $z_i\ge d_i$. Therefore $E_j\le\log(d_{j-2h}/d_{j+h})+O(J^{-2})$. Each nonnegative consecutive log drop occurs at most $3h$ times. The digit product estimate (152) bounds their entire sum by $O_k(\sqrt{M+3h})$.

**A simultaneous conclusion.** Take $s=\lfloor J^{1/4}\rfloor$ for sufficiently large $J$. Mark exactly the blocks with $E_j>J^{-1/8}$. There are $O_k(J^{7/8})$ marked blocks. On all remaining lengths, for any fixed $\gamma>0$ eventually, every extension of any maximum by at least $\gamma r_k(N)$ sites creates at least
$$
 (\gamma/2)\,2^{\lfloor J^{1/4}\rfloor} r_k(N)
$$
progressions. This exceeds every fixed polylogarithmic multiple of the rank. At the same lengths $J(p_*)=o(1)$ in the notation of the site sampling test below. Indeed take $G=H^{1/(k-1)}J$ there. Then $p_*G=J$, $G$ is polylogarithmic, and $G^{k-1}\le v$ eventually. Hence $M_{[N]}(p_*)/p_*\le(1+o(1))C_v(N)\le(1+o(1))r_k(N)$.

**Remaining gap.** This certifies full intervals including the critical sampling scale, but only on the unmarked blocks. A marked block need not have an actual rank discrepancy. The two scores may straddle a large drop in density. An unbounded sequence of actual exceptions could still lie entirely within the marked blocks.

### The critical sampling obstruction

Write $p_*=H^{-1/(k-1)}$, $H=H(N)$ as in A1. For a source $V\subseteq[N]$ use $M_V(p)$ for the expected free rank after independent site sampling, with every progression induced on $V$ included. Let $r_V$ be its free rank. On the arithmetic sources constructed in “A gap at the original counting scale” one has simultaneously
$$
 |V|=N^{1-o(1)},\qquad C_H(V)=r_V,\qquad
 \liminf_{N\to\infty}\frac{M_V(t p_*)}{t p_* r_V}
 \ge 1+\frac{\exp(-2t^{k-1})}{k-1}
 \quad\text{for every fixed }t>0.
$$
Yet $M_V(p)/(p r_V)\to1$ whenever $p/p_*\to\infty$. Thus even knowing the entire comparison above the critical scale and exact equality at price $H$ does not yield the desired endpoint bound for general induced sources.

**Lower bound.** In the digit construction let $A$ contain $k-1$ roles and $U$ the remaining one. Each progression meets $U$ exactly once, each site belongs to $\Delta$ progressions with $H\le\Delta<2H$, and $|U|=r_V/(k-1)$. Keep all sampled sites of $A$. A sampled $y\in U$ may be added if none of its $\Delta$ incident progressions has all other sites sampled. These avoidance events are decreasing on the independent bits of $A$, so their joint probability is at least $(1-p^{k-1})^\Delta$ by the elementary positive correlation argument in the digit section. All such insertions are simultaneous. Therefore
$$
 M_V(p)\ge p r_V+p|U|(1-p^{k-1})^\Delta .
$$
At $p=t p_*$ the last probability is at least $(1-t^{k-1}/H)^{2H}$ eventually. The excess also holds with probability tending to one up to an $o(1)$ relative error by the variance bound below.

[Proof of the upper bound above the critical scale](ERDOS_142.md#the-critical-sampling-obstruction)

**A necessary full-interval test allowing interacting insertions.** Let $A$ be any maximum free subset of $[N]$, $r=|A|$, and let $U$ be disjoint from $A$ with $|U|\ge\gamma r$, $\gamma>0$ fixed. Suppose at most $C H r$ progressions lie in $A\cup U$ for fixed $C>0$. No restriction on the number of sites of $U$ on one progression is needed. At least half of $U$ have degree at most $2kCH/\gamma$ there by the degree sum. Order all sampled sites of $A$ first, then all sampled sites of $U$ in any fixed order. Keep a sampled site if no progression ending there has all earlier members sampled. This rule produces a free set because the last member of any fully sampled progression is rejected. All sampled sites of $A$ survive. By the same decreasing-event bound,
$$
 \liminf_{N\to\infty}\frac{M_{[N]}(t p_*)}{t p_* r}
 \ge 1+\frac{\gamma}{2}\exp(-2kCt^{k-1}/\gamma).
$$
In particular a proof of $J(p_*)=o(1)$ must establish that for every fixed $\gamma>0$ adjoining $\lceil\gamma r\rceil$ sites to **any** maximum creates $\omega(Hr)$ progressions uniformly whenever such extensions exist. A1 alone gives only the lower bound $(\gamma-o(1))Hr$ by testing the enlarged set. This identifies a stronger supersaturation requirement introduced by the endpoint strategy. It does not settle whether the requirement holds on intervals.

### A test using only free sets in random subsets of the interval

This separates the bounded-price alternative below from the growing-price alternative. Here we sample **sites**. Keep each integer of $[N]$ independently with probability $p$, obtaining $S_p$. Write $R(S)$ for the largest size of a free subset of $S$, and $K(S)$ for the intersection of all such maximum subsets. Put
$$
 M(p)=\mathbb E R(S_p),\quad
 \phi(p)=\frac{\mathbb E[R(S_p)-|K(S_p)|]}{M(p)},\qquad
 J(p)=\int_p^1\phi(u)\,\frac{du}{u}.
$$
The numerator counts, in expectation, how many sites of any one maximum can each be omitted in another maximum. They need not be simultaneously omissible.

**Exact identity and comparison.** With $r=r_k(N)$,
$$
 J(p)=\log\frac{M(p)}{pr},\qquad
 C_{p^{1-k}}\ \le\ \frac{M(p)}p\ \le\ (1+o(1))C_{G^{k-1}}
 \quad\text{if }pG\to\infty
$$
for $0<p\le1$ and $G$ at most a fixed power of $\log N$. The identity and lower bound hold with no scale restriction.

Indeed, removing a present site decreases rank by one exactly when that site belongs to $K$. Differentiate the finite product expectation one coordinate at a time, then multiply by $p$ to get $pM'(p)=\mathbb E|K(S_p)|$. Integrate the logarithmic derivative of $M(p)/p$ using $M(1)=r$. For a fixed $Y$, intersect with $S_p$ and delete one site per remaining progression. This gives $M(p)\ge p|Y|-p^k e(Y)$, proving the lower comparison.

For the upper comparison put $z=(pG)^{-1/2}$ and $w=1/(pz)$. The free subsets of a maximum in $S_p$ contribute $(1+z)^{R(S_p)}$ to its weighted free-set sum. If $a_j$ counts free $j$-sets in the original interval, Jensen gives
$$
 M(p)\log(1+z)\le \log\mathbb E(1+z)^{R(S_p)}
 \le\log\sum_j a_j(pz)^j
 \le(1+o(1))pz\,C_{G^{k-1}}.
$$
The last step is the weighted record bound in “Small-set counts and the penalized optimum”, since $w\to\infty$ and $G/w=\sqrt{pG}\to\infty$. Divide by $\log(1+z)\sim z$.

**Exact bounded-price criterion.** The following are equivalent along any sequence of lengths.

* $C_v/r\to1$ for every fixed $v>1$.
* $J(p)\to0$ for every fixed $0<p<1$.
* $R(S_p)/(pr)\to1$ in probability for every fixed $0<p<1$.

For the first implication choose $G\to\infty$ sufficiently slowly by diagonalization over positive integers, capped at $\log N$, so $C_{G^{k-1}}/r\to1$. The reverse follows using $p=v^{-1/(k-1)}$. For the probability statement, the product variance bound gives
$$
 \operatorname{Var}R(S_p)
 \le (1-p)\mathbb E|K(S_p)|\le M(p).
$$
Indeed expose site bits successively and apply conditional Jensen to each martingale difference. The sum of their second moments is bounded by the sum of the expected variances in individual bits with all other bits fixed. Each such variance is $p(1-p)$ times the indicator that adding that bit raises the rank. Thus $R/M\to1$ in probability whenever $pr\to\infty$, proving both directions. In particular a persistent excess at a fixed price forces a proportional rank gain with high probability at a fixed sampling probability.

**Where A1 still needs work.** Put $p_*=H^{-1/(k-1)}$. If A1 fails by a factor $a>1$ but every fixed-price comparison holds, then
$$
 \int_{p_*}^{b_N}\phi(u)\,\frac{du}{u}\ge\log a-o(1)
$$
for some $b_N\to0$ with $b_N/p_*\to\infty$. Choose $b_N$ by the same diagonal procedure so $J(b_N)=o(1)$, taking the maximum with $\sqrt{p_*}$ if necessary. The lower comparison gives $J(p_*)\ge\log a$. In contrast A1 implies $J(p_N)\to0$ whenever $p_N/p_*\to\infty$ by taking $G=1/p_*$. This last conclusion does not reach $p_*$. A sufficient target is $J(p_*)=o(1)$, but no necessity at that exact endpoint is claimed. A failure of the bounded-price criterion alone would already disprove A1, without deciding the original asymptotic question.

### What failure forces at a single price

Fix $k\ge3$. Suppose $C_H\ge a r$ along unbounded lengths, where $a>1$ and $r=r_k(N)$. Pass to a subsequence. At least one of the following holds.

1. Some fixed $v_0>1$ has $C_{v_0}\ge(1+\epsilon)r$ for fixed $\epsilon>0$. Its winner has at least $(1+\epsilon)r$ sites and maximum progression degree at most $v_0$. Conversely a set of this size and bounded maximum degree implies fixed-price failure, by testing at a sufficiently large constant price.
2. For any fixed $0<\theta<1$ there are prices $v\to\infty$ with $v\le e^B H$ for fixed $B$, and $C_v\ge(1+\epsilon)r$. Write $m=|Y|$ for a winner at $v$ and $P=e(Y)/v$. Define
$$
 W(v)=(1+\log v)(1+\log(1+\log v))^2 .
$$
Then $P\gg m/W(v)$. In **every** winner, discard all sites of original degree at least $\theta v$. One may also discard any further $\lfloor P\rfloor$ sites. Even after excluding any $\lfloor v/W(v)^2\rfloor$ positive step sizes, there is a subset of $\gg P$ surviving sites each lying in $\gg v/W(v)$ surviving progressions inside the subset. The constants may depend on $k,a,\theta$.

**Selecting the price.** Assume case 1 does not occur, so for every fixed $b$, $C_{\exp b}/r\to1$. Use the deterministic high-degree deletion result below with $c=k/\theta+1$. For each $x=\log v$ choose the winner and the deletion of at most $cP$ sites minimizing the remaining penalty $T(x)$. Finite tie rules give measurable choices. Write $C(x)=C_{\exp x}$. Except at finitely many crossings $P=C'(x)$ for every winner. The result below gives
$$
 \int_0^{L+B} T(x)\,dx\ge\gamma C_H,\qquad L=\log H .
$$
By (54), $C(L+B)\le A C_H$ for a fixed $A$. Since $T\le P$, the region $C(x)\le(1+\epsilon)r$ contributes at most $\epsilon r$. The region $T<\eta P$ contributes at most $\eta A C_H$. The region $T<\eta C_H/W(e^x)$ contributes at most $\eta C_H$ because the reciprocal weight integrates to one on $[0,\infty)$. Choose positive $\epsilon,\eta$ so these bounds sum to less than $\gamma C_H$. Choose a point outside their union and outside the crossing set. Its price tends to infinity by the exclusion of case 1. All winners there have the same $P,m$, with $m\le k C(x)/(k-1)$ by the degree bound.

The prescribed deletions fit the budget by the degree sum $k vP$. At least $\eta vP$ progressions survive. A single step has at most $m$ starts, so all forbidden steps cost at most $mv/W(v)^2=o(vP)$. Now repeatedly remove sites of remaining degree below $\eta vP/(4m)$. This costs at most $\eta vP/4$ edges. At least $\eta vP/2$ remain eventually. The degree cap $\theta v$ gives $\gg P$ remaining sites and the minimum degree is $\gg v/W(v)$, as claimed.

**Arithmetic consequence.** In case 2 write $d$ for the resulting minimum degree. From **any** site in this subset one can grow any prescribed abstract tree of $k$-sets built by attaching one edge at a time at one existing vertex, adding $k-1$ fresh vertices. Up to $c_k\sqrt d$ edges can be grown so that the only ordinary $k$-progressions on the chosen vertices are precisely the tree edges, with distinct steps. The attaching vertex's position within the ordered progression is not prescribed.

Indeed with $s$ sites already used, at a specified attachment $z$ there are at least $d$ incident choices. At most $\binom k2 s$ also meet another old site. Any extra progression using two old sites and a new one fixes that new coordinate from two old coordinates and their slots and the new slot, giving $O_k(s^2)$ forbidden choices since $z$ and a new coordinate determine at most $\binom k2$ edges. An extra progression with just one old site $y$ must use at least two new coordinates $z+i h,z+j h$, with nonzero distinct bounded offsets and proposed step $h$. Fixing their slots and the slot of $y$ gives $y=z+\lambda h$ with fixed rational $\lambda$. If $y\ne z$ there is at most one $h$ per pattern. If $y=z$ the progression uses all $k$ sites of the new edge. There are only $k-1$ fresh sites. Avoiding used steps costs at most $ks$ further choices. Thus $O_k(s^2)<d$ suffices.

For a fixed positive integer $R$, the first $\lfloor\log d/(2\log(2R+1))\rfloor$ steps can also be required to satisfy no nonzero integer relation with coefficients of magnitude at most $R$. At stage $j$ at most $2R(2R+1)^j$ new step values are forbidden by relations using the new step, each costing at most $k$ incident choices. Their total cost at any such stage is $O_{k,R}(\sqrt d)$. This works also for a star centered at the original site. It quantifies the diversity of steps even after the arbitrary step exclusions.

**Limitation.** This is a necessary alternative. The tree argument uses minimum degree and the arithmetic of progressions, and gives no contradiction to optimality by itself. The bounded-price case does not supply growing trees by this argument.

### A positive penalty survives high-degree deletions

Fix $k$ and a constant $c>1$. Let $x=\log(1/p)$, $L=\log H$, $\ell=\log L$ and $C(x)=C_{\exp x}$, extended by $r=r_k(N)$ for $x<0$. Sample as below with any $D/\ell^2\to\infty$. From any sampled winner $Y$ remove **any** set of at most $c\,t_J(Y)$ sites and call the remainder $R$. The choice may depend on the sample. Write $T_R(x)=\mathbb E t_J(R)$. The following bound also holds deterministically, using an exact winner for $C(x)$ and replacing $t_J(Z)$ throughout by $p e(Z)$.

Put $\alpha=1/(2c)$, $b=2c\log 2$, $w(x)=\exp(-\alpha(x-L)_+)$. Then
$$
 2 e^b\int_0^\infty w(x)T_R(x)\,dx
 \ \ge\ C_H-r-o(C_H).
$$
In particular if $C_H\ge a r$ for fixed $a>1$, there are constants $B,\gamma>0$ depending only on $k,c,a$ with
$$
 \int_0^{L+B} T_R(x)\,dx\ge\gamma C_H .
$$
This permits deletion of every site of sampled degree at least $\theta D$ for **any fixed** $0<\theta<1$, by choosing $c=k/\theta$. Even iterative deletion at that residual degree threshold costs at most $c\,t_J(Y)$ sites, since each active copy disappears at most once. In the deterministic version the threshold is $\theta/p$. Thus failure requires a contribution from edges avoiding all originally high-degree sites, even with an arbitrarily small fixed relative cutoff.

[Proof including the effect of adaptive deletions](ERDOS_142.md#a-positive-penalty-survives-high-degree-deletions)

**Limit of the reduction.** A sufficient target is now $o(C_H)$ for the residual integral at a single fixed cutoff and every fixed extension $B$. The proof does not confine this mass to $x\le L$, and the constants deteriorate as $\theta\downarrow0$. It gives no estimate forcing the low-degree contribution to vanish.

### Integrating the entropy of a single winner

Use the sampled model below. Let $H$ be the A1 price, $L=\log H$, $\ell=\log L$, $I=I_{N,D}$ and $B(Y)$ the normalized integral of the active penalty of **one** sampled winner chosen by any fixed tie rule. For all sufficiently large $N,D$,
$$
 0\le I-B(Y)\ll_k \frac{(1+I)\ell}{\sqrt D}.
$$
Consequently A1 is equivalent to $B(Y)\to0$ already for $D/\ell^2\to\infty$. This reduces the previous sufficient copy scale from above $\log H$ to above $(\log\log H)^2$. The improvement is for a winner, with no size assumption on the intersection of all winners.

[Proof in the notebook](ERDOS_142.md#integrating-the-entropy-of-a-single-winner)

The estimate controls the additional cost of ties. It does not bound $B(Y)$ itself. In particular, a chosen winner with a large active penalty on a significant range of prices remains compatible with the entropy estimate.

### Bounding all switching losses by one sampling error

The tie issue in the next section admits a uniform estimate. Put $L=\log H$, and use its sampled list $J$, core $K(J)$, value $f(p)$ and integral $I_{N,D}$. Write $t_J(Y)=e_J(Y)/D$. Choose **any** single sampled winner $Y_J$ by a fixed tie rule, and put
$$
 B(Y)=\int_{1/H}^1\frac{\mathbb E t_J(Y_J)}{f(p)}\,\frac{dp}{p}.
$$
Also define $B(K)$ by substituting $K(J)$ for $Y_J$. For $D\ge16$ and $2/\sqrt D\le\lambda\le1/2$,
$$
 (1-\lambda)I_{N,D}-\frac{K_k L}{\lambda D}
 \le B(K)\le B(Y)\le I_{N,D}.
$$
Here $K_k$ is the exponential-sum constant in the counting lemma. Thus for **any $D/L\to\infty$**, A1 is equivalent to $B(Y)\to0$, and separately to $B(K)\to0$. For example $D=\lceil L\log(2+L)\rceil$ suffices. This concerns vanishing of the integral, without assuming a rate for A1.

**Proof.** Write $U=pA(p)$ for the expected active penalty in the union of all winners' progression families. The absent-copy identity gives the exact difference
$$
 U-\mathbb E t_J(K)=\mathbb E[p\,e(K)-t_J(K)] .
$$
Indeed $(1-p)A(p)=\mathbb E[e(K)-t_J(K)]$. In particular the right side is nonnegative, although the integrand inside that expectation need not be. The core need not itself maximize the score.

For any fixed $Z$ the sampled count has law $\operatorname{Bin}(D e(Z),p)$. Since $1-e^{-\lambda}\ge\lambda-\lambda^2/2$,
$$
 \mathbb E\exp\{\lambda D[(1-\lambda)p e(Z)-t_J(Z)]\}
 \le \exp(-D\lambda^2p e(Z)/2)\le e^{-p e(Z)}.
$$
Sum over all $Z$, bound the maximum by the sum after exponentiating, then use Jensen and the counting lemma at $v=1/p$. For any sample-dependent set $Z_J$, even the core,
$$
 (1-\lambda)p\,\mathbb E e(Z_J)-\mathbb E t_J(Z_J)
 \le K_k C_{1/p}/(\lambda D)\le K_k f(p)/(\lambda D).
$$
The last comparison tests a deterministic winner. Now $p\mathbb E e(K)=(1-p)U+p\mathbb E t_J(K)\le U$. Substituting the exact difference proves $U-\mathbb E t_J(K)\le\lambda U+K_k f(p)/(\lambda D)$. Integrate and use containment of the core in each winner and each winner's edges in the union. Taking $\lambda=1/2$ gives the equivalences by the next section. If $I_{N,D}=O(1)$ and $D/L\to\infty$, taking $\lambda=\sqrt{L/D}$ eventually even gives $I_{N,D}-B(K)=O_k(\sqrt{L/D})$.

**Consequence at a fixed failure margin.** Suppose $C_H\ge a r_k(N)$ for fixed $a>1$. Already $D=\lceil c L\rceil$ with fixed $c>8K_k/\log a$ forces $B(K)\ge(\log a)/4$ eventually. At some $1/H<p<1$ the expected number of active copies lying entirely in the core is at least
$$
 \frac{D\log a}{4L}\,f(p).
$$
This follows by averaging against $dp/p$. At this copy count the lower bound is a constant times the expected optimum. Even choosing the winner with the fewest active copies cannot evade it. The remaining problem is to exclude this integrated active penalty using arithmetic properties of the sampled winners. No bound making $B(K)$ vanish is proved here.

### Progressions forced in every sampled optimizer

Here is a rank-free criterion for A1 for every fixed $k$. It concerns intersections of optimizers and does not use the B1 selection, AG.2 or any finite grid check.

Give each progression $F$ exactly $D$ labelled copies, $D$ a positive integer. Independently activate each copy with probability $p$. For the active list $J$ write
$$
 V(J)=\max_Y\{|Y|-e_J(Y)/D\},\quad
 K(J)=\bigcap_{Y\text{ attaining }V(J)}Y,\quad
 f(p)=\mathbb E V(J).
$$
Here $e_J$ counts copies with multiplicity. For each $F$ force one particular copy inactive, sampling every other copy as usual, and denote the resulting list by $J_F$. Put
$$
 A(p)=\sum_F\Pr(F\subseteq K(J_F)),\qquad
 I_{N,D}=\int_{1/H}^1\frac{A(p)}{f(p)}\,dp .
$$
Then uniformly for large $D$ and $N$,
$$
 0\le I_{N,D}-\log(C_H/r_k(N))
 \le O_k(D^{-1/2})+2N e^{-2r_k(N)}/r_k(N).
$$
In particular **A1 is equivalent to $I_{N,D(N)}\to0$ for any one choice $D(N)\to\infty$**, such as $\lceil\log\log N\rceil$. The integrand can be specified without optimizing any instance at $p=1$.

**Exact derivative.** Adding a copy decreases $V$ by exactly $1/D$ if its progression belongs to every winner. All winners then lose $1/D$ and all previous nonwinners lag by at least $1/D$ by integrality. If some winner avoids the progression, the value is unchanged. Differentiating the finite product expectation in each activation probability and then setting them equal gives $f'(p)=-A(p)$, since the $D$ copies cancel the divisor. At $p=1$ the score is $|Y|-e(Y)$, whose maximum is exactly $r_k(N)$ by deleting one site per progression. Thus the integral equals $\log(f(1/H)/r_k(N))$.

**Initial value.** Testing a deterministic winner gives $f(1/H)\ge C_H$. The [counting lemma](ERDOS_142.md#counting-at-the-score-scale) gives $\log\sum_Y\exp(-e(Y)/H)\le K_k C_H$. For each $Y$, $e_J(Y)$ is binomial with mean $D e(Y)/H$ at the initial probability. Set $\epsilon=\sqrt{3(K_k+2)/D}\le1/4$. Bernstein's bound at deviation $\epsilon D(C_H+e(Y)/H)$ has exponent at least $\epsilon^2D(C_H+e(Y)/H)/3$. Summing the two tails via the counting lemma costs at most $2e^{-2C_H}$. On the good event, for a sampled winner with $t=e_J(Y)/D$,
$$
 V(J)\le C_H+\frac{\epsilon}{1-\epsilon}(C_H+t),\qquad
 t\le V(J)/(k-1).
$$
The first inequality rearranges the lower sampling bound. The second follows by summing the degree bound $D$ at each winning site, which holds by single-site deletion. Thus $V(J)\le(1+O_k(\epsilon))C_H$ there, and always $V(J)\le N$. Taking expectations and using $\log(1+x)\le x$ proves the estimate.

**A local necessary condition for failure.** In the ordinary sample let $m_F$ count active copies of $F$. Conditioning on an absent copy shows
$$
 (1-p)A(p)=\mathbb E\sum_{F\subseteq K(J)}(1-m_F/D).
$$
The sum is over progressions. Every mandatory site has active degree at most $D-1$ in every winner, since degree $D$ would allow its deletion at a tie. In particular the core contains no fully active progression. If $C_H\ge a r_k(N)$ for fixed $a>1$, continuity and integration against $dp/p$ force some $1/H<p<1$ with
$$
 \mathbb E\sum_{F\subseteq K(J)}(1-m_F/D)
 \ge \frac{(1-p)\log a}{p\log H}\, f(p).
$$
Here one may even fix $D$ since the lower bound uses only the deterministic winner. The role of the missing multiplicity is essential near $p=1$.

**Eliminating the missing-copy weight.** Let $\mathcal U(J)$ be the union of the progression families of all winners. A progression belongs to this union only when one winner contains all its sites. Then
$$
 p A(p)=\mathbb E\sum_{F\in\mathcal U(J)}m_F/D,\qquad
 I_{N,D}=\int_{1/H}^1
 \frac{\mathbb E\sum_{F\in\mathcal U(J)}m_F/D}{f(p)}\,\frac{dp}{p}.
$$
Indeed after adding one copy, the value dropped exactly when **some** new winner contains its progression. In that case undoing the addition increases that winner's score by the full possible increment. Conversely a drop leaves every old winner optimal and containing the progression. Condition on the specified copy being present and sum over copies.

Equivalently freeze all other progressions and measure scores in integer units of $1/D$. With all copies of $F$ absent let $b$ be the best containing score minus the best avoiding score. Then $b\le D$ by deleting a vertex. With $j$ copies present, membership in the core requires $j<b$, and membership in the union requires $j\le b$. Thus the contribution to $A(p)$ is the conditional probability $\Pr(\operatorname{Bin}(D-1,p)<b)$ averaged over the other edges. At $j=b$ the tie contributes only to the union. This explains why the penalty of a single chosen winner does not directly give an upper estimate.

**Verification and gap.** [Exact check](check_mandatory.py) enumerates 9,728 activation states and 56,320 single-copy additions in five small instances, checking each drop and the derivative coefficients. The criterion does not bound the integral by itself. One sufficient estimate is $\sup_{1/H<p<1}pA(p)/f(p)=o(1/\log H)$ along a diverging copy count. Knowing only the active degrees leaves the inactive progressions in the core uncontrolled.

### One physical deletion for a group of competing words

**Claim.** In the strengthened lists below, require $q$ coprime to $((k-1)^2)!$ as in BI.2. This leaves a positive proportion of the modulus interval for fixed $k$. Let $C$ bound the number of FQ groups per base word. The original demand $s=\lceil\delta g/(16k)\rceil$ is attainable on every one of the $B_+$ lists with the tag exclusions whenever
$$
 C<30k .
$$
This doubles the permissible group count. All assumptions about the B1 gap and BF.3 scale remain in force.

**Why the row is determined.** In the rational coordinates of FQ, two competing words have grids with positive rational spacings, truncated to finite index intervals. If they share at least three positions, their intersection is an arithmetic progression. Indeed, after clearing denominators, common points of the infinite grids form a single residue class modulo the least common multiple of their spacings. Truncation intersects this class with an interval. The index strides in the two words are coprime, since each is the least common multiple divided by the corresponding spacing. Reversing either word for the comparison has no effect on row membership.

At a common rational position the source is the same by modular interpolation along the base word and injectivity modulo $q$. On the first three common positions the signed source second difference is zero for even index stride. For odd stride it is $+h$ starting in the even row and $-h$ starting in the odd row, by subtracting the alternating offsets from the physical progression and dividing by two. At least one stride is odd, so both must be odd. The signs and heights agree. Alternation now gives the **same physical copy at every common position**.

In an FQ group, realized options have compatible source parity on every common position. The checker ensures that compatible distinct options within the group share at least three positions, and that their compatibility component has a common position. Repeated realizations of a single option also share its entire grid. Consequently one physical site at one height hits all realized competitors in a group. This argument concerns the competitors of a fixed selected word. It does not identify the two copies of an arbitrary source.

**Selection.** Use $s$ in the across-list exclusion budget below. After removing old conflicts, the minimum physical cover at each height is at least $(2-o(1))\delta g$, since preliminary source deletions cost twice their size and clipping costs $o(\delta g)$. Keep physical words as candidates. Choosing one word discards all words at that height meeting its sources, covered by at most $2k$ physical sites. Across other heights discard words sharing a source pair, covered by at most $C$ physical sites by the group argument. Same-tag conflicts need no further charges by modular injectivity. Thus the exponential balancing proof of FP.1 applies with same-height cost $2k$ and other-height cost $C$. Taking $\eta=1/2$ gives
$$
 (2k+C+\eta)(s-1)+(C+\eta)^2\log(m)/\eta
 <(2-o(1))\delta g
$$
for fixed integer $C<30k$, since $\log m=o(\delta g)$. The strict margin follows from $2k+C+1/2\le32k-1/2$. This proves the claim.

[Full verification](ERDOS_142.md#one-physical-deletion-for-a-group-of-competing-words)

| $k$ | Groups $C$ | $2k+C$ | $32k$ |
|---:|---:|---:|---:|
| 16 | 270 | 302 | 512 |
| 17 | 305 | 339 | 544 |
| 18 | 374 | 410 | 576 |
| 19 | 419 | 457 | 608 |
| 20 | 506 | 546 | 640 |

[Group checker](../erdos142-rounding/slots.py) with `--physical` · [Counts by residue](../erdos142-rounding/physical.log) · [Small signed-row check](../erdos142-rounding/physical_rows.py)

**Scope.** This reaches the original demand through $k=20$ on the enlarged collection of lists, conditional on B1 failure and the stated density input. These are necessary packings. Their existence under the failure assumption does not establish the upper bound (259). No uniform bound $C<30k$ for all fixed lengths has been proved.

### More full lists with no repeated pair values

Under the B1 gap and the density input of BF.3, retain its $m,Q,L$ and EG's $D,W$. Write $r=r_k(Q)$ and set
$$
 B_+=\left\lfloor\frac{Q}{m^2 rL}\right\rfloor .
$$
EG holds with $B_+$ lists. In addition, no two selected words anywhere share a tagged sum $S(x+z)$ or difference $D(x-2y),D(z-2y)$ from any consecutive source triple $(x,y,z)$. Here the tag $D(\cdot)$ is distinct from the degree constant $D$. One can forbid in advance any set of at most $B_+mW$ tags. For instance all tags with more than $2g^2/(B_+mW)$ ordered representations may be forbidden together. This last assertion counts pairs in the original maximum, before any deletion.

[Proof and size comparison](ERDOS_142.md#more-full-lists-with-no-repeated-pair-values). This increases the number of full lists from (613) by a factor asymptotic to $g/r_k(Q)$. It reaches (243)'s demand for triples. The displayed argument uses EG's smaller demand for general $k$ and gives no contradiction to B1.

**Transfer to the original demand for four and five terms.** Replace $W$ throughout the induction and advance budget by $s$. This changes the incidence estimate by a fixed factor only. After the old-object deletions the covering number is still at least $(1-o(1))\delta g$ at each height. The finite lemma of EH therefore supplies the degree-bounded families used in (615). The new exclusions only remove words, and a tag collision is already a same-height site conflict. Thus the closed neighborhood bounds of EH and EI.1 remain 43 and 75 respectively, with the same variance estimate. The retained fractions $3/172>1/64$ and $31/2400>1/80$ suffice after rounding. This gives $s$ on all $B_+$ lists for $3\le k\le5$ under the corresponding BF hypotheses. The earlier bound 155 exceeds 96 at $k=6$, where the stronger selection above applies.

### Charging pair values by the rank of the signed heights

Use the pair values from the next section, allowing them on **any** consecutive triple. Write $Q=r_k(H\cup(-H))$ for the largest size of a progression-free subset of the signed heights. Let $p_h(F)$ be the largest number of physically disjoint mixed progressions at height $h$ avoiding all tags in $F$ throughout. Then
$$
 M(2g-r_k(N))\le \sum_h b_h+\min(g,Q)|F|+
 \sum_h\min\{R_{*,h}(F),k p_h(F)\},
$$
where $R_{*,h}$ counts the surviving progressions before any actual deletions.

**Proof.** For a fixed sum label $S(v)$ each charged source $y$ maps to the signed height $v-2y$. For a fixed difference label $D(v)$ the charged source $w$ maps to $v+w$. Each map is injective and affine, so its image on charged sources is free. The sign specifies the physical row even when the same label arose in different triple positions. This proves the charge limit. After these deletions any surviving word avoids all the selected labels. Either remove one site per such word or remove the union of a maximal disjoint family, then average over heights.

**Stronger test at a bad doubling.** Put $n=2^{i-1}$, $g=r_k(n)$, $N=2n$, $\delta=1-e^{-\lambda_i}$ as below. Choose $m=2^{\lceil2\log_2\log i\rceil}$, $M=n/m$ and the first $M$ positive odd heights. Their signed union is a progression of length $2M$. The preceding ranks give
$$
 Q=r_k(2M)\le(2+o(1))g/m,\qquad b_h\le r_k(M)=o(\delta g).
$$
Choose $T=8g^2/(\delta n)$ and use all tags with more than $T$ ordered representations. Then $|F_T|\le\delta n/4$ and the charge is at most $(1/2+o(1))\delta gM$. The gap forces
$$
 \sum_h\min\{R_{*,h}(F_T),k p_h(F_T)\}
 \ge (3/2-o(1))\delta gM.
$$
Thus one may lower the popularity threshold by a factor of order $(\log i)^2$ relative to the whole-source estimate. Moreover at least $(1/2-o(1))M$ heights have $k p_h(F_T)\ge(1-o(1))\delta g$. Indeed at most $(1/2+o(1))M$ heights incur more than $\delta g$ tag deletions, and the remaining loss must be supplied individually at each other height.

**What remains.** An upper estimate below the displayed sum threshold by a fixed fraction for one maximum would rule out the selected gap. The disjoint families here are within individual heights. No cross-height disjointness of source pairs is asserted. The previous, higher threshold remains valid but is no longer needed.

### A constructive test using pair values

Here is an upper bound on joining loss for every fixed $k\ge3$. It uses actual representation counts and keeps track of the row in which each site must be removed.

Take any free $A\subset[0,n)$ of size $g$ and any nonempty finite set $H$ of positive odd heights. Use rows $2A,2A+h$ in $[0,N)$, where $N=2n$ or $2n-1$. Write $b_h$ for the number clipped. For each increasing mixed $k$-term progression record the sources $x,y,z$ of its first three terms. Form three tagged values
$$
 S(x+z),\qquad D(x-2y),\qquad D(z-2y).
$$
The tags distinguish sums from differences. Let $R(F)$ count progressions across the list with none of these values in a chosen set $F$. Put $M=|H|$. Then
$$
 2g-r_k(N)\le
 \frac{\sum_h b_h+g|F|+R(F)}M .
$$
In particular, at a gap $2g-r_k(N)\ge2\delta g$ and average clipping $o(\delta g)$, **every** choice of at most $\delta M$ values must leave at least $(1-o(1))\delta gM$ actual progressions.

[Proof, threshold choice and remaining estimate](ERDOS_142.md#a-constructive-test-using-pair-values)

### Local energy required by cheap height-dependent covers

For triples, consider **all** odd heights $1\le h\le 2L$ and the two rows $2A,2A+h$ clipped to $[0,2n)$, with $A\subset[0,n)$ of size $g$. Put $n=mL$, $B=g/m$. In each of the first $m-1$ consecutive length-$L$ blocks choose any subset $U_j$ of the source sites there. Let $u_j,e_j,o_j$ be its size and even and odd counts. Define
$$
 E(U)=\sum_t|\{(x,z)\in U^2:x+z=t\}|^2 .
$$
If $V_h$ is a separate site cover at each height, then
$$
 \sum_h |V_h|\ \ge\
 \sum_{j:u_j>2}\frac{[e_j o_j(u_j-2)]^2}{36u_j E(U_j)} .
$$

[Proof and application to the cap](ERDOS_142.md#local-energy-required-by-cheap-height-dependent-covers)

**Consequence for (259).** Use this full height list, $k=3$, $s=\lceil\delta g/48\rceil$ and at most $C\delta g$ preliminary site deletions per height. Let $D$ bound actual pair activity after these deletions as in BD.3. If (259) holds then
$$
 \sum_h |V_h|\le C\delta gL+36sL+36gL/D .
$$
Indeed restore preliminary deletions, pay all $g$ sites on each capped height (at most $36L/D$ such heights), and on the rest pay the cut and one endpoint per active selected pair. The latter two charges together are at most $D$ times the objective. This argument allows different covers at every height.

On the lengths below take $m$ dyadic of order $(\log i)^2$ and $\delta=1-e^{-\lambda_i}$. Then $B\delta\to\infty$. Each block parity count is at most $(1+o(1))B/2$ by the shorter rank at depth $\log_2 m+1$, so all but $o(m)$ blocks have both counts at least $B/4$ by summation. On these good interior blocks $A_j$ the necessary condition for **any** valid $D$ is
$$
 \frac1m\sum_j \frac{B^4}{L E(A_j)}=O_C(\delta).
$$

For $D\ge1/\delta$ this follows immediately by combining the two bounds and using $u_j\le2B$. For $D<1/\delta$, fix an even and an odd endpoint in one good block. After preliminary deletions, at most $2D$ centers survive for this pair across the entire list, since each absolute height allows at most two centers. Thus at least $e_j o_j(u_j-2-2D)$ choices already meet the preliminary deletions, which is at least half the original count eventually since $B\delta\to\infty$. Apply the same incidence Cauchy bound to these choices alone, losing a factor of four, and use the preliminary budget $C\delta gL$. This case needs no assumption on the cut cost.

In particular for any $F\to\infty$, all but $o(m)$ blocks must have $E(A_j)\ge B^4/(F\delta L)$, by Markov.

**Direction of implication.** This is a necessary condition for a proposed cheap cover on the full list. It does not give the upper bound (259), apply to arbitrary sparse sublists, or establish the required energy concentration for genuine optimizers.

### Common deletions on a progression of heights

Use the selected lengths and shorter rank bounds in “Before a bad doubling” below. Take $k=3$, a maximum $A\subset[0,n)$ of size $g$, $m=2^s\to\infty$, and integer $d\ge1$ with $\log(md)=o(\log i)$. Write $L=n/m$. For any $0\le a=o(n)$ and odd integer $b$, take all heights
$$
 a<h\le a+8L,\qquad h\equiv b\pmod{2d}.
$$
Consider distinct source sites $x,y,z\in A$ with $x+z-2y=h$ at these heights. They yield clipped triples with endpoints $2x,2z$ and midpoint $2y+h$ automatically inside $[0,2n)$.

**Claim.** If a common deletion set $S\subseteq A$ and a set $P$ of unordered site pairs hit every such triple by a site or a contained pair, then for fixed $0<\eta<1/2$,
$$
 |S|\le(1/2-\eta)g\quad\Longrightarrow\quad
 |P|\gg\eta^4 g^2/(md)
$$
eventually. Thus with $o(g^2/(md))$ pairs the minimum common deletion is $(1/2+o(1))g$. Deleting the smaller parity class suffices since $x+z$ is odd. This upper bound also clears the negative sign.

[Full proof](ERDOS_142.md#common-deletions-on-a-progression-of-heights)

**Scope.** This also bounds the union of height-dependent deletion sets if their union is used as $S$. Equation (259) charges capped local costs separately and permits a different pair budget. The result gives no cheap cover and the selected lengths need not retain the original B1 hypotheses.

### Before a bad doubling

[Selection and proof](ERDOS_142.md#before-a-bad-doubling). A1 failure forces a doubling loss of order at least $1/\log\log n$ immediately after $(\log\log n)^2$ dyadic steps with losses below the same threshold. Every maximum on the shorter interval is then balanced in each fixed residue modulus up to relative error $O(1/\log\log n)$. Even on these selected lengths, independent residue-class joins using moduli up to any fixed power of $\log n$ miss at least a $1/k-o(1)$ fraction of the desired two-copy size. This selection preserves a rank gap and does not guarantee score excess at the new length.

### Limit of independent residue-class joins

[Proof for varying moduli](ERDOS_142.md#limit-of-independent-residue-class-joins). Along infinitely many genuine lengths with $2r_k(N/2)\sim r_k(N)$, any disjoint family of growing full residue classes of moduli at least two that excludes mixed progressions before filling has total rank at most $(1-1/k+o(1))r_k(N)$. For prime $k$ this is sharp. The bound rules out achieving a uniform asymptotic by this independent construction. Coordinated fillings and the exceptional B1 lengths remain open.

### A direct joining bound

[Construction and proof](ERDOS_142.md#a-direct-joining-bound-from-omitted-residue-classes). For $k\ge4$ the inequality $r_k(2n)\ge r_k(n)+r_k(\lfloor n/2\rfloor)$ follows by using an entire even row and only one class of odd sites modulo four. The general prime-power construction gives a weighted bound on consecutive dyadic losses. It falls short of the vanishing bound needed for B1. An odd-defect conclusion for every large subset of an optimizer is impossible because the larger parity class alone has no odd defects.

### Many defects through almost every site

[Proof](ERDOS_142.md#many-defects-through-almost-every-site). For any maximum free set and $b\to\infty$ with $b^2r_k(N)/N=o(1)$, almost every modulus of order $N/b$ admits a common negligible deletion. On any fixed positive fraction of the remainder, almost every site then has $b^{1-o(1)}$ distinct nonzero second-difference vectors through it, each realized by at least $\exp(c_k(\log b)^{3/2})$ words. This uses the ambient rank directly. The vectors are not required to have the alternating odd defects in (259).

### Ambient rank test

[Rank comparison](ERDOS_142.md#ambient-rank-test-for-block-constructions). The restricted-source construction has $|V|=o(r_k(N))$, despite $|V|=N^{1-o(1)}$. Even its inflated estimator is negligible relative to the full rank. More generally, full blocks of length $b$ carrying a fixed fraction of ambient rank at mean occupancy at most $b^{1-\varepsilon}$ must have at least $\exp(c(\log b)^2)$ progressions per block on average among their indices. This does not count progressions on the actual sites.

### A gap at the original counting scale

[Proof for every fixed length](ERDOS_142.md#a-gap-at-the-original-counting-scale). There are restricted sources of size $N^{1-o(1)}$ on which the score at the original price equals the free rank exactly, while the original small-set estimator exceeds that rank by a fixed relative amount. The construction uses actual integer progressions and includes every induced progression. It shows why the two scales in the counting comparison matter. It leaves the full interval question open.

### Small-set counts

[Two-sided comparison](ERDOS_142.md#small-set-counts-and-the-penalized-optimum). The first-crossing statistic of E, computed from counts of small free sets, now has a direct link to A1. For $g=\lceil\log_2(2N)\rceil^4$,
$$
 F_{64kg}\sim r_k(N)\quad\Longrightarrow\quad
 C_H(N)\sim r_k(N)\quad\Longrightarrow\quad
 F_{g/\log\log N}\sim r_k(N).
$$
Both comparisons hold for all fixed $k\ge3$. The first uses a local probability estimate, the second charges each recorded site at the sparse counting weight. Neither outer asymptotic has been proved at every length. The two sample scales differ.

### Typical sampling prices

[Theorem and limitation](ERDOS_142.md#typical-sampling-prices-and-a-later-drop). For every fixed $k$ and all lengths tending to infinity, most centers on a growing logarithmic price interval give a nearly constant sampled maximum. The binary logarithm of the number of sampled free sets is asymptotic to that same maximum. The proof constructs a subexponential family of containers at the higher score price.

For triples on genuine intervals, the sampled maximum can then fall by an unbounded factor before all progressions are restored. This example uses inverse sampling probabilities larger than every polylogarithm. It rules out an inference from near constancy alone and leaves A1 open. The covering lemma also shows A1 would imply $\log_2 I(1)\sim r_k(N)$ at all lengths.

### Sampled free sets

[Conditional theorem and proof](ERDOS_142.md#sampled-free-sets-at-a-supporting-price). A1 failure forces a price $v$ and size $m\ge(1+\eta)r_k(N)$ at which the largest set avoiding all sampled progressions has size $(1+o(1))m$ simultaneously for retention probabilities from $e^{-\sqrt J}/v$ to $\sqrt J/v$, where $J=\lfloor\sqrt{\log H}/\log\log H\rfloor$. All maximizing sets across this range together number at most $\exp(o(m))$ with high probability. The sampling uses a common label per progression. This is a necessary consequence of failure. The proof does not show that the sampled maximum remains large up to retention probability one.

### Counting at the score scale

[Proof](ERDOS_142.md#counting-at-the-score-scale). For any $v\ge1$ the number of subsets with at most $vC_v$ progressions is at most $\exp(O_k(C_v))$, where $C_v$ is the optimal penalized score. The argument combines (54) and P.2. It also yields the known all-length counting upper bound at $v=1$ without using it as an input.

For A1 we can now hold the sampled price $D$ fixed while $N$ grows, then take $D$ large. With retention probability $D/H$ the expected optimal score approximates $C_H$ to relative error $O_k(D^{-1/2})+o_N(1)$. This improves the thinning argument below. No estimate here bounds that expectation by $(1+o(1))r_k(N)$ in the required double limit.

### Random thinning

[Uniform score comparison](ERDOS_142.md#random-thinning-at-the-a1-price). Independently keep each progression with probability $D/H$, where $H$ is A1's price and $D=\exp((\log H)^{2/3})$. With probability tending to one, the maximum score at price $D$ on the retained progressions agrees with the original maximum at price $H$ to relative error $O_k(1/\log H)$. The proof uses the [all-length counting theorem](https://arxiv.org/html/2607.17746v1) and an entropy bound valid even for sets chosen after seeing the sample.

This reduces the maximum induced degree of a score optimizer from $H$ to $H^{o(1)}$ in the random system. Proving that the sampled score is asymptotic to the original free rank remains open.

### Weighted subset sum

For each fixed $k\ge3$, put $\beta=(\log N)^{1/k}\log\log N$. Using [Morris, Ortega and Rué, Theorem 1.4](https://arxiv.org/html/2607.17746v1), the [coloring and deletion proof](ERDOS_142.md#weighted-subset-sum-at-all-lengths) gives
$$
 \frac1\beta\log\sum_{B\subseteq[N]}\exp\{\beta(|B|-e_k(B))\}
 =r_k(N)\bigl(1+O_k(1/\log\log N)\bigr).
$$
This holds through all integers. The sum still encodes the rank in its largest summand. No independent evaluation of its growth or proof of A1 follows.

### Elementary selection

[Direct proof from the score](ERDOS_142.md#elementary-selection-with-a-variable-slope). If the score exceeds rank by a fixed factor $a>1$ infinitely often, then for any fixed $0<\lambda<1$ there are selected lengths retaining a score ratio at least $a^{1-\lambda}-o(1)$ and satisfying
$$
 \liminf (\log\log N)\log\frac{\rho_k(\lceil N/2\rceil)}{\rho_k(N)}
 \ge \frac{\lambda\log a\log2}{4k-3}.
$$
The proof uses prime-power weights and the central binomial coefficient, with a larger cutoff than B1. The rank-only coefficient reaches twice B1's by allowing the guaranteed score excess to vanish. The missing step remains an independent upper bound on the loss at selected lengths. The audit below predates this alternative proof.

### Critical path audit

**Erdős #142 remains open here.** The [target and estimator](ERDOS_142.md#a-the-estimator) require a uniform score comparison A1. The unresolved step is to exclude a fixed excess along any unbounded sequence. A2 would then suffice for the formula $r_k(N)\sim D_G$.

[Cost comparison](ERDOS_142.md#critical-path-audit). On the separated lists, (259) would force one residual site cover of cost below $\delta g/16+k$. The direct rank contradiction allows cost below $\delta g-d_h-b_h/2$, where $d_h$ counts prior source deletions and $b_h$ counts clipped copies. Thus pursuing (259) imposes a substantially stronger cost target. No estimate in FV–FX supplies the required single height. Finite checks below address the stated algorithms only.

### FX

[Sharing payments between paths](ERDOS_142.md#fx-sharing-local-and-global-payments-between-paths) gives an upper test for (259) on separated lists. Compute $V_0$ with every local site and global pair priced independently on each path. For successive forest merges of $t_j$ tight copies in distinct components,
$$
 U_s\le s(m-|J|)+V_0-\sum_j(t_j-1).
$$
Thus on the full-cap systems the target is a saving strictly above $V_0-s|J|$. The proof works with arbitrary residual windows, adding any initial payments to the right side. For fixed $J$ it also gives exact uncapped cost by conditioning on payments breaking all incidence cycles.

**A genuine maximum where single merges miss.** Take $k=4,n=18,N=36,q=h=17$ in zero-based coordinates and
$$
 A=\{0,1,2,4,7,8,9,11,14,15,16\}.
$$
The [checker](../erdos142-rounding/path_cover.py) verifies maximal size by enumerating subsets in decreasing cardinality. Residues are distinct. The four consecutive-pair paths carry the following windows, displayed as source sets.
$$
\begin{array}{c|l}
1&\{2,7,9,14\}\\
2&\{0,1,8,9\}\\
3&\{1,4,8,11\},\ \{1,4,11,14\},\ \{4,7,11,14\}\\
4&\{7,8,15,16\}
\end{array}
$$
Each private cost is one. On path 3 only 4 and 11 are common sites, neither present elsewhere. Among paths 1, 2 and 4 no site belongs to all three, and each two intersect in a singleton. Hence one tight merge joins two singleton paths and no further such merge is possible. The merged component can cost one only by using its unique common payment. Path 3 and the remaining singleton still have disjoint common-site sets. The resulting bound is three. Paying local sites 1 and 7 instead costs two and covers everything. No single payment suffices. This disproves universal exactness of tight merges even on a genuine maximum. It does not decide the asymptotic B1 gap.

### FW

[Odd-stride paths](ERDOS_142.md#fw-odd-strides-and-shared-payments-across-runs) give an exact interval formulation of (260) and the following upper bound on the separated systems where (259) targets $ms$.
$$
 U_s\le \min_{J\subseteq H}\left[s(m-|J|)+R(J)-\sum_D\lfloor b_D/2\rfloor\right].
$$
Here $R(J)$ counts maximal physical runs carrying a word on the chosen heights. The correction pairs length-$k$ runs joined through runs of length $k+1$ by shared consecutive source pairs. This improves (517) whenever the minimizing choice there allows such a saving. The bound uses a restricted payment rule. Under B1 failure it would require $R(J)\ge s|J|+\sum_D\lfloor b_D/2\rfloor$ for every $J$.

**A strict saving for every length.** Choose a prime $q>4k$, put $B=20kq+1$, and start at zero. Take $2k-3$ successive gaps indexed $j=0,\ldots,2k-4$. Use $B$ when $j\equiv k\pmod2$. At other indices use $B+q$ before $k-2$ and $B+3q$ after it. Use heights $q,3q$ with room for both complete lifts. The $2k-2$ source sites have residues equal to their indices. Any ordinary or mixed progression of length $k$ would have index second differences divisible by $q$, hence zero by the size bound. Its distinct indices must be consecutive up to reversal. No such block has constant gaps, proving freeness. Only the first and last blocks have alternating gaps of constant absolute difference, as every other block contains both kinds of increased gap. These two blocks do lift, by adding the height to the doubled sites of the appropriate alternating parity to equalize the gaps. They share the pair at gap $k-2$, so one payment replaces two. This example is a free source with no assertion of optimality. No uniform saving sufficient for (259) has been established.

### FV

[Adjusted coordinates](ERDOS_142.md#fv-removing-the-shift-from-grid-comparisons) extend FU's original demand to every prescribed shift through thirteen terms. The shift can depend on the optimizer. The exceptional moduli need not be uniform simultaneously over shifts.

**Paying with original sites.** Fix a chosen word. Enumerate all competitor grids sharing a pair at a different height. Keep only grids meeting the base in exactly two positions and satisfying FP.2's necessary even-distance test. Group these options so that every two grids in a group share at least three positions. Require in addition that within each group, for each fixed two-adic valuation of the grid spacing, the corresponding base pairs have a common endpoint.

By FV's three-position proof all realized options in one group have the same valuation and the same height. This also holds for multiple realizations of one grid by comparison on the grid itself. Hence **one original base endpoint at one other height** covers all realized words in the group. There is no charge for an unrealized group. This argument never spends an adjusted coordinate as a source site.

For $k=6,\ldots,13$ the [checked group bounds](../erdos142-rounding/shift_grids.log) are respectively
$$
 C=34,44,68,83,114,133,174,194 .
$$
Thus $k+C+1/2<16k$ throughout. Apply (742) with $\eta=1/2$ using the total site charges as in FQ. FU's extra deletions and earlier-list payments still cost $o(\delta g)$, so the strict margin suffices even at $k=13$. FU already covers smaller $k$. This proves a necessary consequence of B1 failure. It leaves (259) open.

### FU

[Every prescribed shift](ERDOS_142.md#fu-every-prescribed-shift) supplies a common remainder and at most $2D_k$ active heights per pair. The proof works for the same optimizer in both rows. Here is the selection argument.

All heights are positive and at most $H$. By AZ.4 clipping loses $o(\delta g)$ uniformly. A cover of surviving mixed words by source sites deletes at most twice its size from the two rows and leaves a free set. The gap $2g-r_k(N)\ge2\delta g$ therefore forces every cover number to be at least $(1-o(1))\delta g$. By FP.1 use $C=\binom k2(2D_k-1)$. At $k=3,4,5$ the bounds $D_k\le3,4,4$ give $k+C\le18,46,75$ respectively. Thus (742) holds with $\eta=1$ at the original demand, since $\log m=o(\delta g)$. The stated smaller demand gives strict slack for every fixed $k$. At zero shift use FP and FQ directly with $\eta=1/2$ through fifteen terms. Their arithmetic needs only the injective remainder and the prescribed coprimality.

To repeat, after $J<T/m^{2+\epsilon}$ lists exclude at most $Jm^2=o(Q)$ moduli sharing a height, where $Q=H/(8m)$. Write $w$ for the chosen demand. As in EG each of $O_k(Jmw)$ old pairs occurs at only $O_k(g)$ possible heights. Each height and index specifies at most one modulus. Averaging over remaining good moduli gives total old pair incidences per list at most
$$
 O_k(Jm^2wg/Q)=O_k(Jm^3w/T).
$$
Restrict further to moduli with at most $\log^2(2m)$ divisors up to $2m$, losing a vanishing fraction by harmonic summation. For any attainable height fix one representation $h-2r=u q$ with $u$ odd below $2m$. Every other multiplier divides $u q$ and splits into a divisor of $u$ and a divisor of $q$ below $2m$. Thus there are at most $\tau(u)\log^2(2m)=m^{o(1)}$ choices by the divisor bound. Replacing the index factor $m$ by this bound gives $O_k(Jm^{2+o(1)}w/T)=o(w)$ for $J<T/m^{2+\epsilon}$. Pick a modulus attaining the mean or less. Charge one endpoint per incidence at its height to cover every discarded word. The loss preserves the strict slack in (742). Iterate. This is a necessary packing under failure. It gives no upper bound in (259).

### FT

[Disjoint translates](ERDOS_142.md#ft-disjoint-translates-at-prescribed-heights) give the prescribed odd multiples simultaneously for **different** copies for every fixed $k$. Here is the rest of the proof.

Subtract $2t_u$. The effective height is $h=(2i+1)q_j+2(t_v-t_u)$ in FR's range. Each value has probability $O(m/H)$. Two different tests hit any specified ordered heights with probability $O(m^2/H^2)$. Indeed their coefficient vectors have rank two. Proportionality forces the same modulus index and positive ratio, then identical ordered labels by the shift coefficients and finally equal indices. Condition on all but two independent columns.

Use FR's fixed $2s$ words. The missing-height probability over all tests is $O_k(m^6 L^{2+\zeta}/T)=o(1)$ by FR's total loss bound. Counting even equal heights, $O_k(Hsg)$ ordered word pairs share a pair by EG. Expected conflicts across tests are thus $O_k(sm^{10}/T)=o(s)$. With high probability fewer than $s/2$ deletions suffice, and restricting to $Y$ loses only $o(s)$ per test by disjointness. Truncate. This proves FT.

#### Earlier results

**Seven terms at the original demand.** [FO](ERDOS_142.md#fo-full-seven-term-lists-by-balancing-the-conflict-graph) proves full simultaneous lists under B1 failure at $s=\lceil\delta g/112\rceil$ on the same two scales as FN. A rational certificate and eigenvector clock rates replace the insufficient 120 by a bound below 110. Seek an upper obstruction or a uniform estimate for larger lengths. [Exact certificate](../erdos142-rounding/slide7.log).

Six terms at the original demand. [FN](ERDOS_142.md#fn-full-six-term-lists-by-grouping-shifted-words) · [Checks](../erdos142-rounding/slide6.log)

Joint lists at the original demand. [FM](ERDOS_142.md#fm-joint-lists-of-odd-and-even-rows-across-heights) · [Checks](../erdos142-rounding/jointheights.log)

Counting all sites of supporting rows. [FL](ERDOS_142.md#fl-charging-the-omitted-sites-of-the-even-rows) · [Weighted checks](../erdos142-rounding/weightedpaths.log)

Opposite-parity paths. [FK](ERDOS_142.md#fk-opposite-parity-terminals-at-distance-at-least-two-along-a-path) · [Graph checks](../erdos142-rounding/paritypaths.log)

<!--                                                                                                                                              -->

**Avoiding direct odd pairs.** [FJ](ERDOS_142.md#fj-avoiding-direct-odd-pairs-in-the-even-links) proves an arithmetic exclusion and forces at least $(1/80-o(1))T$ site-disjoint terminal paths of length at least two for every allowed choice of even links at the triple threshold. Seek choices that confine those paths to few intermediate sites. [Arithmetic checks](../erdos142-rounding/nonoverlap.log).

**Moving an odd payment.** [FI](ERDOS_142.md#fi-which-odd-payments-can-move) shows that a single additional deletion can separate at most one protected odd pair for fixed links. If it does, that slot can replace either endpoint in an optimum with all other payments fixed. Bound the number of possible replacements or force many payments into the preliminary even cover. [Checks](../erdos142-rounding/robustpairs.log).

**Paths from minimum payments.** [FH](ERDOS_142.md#fh-paths-from-the-payments-of-a-minimum-cover) proves a separator inequality without the component-count loss in (716). If $c$ of $D$ paired payments beyond pins lie outside the odd pairs, (718) forces $D+c$ paths disjoint on surviving slots. Investigate the case of many deleted odd endpoints, where the two-sided requirement is weakest. [Checks](../erdos142-rounding/pairedpaths.log).

**Simultaneous restorations.** [FG](ERDOS_142.md#fg-restoring-deleted-slots-by-changing-component-bits) gives a two-literal obstruction for every payment in a minimum paired cover. Before identifying connected sites, the binary clauses form paths of at most three edges. Inequality (716) bounds how many payments can lose their conflicting paths after common deletions. Seek small separating sets with few requested components per payment. [Checks](../erdos142-rounding/restore.log).

**Disjoint physical paths.** [FF](ERDOS_142.md#ff-two-successive-searches-and-disjoint-physical-slots) confines the paths to a reverse search inside a fixed forward region and enforces disjointness on every slot including terminals. Each downward step in (714) consumes both slots of a site. Seek terminal choices that leave too few such sites for the required span. [Packing checks](../erdos142-rounding/twosided.log).

**Directed growth.** [FE](ERDOS_142.md#fe-directed-growth-from-one-end-of-each-odd-pair) forces at least $(1/4-o(1))T$ short paths at the triple threshold without a cover-size hypothesis. An endpoint-to-center step requires both endpoints in the generated set. Equation (711) bounds total half-span using cancellation at doubly used sites. Seek seed choices or prepayments that make this budget insufficient. [Checks](../erdos142-rounding/directedgrowth.log).

**Shared endpoint payments.** [FD](ERDOS_142.md#fd-shared-endpoint-payments-and-reachable-covers) replaces the large center count in FC with a large minimum slot cover. Otherwise (707) forces many site-disjoint rows connected to odd endpoints, allowing extra steps between endpoint partners congruent modulo four. Test whether the arithmetic of those steps limits reach for a minimum cover. The private-row result in FD.1 requires paired optimality. [Checks](../erdos142-rounding/sharedreach.log).

**Connections to odd endpoints.** [FC](ERDOS_142.md#fc-recoloring-away-from-the-cut-endpoints) proves a dichotomy at the triple threshold. For fixed $\rho>0$ the parity switch either activates more than $(1-\rho)T$ signed centers or forces at least $(\rho/2-o(1))T$ centers with all three row sites connected to odd endpoints in $O_\rho(\log\log N)$ inactive group steps. Seek agreeing links that limit this reach and account separately for large center supply. [Checks](../erdos142-rounding/anchors.log).

**Whole-source interval test.** [FB](ERDOS_142.md#fb-two-parity-thresholds-on-the-whole-source) removes the joint equality assumption at the cost of a half-mass threshold. At the triple threshold an interval containing a fraction $1/2+\eta$ of odd endpoint incidences requires at least $\eta T-o(T)$ eligible signed centers with spans below twice its width. Equation (700) optimizes two thresholds and credits shared payments. Test whether genuine optimizers can supply these centers across all such intervals. [Sweep checks](../erdos142-rounding/nearest.log).

**Short even rows.** [FA](ERDOS_142.md#fa-short-even-rows-near-odd-endpoints) proves that under both triple equalities of EP.3, at least $T_l-o(T)$ distinct signed centers must support residual even rows of span $o(n)$, with at least $T_l/18-o(T)$ site-disjoint rows. The interval bound (696) also tests each region separately. Use (698) to compare the odd span tail with the number of eligible signed centers at each width. The joint equality hypothesis and the missing upper bound limit this route to (259). [Exact checks](../erdos142-rounding/intervals.log).

**A cut with shared slot payments.** [EZ](ERDOS_142.md#ez-a-minimum-cut-that-shares-slot-payments) gives an exact network formula for fixed-middle paired loss. For every choice of even endpoints the triple threshold requires at least $(1/4-o(1))T$ paths through distinct signed center groups with $O(\log\log N)$ groups per path. Seek a link choice with a small separating cut. The contradiction remains open. [Checks](../erdos142-rounding/routing.log).

**Local thresholds for the odd pairs.** [EY](ERDOS_142.md#ey-local-thresholds-inside-even-row-components) chooses a separate cut in each group connected by even rows. Only centers within $h$ of the threshold can need payment. Equation (687) combines these savings with a matching between groups. At the triple threshold (690) bounds the total local overlap excess by compensating deficits and a boundary term. Seek partitions where compensation is impossible. The rank contradiction remains open. [Checks](../erdos142-rounding/localcut.log).

**Separating the uncut pairs.** [EX](ERDOS_142.md#ex-separating-physical-slots-inside-the-uncut-pairs) eliminates the three-pair term in EW using the physical midpoint order. At the triple threshold, any coloring cutting at least three quarters of the odd pairs must leave at least $T/8-o(T)$ even rows meeting fewer than three uncut pairs. Equation (685) also forces a cover cost on their unpaired slots. Seek a coloring violating this cost on genuine optimizers. The general gap remains open. [Checks](../erdos142-rounding/threshold.log).

**Reusing odd payments.** [EW](ERDOS_142.md#ew-reusing-odd-payments-before-contracting-any-links) reduces the exact complementary cost at fixed colors to a family of even rows with maximum matching deficiency. Only odd pairs whose two slots are both requested need remain in the choice problem. Equation (680) constrains the residual incidence counts at the triple threshold. Seek a coloring violating either bound on a genuine optimizer. The contradiction remains open. [Checks](../erdos142-rounding/choices.log).

**Exact complementary costs.** [EV](ERDOS_142.md#ev-exact-complementary-costs-by-contracting-even-rows) links each surviving even center to one endpoint. After the disjointness trim the exact paired cost becomes a maximum cut problem on the resulting parts. Near the triple threshold every such contraction must satisfy (676). Seek links keeping many odd pairs between distinct small parts, so the matching weight beats the loop count. The rank contradiction remains open. [Checks](../erdos142-rounding/contract.log).

**Coordinating odd endpoint components.** [EU](ERDOS_142.md#eu-coordinating-choices-on-the-odd-endpoint-graph) gives a computable upper bound on the full fixed-middle loss. Opposite assignments cancel odd terms and a weighted matching gives a saving in (672). At the triple threshold every preliminary slot set must satisfy (673). Seek a violation using actual even rows and their required signs. This does not yet establish (259). [Checks](../erdos142-rounding/components.log).

**Whole-source switches.** [ET](ERDOS_142.md#et-a-whole-source-switch-with-the-middle-copy-fixed) gives the exact minimum loss (666) when every middle copy is retained. At the triple threshold every cover of residual even rows must force at least $(1/4-o(1))T$ vertex-disjoint paths of length zero or one. Seek a cover reducing the explicit bipartite matching test (669). This modified lift has not yet contradicted B1 failure. [Checks](../erdos142-rounding/middle.log).

**Original rank and even witnesses.** [ES](ERDOS_142.md#es-even-witnesses-forced-by-the-original-rank) shows that near the triple threshold some translated pool of odd endpoints forces physical cover cost at least $(1/8-o(1))T$ from even defects alone. This uses the original source rank. The witnesses can involve sites forbidden in ER. Control the cost of losing those witnesses before transferring the estimate to a switch. The contradiction remains open. [Checks](../erdos142-rounding/endpoint_rank.log).

**Even witnesses at odd endpoints.** [ER](ERDOS_142.md#er-where-the-even-defect-witnesses-must-occur) gives an exact graph formula for a fixed switch and a lower bound for choosing the switch adaptively. At joint equality, if a positive fraction on the $T$ scale of odd endpoints lack enough even center witnesses, then the graph of even rows joining those deficient sites must have more than any fixed multiple of $T$ edges. Seek an upper bound on this restricted graph together with a deficit of center witnesses. The contradiction remains open. [Tests](../erdos142-rounding/ports.log).

**Switching one residue class.** [EQ](ERDOS_142.md#eq-independent-switches-inside-one-residue-class) proves the finite bound (655) by changing individual copy positions and pairing complementary assignments. At joint equality, every parity cut must leave even-defect covers satisfying (656), after excluding copies already paid by odd rows. Seek an upper bound for the residual covers or a more profitable cut in (654). This does not yet contradict the gap or establish (259). [Checks](../erdos142-rounding/switch.log).

**Joint divisibility at one height.** [EP](ERDOS_142.md#ep-joint-divisibility-at-one-height) proves (645)–(650) for composite moduli and prime powers. At the triple threshold with $225\mid h$, at least $1/24-o(1)$ of the same rows have all sites congruent modulo 15. At equality up to vanishing error, all but a vanishing fraction of rows sharing any prime factor with the modulus must have sublinear span. The sharp symmetric law for the zero-drift residue tests is unique. Check its compatibility with actual signed centers and slot intersections. No contradiction to the B1 gap is established. [Checks](../erdos142-rounding/joint.log).

**Divisibility of short spans.** [EO](ERDOS_142.md#eo-divisibility-of-short-spans-at-square-multiples) combines a modular ordering with a staircase drift. At $p^2\mid h$ for fixed odd prime $p$, near the triple threshold at that height, at least $1/(p+1)-o(1)$ of rows must lie within residue classes modulo $p$. Equation (643) also localizes this to short spans. Compare the actual counts with (642) before assuming near equality. A uniform residue model meets the lower test and (259) remains open. [Checks](../erdos142-rounding/shear.log).

**Opposite residue orders.** [EN](ERDOS_142.md#en-opposite-residue-orders-and-a-signed-center-test) proves a pointwise cut inequality (637) and a signed Fourier bound (638). Near the triple threshold, a multiplier cutting half the endpoint pairs on average forces small signed center imbalance. Look for an admissible multiplier violating (639), keeping the common slot savings. These rank tests use modified lifts and leave (259) open. [Checks](../erdos142-rounding/opposite.log).

**Endpoint spans at the triple threshold.** [EM](ERDOS_142.md#em-a-staircase-lift-and-a-restriction-on-short-spans) proves (633) by shifting both copies by a common staircase function of their source. At $T\sim(8/3)\delta g$ under B1 failure, for every fixed $0<a\le1$ at least an asymptotic fraction $a/32$ of the rows must have span at most $an$. Combine this with EL's disjointness test and the locations of genuine optimizer sites. The span distribution alone admits continuous models and (259) remains open. [Checks](../erdos142-rounding/stairs.log).

**Shared physical copies.** [EL](ERDOS_142.md#el-sharing-physical-copies-under-unit-averaging) proves the joint probability (629) for two rows sharing an endpoint. With $T$ defect rows and minimum physical slot cover $\rho$, the mean bill is at most $T/2+\rho/4+o(T)$. Near equality at the triple threshold $T\sim(8/3)\delta g$ under B1 failure forces almost all rows to have disjoint physical copies after discarding $o(\delta g)$ rows. Seek a quantitative overlap bound or control of larger row counts on genuine optimizers. This does not establish (259). [Checks](../erdos142-rounding/shared.log).

**Averaging the lift over units.** [EK](ERDOS_142.md#ek-averaging-the-signed-center-cost-over-units) bounds the mean center cost by $H-H^2/(4T)+o(H)$ for $T$ assigned local triples grouped into $H$ signed centers on a separated source. At a triple B1 gap this forces at least $(8/3-o(1))\delta g$ odd-defect supports per trimmed height. Seek a smaller weighted count using the actual endpoint increments in (623)–(626). This tests rank through a modified lift. The original (259) remains open. [Exact checks](../erdos142-rounding/units.log).

**Full lists or a sparse remainder.** [EJ](ERDOS_142.md#ej-a-sparse-remainder-if-simultaneous-packing-fails) shows that the EI weight obstruction already requires a local matching below $\lceil4s/3\rceil$. For every fixed $k$, a common random marking gives the full simultaneous packing if each height still has $16ds$ supports after any $k(s-1)$ site deletions, where $d=\binom k2(\binom k2-1)$. Under B1 failure, failure of this packing forces an induced family of bounded degree and large cover number in (622). Test that alternative using optimizer structure. The upper estimate (259) remains open. [Search checks](../erdos142-rounding/exposure.log).

**Five terms and dense height sets.** [EI](ERDOS_142.md#ei-counting-admissible-slots-and-retaining-dense-height-sets) rules out simultaneous left or right extensions of a shared pair at different heights. This lowers the five-term bound to $75<80$, reaching the original demand on full lists under the hypotheses of EH. For every fixed length the weighted coloring argument (619) retains a fixed fraction of any nonnegative height weights with no pair reused. See EJ.1 for a restriction on this weight test. The upper bound (259) remains open. [Slot counts](../erdos142-rounding/slots.log).

**Four-term crossing words.** [EH](ERDOS_142.md#eh-site-capacities-before-selecting-crossing-words) extends EG to the original per-height demand for $k=4$. A maximal collection with site degrees at most four has at least as many members as the minimum site cover. Random priorities then select disjoint supports without reusing a pair across lists. The closed neighborhood bound is $43$, below the threshold $64$. The BF.3 scale retains its density hypothesis. Equation (616) gives shorter lists without AG.2. Seek an independent obstruction to these simultaneous packings. This establishes a necessary lower bound under B1 failure, leaving (259) open. [Finite checks](../erdos142-rounding/capacity.log).

**Full height lists for (259).** [EG](ERDOS_142.md#eg-simultaneous-crossing-packings-on-full-height-lists) proves that under the triple B1 gap, every height on each of $B=\lfloor Q/(m^2gL)\rfloor$ disjoint BF lists must support $s$ site-disjoint crossing words with no original pair reused anywhere. Averaging over moduli avoids earlier pairs. Within one list, random priorities in a graph of degree at most six suffice simultaneously at all heights. For larger $k$ the result uses BF.3 and a reduced demand. An independent upper bound on how many lists admit such packings would be needed for a contradiction.

**Repeated bases and pair avoidance.** [EF](ERDOS_142.md#ef-repeated-residues-and-pair-avoidance-across-moduli) proves (609)–(612) for every fixed $k\ge3$. Injection modulo $pT$ suffices for the lift. A fixed pair has some nonzero completion error in every eligible tuple, so averaging over $T$ bounds the expected number of its completions by $O_k(\eta)$. Under B1 failure, even with one divisor repeated, $J=\lfloor R/(L\eta)\rfloor$ distinct moduli must each support $(1-o(1))\delta g/k$ disjoint surviving tuples without any repeated pair across lists. This statement takes no initial exclusions. The proof allows exclusions at a quantified cost. The ordinary pair count still accommodates these lists. Seek an upper bound using simultaneous constraints on the errors (610) within each list. The crossing-word estimate (259) remains open. [Checks](../erdos142-rounding/repeated.log).

**Original levels and divisibility.** [EE](ERDOS_142.md#ee-restricting-ordinary-orders-by-the-original-levels) eliminates mixed words by moving all sites to even representatives. For each $p\le R/2$ only even-step base progressions whose original level second differences are all divisible by $p$ survive, with exact probability $1/((k-1)R)$. Equations (606)–(608) give a rank test and necessary fractional packings. No divisor with a sufficiently small surviving family has yet been proved to exist. [Checks](../erdos142-rounding/slopes.log).

**Coloring the base representatives.** [ED](ERDOS_142.md#ed-coloring-the-base-representatives) proves that lifting by colors from a progression-free palette at spacing $3T$ leaves exactly monochromatic base progressions before clipping. This gives a direct sufficient rank test and forces the edge lower bound (603) under B1 failure. The maximum-degree test can succeed where EC.2 stalls. Control of the ordinary base edges for genuine optimizers is still missing. [Checks](../erdos142-rounding/palette.log).

**Repeated residues across optimizer choices.** [EC](ERDOS_142.md#ec-a-common-allocation-when-the-union-has-repeated-residues) proves the shared pair budget remains valid for alternative representatives modulo $(2m+1)q$. Each ordered progression forbids at most one choice for its last site. Equation (600) gives a direct rank test if successive low-degree removals leave no mixed order. The remaining mixed orders have not been eliminated. [Checks](../erdos142-rounding/levels.log).

**One-height test across optimizer choices.** [EB](ERDOS_142.md#eb-a-single-height-test-without-fixing-a-projection) assigns pair capacities before choosing an optimizer. A strict saving in (593) at one height on one maximum suffices for (259) after common deletion. Under B1 failure, fractional packings of actual rows at demand $8s$ would obey (596) even for different maxima selected at different heights within the separated family. This removes the projection choice for the actual-row test. It leaves the strict saving unproved. [Finite certificates](../erdos142-rounding/quotas.log).

**Switch conflicts for all fixed lengths.** [EA](ERDOS_142.md#ea-fractional-switch-conflicts-at-every-fixed-k) extends BZ.3 to every fixed $k\ge3$ on the common BF modulus. B1 failure forces simultaneous fractional packings of the same-height conditions (370) at demand $4s$, for every directed switch system of two genuine parents. This concerns fractional conditions, not integral words. The upper test now needs only a strict fractional saving on same-height conflicts. No such uniform saving is proved. [Exact checks](../erdos142-rounding/conflicts.log).

**Full fractional threshold.** [DZ](ERDOS_142.md#dz-strict-fractional-savings-suffice-after-common-deletion) proves for every fixed $k\ge3$ that any strict saving $F_1(H_q)<ms$ on the original BF system yields (259) after an allowed common deletion. The proof checks the harmonic cost bound by [integer arithmetic](../erdos142-rounding/harmonic.py) below 16,000 and analytically thereafter. It remains to exclude the simultaneous fractional packing (588) by independent arithmetic, or find a saving directly. This is a reduction, with the general BF density hypothesis unchanged.

**Constructive upper bound for (259).** [DY](ERDOS_142.md#dy-a-constructive-upper-bound-for-the-combined-cost-at-every-length-k) rounds fractional local, shared pair and height payments together for every fixed $k\ge3$ on the BF source. Equation (580) gives an explicit cover cost from any feasible weights. The worst-case factor in (581) is at most $k/2+1+H_{\binom k2}$ with $H_d$ the harmonic sum. The outstanding step is to find weights giving a strict saving at the original demand on genuine optimizers. [Numerical checks](../erdos142-rounding/check.log).

**Binary recovery under B1 failure.** [CU](ERDOS_142.md#cu-binary-recovery-on-a-large-set-of-endpoints) shows that (475) requires savings of order at least $\delta g|J|$ on BF.3. Even after $ms$ global pair payments a large endpoint set remains. Given its ordered equations with signed heights, one root per component determines all endpoint coordinates by (480), with outside middles supplied for triples. The next issue is to restrict the possible equations and signs independently of those coordinates. This does not prove (259). [Checks](../erdos142-binary-recovery/check.py).

**Combined payments in (259).** [CT](ERDOS_142.md#ct-a-bounded-search-for-savings-over-a-matching) proves that a saving of $b$ over the two-row matching cost, if attainable, can be witnessed by larger payment groups involving at most $6b$ rows plus a residual matching. A first saving can require two simultaneous triples. This applies to all $k\ge3$ for fixed uncapped heights. Estimate the deficit (475) on genuine optimizers and seek disjoint groups meeting it. No uniform saving has been proved. [Arithmetic examples](../erdos142-row-matching/checks.log).

**Same-parity payments in (259).** [CS](ERDOS_142.md#cs-a-matching-formula-for-same-parity-payments-in-259) gives an exact residual matching problem for four terms after fixing local payments, opposite-parity pairs and capped heights. On the injective moduli the graph splits into two families of paths and cycles. For $k>4$ the first four positions give an upper test. Seek a bound on the component imbalance or matching deficiency in (471) at the original demand. [Checks](../erdos142-parity-pair-graph/check.py).

**Independent parity rows.** [CR](ERDOS_142.md#cr-independent-parity-rows-and-nearby-source-blocks) gives a distinct-start cover (465) and a source-only alternative (468) for $k\ge6$. Either long blocks are numerous or the two parity classes support many nearby pairs of shorter blocks with equal step. Test whether overlapping height sets in (465) keep the mixed cost small when the ordinary row costs are small. The alternative remains compatible with B1 failure. [Checks](../erdos142-row-alignment/check.py).

**Parallel extensions over long intervals.** [CQ](ERDOS_142.md#cq-counting-parallel-extensions-over-a-long-interval) proves (459)–(463). Under B1 failure for $k\ge5$, even after deleting $\delta g/4$ source sites, at least $\delta n/(\log\log N)^\varepsilon$ ordinary blocks must have surviving extensions for each fixed $\varepsilon>0$ eventually. This uses no AG.2. For $k\ge7$ both step classes require parallel pairs. The next step is to bound the weighted sum in (462) using the locations of these pairs. Neither (259) nor B1 is proved. [Finite checks](../erdos142-parallel-extensions/check.py).

**One test for both step classes.** [CP](ERDOS_142.md#cp-paying-for-both-step-classes-with-ordinary-source-triples) replaces the separate even-step cost in CO by a weighted count of shorter source progressions for $k\ge5$. On one BF modulus an eligible even-step progression can serve only one test and an odd-step progression at most two. Seek a small preliminary deletion for which the residual counts violate (458). This upper bound remains open. [Checks](../erdos142-triple-anchors/check.py).

**Period-four lift.** [CO](ERDOS_142.md#co-a-period-four-lift-and-ordinary-four-term-progressions) removes compulsory change payments for $k\ge6$. For $k\ge7$, (451) separates the two shorter parity-row costs from a weighted count of ordinary four-term progressions. Seek a mean even-step cost below the gap and test the residual blocks against (452). Neither bound is settled. [Checks](../erdos142-period-four/check.py).

**Compulsory centers and matchings.** [CN](ERDOS_142.md#cn-counting-the-compulsory-centers-in-the-phase-construction) splits the phase-specific change payments for $k\ge4$ into compulsory copies and a bipartite matching cost. Count the displaced extensions of ordinary $(k-1)$-term progressions in (443), then test the required mean matching size (445). The uniform estimates remain open. [Offset checks](../erdos142-change-centers/check.py).

**Phase intervals for all lengths.** [CM](ERDOS_142.md#cm-exact-phase-intervals-for-every-fixed-length) characterizes lifted progressions by two gaps and a starting interval. Equation (440) charges one forced center copy per signed site and phase. Seek a unit and assignment with total interval size strictly below the B1 threshold. The uniform estimate remains open. [Checks](../erdos142-phase-words/check.py).

**Ordering residues before doubling.** [CL](ERDOS_142.md#cl-ordering-residues-before-doubling) gives an exact survival criterion (433) and a direct rank test (434) for triples. Seek a unit and a common phase minimizing the number of charged center copies, allowing for the boundary. A trimmed finite example saves two deletions. The target construction changes, so this does not prove (259) on the original family. [Checks](../erdos142-phase-order/check.py).

**Reverse cuts for triples.** [CK](ERDOS_142.md#ck-reverse-cuts-cyclic-windows-and-the-second-rank-difference) separates long crossings from local cyclic triples and pairs at distance $h$. Any cheap cover must satisfy the two-sided window and rank tests (426)–(430). For an upper estimate in (259), seek a common cover of the reverse crossings and cyclic windows in (425). This remains open. [Finite checks](../erdos142-reverse-cuts/check.py).

**Interval cuts for odd defects.** [CJ](ERDOS_142.md#cj-odd-defects-as-crossings-of-interval-cuts) represents all triple supports of odd defect $h$ by cuts in length $n+h$. The upper test (422) requires only crossing covers. Seek a small union of projected payments across the grid, counting repeated sites once. The intermediate rank gives lower bounds (423)–(424), but the required upper bound remains open. [Checks](../erdos142-odd-cut/check.py).

**Distinct centers for triples.** [CI](ERDOS_142.md#ci-distinct-old-centers-after-removing-an-odd-defect) shows that after deleting an odd defect, the remaining translated candidates must support a forest with distinct old centers and at most the rank deficit many components. Test (420) with the actual local deletions. The pools may be empty, so this gives no uniform saving yet. [Finite checks](../erdos142-midpoint-core/check.py).

**Weighted local covers.** [CH](ERDOS_142.md#ch-deterministic-local-costs-and-slack-at-the-original-demand) brackets the pair cost using one fixed collection of bounded groups for every residual list. On the BF family, (415) for a nonempty set of heights suffices for a strict saving after enlarging the common deletion within its allowance. For the unchanged instance use the upper sum in (413). The missing arithmetic step is to prove (415) independently of the assumed gap. [Finite checks](../erdos142-ticket-average/check.py).

**Bounded groups for every fixed length.** [CG](ERDOS_142.md#cg-bounded-groups-for-all-pair-payments) proves (406)–(411) on the BF injective family. For any fixed tolerance the residual pair cost is approximated by summed exact costs on bounded sublists with no shared pair across sublists. Local payments and caps stay shared globally. Seek a preliminary choice for which every such collection falls below the threshold in CG.3. The relative error can miss a one-payment saving, and (259) remains open. [Overlap checks](../erdos142-affine-cells/check.py).

**Triple pair payments.** [CF](ERDOS_142.md#cf-opposite-parity-pairs-form-a-pseudoforest-for-triples) gives the exact cost (402) after local payments. Each opposite-parity component has at most one cycle. A prime choice makes the relative matching error in (405) $O(Q^{-1/3})$ under BF.3. Seek local and same-parity payments that reduce the remaining matching size by more than their cost plus the cycle allowance. This saving is unproved. [Checks](../erdos142-pair-forest/check.py).

**Common-step covers.** [CE](ERDOS_142.md#ce-covering-arithmetic-segments-with-the-same-step) gives the matching upper bound (398) for (259) and the step-count test (400)–(401) for independent shifts. On BF moduli the chosen within-row pairs cannot pay across heights. Test other index distances first, then bound the residual matching. A uniform strict saving remains open. [Checks](../erdos142-step-runs/check.py).

**Independent row shifts.** [CD](ERDOS_142.md#cd-independent-parity-shifts-in-the-two-rows) proves (390)–(395). For $k\ge5$ five entries recover both shifts and the height. Under B1, either more than half the shifts require large ordinary covers or the array forces order at least $M^3\delta g$ distinct five-entry prefixes. For $k=4$ the corresponding lower bound is of order $M^2\delta g$. Test the first alternative by bounding ordinary covers and the second by counting extensions with the common step in (392). Neither exclusion is established. [Finite checks](../erdos142-independent-shifts/check.py).

**Counting full words without a modulus.** [CC](ERDOS_142.md#cc-a-larger-translation-array-for-counting-actual-progressions) proves (385)–(389). Under the B1 gap and the density condition of CC.3 one can use order $n/(\log\log N)^{1+\zeta}$ tests, even repeating one height. Each test forces disjoint full words. Their consecutive triples cannot recur across tests, though pairs can. Seek an upper bound on the participating sites after removing repeated indices by (387). The combined upper bound (259) remains open. [Finite checks](../erdos142-parity-array/check.py).

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**Translated switches, (376)–(380).** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) starts with one maximum and allows individual sites to move by a fixed offset. Retaining boundary constraints gives an exact test for (259) within this family. At length 12 moving 7 to 11 lowers the combined cost from six to five while all three local costs stay two. In a separate trimmed network, under the BF density and B1 gap assumptions, every prescribed height admits the original demand of index-disjoint paths for every fixed $k\ge3$. Each path marks a pair in a triple of absolute second difference $3h,5h$ or $8h$, with no marked pair repeated globally. Other sites can recur and ordinary progressions can supply marks. A uniform upper bound remains open. [Checks](../erdos142-shift-flow/README.md).

**Optimizer conflicts and (259), (370)–(375).** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) computes the best combined cost over genuine maxima between the intersection and union of two parents. Fix an ordinary projection and one proposed omission per mixed row where possible. Pay for unavoidable rows and at least one row of each incompatible pair. Minimizing over the choices gives the exact cost. Without a fixed projection, obstructions of size three are already necessary at length seven. Under the BF density and B1 gap assumptions the same-height conflicts give a fractional certificate of the original demand for $D_k<8$. The independent upper bound needed to prove (259) remains open. [Finite checks](../erdos142-conflict-cover/README.md).

**Two choices for the replacement row, (361)–(369).** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) splits new sites by parity. Under BS near equality, at least $(1-o(1))G/[4(2k-1)]$ physically disjoint witnesses are necessary, each a mixed progression or two progressions sharing a displaced site. Both progressions of a pair may be ordinary. Allowing an arbitrary split gives an exact minimum deletion formula (367) with the common sites fixed. For $k=3,4$ every odd cycle in that formula uses both a mixed progression and an ordinary progression. The compulsory single-site deletions can already exhaust the gap. A uniform upper bound on their cost together with the cycle cost remains open, as does (259). [Checks](../erdos142-parity-switch/README.md).

**Insertions into genuine price optimizers, (357)–(360).** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) considers all new progressions created by inserting external sites. If at most one omission per old progression clears them, the insertion has size at most the rank deficit $d$. Every minimal obstruction has more incident blockers than labels on every nonempty subset of its active labels. In the BU row replacement, hitting the unions of just the minimal obstructions involving a mixed progression costs at least $d_0-d$, asymptotic to $G/2$ in BS near equality. A contrary arithmetic upper bound would exclude that branch. It remains open. [Checks](../erdos142-insertion/README.md).

**Packing at every height, (351)–(356).** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) shows that a row gap $\Delta$ forces at least $\Delta/k$ disjoint mixed progressions. Choose any one eligible even site from each. A matching saturating the old sites can leave all those representatives unmatched. Under the BF.3 density estimate and B1 failure, for $k=3,4$ all $m$ prescribed heights simultaneously admit $s=\lceil\delta g/(16k)\rceil$ words each, disjoint within heights with no pair reused anywhere, even after a common deletion of size up to $\delta g/8$ containing $S_q$. The matching can vary with the height and choices. For four terms the conflict degree is at most 11 by parity. This certifies $U_s=ms$ under the gap. The independent upper bound (259) remains open. [Finite checks](../erdos142-routed/README.md).

**Restoring the old row, (344)–(350).** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) gives an exact optimization when the odd row and the shared even sites are kept. The cost of displaced old sites depends on a directed boundary. In BS near equality, every choice of even maximum and omissions forces $\gg_k g/(\log\log N)^2$ short conflicts, even for poor overlap. Different witnesses have disjoint sites on the progressions supplying their arcs and terminal constraints. The matching used to route paths is held fixed.

An upper bound of $o(G)$ on the sites needed to hit these short conflicts for one choice would exclude this branch. That bound and the larger-loss case remain open. [Finite checks](../erdos142-restoration/README.md).

**Replacing one row, (337)–(343).** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) restores a repair allowance of $G/2+o(G)$ in the BS near-equality case, where $G=2r_k(\lceil N/2\rceil)-r_k(N)$. Keep one parity row of the priced parent and use a genuine free maximum in the other. Equation (341) computes the remaining cost by optimizing omissions and bipartite matchings. Equation (343) bounds how many new sites can survive together when the previously occupied sites are retained.

A cost below the allowance at one height would give a contradiction. Finding that cost uniformly remains open. This test permits different sources in the two rows and does not establish (259) for identical copies. [Exact checks](../erdos142-asymmetric/README.md).

**Transferring the matching.** [BT, (330)–(336)](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) shows that the near-equality case of BS forces shorter lengths $M$ with fixed excess at $H(M)$ and
$$
 \liminf (\log\log M)\left(1-\frac{r_k(M)}{2r_k(\lceil M/2\rceil)}\right)
 \ge c\log 2
$$
for any fixed $0<c<\log(k/(k-1))$. The length sequence can depend on $c$. For the smaller range in BT.4, either a fixed positive halving loss occurs along a subsequence or increasingly many steps have the displayed scale of loss and every shorter optimizer in a fixed price range below two has linearly many disjoint progressions. The deficit after omissions may still exceed the allowance for (259). [Exact finite checks](../erdos142-short-transfer/README.md).

**A transition near price one.** [BS, (322)–(329)](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) adds a price to the BQ selection. If the first halving is within $o(1/L)$ of its prescribed log slope, the parent has an induced matching of size $(1-o(1))r_k(N)/(k-1)$ and the original score ratio is at least $k/(k-1)-o(1)$. This connects that branch to the matching question in F at multiplier two.

The shorter optimizer has $o(g)$ ordinary progressions at the BR price. Above the transition it has $(1-o(1))g/(k-1)$, but the size deficit after omissions is asymptotic to the whole halving allowance. The estimate leaves the larger-loss case and the strict saving in (259) open. [Finite verification](../erdos142-price-transition/README.md).

**An upper bound for the combined cover.** [BR, (317)–(321)](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) uses a shorter optimizer at price one. Its ordinary progressions are disjoint. Omitting one site per progression produces a maximum free set. A weighted matching assigns groups of mixed words to these omissions, leaving only unmatched groups to pay for. Optimizing the grouping gives the exact minimum over those free outcomes. At prices just above one, (321) bounds the possible size deficit and (320) gives a test against the halving gap.

At length eight, one choice of omissions and shared pairs costs three against a cap of four, while each height separately reaches its cap. [Finite checks](../erdos142-omission/README.md) verify all nine outcomes. This example uses test demand two. Finding a sufficiently cheap grouping at the asymptotic demand of (259) remains open.

**First halving across prices.** [BQ, (310)–(316)](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) shows that if the original score ratio reaches $a>1$ infinitely often, then for any fixed $0<c<\log a$ there are lengths retaining fixed excess at $H(N)$ with
$$
 1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ge 1-2^{-c/\log T},\qquad \log T\sim(4k-3)\log\log N .
$$
The original B1 coefficient was $(\log a)/2$. The retained excess here depends on $c$ and can decrease as $c$ increases. The proof weights the full score curve in log price. Near equality forces a price below or at the parent cap with a fixed score excess, normalized edge penalty at least $A/(4L)$, and negligible fractions of odd-step or boundary-crossing edges. At that price both partitions have small row deficits relative to the edge penalty. The priced optimizer is distinct in role from the free source needed for (259). [Checks including price ties](../erdos142-price-integral/README.md).

**Two partitions, (303)–(309).** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) shows that the rank at $\lceil N/q\rceil$ tests all strides up to $q$. For each stride use two partitions with the same row count, starting from opposite ends. An edge internal to both has step divisible by that stride. Averaging over prime powers gives the finite comparison
$$
 q C_{v(1+r_*)/2}(\lceil N/q\rceil)\ge C_v(N),\qquad
 r_*=\min\left(1,\frac{\log\lfloor(N-1)/(k-1)\rfloor}{\log\operatorname{lcm}(1,\ldots,q)}\right)
$$
for $N\ge k$, $2\le q\le N$ and $v>0$. On BO lengths, throughout $(1+\epsilon)\log N\le q\le T$ the ratio $q r_k(\lceil N/q\rceil)/r_k(N)$ exceeds the baseline $q^{\sigma/2}$ by a relative amount $\gg_\epsilon\beta$. This forces extra loss at some halving in (309). It does not identify the first halving or prove the upper bound (259). [Exact checks](../erdos142-two-partitions/README.md).

**Joint length and price selection.** [BO, (297)–(302)](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) shows that failure of A1 would give a halving gap of order at least $1/\log\log N$ and a genuine optimizer at a supporting price $v\le H(N)^{1+o(1)}$ on the same interval. If the loss $1-r_k(N)/(2r_k(\lceil N/2\rceil))$ is $O(1/\log\log N)$, each parity row and each consecutive half must contain a positive fraction of its progressions. At the smallest slope in (300), almost every progression has even step and stays in one consecutive half.

The proof prices each restricted row according to its shares of sites and edges. Keeping the full price function gives the logarithmic penalty (299) for sparse rows. The parent price may exceed $H(N)$. The free half-set in (259) is a different optimizer. The required upper bound remains open. [Finite checks](../erdos142-joint-rows/README.md).

**29 December · Simultaneous row bounds.** [BN, (289)–(296)](ERDOS_142.md#bn-restarting-b1-at-a-short-row) proves a selection theorem under failure of A1. For any fixed $0<b<1$ there would be B1 lengths retaining a fixed excess, depending on $b$, with
$$
 \min_{2\le q\le N}\sum_{i\bmod q} r_k(|I_i|)\ \ge\ (b-o(1))C_{H(N)}(N),
$$
where $I_i$ are the residue classes in $[N]$ modulo $q$. Thus a prescribed prime mean cutoff strictly below one can be excluded on a suitable selection. This gives no uniform exclusion for cutoffs approaching one.

**Proof.** Choose $1<a<1/b$ below the limsup of the score ratio. If a B1 test length has rank density below $b$ times the selected score density, partition and transfer the price to restart there with ratio greater than $a$. Every block shrinking by the mixed-prime scale increases score density by a fixed factor. The digit bound limits total logarithmic shrinkage to $O((\log\log M)^2)$ from the starting length $M$. At termination rounded subdivisions give the displayed estimate. For every fixed $\epsilon>0$ choose $b>1/(1+\epsilon)$. Either infinitely many selected ratios are at most $1+\epsilon$, or (296) forces a positive fraction of the half-set as local cover cost. Both cases remain open. [Workspace audit and exact checks](../erdos142-review-2026-12-29/README.md).

**Inequality (259) remains open.** The [switching argument, (279)–(288)](#a-combined-cover-after-switching-optimizers) shows that switching between genuine maximum sets can turn equality into a strict saving at finite test demand. The [common-deletion argument, (265)–(278)](#the-combined-cost-in-259) shows that, under the density estimate and a hypothetical B1 failure, the crossing words alone force the entire cap on selected heights. A proof of the required upper bound still has to contradict that conclusion using optimality at the same length.

**Testing (259).** [The column comparison](#testing-inequality-259-on-genuine-optimizers) gives an exact cost formula and a new restriction on all maximum half-sets under B1. The upper bound needed for a contradiction remains open.

**Odd heights.** [A matching upper bound](#an-upper-bound-at-the-prescribed-odd-heights) applies directly to (243). It improves finite examples. The quantitative estimate needed for all B1 sequences is open.

**Packing test.** [Equations (244)–(252)](#can-genuine-optimizers-support-the-rounds-in-243) show what would follow if a maximal packing stopped early. A maximum set on 15 sites supports three odd rounds. Excluding the required asymptotic packings is still open.

**27 December update.** [Packings across heights](#what-a-b1-exception-forces-across-different-heights) give a necessary condition for every B1 exception. The same pair of sites need never be reused. Under the quantitative hypothesis in AG.2 the words can also be chosen with distinct entries for every fixed $k$.

**Exact occupancy.** [The tests on actual sets](#prime-weight-from-actual-occupied-sites) give sufficient conditions for the required weight. Every exceptional sequence must satisfy the packing bounds (229) and (233). [The rank test](#exact-occupancy-and-qualifying-primes) uses a common price and shorter free ranks. The earlier numerical assignment cannot come from actual occupied sites. A different family with all affine restrictions has zero qualifying weight but excludes unrestricted competitors. [Mixed strides](#a-stronger-mixed-prime-comparison) improve the B1 constant to $4/3$, with a further saving for positive penalty fractions. For triples, (238) tests the joint residue populations across multiple moduli. The proof for all genuine optimizers remains open.

**Qualifying primes.** [One shorter score](#a-lower-bound-on-qualifying-prime-weight) can certify several disjoint prime ranges. The B1 numerical conditions still permit only $O(t)$ qualifying weight even with consistent upper bounds on child step counts. Exclusion for actual sets remains open.

**Inequality (166).** [The exact threshold](#exactly-when-a-prime-satisfies-166) characterizes each prime and gives a sufficient test using shorter free ranks. The weighted contradiction required for all B1 sequences is still missing.

**Nonflat profiles.** [The all-price comparison](#a-comparison-for-nonflat-density-profiles) rules out the earlier two-line score family. A different numerical curve passes this comparison, leaving the general exclusion open.

**Squared deviations.** [The squared window bound](#a-bound-that-survives-the-two-site-perturbation) rules out every bounded additive perturbation of the model's flat intervals. A proof for general B1 sequences remains open.

**Shared-site update.** [The window theorem](#what-shared-residue-incidences-rule-out) excludes the exact numerical rank profile in AI.2. Its conclusion is sensitive to additive errors of only two sites. The general B1 exclusion remains unproved.

**Exception count.** [The score bound](#how-tightly-b1-lengths-must-cluster) confines all fixed-excess lengths to $O(\sqrt J\log J)$ blocks among $J\le j<2J$. An explicit numerical model attains that order. Exclusion for genuine interval optimizers remains open.

**Joining update.** [The two-piece theorem](#two-piece-joining-theorem) achieves the required rate simultaneously for every length in most dyadic blocks. The proof does not control a sequence confined to the exceptional blocks.

## The target and the proposed answer

For fixed $k\ge3$, let $r_k(N)$ be the largest size of a subset of $[N]=\{0,\ldots,N-1\}$ containing no nonconstant $k$-term arithmetic progression. We seek an independently specified $f_k$ such that $r_k(N)/f_k(N)\to1$ along **all** integers.

Write $e_k(B)$ for the number of increasing progressions in $B$. Let $G=\lceil\log_2(2N)\rceil^{4(k-1)}$, $H=2^kG$, and $C_v(N)=\max_{B\subseteq[N]}(|B|-e_k(B)/v)$. The candidate in [A2](ERDOS_142.md#a-the-estimator) is
$$
 D_G=\max_{z\ge0}\left\{\sum_x z_x:
 \sum_{F}\prod_{x\in F}z_x\le G\sum_x z_x(1-z_x)\right\},
$$
where $F$ runs over the increasing progressions in the full interval.

### Finite theorem

For every $N$ and $k\ge3$, $r_k(N)\le D_G\le C_H(N)$.

**Proof.** A maximum free set supplies its indicator. Every feasible vector satisfies $\sum z_x^2\le\sum z_x$, hence $\sum z_x\le N$ by Cauchy–Schwarz. The feasible set is closed and bounded. For a feasible vector retain sites independently with probabilities $\min(1,2z_x)$. Each probability is at least $2z_x-z_x^2$. The expected size is therefore at least $\sum z_x+\sum z_x(1-z_x)$. The expected progression penalty divided by $H$ is at most $\sum_F\prod_{x\in F}z_x/G$, which by feasibility is at most $\sum z_x(1-z_x)$. Some realization scores at least $\sum z_x$. Maximizing proves the inequality.

**Missing step A1.** Prove $C_H(N)-r_k(N)=o(r_k(N))$. This would give the claimed ratio by squeezing. It is sufficient for this route. Refuting it would leave the original problem open.

## What the OpenAI result changes

[OpenAI’s arithmetic-progression manuscript](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) states $r_k(N)\le C_k N\exp(-c_k(\log N)^{\epsilon_k})$. Its [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) covers the reciprocal-sum consequence. We keep the quantitative input explicit.

[AG, equations (146)–(147)](ERDOS_142.md#ag-transferring-an-absolute-bound-to-the-score) proves a finite prime-row inequality unconditionally. Assuming the displayed external estimate, it yields
$$
 r_k(N)\le D_G\le C_H(N)\le
 2C_k N\exp\!\left[-c_k4^{-\epsilon_k}(\log N)^{\epsilon_k}\right]
$$
for all sufficiently large $N$. The proof charges each ordinary progression to primes dividing its step. Primes greater than $\sqrt N$ charge a given step at most once. This upper bound leaves the ratio $C_H/r_k$ undetermined.

## A combined cover after switching optimizers

**A strict finite case.** [BM, equation (288)](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) allows the source to change while certifying it remains maximum. At $n=18$, $N=36$, put $C=\{0,1,6,13,14,17\}$. With heights $3,9,15$ and test demand two, the exact combined costs are

| Maximum source | Costs at the three heights | Combined capped cost |
|---|---|---:|
| $C\cup\{4,16\}$ | 3, 2, 2 | 6 |
| $C\cup\{5,8\}$ | 3, 3, 3 | 6 |
| $C\cup\{5,16\}$ | 3, 2, 2 | 5 |

The third source beats the cap although each parent saturates it. Pay the cap two at height 3, site 5 at height 9, site 1 at height 15 and the pair $\{6,13\}$ once. [Exact enumeration](../erdos142-combined-259/switches.log) verifies the ranks and costs.

**Why switching works.** Each ordinary progression in the union of two maximum sets meets both differences. Choose one opposing pair per progression. The resulting bipartite graph must have a perfect matching, since otherwise some group of sites on one side could replace fewer neighbors on the other and improve the maximum. Keep one endpoint per matched pair and forbid selecting both members of any chosen opposing edge. These implications preserve freeness and size. A directed cut implements the implications and charges a shared resource only once. The cut bound still requires a suitable choice of graph at B1 scale.

**A second exact comparison.** [BL](ERDOS_142.md#bl-exchanging-sites-while-preserving-genuine-optimality) gives two maximum sets on 19 sites differing by moving 6 to 0. This preserves the occupancies modulo six, all clipping losses, all individual height costs and the separate costs for internal and crossing words. The combined cost at test demand three drops from nine to eight. Equation (287) bounds the cost by sampling legal replacements and grouping payments triggered by the same event.

**Asymptotic tests.** [BJ](ERDOS_142.md#bj-a-direct-upper-bound-by-removing-low-degree-sites) gives a direct upper bound. After paying for global pairs, repeatedly remove sites in fewer than $d$ remaining rows across heights. Charge each disappearing row to its first removed site. Cover the surviving rows at each height by the less frequent parity, since odd defects use both parities. Equation (279) gives the resulting price. A surviving system with minimum degree $d$ satisfies the linear dimension bound (281).

[BK](ERDOS_142.md#bk-identical-joint-residues-can-give-opposite-combined-costs) constructs two unbounded families of triple-free sources with identical residues modulo $2q$ and no clipping. One has zero cost and the other saturates every tested height at the same demand based on their size. Both use maximum sets as seeds. Equation (285) proves that the constructed sources themselves fall short of the final rank. They demonstrate a limitation of the residue data.

**Unresolved.** The finite demands above are chosen tests. None of these arguments proves a cost strictly below (259)'s threshold for some genuine maximum at every hypothetical B1 length.

**Demand check.** The [integer packing audit](../erdos142-combined-259/saturation.log) found full packings at demand one for all 2,469 maximum triple-free sets at lengths 16–47 tested with heights $3,9,15$, and all 394 maximum four-term-free sets at lengths 26–38 with heights $5,15,25$. It uses the version allowing repeated entries. Here $g\le21$, so $\lceil\delta g/(16k)\rceil=1$ for every $0<\delta\le1$. Thus none of those unmodified instances gives a strict saving at that demand. The lengths have not been shown to satisfy the B1 hypotheses. The [full audit](ERDOS_142.md#combined-cost-search-and-demand-audit) describes the other demands.

## The combined cost in (259)

**Partial result.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) removes all internal words for a large family of heights. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) strengthens the necessary packing. [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) computes exactly how much two separate covers can save by sharing sites and pairs. We use the research plan’s separation of finite identities, external estimates and the asymptotic claim.

**One common deletion.** Put $L=\log\log N$, $n=\lceil N/2\rceil$, $g=r_k(n)$ and $s=\lceil\delta g/(16k)\rceil$. Under AG.2, or the triple estimate in AY.4, fix $m=\lceil\exp(L^\gamma)\rceil$ for sufficiently large fixed $\gamma$ and $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$. For any maximum free $A\subseteq[n]$ we can choose an odd $q\in[Q,2Q)$ coprime to $(k-1)!$ and delete $o(\delta g)$ sites so that the survivors have distinct residues modulo $q$. Indeed, averaging over such $q$, at most $O_k(g^2n/Q^2)$ sites participate in collisions, by counting the possible quotients $|x-z|/q$. The strengthened deletion (265) also enforces (240).

At heights $q,3q,\ldots,(2m-1)q$ only crossing words survive. Fix two sites and orient a word to put the first chosen site before the second. Their index distance fixes the modular step. For distance at least two, three consecutive sites between them are fixed by injectivity and determine the height. For distance one, extension to the left or right gives at most two heights. **A pair can therefore occur at at most $k$ heights.**

Write $\tau_h$ for the minimum site cover at height $h$ and $U_s$ for the minimum combined left side of (259). Replace each paid pair by an endpoint at each height where it occurs. With $\epsilon=1$ and $D=k$ the target is $U_s<ms$, and
$$
 \sum_h\min(s,\tau_h/k)\ \le U_s\le\ \sum_h\min(s,\tau_h).
$$
If any $\tau_h<ks$, we can additionally delete that cover from the common source within the budget, making one height empty and proving the strict bound on the resulting instance. Conversely $U_s<ms$ already forces some $\tau_h<ks$ on the tested source. Under the B1 gap, however, deletion from both rows gives $\tau_h\ge(1-o(1))\delta g$ and hence $U_s=ms$. This is a necessary consequence of the assumed failure. To reach a contradiction we still need an independent upper estimate on the realized crossing words.

**Stronger packing requirement.** On a suitable subprogression of $\lfloor m^{1/4}\rfloor$ heights a hypothetical B1 exception has $s$ disjoint words at **every height**, without reusing a pair anywhere. Starting from $2s$ words per height, count conflicts by (266). A random subprogression from the family in BG.1 has only $o(s)$ conflicts in expectation. Remove one word per conflict on a suitable choice.

**When both kinds of words occur.** At fixed retained heights $J$, let $b_I,b_X$ be the costs of covering the internal and crossing words separately. Let $e_I(T),e_X(T)$ be the additional costs of requiring both covers to include the same set $T$ of shared resources, each charged in full on both sides. Taking unions and then intersections gives the exact identity
$$
 B(J)=b_I+b_X-\max_T(|T|-e_I(T)-e_X(T)).
$$
A maximum triple-free set on 19 sites, $\{0,1,4,5,11,12,15,16\}$, has separate costs four and five at heights $3,9,15$ in $[38]$. The combined optimum is eight. Fixing either side at its separate minimum costs nine. At **test demand three**, only all three heights together beat the cap. At demand one the bound is saturated. The [integer verification](../erdos142-combined-259/witness.py) checks maximal size and every one of the 1,024 choices of shared resources. This finite example does not prove (259) at the B1 scale.

The [second exact calculation](../erdos142-combined-259/exact.log) gives a maximum set of length 35 for which the first unit of saving requires eight shared choices. Testing only smaller exchanges misses the saving there.

**Which pairs can be shared?** [BI](ERDOS_142.md#bi-which-crossing-words-can-share-a-pair) proves that the index distances of a common pair at different heights must be coprime. Otherwise the modular subdivisions coincide, and an odd index stride recovers the height on at least one side. With the stronger modulus choice in BI, three shared sites would give proportional index triples by a small determinant. The common reduced denominator would contradict coprimality. Thus different heights can share at most two sites. Equation (278) tests the remaining words after site deletions by charging each global pair at most $\binom{k}{2}$ labelled supports.

## Testing inequality (259) on genuine optimizers

**Partial result.** [BE, equations (260)–(264)](ERDOS_142.md#be-testing-259-by-residue-classes) separates the exact cost from the estimate still needed. Let $m$ count the heights and $\theta=\min(1,(12k-\epsilon)/D)$. On any subset $J$ of the heights let $B(J)$ be the least cost of covering every word by paying once for a global pair or once for a site at a specific height. By (253) the minimum left side of (259) is exactly
$$
 \min_{J\subseteq H}\{s(m-|J|)+B(J)\}.
$$
This follows by deciding at each height whether to pay the cap $s$ or cover all residual words. Pairs active at just one height can be replaced by one endpoint there.

At heights $h=qt$ for fixed odd $q$, the source coordinates of each word form a progression modulo $q$. Constant-residue words are shorter instances at the same $t$ in each column, with the exact clipping in BE.2. If their costs are $B_i(J)$ and the cost of the remaining words is $B_*(J)$, then
$$
 \sum_i B_i(J)\le B(J)\le \sum_i B_i(J)+B_*(J).
$$
Thus the upper sum below $s(|J|-(1-\theta)m)$ proves (259). Separate solutions can overcharge shared sites, as the example at $N=19$ shows.

**A restriction on every B1 exception.** Let $e_q(A)$ be the fewest sites one must delete from a maximum half-set $A$ to leave occupied residues containing no modular $k$-term progression of nonzero step. Write $L=\log\log N$. In any $W$ consecutive dyadic levels within $[L^6,n/L^6]$, choose a level uniformly and then an odd modulus uniformly in that level. For fixed $0<\eta<1$,
$$
 \Pr_q\{\exists\text{ maximum }A:\ e_q(A)<(1-\eta)\delta g\}
 \ll_{k,\eta}\frac{1}{\delta\sqrt W}.
$$
This tends to zero if $W/L^2\to\infty$. At each good modulus every maximum half-set therefore supports at least $(1-\eta)\delta g/k$ disjoint modular witnesses.

**Proof outline.** Each retained class contributes at most $r_k(\lceil n/q\rceil)$ sites. Populate those same classes independently in the parent with $r_k(\lfloor N/q\rfloor)$ sites each. Modular freeness prevents crossings. A small $e_q(A)$ would force a proportional rank loss at this shorter scale by B1. The transitions $q\mapsto2q\pm1$ preserve the uniform distribution on odd integers in successive levels. The rank losses telescope along these paths, with summable rounding errors. The density estimate (152) bounds their total by $O(\sqrt W)$, giving (264).

**Remaining gap.** Modular witnesses need not lift to actual mixed progressions at a prescribed odd height. The argument excludes cheap restriction to modular free residues on most of these moduli. It does not prove the required upper bound on the combined cost, so (259) and the general B1 exclusion remain open.

## An upper bound at the prescribed odd heights

**Partial result for genuine optimizers.** [BD, (253)–(259)](ERDOS_142.md#bd-odd-defects-and-bipartite-matchings) gives a finite upper bound for the rounds in (243). We separate the exact parity constraint from the quantitative estimate needed to contradict B1, following the research plan.

In each mixed word $y_0+y_2-2y_1=\pm h$. At odd $h$, the first and third sites have opposite parity. Fix any global set $P$ of pairs. Discard supports containing a pair in $P$. From each remaining support choose one even and one odd site and join them. Let $c_h(P)$ be the smallest possible maximum matching size over all such choices at height $h$. Then for demand $s$,
$$
 \boxed{\displaystyle
 s R_s\le |P|+\sum_h\min(s,c_h(P)).
 }
$$
Indeed selected words containing a pair in $P$ consume distinct pairs globally. At each height the others project to disjoint edges. Any explicit choices give a valid upper bound. Optimizing the choices gives exactly the minimum number of sites hitting the remaining supports, by bipartite matching duality and choosing one covered site in every projected pair.

**A strict improvement.** Take $A=\{0,1,3,4\}$, maximum triple-free on $[6]$, with $N=12$, heights $1,3,5$ and $s=2$. The empty $P$ gives three as the upper bound for $R_2$. Taking $P=\{\{0,1\}\}$ leaves cover costs $1,2,1$. Thus $2R_2\le5$ and $R_2\le2$. Heights 1 and 3 attain two rounds with supports $\{0,1\},\{3,4\}$ and $\{0,3\},\{1,4\}$ respectively. This example uses the version permitting repeated entries. BD.1 gives a separate improvement with distinct entries.

**What would finish the argument.** For one height on the full clipped set, with no prior deletions and $P=\varnothing$, a projected graph with a vertex cover of size below $\delta g-b_h/2$ would suffice. Delete those sites from both copies. The remaining free set would have size greater than $2g-2\delta g$, contradicting B1. Here $b_h$ counts the clipped occupied sites. For many heights, (259) gives an alternative threshold including global pair costs. For triples on consecutive odd heights the new bounds on pair multiplicity are $3r_3(2M)$ for opposite parity and $2r_3(2M)$ for equal parity.

**Open step.** Neither the required small cover nor (259) has been proved for every exceptional sequence. Equation (253) shows why merely optimizing the choice of pairs cannot by itself supply the missing estimate.

## Can genuine optimizers support the rounds in (243)?

**Partial result.** [BB, (244)–(248)](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) gives a finite upper bound and an inverse statement. [BC, (249)–(252)](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms) shows why the prescribed odd height matters. We follow the method described in BA of separating exact constraints from quantitative losses.

Let $s=\lceil\delta g/(16k)\rceil$ and let $\tau_h$ count the fewest source sites meeting every remaining mixed word at height $h$. A round chooses $s$ disjoint supports. If $I$ is the set of heights in any maximal collection of rounds with no repeated pair, then
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le \binom{k}{2}s|I|\big(2k(k-1)r_k(M)-1\big).
$$
Indeed at each unused height discard words containing an already used pair. The union of a maximal disjoint family of remaining words meets all of them and costs at most $k(s-1)$ sites. For discarded words add one endpoint per active used pair. Each such pair is active at most $2k(k-1)r_k(M)-1$ times outside the selected heights by BA.5.

Consequently if even one maximal collection stops at $o(M/r_k(M))$ rounds, then almost every good height has $\tau_h\le k(s-1)+o(s)$. Delete this cover from both rows. Counting the two source deletion allowances of $\delta g/8$ each and the clipping loss gives
$$
 2g-r_k(N)\le(5/8+o(1))\delta g,
$$
contradicting the B1 lower bound $2\delta g$. **Early termination is the unproved premise.** The bound in (244) can certify it using site prices at each height and pair prices shared by all heights.

For triples, even without B1, a genuine maximum $A$ forces $\gg M/r_3(M)$ rounds of $\lceil g/100\rceil$ disjoint triples with one fixed multiplier $j\in\{1,2\}$ and $|x+z-2y|=jh$ under BC.1's size conditions. Indeed after small deletions the two translates $Y_h,Y_h+h$ are disjoint in $[n]$. A cover of both defect families must cost at least $|Y_h|-g/2$, since deleting it from both rows leaves a free set. At least half the good heights therefore have the same multiplier with cover size at least $g/5$. Apply the preceding pair count. Only $j=1$ gives the prescribed odd lift. If odd rounds are scarce at sublinear demand, (252) forces at least $(1-o(1))g$ midpoint incidences in the two directions combined.

**Finite witness.** On $[15]=\{0,\ldots,14\}$ the set $\{0,1,3,4,9,10,12,13\}$ is maximum triple-free. At $N=30$ the following supports give actual mixed triples of $2A$ and $2A+h$ after clipping. Entries in a support are listed in numerical order, with no prescribed midpoint role.

| Odd height | First support | Second support |
|---|---|---|
| 3 | 1, 4, 10 | 0, 3, 9 |
| 5 | 0, 4, 13 | 1, 9, 12 |
| 7 | 9, 10, 13 | 3, 4, 12 |

All 18 pairs are distinct. The [enumeration](../erdos142-paircover-2026-12-27/check.py) verifies maximal size and the lifts. This example concerns the finite incidence requirements alone. It supplies no B1 sequence and no asymptotic upper bound.

## What a B1 exception forces across different heights

**27 December 2026.** [BA, equations (239)–(243)](ERDOS_142.md#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) applies the separation of exact constraints and quantitative losses illustrated in [OpenAI’s research summary, §§31 and 38](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf). The deduction here concerns #142.

Fix $k\ge3$ and an original B1 length $N$. Let $n=\lceil N/2\rceil$, $g=r_k(n)$ and $\delta=1-2^{-\sigma}$ with B1’s exponent. Then $2g-r_k(N)\ge2\delta g$ and $\delta\gg1/\log\log N$. Fix any maximum free set $A$ on $[n]$. Choose any arithmetic progression of $M$ odd heights in
$$
                  1\le h\le n/(\log\log N)^{1+\zeta}
$$
for fixed $\zeta>0$. One can select $\gg_k M/r_k(M)$ different heights. Each selected height has at least $\lceil\delta g/(16k)\rceil$ words on $A$ whose second differences alternate between $h$ and $-h$. Their supports are disjoint within each height. **No pair of distinct sites is used twice across the entire selection.** The conclusion survives any one common deletion of at most $\delta g/8$ sites. This version allows repeated entries within a word.

**Proof.** Interleave $2A$ and $2A+h$ as in AZ.4. A maximal packing that is too small would let us delete its source sites from both copies, leaving a free set larger than $r_k(N)$ even after clipping. Each word has the form $y_i=y_0+i d+h u_i$ with $u_0=u_1=0$ and $u$ having alternating second differences $\pm1$. Fix two distinct sites and their positions. Some other coordinate varies with nonzero slope in $h$, since $u$ is not affine. Its integral values form an arithmetic progression of at most $M$ terms, of which at most $r_k(M)$ belong to $A$. Thus a fixed pair occurs in at most $2k(k-1)r_k(M)$ candidate words across heights. Greedy selection from twice the requested number per height proves the claim.

**What the quantitative input adds.** Assume the manuscript estimate in AG.2, $r_k(M)/M\le C_k\exp(-c_k(\log M)^{\varepsilon_k})$. For $M\ge\exp((\log\log N)^\gamma)$ with $\gamma>1/\varepsilon_k$, the number of selected heights exceeds every fixed power of $\log N$ eventually. Each word can now be required to have **$k$ distinct entries**. For any fixed $D>0$, every relation $\sum_i\lambda_i y_i=0$ with integer coefficients $|\lambda_i|\le(\log N)^D$ and $\sum_i\lambda_i=0$ must satisfy $\sum_i i\lambda_i=\sum_i u_i\lambda_i=0$. These are exactly the relations forced by the pattern.

The key is to remove sites separated by a nonzero rational multiple $ah/b$ with bounded numerator and denominator. Equation (239) controls the total deletion cost averaged over heights. Equation (241) also extends the distinct-site obstruction for the prime test (227) to every fixed $k$. The [finite checks](../erdos142-heights-2026-12-27/checks.log) cover the arithmetic and small examples. They do not prove the asymptotic comparison.

**Remaining gap.** The available pair budget still allows this many rounds. Neither the estimate above nor the disjointness argument forces the low repair cost needed for the prime-weight contradiction. A1 and the requested all-length asymptotic remain open.

## Two-piece joining theorem

Write $n=\lceil N/2\rceil$, $u=r_k(n)$, $r=r_k(N)$. For free $A\subset[0,n)$ and $B\subset[n,N)$ let $\tau$ be the fewest sites of their union meeting every progression that crosses the split.

### Exact cost at every length

$$
 J_k(N):=\min_{A,B}\big((u-|A|)+(u-|B|)+\tau\big)=2u-r.
$$

**Proof.** Deleting a crossing cover leaves a free set, so $|A|+|B|-\tau\le r$. Splitting a maximum free set of $[N]$ attains equality with $\tau=0$. The right half is shorter by one for odd $N$, and its deficit already includes that loss. In particular
$$
 \log(1+J_k(N)/r)=
 \log\frac{\rho_k(n)}{\rho_k(N)}+\log(2n/N),\qquad
 0\le\log(2n/N)\le1/N .
$$
Since $0\le J_k(N)/r\le1$, the requested small joining cost is equivalent to the B2 halving estimate. The identity alone gives no upper bound of the required order.

**Why both halves must be allowed to change.** At $k=5,N=15$ the ranks of the two halves are 7 and 6, and the full rank is 12. The minimum cost is 2. Requiring each piece to be maximum raises the cost to 3. [AH.2 gives the complete case check](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces).

### Uniform construction on most scales

**Theorem.** For large integer $J$, among $J\le j<2J$ at most $O(\sqrt J\,(\log J)^2\log\log J)$ indices need to be excluded. For every other $j$ and **every** integer $2^j\le N<2^{j+1}$ there are free pieces with no crossing progressions and
$$
 (u-|A|)+(u-|B|)=O\!\left(\frac{r}{(\log\log N)^2}\right).
$$

**Proof.** Put $d_i=r_k(2^i)/2^i$ and $h=\lceil3\log_2\log J\rceil$. Take one maximum free set of length $b=2^{j+h}$. Divide its interval into blocks of length $N$ with a possible shorter last block. Translate the fullest block to zero, pad with empty sites, and split at $n$. Its size satisfies $s\ge Nd_{j+h}/(1+N/b)$. Both pieces together remain free. Partitioning the half interval into blocks of length at most $a=2^{j-h}$ gives $u\le(n+a)d_{j-h}$. Therefore
$$
 \frac{2u-s}{r}
 \le (1+1/N+2^{1-h})(1+2^{1-h})\frac{d_{j-h}}{d_{j+h}}-1 .
$$

The $d_i$ decrease weakly by halving. The digit construction in [AH.3](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces) proves $\log(d_l/d_{l+m})\le C\sqrt m$ by copying a maximum free set into residue classes containing no nonconstant modular midpoint. Summing $\log(d_{j-h}/d_{j+h})$ counts each nonnegative consecutive log drop at most $2h$ times. The sum is at most $2Ch\sqrt{J+2h}$. Hence at most $2Ch\sqrt{J+2h}(\log J)^2$ indices exceed $(\log J)^{-2}$. Elsewhere the displayed bound gives the result since $2^{-h}\le(\log J)^{-3}$ and $\log\log N=\log J+O(1)$.

### How tightly B1 lengths must cluster

**Result.** The earlier AH.4 bound can be sharpened. Fix $k\ge3$ and $\delta>0$. Among $J\le j<2J$, at most
$$
                   O_{k,\delta}(\sqrt J\log J)
$$
blocks $[2^j,2^{j+1})$ contain even one $N$ with $C_{H(N)}(N)\ge(1+\delta)r_k(N)$. They can be covered by $O_{k,\delta}(\sqrt J)$ intervals of $O_k(\log J)$ consecutive block indices. This applies both to original excesses and to B1 selected lengths by taking $1+\delta<\sqrt{a_0}$.

**Proof.** Let $X_j$ be the largest log score ratio in block $j$. Take $P=J^{4k-2}$, $h=\lceil2\log_2 J\rceil$, $w=h+\lceil\log_2 P\rceil$. Apply (146) using all primes up to $P$. There are $\gg P/\log P$ primes by AG.2, each step has at most $2J$ distinct prime divisors, and $H(N)=O_k(J^{4k-4})$. The progression term is therefore nonpositive for large $J$. Partition each shorter interval into pieces of length at most $2^{j-w}$ and the interval of length $2^{j+h}$ into pieces of length at most $N$. The two rounding factors are each at most $1+2^{1-h}$, giving
$$
 X_j\le\log(d_{j-w}/d_{j+h})+2^{2-h}.
$$
Each consecutive drop appears at most $h+w$ times. Equation (152) bounds their total over the union by $O(\sqrt J)$. Thus $\sum X_j=O_k(\sqrt J\log J)$, and each counted block contributes at least $\log(1+\delta)$. If indices are separated by at least $h+w$, their drops are disjoint and each contributes at least $\tfrac12\log(1+\delta)$ for large $J$. Taking a maximal such subfamily proves the covering assertion.

**Why this still allows every selected length to be exceptional.** B1 itself forces, along its selected sequence,
$$
 \liminf(\log\log N)\frac{J_k(N)}{r_k(N)}
 \ge\frac{\log a_0\,\log2}{2(4k-3)}>0 .
$$
By (154), every sufficiently late selected length must therefore lie in a discarded block. Proving that this cannot happen would exclude the assumed unbounded fixed-excess sequence and establish A1. A vanishing proportion of exceptional blocks is compatible with this concentration.

**Test of the method.** [AI.2–AI.3](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) construct an artificial integer rank and score model attaining $\Omega(\sqrt J\log J)$ selected blocks. It obeys the stated subadditivity and product tests, uses one integer step profile for every aggregate row test, and makes the displayed B1 minimization select the starting length itself on those blocks. This shows that those numerical conditions alone cannot prove the desired exclusion. The following result shows why the exact rank profile cannot come from actual subsets.

## What shared residue incidences rule out

**Finite theorem.** Let $F$ be a maximum free subset of $[N]$, $m=|F|$, $\delta=m/N$. For integers $Q,\ell\ge1$ with $4Q\ell<N$ put
$$
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Then
$$
 \boxed{(m-4Q\ell)_+\big(1-r_k(Q)/Q\big)\le ND+\ell(Q+1)E.}
$$

**Proof.** Fix an occupied site $x$ at least $2Q\ell$ places from the ends. The indices $1\le q\le Q$ for which $x+q\ell\in F$ are free, since an index progression would give an actual progression in $F$. Thus at least $Q-r_k(Q)$ translates are missing for each such $x$.

Fix $q$ and consider consecutive windows of length $\ell$ in each row modulo $q$. If $x+q\ell$ is missing, moving the window starting at $x$ forward one position loses one point. The new window is at least one below rank. Distinct starting sites charge distinct windows at this stride.

To count the deficits, partition each row with a prefix of length $\ell+a$, full middle windows, and a suffix of length between $\ell$ and $2\ell-1$. As $a$ runs from $0$ through $\ell-1$, every charged window occurs exactly once. In one partition with $z$ middle windows the two ends in each row exceed their combined density allowance by at most $2E$. The total middle deficit is at most $zD+2qE$ since the whole set has density $\delta$. Sum over all phases using $z\le N/\ell$, then over $q$, and divide by $Q$. This proves the inequality. [AJ.1](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) also gives the correction terms for a set containing progressions, retaining the same original sites across strides.

**Consequence for the AI model.** Before ramp $i$, take $N=2^{i^2-1}$, $A=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. The model prescribes $r_3(t)=\lceil\alpha t\rceil$ at $N$ and throughout $[A,4A]$. The rounding argument in AJ.2 finds $\ell\in[A,2A]$ with $D\le\alpha/4$, while $E\le1$. Use $Q=9$ and $r_3(9)\le6$ from three disjoint triples. The theorem forces $\alpha N\le264\ell$, contradicting $\alpha N/\ell\to\infty$. Thus these exact large-length rank prescriptions cannot occur for actual progression-free sets.

**Why the exceptional blocks remain possible under this test.** B1 requires no exact rounded plateau. In AJ.3, raising the artificial ranks by at most two sites preserves the model's fixed excess and selected blocks while making $ND\ge m$ in the free-set inequality. This modified numerical profile has no claimed realization by actual sets. The argument eliminates the original profile but does not exclude an unbounded B1 sequence.

## A bound that survives the two-site perturbation

**Theorem.** Let $K,L\ge1$ be integers, $Q=4K$ and $N\ge4Q^2(L+K)$. Take $F(t)=r_k(t)$ and $a=1$, or $F(t)=C_v(t)$ and $a=1-1/k$ at one fixed price $v>0$. If $\delta=F(N)/N\le a/2$, then
$$
 \boxed{\displaystyle
 \left(\max_{L\le t\le N}\big[F(t)-\delta t\big]\right)^2
       \ge Q\delta(a-\delta)/192 .}
$$

**Proof.** Call the maximum $E$. For the rank use the indicator $u$ of a maximum free set. For the score give each occupied site of an optimizer weight $1-\deg(x)/(kv)$ and all other sites zero. One-site deletion gives $\deg(x)\le v$. In either case the weights sum to $F(N)$, their nonzero values are at least $a$, and their sum on any progression of length $t$ is at most $F(t)$. In the score case all internal progressions are fully charged. Thus $f=u-\delta$ has zero total and every progression of length at least $L$ has sum at most $E$.

Restrict $f$ to $[QL,N-QL)$, extending by zero to obtain $g$. For the sums of $g$ on all length-$K$ windows at strides $1\le q\le Q$, denote the sum of squares by $\mathcal W$. [AK.1 gives the full counting argument](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) for
$$
 \frac{K^2}{2}\sum_x g(x)^2\le\mathcal W\le3NQE^2 .
$$
For the lower bound each Fourier frequency has a stride with all $K$ phases in a quarter circle. For the upper bound group starts in each residue row modulo $L+K$ in row coordinates. The gaps between selected windows have at least $L$ positions. Complementary gaps bound the negative excesses, while overlapping intervals bound the positive ones. Both totals are at most $E$ minus the full row sum. Squaring before combining rows preserves the gain missing in AJ.

Put $V=\delta(a-\delta)$. The inequality $u^2\ge au$ and the upper bounds on the two trimmed ends give $\sum g^2\ge3NV/4-2E$. If $E\le NV/8$, inserting $\sum g^2\ge NV/2$ proves the theorem. Otherwise $E^2>N^2V^2/64\ge QV/192$ since $NV\ge1/3$ and $N\ge Q$.

**What this excludes.** For $N=2^{i^2-1}$, $L=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$, suppose $|r_3(t)-\alpha t|\le B_i$ throughout $[L,N]$. Then $E\le2B_i$. Taking $K=\lfloor2^{i/2}/32\rfloor$ forces $B_i\gg2^{15i/64}$ by AK.3. The perturbed ranks of AJ.3 have $B_i\le3$, so they cannot be genuine ranks. The same proof rules out every fixed additive tolerance on these intervals.

**Why this does not exclude every B1 sequence.** B1 itself gives $E\gg r_k(N)/\log\log N$ at a selected length by testing $t=\lceil N/2\rceil$. That already exceeds the scale required here, which is at most $O(N^{1/6})$. The contradiction above uses a long flat interval *before* the selected length. B1 does not force one. AK.4 also gives a numerical rank profile with a growing additive correction that passes the displayed rank inequality and retains the B1 selection gaps. No actual sets realizing that profile are known from this work.

## A comparison for nonflat density profiles

**Theorem.** Fix $N\ge k\ge3$, $H>1$ and a price reduction factor $t\ge1$. Let $n_{qi}$ be the lengths of the residue rows modulo $q$ in $[N]$. Set
$$
 D_q=\max_{1\le v\le H}
 \left(C_v(N)-\sum_{i=0}^{q-1}C_{v/t}(n_{qi})\right)_+,\qquad
 \Delta=C_H(N)-r_k(N).
$$
For every choice of nonnegative weights $\lambda_q$ on $2\le q\le N$,
$$
 \boxed{\sum_q\lambda_q D_q\le t\Delta
 \max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}\sum_{q\mid d,\ q\ge2}\lambda_q .}
$$
No density regularity is assumed. The maximizing price may differ for every modulus.

**Proof.** Take a common price subdivision including the maxima and all breakpoints of the score curves, which are piecewise affine in reciprocal price. On each segment $[v_-,v_+]$ use one full-interval optimizer for every modulus. Let $m,e$ be its size and progression count, and $e_q$ the count with step divisible by $q$. The sum of row scores at price $v_+/t$ is at least $m-t e_q/v_+$. A positive gap at $v_+$ therefore requires $e<t e_q$. The row sum is nondecreasing with price, so the increase of the positive gap is at most $t e_q(1/v_- - 1/v_+)$. If the gap ends at zero the same bound is immediate.

All gaps start at zero by restriction of a free maximum. Sum up to each maximizing price and extend the nonnegative bounds to the full subdivision. On each segment a progression with step $d$ incurs weight at most the displayed maximum. The increments $e(1/v_- - 1/v_+)$ telescope to $\Delta$. This proves the theorem.

**What it forces at B1 lengths.** Choose prime weights $\log p$. The maximum divisor weight is at most $\log N$. For $\Delta>0$, at most $2t\log N/(\eta\log P)$ primes in $[\sqrt P,P]$ can have $D_p>\eta\Delta$. On every other prime the shorter scores must recover the full score up to $\eta\Delta$ at **all** prices simultaneously. If the shorter free ranks account for at most $(1-2\eta)\Delta$ of the gain above $r_k(N)$, the row scores must still exceed their free ranks by at least $\eta\Delta$ in total at price $H/t$.

**What this rules out.** [AL.3](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) excludes the AI step assignment at its selected ramp lengths by the parity test $e<2e_2$. A separate test at later lengths rules out the entire two-line score family attached to the nonflat AK.4 ranks independently of step assignments. The later lengths are not assumed to be B1 minimizers.

**What remains open.** AL.4 retains the same numerical ranks and B1 selection gaps but changes the score curve. It passes the boxed comparison for every choice of weights and reduction factor at large lengths. No common set realizing that curve has been constructed. The missing step is to show that genuine optimizers on every hypothetical B1 sequence violate a necessary condition, for example by forcing the weighted shortfalls in (166). The present theorem bounds those shortfalls from above.

## Exactly when a prime satisfies (166)

**Status.** The individual-prime question has an exact answer. The requested contradiction for an entire prime family remains open.

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $0<\eta<1$, $c=\eta\Delta$ and $t\ge1$. Let $R_p$ be the sum of the free ranks of the actual residue rows modulo $p$. Inequality (166) asks for some $1\le v\le H$ with
$$
             \sum_i C_{v/t}(n_{pi})<C_v(N)-c .
$$
This is impossible if $R_p\ge U-c$. Otherwise let $g_j$ be the minimum number of ordinary progressions on $j$ sites, and $h_j$ the minimum number internal to the rows on $j$ sites. For either table write $L_b(z)=\max_{j:b_j>0}(j-z)/b_j$. Then (166) holds exactly when
$$
 t\,\theta_p(\eta)>1,\qquad
 \theta_p(\eta)=\max_{R_p\le z\le U-c}
                   \frac{L_g(z+c)}{L_h(z)} .
$$
Set $\theta_p=0$ in the impossible case.

**Proof.** A score above free rank equals $z+c$ at reciprocal price $L_g(z+c)$ by solving all the affine score inequalities. For $z>R_p$ the row sum is strictly below $z$ precisely when its reciprocal price exceeds $L_h(z)$. This gives the test in both directions. A strict ratio at the left endpoint persists immediately to its right by continuity. On each common linearity interval the ratio lies between its endpoint ratios, so a finite check suffices.

**A sufficient condition using only free ranks and the full score.** If
$$
 R_p<U-c,\qquad t>H\left(\frac{R_p}{U-c}\right)^{k-1},
$$
then (166) holds at $v=H$. Indeed, set $z=U-c$ and retain sites of an internal-edge minimizer independently with probability $s=R_p/z$. Deletion of one point per surviving internal edge gives $sj-s^k h_j\le R_p=sz$. Thus $L_h(z)\le s^{k-1}$ and $L_g(U)=1/H$, proving the strict comparison.

**A genuine example.** For triples in $[5]$ at $H=524288$, take $p=2,t=10,\eta=1/2$. The full and row scores are $\max(4,5-4/v)$ and $\max(4,5-10/v)$. The gap at $v=10$ is $3/5>\Delta/2$. The gap at $H$ is only $6/H<\Delta/2$. Testing the endpoint alone can miss a qualifying prime.

**The remaining quantifier.** To obtain the requested contradiction, B1 would have to force primes with $\theta_p(\eta)>1/t$ of total log weight greater than $t\log N/\eta$. The preceding all-price theorem forbids that weight at every genuine finite instance. A single qualifying prime cannot resolve the conflict. [AM.4–AM.5](ERDOS_142.md#am-an-exact-threshold-for-166) also prove the simultaneous bound
$$
 \sum_p(\log p)\int_0^1\theta_p(\eta)\,d\eta\le\log N
$$
and derive the rank-only inequality (171). B1 supplies lower bounds on shorter densities, while the sufficient condition above needs upper control of the shorter ranks. That implication is missing.

## A lower bound on qualifying prime weight

**Conditional result.** Fix the same $t,\eta$ for all primes. Write $W$ for their qualifying log weight. A single shorter length $n\ge2$ suffices if, writing $Q=N/n$, we can prove
$$
 (1+\epsilon)Q C_{v/t}(n)<C_v(N)-\eta\Delta
$$
for some $1\le v\le H$ and fixed $0<\epsilon<1$, with $Q$ sufficiently large relative to $t\log N/\eta$. More precisely, as $Q\to\infty$,
$$
 W\ge\left[\epsilon\left(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}\frac1j\right)+o(1)\right]Q.
$$

**Proof.** Split each residue row into at most $\lceil Q/p\rceil$ pieces of length at most $n$. Ignoring edges between pieces gives a row sum at most $p\lceil Q/p\rceil C_{v/t}(n)$. All primes up to $\epsilon Q$ qualify. So do those in each interval $(Q/j,(1+\epsilon)Q/j]$ for the indicated $j$. These ranges are disjoint. Summing their log weights by the prime number theorem gives the bound. See [AN.1](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) for the finite form and the precise contradiction threshold.

**Why B1 has not supplied this witness.** At $v=t=H$ the test needs an upper bound on the shorter free density. At smaller $t$ it needs an upper bound on the shorter score. B1's density gains alone supply neither.

**A stronger obstruction.** [AN.2–AN.3](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) construct a numerical triples model with the B1 excess and minimizer. Each option has integer counts $a_s$ by step, decreasing in $s$. At every subdivision the child counts at step $s$ sum to at most the parent count at step $qs$, and the child sizes cover the parent size. Thus for cost $e=\sum_s a_s$ the internal cost satisfies $e_q=\sum_s a_{qs}\le e/q$. Whenever $q\ge t$, the row score at $v/t$ is at least the parent score at $v$. Every qualifying prime is below $t$, so $W=O(t)$, far below the required weight. The model allows slack when subdividing. It does not realize the rows as restrictions of a common set. **The proof for genuine B1 sequences remains open.**


## Exact occupancy and qualifying primes

**Status under B1 failure.** Equation (238) gives a sufficient prime-weight test directly in the joint residue counts for triples. A separate selection gives a test from the shorter free ranks for every fixed progression length, including reduced prices above one. The rank test may certify an empty family. A restricted-family construction shows why unrestricted optimality matters.

### Prime weight from actual occupied sites

[AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give two sufficient tests. Here is the two-row version. Take $F=C_v(N)$, $1\le v\le H$, $w=v/t$, $t\ge1$, $0<\eta<1$, $c=\eta\Delta<F$ and $0<\epsilon<1$. For $Q=2^b$, $b\ge1$, with $(1+\epsilon)Q\le N$ put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$.

At each $j=1,\ldots,b$, take two optimizers $A,C$ on $[n_j]$, allowing $A=C$. Interleave them as $2A$ and $2C+h$ for a positive odd $h$. Delete $U\subseteq A$, $V\subseteq C$ and clip to $[n_{j-1}]$. Write $B_j$ for the number of additional sites lost in clipping and $M_j$ for the number of surviving **mixed** progressions. These alternate between the copies. In the original coordinates their second differences alternate between $h$ and $-h$. Put
$$
 l_j=\min\left\{\frac12,\,
         \frac{|U|+|V|+B_j+M_j/w}{2g_j}\right\}.
$$
Then
$$
 \sum_j-\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p
$$
with the sum over primes. Indeed internal edges can only disappear and the score after clipping is at most $g_{j-1}$. Inclusion also gives $g_{j-1}\ge g_j$. Thus $g_{j-1}\ge 2g_j(1-l_j)$. Multiply the bounds and split every prime row into pieces of length at most $n_b$. At a common price the contradiction threshold for this sum is $t d_v\log N/(d_v+c)$ with $d_v=e(B)/v$ for a full optimizer $B$ at $v$ and $F>r_k(N)$.

**What failure forces.** Write $F=C_H(N)$ at an original B1 length. For any fixed $\tau>0$ and $1\le w\le H$ with $C_w(N)\le(1-\tau)F$, a chain of $O_k(\log\log N)$ halvings must have one length where every pair of optimizers and every sufficiently small odd shift incur large mixed costs. Equation (233) gives the quantitative bound after deletions. At price one even the first halving works by B1.

In particular let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $L=\log\log N$. For **every** maximum free set in $[n]$ and each fixed $\zeta>0$, almost every odd $h\le n/L^{1+\zeta}$ must admit at least $(1-2^{-\sigma})g/48$ pairwise disjoint triples of distinct source sites with $|x+z-2y|=h$, where $\sigma$ is the original B1 exponent. The proof uses actual occupied sites at the ends and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353) to control repetitions. Disjointness is for each height separately.

Reflection also gives a simultaneous residue test in (235)–(236). For any fixed $0<\xi<1$, remove at most $(1-\xi)(1-2^{-\sigma})g$ sites from any such maximum to obtain $A'$. The sums $x+2y+z$ with $x,y,z\in A'$ cover every class modulo every odd $q\le n/L^{1+\zeta}$. This uses the same surviving sites for all moduli. With the smaller deletion allowance $(1-2^{-\sigma})g/4$, AZ.8 gives a stronger conclusion up to $q\le \lfloor n/L^{1+\zeta}\rfloor/(4\lceil\exp(L^{10})\rceil)$. Every class modulo each such odd $q$ contains one exact sum with at least $(1-2^{-\sigma})g/6$ disjoint representations on distinct surviving sites.

**Joint parity constraint.** For odd $q\le n/L^{1+\zeta}$ put $m_{i,0},m_{i,1}$ equal to the even and odd populations in residue $i$ of the original maximum. If $T\cup(c-T)$ is free of nonconstant modular midpoint triples, (237) forces
$$
  \sum_{i\notin T}(m_{i,0}+m_{i,1})
      +\sum_{i\in T}\min(m_{i,0},m_{i,1})
        \ge(1-o(1))(1-2^{-\sigma})g.
$$
Otherwise delete those sites and use the odd target in class $2c$ from (235). The two endpoints would be in the same class modulo $q$ and have the same parity, which is impossible. This uses the actual populations modulo $q$ and $2q$.

**Direct prime test (238).** At each halving take a maximum free source. Group its sites by parity and their joint residue vector in any finite list of odd moduli. For one positive odd $h_j$ discard types containing $D_j$ sites in total so that every remaining triple of types with opposite endpoint parities fails $x+2y+z\equiv 2(n_j-1)+h_j$ in at least one listed modulus. Let $B_j$ count sites clipped in the reflected lift. Then
$$
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{C_H(N)-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p .
$$
Each discarded site is counted once across its congruences. At the B1 parameters in AZ.10 the weighted loss must be at least $\tau C_H(N)/2$. Proving a smaller loss for some choice on every exceptional sequence is open. In the [finite tests](../erdos142-occupancy-2026-12-26/joint.log), 146 of 804 parameter choices met the sufficient test in (238). All 162 certified prime occurrences passed direct comparison. None reached the weight needed for a contradiction.

At $N=30$ a symmetric lift produces 12 sites, the full rank. If its source must be a subset of a maximum free set at length 15, the best such lift at height one gives only ten sites. [AZ.7](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) verifies this by enumeration. The general test (230) permits a smaller starting set with its score deficit included.

The other test (227) works with **one optimizer on one shorter interval**. Its residue labels encode a list of nonzero second differences while allowing at most two label directions per ordered word. Equation (229) shows how many such words must remain after every small deletion on an exceptional sequence. Neither test supplies a cheap repair in general.

### A common price for the rank test

Suppose $C_{H(M)}(M)\ge a r_k(M)$ on an unbounded sequence, $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. [AR.1–AR.3](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) give new starting lengths $M$, selected lengths $N$ and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. This selection need not equal the original B1 minimizer. Write
$$
 T=(21/13)H(M)\log M,\quad \sigma=\frac{\log b}{2\log T},
 \quad s=\frac{\nu\log b}{\log H(M)},\quad
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)} .
$$
Take $0<\xi<1-1/\sqrt b$, $\eta=\xi F/\Delta$, $\Delta=C_{H(N)}(N)-r_k(N)$, and $t\ge1$. Then **every prime** in
$$
       \mathcal P=\{p\le N:u_p<(1-\xi)
                        \min(\sqrt b,Q_p^{\sigma/2}t^{s/2})\}
$$
satisfies (166) at $v$. Their total log weight is therefore a lower bound on $W(t,\eta)$.

**Proof idea.** Select near a running maximum or limsup of the best ratio $C_w(l)/(r_k(l)w^{s_l})$ with $s_l=\nu\log b/\log H(l)$. Freeze the price cap at the smallest $H$ in the selection interval and maximize the resulting ratio times $(M/l)^\sigma/\rho_k(l)$. The two factors of inverse density give the square in
$$
 \frac{J_q(v/t)}F\le\frac{u_q^2}{Q_q^\sigma t^s}
$$
when $v/t\ge1$ and $n_q$ is inside the selection interval. At smaller prices use the free rank. Below the interval B1 already forces $u_q>\sqrt b$. These give the strict gap. The full proof checks the floor, the frozen exponent and both ends of the price range.

**Exact occupancy constraint.** Fix one optimizer at $v$. Let $a_j$ count its progressions of step $j$, $e=\sum_j a_j$, $e_q=\sum_{q\mid j}a_j$. Restricting this same set gives $J_q(v/t)\ge F+(e-t e_q)/v$. If $u_q<\sqrt b$, then $e_q>0$ and taking $t=e/e_q$ forces
$$
     \frac{e_q}{e}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
In particular
$$
 \boxed{\displaystyle
 \sum_{\substack{p\ \mathrm{prime}\\p\le N,\ u_p<\sqrt b}}
  (\log p)Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j (a_j/e)\log\operatorname{rad}(j)\le\log N.}
$$
Here $\operatorname{rad}(j)$ is the product of the distinct primes dividing $j$. For a nonempty certified family the common price also gives
$$
        \sum_{p\in\mathcal P}\log p <
             \frac{t\log N}{1+(k-1)\xi}.
$$
Either inequality would suffice for a contradiction if the shorter ranks forced a violation. Neither violation has been established.

**The same sites in every row.** [AR.5–AR.6](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) strengthen the inverse-power sum by choosing the price separately in every row, with gains from changing occupied sites and vacancies. Set $\Lambda_q=(Q_q/q)u_q^2 Q_q^{-\sigma}$, $t_0=\Lambda_q^{1/s}$. For $u_q<\sqrt b$ and $1<t_0<v$, equality $t_0 e_q=e$ forces every row to be optimal at $v/t_0$ and all row occupancies and costs to be equal. Away from both price endpoints, $t_0 e_q/e=1+o(1)$ forces mean absolute relative occupancy deviation $o(s)$. These are necessary conditions. The argument does not force equality.

### A stronger mixed-prime comparison

For $Q=N/n\to\infty$ and positive prices,
$$
 Q\ge\frac43\frac vw\log N
 \quad\Longrightarrow\quad C_v(N)\le(1+o(1))Q C_w(n).
$$
Thus the B1 cutoff with $v=H(N),w=1$ can use **$4/3$ in place of $21/13$**. The previous constant above also remains valid.

**Proof.** [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) constructs weighted partitions of $D$ slots, $D$ dyadic. At each position and width the covering weight is at most one. Count the first and last blocks to get total weight at most $3D/4+1/2$. The construction attains this by adding pairs of blocks around each successive dyadic center to balance the flow across cuts. Give width $h$ a prime proportional to $\log p$ in $[hQ/D,(h+1)Q/D)$. Each residue row has length at most $n$. A progression can be charged only when both ends are inside the block and its step is divisible by that prime. The disjoint bins and position capacities bound the mean charge per edge by $(4/3+o(1))\log N/Q$. The number of rows in expectation is at most $(1+o(1))Q$ with $D$ growing sufficiently slowly. Apply the row score bound and absorb the remainder by the degree inequality.

**When full optimality helps.** For polylogarithmic $Q\gg\log N$ with $Q/\log N\to\infty$, AW.4 gives actual sets that satisfy all deletion comparisons and force that constant even if a full partition can adapt to the set, with row budget $(1+o(1))Q$. They admit a profitable insertion. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) adds partial partitions through previously unused widths. Two short ends are omitted. Copying a shorter optimizer into ternary residue classes bounds the number of occupied sites lost from a genuine full optimizer. Consequently, for each fixed $\beta_0>0$ there exist $c<4/3$ and $\epsilon>0$ such that if $e/(v C_v(N))\ge\beta_0$ for a full optimizer and $Q\ge c(v/w)\log N$, then
$$
             Q C_w(n)\ge(1+\epsilon-o(1)) C_v(N).
$$
At the $4/3$ cutoff, near equality forces the penalty fraction to vanish. The gain for a positive fraction strengthens a lower bound on shorter scores. Certifying primes still requires upper bounds.

### What the occupied sites add

* [AO](ERDOS_142.md#ao-shared-occupied-runs-and-the-cost-of-a-qualifying-prime) proves $a_{js}\ge(m-j(m-a_s))_+$ and $m-a_s\ge m^2/(2e+m)$ for any nonempty $m$-site set. Split the step-$s$ rows into occupied runs. A run of length $l$ supplies $(l-(k-1)j)_+$ progressions of step $js$. Sum first over runs, then over $j$. This rules out (176) even with $o(m/H)$ changes to its size and first count at cost $O(Hm)$. [Lean checks the inequality from the occupied-site predicate](../erdos142-occupancy-2026-12-26/Occupancy.lean).
* [AQ](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) charges each strict gap to **all** full optimizers along the price curve. Writing $d_H=e(H)/H$ for the endpoint optimizer continued from the left in price, a nonempty qualifying family satisfies
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3\eta\Delta/(d_H+\eta\Delta)\}
                     \frac{d_H}{\Delta}\right).
$$
  The endpoint term matters. The factor approaches one quarter of the old bound if $d_H=o(\Delta)$. [AQ.3](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) gives the exact cost of optimizing the rows separately.
* [AS](ERDOS_142.md#as-when-row-reoptimization-removes-a-prime-entirely) proves for triples that $N\le7q$ implies $C_v(N)\le J_q(v/q)$ for every price, using pairs with the same parity and the missing midpoints. [AU](ERDOS_142.md#au-what-full-interval-optimality-forces-at-a-cluster-boundary) excludes separated equal blocks on common spacing at least $2L$ for $v>\lfloor L/2\rfloor+1$ by inserting one site. For three-site blocks a universal periodic free replacement has mean size at most two. Even when the starts are required to be multiples of five with free labels, the mean is at most $8/3$.
* [AV](ERDOS_142.md#av-the-initial-price-range-supplies-no-primes) proves at the original B1 lengths that no witness can have score at most $r+\eta\Delta+c_0r/\log\log N$ for fixed $0<c_0<(\log a)\log 2/(2(4k-3))$. At $N=23$ the genuine triples optimizer $\{0,5,15,20\}+\{0,1,2\}$ scores 11 at price 4 against rank 9. Every shorter density is larger, but all its rows at every modulus at least two are free. No prime qualifies up to price 4. The original cap $H(23)$ is much higher.

### Why the remaining implication is substantive

[AP](ERDOS_142.md#ap-exact-row-restrictions-still-leave-a-gap) realizes the numerical B1 conditions with integer sites, exact repeated row restrictions and $W=O(t)$. [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight) goes further. It allows every affine restriction and embedding of a subset of any one permitted set. It has unit rank increments, subadditivity and infinitely many B1 minimizers with **zero qualifying primes**. At each selected length the winning set consists of separated consecutive $k$-tuples with no mixed progressions. Every row of stride at least two is free.

Both constructions restrict which sets may compete. Adding a site outside the allowed family can improve the score. They therefore isolate a limitation of the occupancy argument and do not disprove A1. **The unresolved step is to force a cheap repair in AY or AZ, enough ranks below the AR threshold, or another contradiction on every failure sequence.**

## Evidence and limits

| Item | Current scope |
|---|---|
| [AF](ERDOS_142.md#af-a-row-construction-for-every-divisor) | Under (57), the residue comparison holds at every divisor. For triples, cheapness plus small overlap forces many local incidences. The converse has not been established. |
| [Lean checks](../erdos142-fibers-2026-12-26/lean.log) | Twelve arithmetic lemmas from AF. The construction, combinatorial counts and limits have separate written proofs. |
| [AG check](../erdos142-review-2026-12-26/check.py) | 660,036 finite cases for (146) after cancellation of the price term. The range is $2\le N\le12$, $3\le k\le5$, all subsets and all nonempty prime lists. |
| [Joining checks](../erdos142-join-2026-12-26/Join.lean) | Five Lean lemmas cover the finite identity under rank hypotheses, supporting steps, the counterexample arithmetic and the cleared partition bound. [Enumeration](../erdos142-join-2026-12-26/verification.txt) covered 662,862 pairs. The scale argument is a written proof. |
| [Block checks](../erdos142-blocks-2026-12-26/Block.lean) | Six Lean lemmas cover integer telescoping and step charging. [Numerical probes](../erdos142-blocks-2026-12-26/tests.log) test the model. The asymptotic comparison and minimizer arguments are written proofs. |
| [Window checks](../erdos142-windows-2026-12-26/Windows.lean) | Nine Lean lemmas verify parts of the finite argument. [Tests](../erdos142-windows-2026-12-26/tests.log) covered 197,440 cases. The full theorem and asymptotics are written proofs. |
| [Squared deviations](../erdos142-energy-2026-12-26/Energy.lean) | Seven Lean lemmas check arithmetic components. [Window tests](../erdos142-energy-2026-12-26/tests.log) and [plateau checks](../erdos142-energy-2026-12-26/exact.log) supplement the written proof. |
| [All-price checks](../erdos142-prices-2026-12-26/Price.lean) | Six Lean lemmas verify arithmetic steps. [Exact tests](../erdos142-prices-2026-12-26/tests.log) cover 18,948 endpoint comparisons. The full argument and stress tests are written proofs. |
| [Threshold checks](../erdos142-threshold-2026-12-26/Threshold.lean) | Seven Lean arithmetic lemmas and [19,083 exact comparisons](../erdos142-threshold-2026-12-26/verify.log) supplement the written argument. |
| [Prime weight checks](../erdos142-weight-2026-12-26/verify.log) | 29,754 partition comparisons, 136 strict qualifications and 77,124 numerical step comparisons. |
| [Shared occupancy checks](ERDOS_142.md#checks-for-ao-through-az-on-26-december-2026) | Lean checks the site inequality and selected finite price arguments. The [23-site enumeration](../erdos142-occupancy-2026-12-26/v23.log) covers every subset. [Joint residue tests](../erdos142-occupancy-2026-12-26/joint.log) check the input to (238). |
| Remaining work | Prove A1 or find another route to relative error. A result for triples would answer only that case. No external review of the local deductions is claimed. |


**Unsigned recovery.** [CV](ERDOS_142.md#cv-recovery-without-signs-or-designated-middles) removes the signs, designated middles and outside coordinates from the recovery problem on a new large subset for all $k\ge3$. Given the unordered consecutive triples grouped by word and height class, (484) bounds the number of supplied site values, even when the numerical heights are unknown. Three disjoint partner pairs suffice locally and two can fail. The unresolved issue is which incidence systems genuine optimizers realize. [Checks](../erdos142-unsigned-recovery/check.py).


[CW](ERDOS_142.md#cw-recovery-from-unordered-supports) bounds assignments for fixed supports by $\exp(o(|V_*|))$ on restricted BF moduli for $k\ge4$.

[CX. Paired heights](ERDOS_142.md#cx-paired-heights) shows two possible heights per triple permit exponential ambiguity on suboptimal sources. Use genuine rank next.


































[CY](ERDOS_142.md#cy-insertion-witnesses-for-paired-heights-at-true-rank) proves (493)–(495). Exponential ambiguity among genuine triple-free maxima with fixed paired tests forces many sites with almost unanimous directions and few ordinary completions after shifting by twice the modulus. Test these even defects on the same optimizer. One exceptional maximum is still possible.

[CZ](ERDOS_142.md#cz-a-two-translate-count-for-a-single-maximum) uses the shorter-score hypothesis of BS.3 on one triple-free maximum. After negligible trimming, each admissible disjoint double translate contains at least $(4-o(1))g$ triples. At the modified cover scale a cheap odd cover would leave more than $3.32g$ even-defect witnesses. Seek an independent upper estimate on these witnesses. Neither (259) nor B1 is proved.

[DA](ERDOS_142.md#da-two-translates-for-general-lengths) extends (498) to all $k\ge4$. If only alternating words survive, (503)–(504) force many distinct shorter source progressions across heights, without a price hypothesis. A cover in (259) does not automatically ensure alternation in this different lift. Seek a bound on the nonalternating words before applying (504).

[DB](ERDOS_142.md#db-separating-the-two-lifts-by-five-consecutive-sites) proves that for $k\ge5$ a mixed five-site window in ordinary translates cannot reappear in the same order in the doubled lift. Equations (506)–(508) subtract those windows from a direct upper bound on (259). The next issue is bounding the remaining modular windows tightly enough. Four sites do not suffice.

[DC](ERDOS_142.md#dc-modular-windows-unusable-in-either-lift) subtracts windows that neither lift can realize. Equations (511)–(512) show that reversing the earlier (508) on typical BF moduli would require very close balance in each fixed odd prime modulus. This limits the earlier test, not B1. The open estimate is now on the remainder in (510).

[DD](ERDOS_142.md#dd-a-period-three-obstruction-to-510) subtracts (513) from (510) for $k\ge7$. These five-site patterns survive the four-entry test but are impossible in both lifts. Equation (515) limits the earlier bound at $s=O(g/L)$. Control of the remaining windows is open.

[DE](ERDOS_142.md#de-exact-paths-for-the-original-cost) recovers all usable doubled words from paths of source pairs for every $k\ge3$ on an injective modulus. Equation (518) reduces the exact local cost after global pair payments to splitting each run into at most two groups of starts. Test the shared payments in (519) on genuine maxima. No strict saving at the B1 demand is known.

[DF](../erdos142-odd-cut/CJ.md#df-exact-expected-local-cost-for-triples) computes the exact expected local cost after global pair payments for triples via independent sets on classes of at most two sites. The rounded bound matches 438 of 493 exact uncapped costs in the finite test. Control of the remaining gap at the B1 demand is open.

[DG](../erdos142-reverse-cuts/CK.md#dg-choosing-pair-payments-after-local-orders) proves (522)–(524). Choosing pairs after local orders permits an explicit discount for pairs assigned rows at multiple heights. On injective triples a row with a site of degree $d$ contributes a singleton winner with probability at least $1/(24576d^{3/2})$. The adaptive floor matches 471 of 493 finite uncapped optima. A genuine length-23 maximum defeats the local greedy rule without prepayments. Adding $s(m-|J|)$ to (523) bounds $U_s$ from above, but the required comparison in (259) remains open.

[DH](../erdos142-parallel-extensions/CQ.md#dh-one-site-order-across-heights) proves (525)–(526) for BF triples with $R\ge10$. A common random order saves at least a constant times $(1+d)^{-2}$ per two-site overlap among rows of local degrees at most $d$, counting all overlaps simultaneously. The proof uses the exclusion of a third modular triple on four sites. A uniform saving sufficient for (259) remains unproved.

[DI](../erdos142-phase-order/CL.md#di-a-degree-test-for-averaged-covers) proves (527) for all $k$. Sparse free examples separate averaged and optimal covers. The optimizer case remains open.

[DJ](ERDOS_142.md#dj-large-free-sources-and-the-cost-of-reusing-centers) extends DI's separation to free sources of size $n^{1-o(1)}$ on $o(\log\log N)$ selected heights. On the full BF list (531) requires many centers. The remaining question is whether genuine maxima can sustain this concentration after common deletions.

[DK](ERDOS_142.md#dk-separation-at-every-height-for-triples) extends DJ to every BF height for triples. The exact cost is negligible at the constructed demand while the averaged test fails on every nonempty fixed height subfamily. The shared centers can be deleted cheaply, and (535) quantifies the rank deficit. Test concentration after common deletions on genuine maxima.

[DL](ERDOS_142.md#dl-how-many-heights-can-a-common-deletion-clear) proves (536) for genuine sources and shows sharpness on suboptimal examples. The averaged obstruction survives any allowed common deletion on most heights at the constructed demand. A single height can still be cleared. Seek a bound on the cheapest height at genuine rank.

[DM](ERDOS_142.md#dm-a-sharp-bound-for-clearing-several-heights) improves (536) by counting shared sites once. The uniform factor in (541) is sharp on arithmetic triple systems for pair multiplicities two and three, with an upper height band for three. Seek bounds on the site counts in (540) for genuine maxima. This does not force the initial saving in (259).

DM.3 gives a genuine maximum at length eight where the successive bounds for clearing two heights fall from three sites to two to one. The last bound is exact. [All 496 finite checks](../erdos142-phase-order/shared_max.log) passed. The example uses clipping, so extending the saving to the B1 scales requires control of endpoint overlap away from the boundary.

[DN](ERDOS_142.md#dn-a-fourth-triple-forced-by-three-small-heights) proves (544)–(546) for the trimmed full BF list at $k=3$ with $3\nmid q$. A pair used at three small heights forces a fourth support avoiding it. Cubic length weights bound the total charge received by another pair by $17/27$ of its weight. The remaining task is to control short pairs, local payments and the cost of a full cover on genuine maxima. The argument does not establish (259).

[DO](ERDOS_142.md#do-sharpness-of-the-triple-factor-with-every-height-occupied) proves that the factor three in (268) is sharp even with every height occupied to arbitrarily large prescribed minimum demand. Short pairs can form closed fourth-row cycles. These examples have low rank relative to their interval. A uniform improvement needs further hypotheses such as genuine optimality or quantitative density.

[DP](ERDOS_142.md#dp-choosing-primes-to-exclude-outer-cycles) excludes all outer cycles on an admissible BF prime family for genuine triple optimizers. Parity fixes the sign in (550), and (551) charges repeated midpoint heights only once per path. Mixed cycles must be long. The remaining exits through adjacent assignments and out-of-list defects are uncontrolled, as is the initial cost needed in (259).

[DQ](ERDOS_142.md#dq-shared-sites-on-adjacent-transitions) extends the shared midpoint count to both adjacent transitions. Equations (552)–(553) exclude every constant-type cycle from equality in (268) at the selected BF primes. Mixed cycles at equality must change type at least once per $m-1$ arrows on average. Control of frequent changes, terminating paths and the initial covering cost remains open.

[DR](ERDOS_142.md#dr-local-payments-forced-on-a-genuine-optimizer) and [DS](ERDOS_142.md#ds-energy-bound-for-the-full-collision-deletion) repair the exceptional-modulus estimate using additive energy. Under B1 failure for triples, for any prescribed odd index $t<2m$, more than $g(mL\log N)^B$ moduli for every fixed $B>0$ eventually retain $n^{2-o(1)}$ rows at $tq$ after the full BF deletion. This forces (555) for minimum full covers. The modulus can depend on $t$. Simultaneous control across heights and an upper bound in (259) remain open.

[DT](ERDOS_142.md#dt-one-modulus-for-a-growing-set-of-prescribed-indices) now couples up to $(\log n)^{1/10}$ prescribed odd indices at one BF modulus under the triple B1 gap. A single representative-preserving deletion leaves $n^{3/2-o(1)}$ supports at each, forcing $n^{1/2-o(1)}$ local payments per retained index in every minimum subfamily cover. The next issue is to control overlapping site neighborhoods at the original demand. This does not prove (259).

[DU](ERDOS_142.md#du-weighted-simultaneous-covers-and-the-moved-endpoint) raises DT's simultaneous local-payment bound to $n^{1-o(1)}$ even after $mg$ global payments. The explicit fraction of the cap still vanishes. At the actual cap, (567) forces many prescribed indices to be skipped or to rely on centers and stationary endpoints. The unresolved step is to control how those sites also serve other rows, or to obtain an independent cheap cover for (259).

[DV](ERDOS_142.md#dv-exchanging-endpoints-across-moduli) reaches the entire BF list under the triple B1 gap. For almost every admissible modulus one representative-preserving deletion leaves at least $n^{13/10-o(1)}$ supports per height outside each of up to $n^{1/4}$ prescribed site sets of size $s$ per index. Equation (569) quantifies the price of allowing sets to vary across moduli. The next question is whether actual low-cost covers can be restricted to such collections or forced to vary less than $b^2/n$ on average. The unrestricted (259) remains open.

[DW](ERDOS_142.md#dw-sites-chosen-after-the-modulus) allows up to $n^{1-\epsilon}$ prescribed site sets per index plus $\lfloor\eta H/100\rfloor=n^{1-o(1)}$ arbitrary sites chosen after the modulus and the common deletion. A bounded-degree family still leaves $\eta H/84$ disjoint supports after $mg$ global payments. This rules out covers close to the prescribed sets under the triple B1 gap. The allowed distance is $o(s)$, leaving unrestricted (259) open.

[DX](ERDOS_142.md#dx-a-variance-test-for-unrestricted-local-choices) gives a necessary variance threshold for arbitrary local masks of size $s$ with the original BF deletion. A cheap retained height throughout a polynomial-size subfamily at one index requires (577) for every choice of disjoint input lists. The centered overlap sum (578) isolates the unknown correlation. This is a lower test and does not give the upper bound (259).

### Full eight- and nine-term lists

[FP](ERDOS_142.md#fp-balancing-lost-cover-capacity-across-heights) · [Table](RESEARCH_PLAN.md#fp2--counting-other-heights-with-the-physical-parity-constraint)

#### FP.1 · A finite selection lemma

At $m$ heights take finite $k$-set families with cover numbers $\tau_h$. Suppose each candidate's pairs occur at other heights in at most $C$ pair-height incidences. For $\eta>0$, $\alpha=\eta/(C+\eta)^2$, disjoint selections of $s$ per height without pair reuse exist if
$$
 \min_h\tau_h>(k+C+\eta)(s-1)+\alpha^{-1}\log m.               \tag{742}
$$

Start $d_j=0$. At an active height $h$ maximizing $d_h$ take any remaining set. Discard intersecting sets there for $k$ sites and pair-sharing sets elsewhere for $c_j$ endpoints with $\sum c_j\le C$. Add $c_j$ to other active scores, subtract $C+\eta$ from $d_h$, retiring completed heights.

Active exponential mass $\sum e^{\alpha d_j}$ never increases. Dividing by the largest term, other increases total at most $e^{\alpha C}-1$ by superadditivity, offset by the chosen decrease since
$$
 e^{\alpha C}+e^{-\alpha(C+\eta)}
 =2e^{-\alpha\eta/2}\cosh(\alpha(C+\eta/2))
 \le 2e^{-\alpha\eta/2+\alpha^2(C+\eta/2)^2/2}\le2 .
$$
Use $\cosh x\le e^{x^2/2}$ termwise. After $t<s$ choices at active $h$, discarded sets there cost at most $(k+C+\eta)t+d_h$ by updates. Since $d_h\le\alpha^{-1}\log m$, (742) ensures another candidate.

### FQ

FP.1 only needs $C$ sites in total across other heights covering the discarded words. For $10\le k\le15$ use FP.2, enumerating **all** competing words per pair. Normalize $(b,u)$ to $(1,H)$ modulo 16 ($H=ub^{-1}$) by odd scaling, preserving the tests since $2p\le16$. Place competitor index $t$ at $i+d(t-j)/e$. Equal rational positions give equal sites by modular interpolation (denominators are units) and source injectivity. Label sites by parity relative to base site zero. Base labels are $(v+(v\bmod2)H)/2\bmod2$ by (743). Enumerate labels matching both endpoints with $c_{t+2}=1-c_t$ since the two-step source difference is odd.

Within each computed group join options agreeing on all shared labels. Each edge shares at least three positions and each connected component has a common position. Thus realized options form a clique, have one height by (277), and one site hits them all. The checker maintains component intersections by merging all neighbors' components on insertion, rejecting empty intersections. Hence one charge per group suffices. With the bounds in FP.2's addendum FP.3 applies with $\eta=1/2$. This strengthens the forced packing only. (259) remains open.

### FR

For both [lists](ERDOS_142.md#fr-affine-height-lists), at remaining heights word residues are distinct by separation and nonzero modular step (injectivity excludes constant words). Fix $2s$ disjoint words by BA.4.

Each pair occurs at $O_k(g)$ heights by EG, so $O_k(Hsg)$ conflicts give expected internal count $o(s)$ by sampling. Thus almost every FS shift leaves almost every eligible modulus with no missing height and fewer than $s/2$ conflicts by Markov. Fix such a shift. After $J$ lists the probability of hitting used heights is $Jm^{2+o(1)}/H=o(1)$. Earlier pairs spoil in expectation $O_k(Jmsg)$ times the single-height probability, below $s/4$ for small $c_k$ or eventually in FS. Hence some list loses under $s$ words dropping one per conflict. Truncate and iterate. By (255) each has $R_s=\Phi_{s,0}=m$, $U_s=ms$.

<!--                      -->
