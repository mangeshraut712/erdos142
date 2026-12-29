# Erdős #142 · Findings toward an asymptotic formula

**Mangesh Raut · Research through 22 December 2026 · Open · Paused**

This is the working record for the interval problem. Keep future findings here. The original proofs, programs and logs are recoverable from the local snapshot described in [Evidence and recovery](#evidence-and-recovery). The labels A1–D5 retain their meanings from the earlier proof map.

**Target.** In $[N]=\{0,\ldots,N-1\}$ let $r_k(N)$ be the maximum size of a set containing no nonconstant arithmetic progression of length $k$. Such sets are called free. For each fixed $k\ge3$ seek an independently specified $f_k$ satisfying

$$
\frac{r_k(N)}{f_k(N)}\longrightarrow 1\qquad\text{as }N\to\infty\text{ through all integers}.
$$

Write $\rho_k(N)=r_k(N)/N$ and $E_k(N)=-\log\rho_k(N)$. Logs are natural unless marked. The equivalent precision requirement for predicting $E_k$ is additive $o(1)$. A constant additive error of one can change the predicted size by a factor of $e$.

## What would finish the proof

| Step | What we have | What is still needed |
|---|---|---|
| [A. An estimator](#a-the-estimator) | A finite comparison and an algorithm for approximating the optimum. | Prove A1, a uniform bound on the score of sets with progressions. A2 and A3 then give the desired formula. |
| [B. Exceptional lengths](#b-exceptional-lengths) | Failure of A1 forces a quantitative gain in density on every fixed subdivision of selected intervals. | B2 would contradict that gain. The rate and the choice of interval both matter. |
| [C. Rows for triples](#c-rows-for-triples) | At the original prime the desired rank comparison separates into two nonnegative errors. | Control both errors on the same primes. Then connect the comparison to a contradiction. This route treats $k=3$ only. |
| [D. Signed defects](#d-signed-defects) | One coordinated construction bounds one of those errors. Low cost forces rigid local behavior. | A useful pair must work at the required length and dilation. The failed-witness test (24) always gives zero. |
| [I. Arithmetic supersaturation](#i-arithmetic-supersaturation-without-smoothness) | At the original price, every optimizer supports large families of modular progressions for many shorter periods. | Use the excess above the free maximum to force ordinary progressions. The affine improvement test in I.3 fails below that maximum. |
| [J. Counting ordinary progressions](#j-what-25-implies-about-ordinary-progressions) | (29) converts the fold cost to a lower bound. For triples, (31) blocks the exact low-cost test except on at most $126m$ periods. | Use the full ordinary edge set of the true optimizer. Above-rank examples limit both the cut and rank arguments. |
| [K. Ordinary completions](#k-reconstructing-ordinary-completions-from-free-subsets) | Every original optimizer admits simultaneous tests on disjoint free samples in (34) and (37). A perturbed optimizer gives (35). | Prove (36) with the ordinary-count check. Linear tests alone can predict twice the true rank for triples. |
| [L. From hits to rank](#l-from-simultaneous-hits-to-a-rank-bound) | Coordinated lists on a genuine optimizer recover all edges. A fractional cover and a graph give (39). The rank gain (42) excludes a common-spacing obstruction for triples. | Obtain the cover with small total rounding cost, or exploit the residual matching in (41). The fractional cost alone fails. |
| [M. Joint deletion costs](#m-joint-deletion-costs-on-one-optimizer) | (46) and (51) combine a fractional price with weighted contradictions. M.8 forces disjoint progressions or repeated families of short odd cycles under a cheap cover. | Find the cheap cover and rule out both alternatives using global optimality. The isomorphic graphs in M.6 have different repair costs. |
| [N. Testing all sizes](#n-a-change-of-price-and-a-test-at-every-cardinality) | A1 failure would force (57), a lower bound at every size on the same interval, at a selected real price. Cheap fractional deletion then requires large exterior surplus. | Control the average degree in N.12. A subpolynomial price alone fails for triples by (75). |
| [O. Complementary exchanges](#o-complementary-exchanges-at-a-single-price) | Two optimizers yield a signed cut inequality. Most nearby translates give disjoint copies with a repair bound (79). | Find a cut that splits many old triples with few new triples after degree capping. The direct real quadratic bound fails. |
| [P. Counting optimizers](#p-counting-entire-families-at-a-supporting-price) | Under (57) the log count of genuine optimizers is $O_k(d)$. Formula (80) includes score slack. | P.6 and P.8 rule out using pair counts and vanishing density alone. The added edges in P.8 are artificial. |
| [Other routes](#other-routes) | Counting, matching, separation, templates and analytic bounds offer different partial conclusions. | Each has a separate missing implication. None currently supplies the all-length estimate. |

**Direct route to the goal.** Prove B2 on the selected sequences of B1. This would give A1 without any assumption about prime-row optimizers. A proof for triples would settle this route only for triples. An example with persistent excess would refute A1 while leaving the original problem open.

**Reading the evidence.** A written result is a claim with a derivation in the notebook. A finite check covers its stated cases. A formal check covers the encoded statement under its stated assumptions. An obstruction rules out the specified inference only. No outside review or complete formal proof of #142 is claimed.

## A. The estimator

### A1 · The missing score bound

Let $e_k(B)$ count increasing $k$-term progressions in $B$ once. Put

$$
b=\lceil\log_2(2N)\rceil,\quad g=b^4,\quad G=g^{k-1},\quad H=2^kG,\qquad
C_v(N)=\max_{B\subseteq[N]}\bigl(|B|-e_k(B)/v\bigr).
$$

Write $r=r_k(N)$ in this section. We always have $C_H\ge r$. The open target is to exclude $C_H\ge(1+\delta)r$ on any unbounded sequence for fixed $\delta>0$. Equivalently, the normalized minimum number of progressions must satisfy

$$
\liminf_{N\to\infty}
\min_{|B|=\lceil(1+\eta)r\rceil}\frac{e_k(B)}{rG}
\ \ge\ 2^k\eta \qquad (0<\eta\le1\text{ fixed}).
$$

The ceiling applies after multiplication. The forward implication follows from $e_k(B)\ge H(|B|-C_H)$. The reverse uses a fixed excess grid and sampling larger sets down to the required sizes. At $k=3$ the target coefficient is $8\eta$ at scale $r_3(N)b^8$. Divergence of the left side would be stronger than required. The equivalence of the criteria leaves their truth open.

### A2 · A finite comparison we can reuse

For $z_x\ge0$ put $s(z)=\sum_xz_x$, $Q(z)=\sum_x z_x(1-z_x)$ and $\mathcal P(z)=\sum_F\prod_{x\in F}z_x$, where $F$ runs over progressions. Define

$$
D_G=\max\{s(z):\mathcal P(z)\le GQ(z)\}.
$$

Coordinates may exceed one. A maximum free set gives a feasible indicator. Independently keep site $x$ with probability $\min(1,2z_x)$. Its probability is at least $2z_x-z_x^2$. Expected size is at least $s+Q$, while the expected progression penalty at price $H$ is at most $2^k\mathcal P/H\le Q$. Some outcome scores at least $s$. Hence

$$
r\le D_G\le C_H.
$$

This comparison also works on finite uniform hypergraphs. That generality applies to the comparison alone. The missing gain in A1 needs arithmetic information.

### A3 · From the comparison to a computable answer

The short-list algorithm enumerates sparse records, candidate supports and a rational derivative grid. For a trial $w$ set $R(w)=\sum w_x^2+\mathcal P(w)/G$. When $s(w)>0$ scale it by $\min(1,s(w)/R(w))$. The resulting vector is feasible by homogeneity. Retain the best feasible mass $Z_g$. The written approximation theorem gives, with $L=\lceil\log_2(2g)\rceil$,

$$
(1-L^{-1+o(1)})D_G\le Z_g\le D_G.
$$

The approximation uses no unknown rank as input. Its stated work bound, up to polynomial factors in input length, is $\exp(O_k(D_G L^{18}/g))$. The finite optimum $D_G$ already specifies a candidate independent of $r_k(N)$. Its computational version is $f_k(N)=Z_g([N])$. **If A1 holds**, A2 squeezes $D_G/r$ to one and A3 gives $Z_g/r\to1$. The construction and approximation theorem are written proofs. Finite Lean results cover parts of the comparison and reduction.

A second short-list statistic in `product17` approximates $C_H$ itself to relative error $o(1)$ in the written argument. For that statistic A1 is the exact remaining comparison. A small error in replacing a dependent distribution by a product optimum still leaves the size of that optimum unresolved.

**Proof sources.** `BRIDGE_LEDGER.md`, `CRITICAL_SCORE.tex`, `QUADRATIC_TEST.tex`, `SAMPLE_OPTIMIZER.tex`, `UNWEIGHTED_PROFILE.tex`, `lean/FlatBridge.lean`, `lean/FlatProfile.lean`, `product17/note.tex`. Source names without a project path are relative to `research/continuation/` in the snapshot.

## B. Exceptional lengths

### B1 · Consequences of persistent excess

Assume $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ for fixed $a>1$ along unbounded $M_0$. The following is a written reduction with a separate calculation of the mixed-prime estimate.

1. **Mix prime strides.** With $c=21/13$, for $M_0/n\ge cH(M_0)\log M_0$ one has $C_{H(M_0)}(M_0)\le(1+o(1))(M_0/n)r_k(n)$. Partition the interval into slots with different prime strides. Charge an edge according to its first point. This avoids assuming that an average of shorter ranks is small.
2. **Choose one length for many tests.** Put $T=cH(M_0)\log M_0$. For $n\le M_0/T$ the density is at least $B\rho_k(M_0)$ with $B=a-o(1)$. Let $\sigma=\log B/(2\log T)$ and $K\sim\log\log M_0$. Minimize $\rho_k(l)l^\sigma$ over $M_0/T<l\le M_0$ with either $l\le M_0/K$ or $l=\lceil M_0/i\rceil$ for an integer $i\ge1$. Call the minimizer $N$. The rounded family is closed under further rounded subdivisions.
3. **Keep the excess.** The selection gives $C_{H(N)}(N)/r_k(N)\ge\sqrt a-o(1)$. Simultaneously $\rho_k(n)/\rho_k(N)\ge\min(N/n,T)^\sigma$ for $n\le N/K$ and every $n=\lceil N/j\rceil$. In particular for each fixed integer $j\ge2$,

$$
\liminf_{N\to\infty}(\log\log N)
\log\frac{\rho_k(\lceil N/j\rceil)}{\rho_k(N)}
\ \ge\ \frac{\log a\,\log j}{2(4k-3)}>0
$$

along these selected lengths. The factor for triples is $\log a\,\log j/18$. The selection can move the starting length.

### B2 · A precise sufficient contradiction

For example, show that every unbounded sequence retaining a fixed score excess contains a subsequence on which

$$
\log \frac{\rho_k(\lceil N/2\rceil)}{\rho_k(N)}
\le o(1/\log\log N).
$$

This contradicts B1 at $j=2$. One other fixed integer $j\ge2$ would also suffice. The stronger simultaneous estimate in step 3 even permits choosing a subdivision separately at each selected length. A qualitative statement that the loss tends to zero allows the rate in B1.

**Tests of the hypotheses.** Numerical rank profiles in `slope18/model.md` satisfy strong scalar comparisons while keeping exceptional losses. They do not realize actual progression-free sets. At $N=50$, actual triple-free ranks satisfy simultaneous gains at all shorter lengths with best exponent about $0.2435292$. They also have simultaneous gains infinitely often at a weaker order $(\log N)^{-8/9}$ in the recorded argument. Neither observation has both persistent score excess and the required asymptotic rate.

### B3 · Another selection with different quantifiers

Price transfer selects a length retaining excess with a simultaneous density gain bounded away from zero for every $n\le N/(\log N)^{1+\epsilon}$, for each fixed $\epsilon>0$. The shift in log length from $M_0$ is $O_k((\log\log M_0)^4)$. This can test an upper bound covering a range of shorter lengths. There is no proof that the first price contact and the minimizer in B1 occur at the same length.

**Proof sources.** `pair18/README.md`, `pair18/REVIEW.md`, `pair18/transport.md`, `slope18/README.md`, `slope18/model.md`, `rows19/README.md`, `SCALE_CONTACT.tex`.

## C. Rows for triples

Here and in D take $k=3$, $m=r_3(N)$, $X=\log N$, $U=\lfloor X^{10}\rfloor$ and a prime $X^{11}\le p\le X^{12}$. Put $n=\lfloor N/p\rfloor$, $r=r_3(n)$, $V=p/U$. For the residue rows $I_i$ of $[N]$ define

$$
R=R(p)=\sum_{i=0}^{p-1}r_3(|I_i|),\qquad
pr\le R\le pr+p,\qquad m\le R\le mX^{o(1)}.
$$

Use “typical primes” to mean all but a vanishing fraction of the primes in this range. When applying B1 at a selected length, choose a fixed excess factor strictly below the guaranteed limiting factor.

### C1 · Exactly what the rank comparison requires

Assume $C_H(N)\ge a m$ with fixed $a>1$. Let $t$ be the first integer price reaching $am$, $s$ the size of a chosen optimizer there, and $y$ the largest unrestricted optimizer size at $U$. Then $am\le s<3am$ and $s\le y$. Write $D_p(v)$ for the maximum score at price $v$ subject to every residue row being free. Cross-row triples are still charged.

Take $v_j=2^j U$, stopping at the first $J$ with $v_J\ge Xm^2/N$. For any row-free maximizers $B_j$ set $F_j=D_p(v_j)$, $E_j=e_3(B_j)/v_j$ and $P=\sum_{j=0}^J E_j$. Comparing each pair of neighboring optimizers at both prices gives

$$
E_j/2\le F_{j+1}-F_j\le E_{j+1},\qquad
F_J-F_0\le P\le2(R-F_0).
$$

Thinning and independently shifting actual row maxima bounds the late-price deficit. At this endpoint $R-F_J=o(m)$. On typical primes the original rank question is equivalent to

$$
R=s+o(m)\quad\Longleftrightarrow\quad (y-s)+P=o(m).
$$

For the shorter schedule ending at $v_J\ge f m^2/N$, $f\to\infty$, $f\le X$, the recorded comparison uses $\min(R,\lceil4a\rceil m)$. This suffices to detect a fixed gap since $s<3am$. The two terms are nonnegative. A stable optimizer size or a cheap single price alone is insufficient. Even the full comparison would still need a further implication to B2 or A1.

**Switches without nesting.** At length 16, maximizing sets at arbitrarily close prices need not nest. For optimizers $A,B$ at $u\le v$, designate one opposing pair in each edge of $A\cup B$ meeting both differences. Switch any union of components of this pair graph to get $A',B'$. With $h=|A'|-|A|$,

$$
uh\le e_k(A')-e_k(A)\le e_k(B)-e_k(B')\le vh.
$$

The middle slack counts split edges. At a tie the hybrids are optimal. The ten-site example prevents discarding the split term at distinct prices.

### C2 · A coordinated construction that would control the penalty

Let $M$ be the square of the least power of five at least $X^3$. Take a positive integer $q\le X^C$ for fixed $C$, coprime to $p$. For a free row $A\subseteq[n-6qM]$ put $u_i=i^2\bmod M$ and form

$$
B=\{px+q(i+5pu_i):x\in A,\ 0\le i<p\}.
$$

The row labels are distinct modulo $p$. For $i<l$ let $j$ be their midpoint modulo $p$. Count the pairs at offset $h$ by $w_h$, where

$$
h=(i+l-2j)/p+5(u_i+u_l-2u_j).
$$

Use ordered triples, **including repeated sources**, in $T_A(d)=\#\{(x,y,z)\in A^3:x+z-2y=d\}$. For $d>0$ set $S_A(d)=T_A(d)+T_A(-d)$. The integer identity and the cost are

$$
e_3(B)=\sum_h w_h T_A(-qh),\qquad W_p(A,q)=\sum_{h\ne0}w_h T_A(-qh).
$$

The zero offset contributes $w_0|A|$ with $w_0\le p^2/\sqrt M$. Every row-free trial gives $P\le2(R-|B|)+2e_3(B)/U$. Thus when $R-p|A|=o(m)$,

$$
P\le 2W_p(A,q)/U+o(m).
$$

**Direction matters.** A pair with $W_p(A,q)=o(Um)$ on typical primes would settle the penalty term of C1. High cost for every such pair would exclude this particular construction. It cannot lower-bound the optimum penalty. A relative deficit $o(r)$ may also be too large when the required deficit is $o(m/p)$.

### C3 · A different way to control the same penalty

At the longer endpoint in C1, $P=o(m)$ is equivalent to the existence of jointly sampled free rows of common distribution on $[n]$ with expected total deficit $o(m)$ from $R$ and expected cross-row count $o(Um)$. A single random translation followed by clipping equalizes the full row distributions with score loss at most $R/Z+pZ=o(m)$ for $Z=\lceil X\rceil$.

Independently resampling identically distributed rows gives expected score at most $o(m)$ at $U$. Common translation can retain at least $m-o(m)$. Even pairwise independence does not determine triple probabilities. For independent uniform $a,b\bmod p$, choosing the single coordinate $2((a+bi+i^2)\bmod p)$ in each row of length $2p-1$ gives pairwise independent rows and a free union. This toy example has no near-maximum guarantee.

### C4 · What simultaneous replacements must overcome

- For actual maxima, charging the size shortfall plus the minimum repair can reproduce the original deficiency exactly. At $N=50$ the row $5\bmod11$ shows that insisting on a maximum replacement can cost more.
- At length 18, after two common deletions all three pairs of changes reach the maximum. Doing all three creates $(11,14,17)$. With $d$ common deletions and no pair conflict, the recorded upper bound on total individually feasible gain is $d\exp(O(\sqrt{\log(2d)}))$ for $d\ge1$. A constant multiple of $d$ fails when large deletions are allowed.
- Under score excess, for every maximum and typical primes, proposals from the translated optimizer force at least $m/3-o(m)$ site-disjoint mixed triples before deletion. After $o(m)$ deletions on both sides, if single-proposal conflicts are $O(tm)$, at least $(1-o(1))tm$ two-proposal conflicts remain. The length-eight test blocks a stronger coefficient.
- Refining parent rows gives size deficit at most $1/\log\log N$ relative to each row maximum while retaining the stated conflict control on almost all rows. The stride becomes a product of primes. Transferring this to the original $p$ is open. Near equality in size also gives no automatic extension to a maximum.

**Proof sources.** `response19/README.md` (3), `couple19/README.md` (1)–(7), `signed19/README.md`, `nesting18/README.md`, `switch18/README.md`, `rows19/README.md`, `batch19/README.md`, `stress19/README.md`, `close19/README.md`.

## D. Signed defects

### D1 · Costs at the original dilation

With the margin in C2, every integer $2\le D\le\sqrt M/25$ satisfies

$$
D|A|-r_3(Dn)\ll D^2 W_p(A,q)/p^2.
$$

For a row on all of $[n]$, add $6DqM$ to the upper bound by trimming. No coprimality between $D$ and $10q$ is needed in this range. The earlier coprime bound extends to $\sqrt M/5$. With only the terms of zero carry $(i+l-2j)/p=0$, the corresponding estimate holds for $D\le\sqrt M/125$ prime to five, including even $D$.

- **Same length.** At $D=2,3$, a fixed positive value of $1-r_3(Dn)/(Dr)$ forces $W_p(A,q)\gg p^2r$ for every row of size $(1-o(1))r$. This rules out C2 there. The record also obtains a simultaneous cost bound $\gg X^{1/9}Um$ on a collection of row lengths of harmonic mass $\gg(\log T)^{1/9}$ through $T$ for deficit at most $cr/(\log n)^{8/9}$, using a cited density-decay input.
- **Possibly later length.** If $\rho_3(n)\ge(1+\delta)\rho_3(N)$ for fixed $\delta>0$, the window theorem forces high cost at $n$ or throughout a later interval whose endpoint ratio is $(1+o(1))V^{1-\epsilon}$ for fixed $0<\epsilon<1$. The later interval can begin at or beyond $nV^{\epsilon/4}$. The original length is essential to C2.
- **Different dilation.** Near maximum, $W_p(A,q)+W_p(A,2q)\gg p^2r$. A stronger result with ordinary midpoints says that low ordinary cost at $q$ forces ordinary cost $\gg p^2r\log\log N$ at $2q$ on every subset of fixed positive relative rank. Neither estimate forces the original cost to be large.

### D2 · Residues, positions and enlargement

Write $W=W_p(A,q)$. In the central range $0<|h|\le M$ the weight comparison gives $\sum_h\omega(h)T_A(qh)\ll MW/p^2$, with

$$
\omega(h)=
\begin{cases}
1 & h\equiv\pm1\pmod5,\\
2\cdot5^u & h=5^{2u+1}v,\quad v\equiv\pm2\pmod5,\quad u\ge0,\\
0 & \text{otherwise}.
\end{cases}
$$

Call a size $h$ uncharged when $\omega(h)=0$. The following tests constrain a proposed row and isolate why simpler tests stalled.

**Residues and local exchanges.** A favorable dilation must absorb certain small discrepant prime factors. The refined test works even for even moduli, powers of five and divisors of $q$. For each residue modulo $d$ partition into intervals of length at least $n/L$. In a cell $C=(i,I)$ put $w_C=|I|/(dn)$ and let $A_C$ be the old sites. For $K^3L\max(d^2,X^{1/4})\ll V$, the specified menus in `refine21` allow up to $K$ proposals per site at a prescribed spacing. If $R-p|A|=o(m)$ and $W=o(Um)$, the cell maxima $c_C$ satisfy

$$
\sum_C\bigl||A_C|-rw_C\bigr|=o(m/p),\qquad
\sum_C(c_C-|A_C|)=o(m/p).
$$

The Fourier test leaves moving frequencies in permitted rational neighborhoods. Some near-maximum rows defeat every small dilation in the tested range. At length 39 two maxima with equal counts modulo 3 and 7 have costs 0 and 168 in a finite test without the asymptotic margin. Under the recorded low-cost premise, a balanced row with robustly high cost can also be built. Balance alone cannot certify low cost.

**All three sites.** Put $a=|A|$ locally. For $A+t\subset[n]$, $t>0$, link $x\to y$ when $x+t<y$ and a distinct third site $w\in A$ equals $2(x+t)-y$ or $2(y-t)-x$. Let $\nu_t(Z)$ be the maximum number of links with each head and each tail used at most once and $w\notin Z$. The path-cover test gives

$$
G_t=\max_{Z\subseteq A}(a-\nu_t(Z)-2|Z|),\qquad
(G_t-(r-a))_+\le S_A(t)+S_A(4t)/2.
$$

Lists can also limit third-site reuse and control counts on three intervals. Prime partitions force many distinct steps at almost every site for most prescribed shifts under the low-cost hypotheses. A digit construction has $W_p(A,1)=0$ together with almost complete lists and long paths, yet $|A|\le3r/(25M)$. Any exclusion needs information that distinguishes a near-maximum row.

**Two translates.** If $S_A(t)=o(a)$ and $S_A(2t)\le(4-\epsilon)a$, exchanges inside the available two translates give linear gain. At $4+o(1)$, failure of linear gain forces long alternating strings $c\pm d(-3)^i$. There are zero-cost rows of size $n^{1-o(1)}$ with unbounded complementary multiplicity resisting every individual tested two-translate exchange. They sit inside much larger free sets. The scale $n^{1-o(1)}$ alone cannot replace near-maximality.

**Three translates.** Suppose $A\subset[n-2d]$ and $S_A(2d)=S_A(3d)=0$. For $C\subseteq B\subseteq A$, the set $C\cup(C+2d)\cup((B\setminus C)+d)$ is free exactly when the endpoints of every defect $\pm d$ in $B$ agree in color and no defect $\pm4d$ is all red, with $C$ red. This gives $3a/2$ on the earlier high-multiplicity example. The general ten-color test gives

$$
11a\le10r+11\tau_d(A)+11\bigl(S_A(2d)+S_A(3d)\bigr),
$$

where $\tau_d$ is the least deletion cost for the specified color constraints at defects $\pm d,\pm4d$. Thus cheap cleanup gives a 10% gain on the survivors. The graph example caps the gain at $1/3+o(1)$ on its tested spacings and has size $o(r)$. It leaves positive gain for near-maxima undecided. A product example gives $6a/5$ with unrestricted label choices while its symmetric rule gives at most $a+o(a)$ after $o(a)$ deletions. For the finite rank test, let $\beta_d(n)$ be the largest free row with $S_A(2d)=S_A(3d)=0$. Two searches give $3\beta_d(n)\le2r_3(n)$ for 2,080 pairs with $6d\le n\le160$. Lowering the cutoff by one fails at $(5,29)$ and $(14,83)$.

**Proof sources.** `carry21/README.md`, `carry21/ORDINARY.md`, `carry21/GENERAL.md`, `carry21/WINDOW.md`, `pairing19/README.md`, `refine21/README.md`, `refine21/FOURIER.md`, `balance19/README.md`, `locations19/README.md`, `spread21/CORE.md`, `spread21/README.md`, `coexist21/README.md`, `enlarge21/README.md`, `high21/README.md`, `three21/README.md`, `three21/FINITE.md`, `three21/PRODUCT.md`, `cyclic21/README.md`, `graph21/README.md`.

### D3 · Distinct defect sizes remain a separate test

Use $L=(M+1)/2$, $r_*=r_3(n+q(L-1))$ and $B\subseteq A$ with $b=|B|$. For each site $x\in B$ count different uncharged sizes $1\le h<M$ with absolute defect $qh$ inside $B$, separately for center and endpoint. Repeated sites are allowed. Let $k_x$ be the smaller count. The phase estimate (18) says

$$
\frac{r_3(L)b^2}{32r_*}\le b+\sum_{x\in B}k_x+O(MW/p^2).
$$

For fixed $0<\epsilon<1/2$ and $b\ge rV^{-1/2+\epsilon}$, a subset with $\sum k_x\le r_3(L)b^2/(100r)$ would rule out $W=O(Um)$ asymptotically. Existence of such a subset in every relevant row is open. Under the low-cost hypothesis, almost every site in a near-maximum row instead needs $M^{1-o(1)}$ distinct sizes in both roles. The count of sizes and the count of disjoint witnesses answer different questions.

### D4 · Unconditional bound for disjoint witnesses

Now require three distinct sites per triple. At $x$ ask for $t$ witnesses with $x$ the center and $t$ with $x$ an endpoint. All $2t$ absolute defects must be distinct and uncharged. No other site may repeat across these lists. Lists for different $x$ may overlap. The letter $t$ here denotes list length, unrelated to the price in C1.

Let $f$ count the sites failing the test inside a free $B\subset[n]$. For every $q,t\ge1$ and $M=25^e$, $e\ge1$, the finite theorem gives

$$
\boxed{r_3(L)f\le15360\,t\,r_*\sqrt M.}
$$

**Reusable proof pieces.**

1. **Blocking and averaging.** At a failing site, greedily alternate roles, recording the three distances and absolute defect of each chosen triple. Failure leaves fewer than $8t$ prohibited values. Keep a common failed role and average modular slopes and translations. At least $f/(512t)$ sites survive without the selected good triples.
2. **Spacing.** Write $d=e-1$, $Q=25q$, $R_0=(25^d-1)/6$. A short interval of diameter $2QR_0$ has at most three survivors in any residue modulo $Q$. Select one of two residue halves and thin within each residue. At least a sixth remain. This controls coincidences even when only $Q\mid2(x-y)$ is known.
3. **Free labels.** Let $\mathcal D$ consist of the $d$-digit base-25 numbers with digits $0,1,2,3,4$. For each free $J\subseteq\mathcal D$, using translates by $Qj$ gives $|J|f\le3072t r_*$. The first nonzero digit **defect**, starting at the least significant digit, governs the argument. Unequal digits can have zero defect.
4. **Intersections with a true maximum.** For a maximum free $F\subset[L]$ take $J_z=\{j\in\mathcal D:z-j\in F\}$ for $z\in[M]$. Every pair in $\mathcal D\times F$ contributes once since $R_0+L-1<M$. Thus $\sum_z|J_z|=5^d r_3(L)$. Summing the previous bound and using $M/5^d=5\sqrt M$ gives the displayed inequality.

A separate sphere estimate gives $f/r\ll\sqrt{\log X}/X$ at $t=\lceil V\rceil$ uniformly over subsets in the original regime. Consequently almost every site in any subset of fixed positive relative rank has the lists, with **no cost assumption**. The limit is a written deduction. At $n=32,q=1,M=625$, the recorded enumeration covered all 8,191 nonempty subsets of one 13-site maximum. At least one site succeeds for $t=1$ from size five and for $t=2$ from size nine.

### D5 · Inequality (24) cannot give a positive lower bound

The hypothesis of (24) is that all sites fail, so $f=b>0$. Its lower-bound expression is

$$
\frac{p^2}{M}\left[\frac{r_3(L)b^2}{262144\,t\,r_*}-\sqrt M\,b\right]_+.
$$

Positivity would require $r_3(L)b>262144\,t\,r_*\sqrt M$. D4 bounds the same left side by $15360\,t\,r_*\sqrt M$. Since $15360/262144=15/256<1$, the expression vanishes for every admissible input. **The actual cost remains unknown.** Do not restart a search for a subset making (24) positive. The earlier conditional lists in (22) are also insufficient as evidence of low cost.

**Proof sources.** `carry21/ROLES.md` (18), `carry21/PARTNERS.md` (22)–(24), `carry21/DIGITS.md`, `inverse21/README.md` (25)–(27), `inverse21/VERIFY.md` and `inverse21/src/Theorem.antt`. The reusable components are in `inverse21/src/Barrier.antt`, `inverse21/src/Thin.antt` and `inverse21/src/Overlap.antt`.

## Other routes

### E. Counting small sets and controlling exceptional scales

Let $a_j$ count free $j$-sets in $[N]$. With $g$ as in A1 take the first integer $t\ge1$ with $t!a_t\le(gt)^t$ and put $F_g=(g+1)t$.

- **Every length.** $r_k(N)<F_g$. If a free set had $(g+1)t$ sites, its ordered $t$-tuples without replacement would exceed $(gt)^t$. The written analysis eventually needs only $t\le r_k(N)(\log N)^{-4+o(1)}$. Computation can still be expensive.
- **Most lengths.** The recorded estimate $F_g/r_k(N)\to1$ holds on one set of logarithmic density one common to all fixed $k$. Infinitely many exceptions may remain. From counts alone one can select a length in $[T,T\exp(O_k((\log\log T)^3))]$ with relative error $O_k((\log\log T)^{-1/2})$.
- **Limitation.** A fixed-cardinality entropy comparison governs the all-length version. Its upper argument imports a counting theorem. A1 suffices for $Z_g$, with no corresponding deduction for this first crossing. Changing $g$ to $N^a$ with $1/(k-1)<a<1$ makes the altered rule predict $(1+o(1))N$, already excluded by disjoint length-$k$ blocks.
- **Critical sets.** A hitting set for crossing edges allows free pieces to be joined after deletion. Maximal disjoint crossing families cover the crossing edges. The local fractional certificate forces many disjoint crossings on a suitable critical subset if a large gap survives. Abstract bounded-degree examples and sparse arithmetic examples below rank cannot decide whether a gap comparable to $r_k(N)$ survives on a full interval.
- **First contact.** In the separate real-price selection of `CRITICAL_SCORE.tex`, excess allows a contact $1<t\le H$ with internal degrees below $t$ and outside insertion degrees at least $t$. The penalty obeys $e_k(B)/(tr_k(N))\ge\delta/((1+\log t)(1+\log(1+\log t))^2)$ for the selected excess parameter. The partition argument pays for crossing edges on a common scale. This contact has its own selection hypotheses.

For doubling let $\Delta_k(n)=1-r_k(2n)/(2r_k(n))$. The window paper reduces $\Delta_k(n)\to0$ to finding a vanishingly small loss in every sufficiently late interval $[s,(2/\lambda)s]$ with $\lambda>1$ solving $\lambda^2(\lambda-1)=1$. The ratio is about $1.36466$. The probability test uses weights $w_t(j)=t/((t+j)(t+j+1))$ on $j\ge0$. Let $V(t)$ and $U(t)$ be the best probability of landing in a free set with one draw and with the sum of two independent draws respectively. A loss $\Delta_k(N)\ge\delta$ implies $1-U(t)/V(t)\ge\delta t/(8N)$ throughout $0<t\le\delta N/4$. An average over many scales leaves individual exceptions possible.

**Proof sources.** `output/erdos142_sparse_counts/README.md`, `output/erdos142_dec13/window.tex`, `output/erdos142_density_drops/README.md`, `MATCHING_COUNT.tex`, `SPARSE_COUNTING.tex`, `EXCEPTIONAL_DROPS.tex`, `ENTROPY_SCALES.tex`, `pressure17/README.md`, `lean/LocalCuts.lean`, `lean/Critical.lean` and `lean/WeightedCuts.lean`.

### F. Induced matchings

Let $M_k(n)$ be the most disjoint $k$-term progressions whose union contains no others. Deleting one point per progression and subdividing gives $(k-1)M_k(Qm)\le Qr_k(m)$. The open challenge is **one fixed** $Q\ge2$ and $\epsilon>0$, depending only on $k$, such that

$$
(k-1)M_k(Qm)\le(1-\epsilon)Q r_k(m)\qquad\text{for every integer }m\ge1.
$$

- The fixed-factor band test is equivalent to a uniform inequality at one multiplier. For the least prime factor $p$ of $k$, the stronger $kM_k(Qm)\le Qr_k(m)$ holds when $m\le(k-1)p$. For triples the computational extension reaches $m=22$ for all $Q\ge2$.
- Exact tilings for triples with $Q=60$ bound $2M_3(60m)/(60r_3(m))$ by $20/23$ through $m=103{,}766{,}362{,}376$ and by $1807/1837$ through $m=19{,}381{,}424{,}329{,}554{,}463{,}401{,}825{,}600$. These are finite ranges proved by estimates. At larger lengths many steps may be divisible by every small modulus.
- For $s$ induced triples at length $60m$, the implication-path argument would give ratio at most $16/17$ from a free exterior pool of size at least $s/2$ and a cover of all short contradictions costing at most $s/4$ old sites or targets. Both opposing paths have length at most $2\lceil\log(3s)/\log(25/24)\rceil$. A general cover is missing.
- Repeated steps, parity, short spans, folding, dispersion and joint replacements give conditional savings. Examples defeat fixed-radius repairs for specified pools, pruning by odd shifts, and conclusions from high raw conflict counts alone. Near-saturation on the required rows still needs proof.

**Missing link to A1.** For a score witness $B$ write $e_p$ for its progressions with step divisible by $p$. Row restriction gives $R(p)\ge |B|-e_p$ and $\sum_p e_p\log p\le e_k(B)\log N$. These give a lower bound on the mean row rank. The earlier saturation argument requires an upper bound and limiting prime weight simultaneously. General score excess has not been shown to give either joint hypothesis. Even a uniform matching gap needs this link or another reduction.

**Proof sources.** `output/erdos142_matching/README.md` and its three papers, `affine17/README.md`, `bridge17/README.md`, `joint17/README.md`, `survive17/README.md`, `jointgain17/README.md`, `paths17/note.md` and `pair18/README.md`.

### G. Separation and shared templates for triples

For this section put $m=r_3(n)$ and suppose $r_3(2n)\le2(1-\delta)m$ with $0<\delta\le1/2$. A challenger is a free set of size at least $m-e$ with $e=\delta m/8$. These are tests for a doubling loss. They do not automatically bound the rate in B2.

**Which sites must interact?** Under the auxiliary size conditions of `block18`, there is a single family of $J$ disjoint free sets $U_i$ of size at least $(1-\delta/2)m$. With $H(U)=\{(2n-1-x-z)/2:x,z\in U,\ x+z\text{ odd}\}$, every challenger $B$ satisfies $\sum_i|B\cap H(U_i)|\ge(\delta/8)J|B|$. Endpoint disjointness for one site need not persist across sites. Mere coverage already fails as a converse at length eight.

**Where must the defects lie?** Choose $L$ with $r_3(L)\le e$. For positive odd $q$ with $2q-1\le L$, assign to $x+z-2y=q$ the interval $[y,z)$ and to $x+z-2y=-q$ the interval $[x,y)$, using $x<z$. Except for at most $4m/\delta$ shifts per challenger, two families each of $\lfloor\delta m/16\rfloor$ triples use distinct sites across both families. For some cut $t$, all first intervals end by $t$ and all second intervals start after $t+L$. The cut may depend on both the set and the shift.

Separated whole triples can occur for a positive fraction of shifts in arbitrarily large near-maximum sets with negligible doubling loss. The unresolved issue is simultaneous behavior across every challenger and almost every allowed shift. For $K$ free references covering a family within $e$ one-sided edits, the union of failed shifts in any progression of $T$ allowed shifts has size at most $16Kr_3(T)/(3\delta)$. Literal coverage of all challengers requires at least $L+1$ references by translations alone.

**How much sharing is feasible?** A challenger may delete another $e$ points and split the survivors into consecutive pieces. Each piece moves by translation or reflection. Images must be disjoint within a challenger. A finite library of free hosts can be combined at equal total size using widely spaced ternary labels. The important quantity is total host size.

| Result | Scope and limit |
|---|---|
| Rigid embeddings | At length 39 the rigid optimum is 1,566 sites for rank 14. At length 50, 55 certified maxima force at least 55 host sites even with one deletion and two pieces. These examples do not determine growth. |
| Fractional assignment | For group parameter $l\ge1$, a full neighborhood has $s=4l-3$ sites. If each retained site sends a unit to fitting free templates $D_i$ under capacities $c_i$ per challenger, Hall matching gives at most $\lfloor m/l\rfloor$ pieces and a host of size at most $\sum_i\lvert D_i\rvert\lceil c_i/l\rceil$. The separate cut budget must also hold. |
| Narrow templates | Put $\alpha=\delta/8$. If each template has at most $(1+\alpha/6)s$ sites, total capacity is at least $(m-2e-s)_+s\alpha^2/36$, even for near-maximum subsets of a single maximum after extra deletions. With variable template sizes that same family needs only $O(m)$ capacity. |
| Padded blocks | Let $w=5l-4$, edit budget $E=\lfloor e\rfloor$ and template cap $W$. The fractional cost is exponential in $w$ for the full family if $w\le W\le(2-\epsilon)w$, $E/w\to\infty$ and $w/\log m\to\infty$. For $W\ge(2+\epsilon)w$ the one-maximum family has integral cost $O_\epsilon((m/l)(1+\log m)^{O_\epsilon(1)})$. |
| Rounding and voting | Capacity constraints are required for every subset of types. Singletons fail at length 26. Shared rounding costs a factor $O(\log(2d))$ for at most $d$ types per template. Local voting needs up to 15 slots per class under its loss hypothesis. At length 39 all 307 maxima fit 130 slots in this more flexible model. |
| Original rank positions | For loss $d=\lfloor Ew/(2m)\rfloor$, $16E\le m$, $m-2E\ge w$, $w=o(n)$ and $\log(n/E)=o(\log(n/w))$, the minimum average class count has logarithm $(1+o(1))(3w-d-1)\log(n/w)$. In the witness family, editing the variable strip first reduces the average to at most four when $E\ge3w$. |

**Reusable modular calculation.** For prime $P$, distinct residues $a_i$ ($1\le i\le s$), and $0\le q\le P$, put $Y(t,z)=\sum_i1_{(ta_i+z)\bmod P<q}$. On all $P^2$ pairs,

$$
\sum Y=Psq,\qquad \sum Y^2=Psq+s(s-1)q^2.
$$

Each single residue has $Pq$ hits. For two different residues, the difference is invertible and each ordered target pair gives one parameter pair. Composite moduli need the separate correction. The capacity proof combines the moments with deletion masks, both orientations, demand aggregation and real allocations via interval names. The narrow-template hypothesis survives every extension.

**Open question.** Can unrelated near-maxima share larger templates after challenger-specific edits within the cut budget? The lower bound before edits cannot resolve this. For odd lengths, three affine orders of the same set detect all modular defects. Separate maximizing sets already fail at length seven. Two orders alone admit large examples that still need substantial repair.

**Proof sources.** `charts18/README.md`, `block18/README.md`, `cut18/README.md`, `separate18/README.md`, `local18/README.md`, `cover18/README.md`, `host18/README.md`, `edit18/README.md`, `capacity18/README.md`, `antt19/MODULAR.md`, `antt19/GEOMETRY.md`, `antt19/REAL_LOADS.md`, `antt19/SLOTS.md`, `antt19/PREFIX.md`, `antt19/VOTING.md` and `antt19/CLASSES.md`.

### H. Bounds, analytic tools and corrections

The entries below preserve the conclusions that remain useful from the earlier papers and audits. Numerical coefficients are those of the archived arguments. No priority or current-record claim is intended.

**Constructions.** The envelope, strip and lift calculations gave the intermediate torus rates 0.560650 and 0.560674. Later refinements and the precision audit give the written interval bound $r_3(N)\ge N2^{-2.578437\sqrt{\log_2 N}}$ for all sufficiently large $N$. The literal last decimal uses the adjusted internal rate $0.562123040$. Direct conversion of $0.562123$ would give a coefficient slightly above $2.578437$. The portfolio review dropped the record claim. A separate group draft gives a proposed $(0.562123m)^d$ construction for fixed modulus $m\ge2$ and sufficiently large dimension $d$. The group theorem has a different domain, and its last Lean statement retains five hypotheses.

**Forcing progressions.** The restricted-grid manuscript, using order-eight convolution and a separate order-two interval estimate, proposes in particular

$$
E_3(N)\ge c\left(\frac{\log N}{\log\log N}\right)^{1/4}
\left(\frac{\log\log N}{\log\log\log N}\right)^{1/16}.
$$

The construction side gives $E_3(N)=O(\sqrt{\log N})$. These claims remain separated even in their leading power. The common-shift, two-site, moment, erasure and overlap arguments quantify losses from simultaneous restrictions. The corrected grid increment after removing background is at least $S/64$ under the paper's $S\ge64T$ hypothesis. Keep the outer shell fixed when shrinking the inner width, and check the rounded ambient law.

**Longer progressions.** For $h=\lceil\log_2 k\rceil$ the encoding and repeated-box work leads to a proposed $\limsup_{N\to\infty}E_k(N)/(\log N)^{1/h}\ll(\log k)^2$ after the jet, valuation and exact-torsion arguments. The earlier exponent on $\log k$ was three. Take the fixed-$k$ limit first. Counts with growing $k$ and comparisons of successive progression lengths have different quantifiers. A small ratio at some length in a bounded range does not settle convergence for a prescribed adjacent pair.

**Tools to keep.** Reverse-order variance and entropy comparisons bound losses on common refinements. Gaussian transfers retain a second moment while paying for precision on old directions. The arithmetic shell prevents treating that cost as constant on every host. Repeated-sum extraction, paired frequencies and entropy growth bound mixing of long sums. The outstanding issue is control of short, signed, correlated sums at the actual progression sites. Shannon entropy alone cannot bound the largest atom. Digit and sphere constructions supply explicit lower ranks for the row and witness arguments.

**Corrections that govern any reuse.**

- The October and November four-term closure claims were withdrawn. The Boolean fourth-moment identity, tight-frame calculation, weighted pair estimates, completion projections, covariance identities and conditional twelve-slot ceiling $7/11$ survive within their stated hypotheses. Neither a terminal inequality nor the Lean recurrence supplies the missing phase selection and signed residual estimate.
- The canonical bound $\Xi\le3a^2$ fails even on the audited cyclic four-term-free example. For a **given** phase $z$ with correlation $\delta=|\mathbb E(1_A-a)z|>0$, some arc of length $1/m$ has discrepancy at least $\delta/m$. This includes the quarter-arc increment. Selecting a phase remains separate.
- The earlier $r_4(N)=o(N/\log N)$ milestone follows from a cited external input in the local audit. Its base-four deduction takes summable $b_j=r_k(4^j)/4^j$, uses subdivision to make $b_j$ nonincreasing, and obtains $jb_j\to0$. This weaker target cannot determine an equivalent.
- The midpoint walk requires the potential $\max V-V$. A source projection may repeat sites within a triple even when different triples are disjoint. For $n=2$, the projected triples $(0,0,1)$ and $(0,1,1)$ exhibit the issue. The signed construction has a separate distinctness argument.
- The 21-paper audit also corrects unequal window lengths, boundary discards, logarithm cutoffs and strict inequalities. Reuse the corrected versions. Earlier closure prompts, token reports, numerical logs and archived manuscript titles supply no new proof obligations.

**Proof sources.** `docs/STUDY.md`, `docs/PROGRESS.md`, `docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md`, `docs/audits/LOCAL_TARGET_20261211.md`, `docs/audits/CR26_CANONICAL_CEILING_20261211.md`, `docs/audits/GEOMETRY_20261211.md`, `docs/audits/REVIEW_21.md`, `output/erdos142_dec13/README.md`, `VERIFIED_RESULTS.md`, `EXACT_TORSION.tex`, `behrend_review/AUDIT.md`, `priority17/portfolio.md`, `paper17/README.md` and `lean_blocks/certificates/panels/lower/README.md`.

### I. Arithmetic supersaturation without smoothness

**What changed on 22 December.** At the original price $H$, a maximizing set must support many modular progressions that fail to be ordinary progressions. This holds simultaneously at a positive proportion of shorter periods, with a bound on how often each site is used. The argument compares scores inside the same $[N]$ throughout. It gives no lower bound of the required size for the **ordinary** count. I.3 explains why a change of affine order alone can fail.

**Scope of the literature check.** The smoothness issue in [Morris, Ortega and Rué, §1.3](https://arxiv.org/pdf/2607.17746#page=5) and the logarithmic-density-one result in [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) leave the all-length step here to prove. Neither result is a premise of the arguments below.

#### I.1 · Shorter periods force many progressions across the boundary

Fix $k\ge3$. Write $h=k-1$, $t\ge1$, $C=C_t(N)$, and let $B$ be **any** maximizer, with $m=|B|$, $e=e_k(B)$. Removing one point shows every internal degree is at most $t$. Thus $ke\le tm$ and $r\le C\le m\le kC/h$.

Use periods $3N/4\le P\le7N/8$ coprime to $h!$. Delete one site from every pair at distance $P$, at a cost of $c_P$ sites. These pairs are disjoint since $2P>N$. Choose either representative of each pair. In the resulting set, a modular word is an ordered progression of distinct sites modulo $P$, counted up to reversal. Different orders on the same sites can count separately. A **wrap** is a word whose ordered integer second differences do not all vanish. Call it active if its step $a\in\{1,\ldots,P-1\}$ satisfies $h\min(a,P-a)<N$.

**Claim.** If $c_P\le C/16$, every inclusion-maximal collection of active wraps with each site used at most $d=\lceil t\rceil$ times has size

$$
 f_P\ \ge\ \frac{tC}{16k}. \tag{25}
$$

For fixed $k$ at $t=H$, all but $o_k(N)$ of the allowed periods satisfy the collision test. Consequently the same set supports $\gg_k NH C_H(N)$ distinct ordered wraps up to reversal across these periods. The degree cap applies separately at each period. In particular, a failure of A1 would force this conclusion at the failing lengths.

**Proof.** After resolving collisions delete any further $s$ sites. Write $w$ for the remaining active wraps. For each of the $P$ translations of the surviving residue set take **all** its representatives in $[N]$. Each original residue contributes $N$ points in total over translations. Each increasing target progression has step less than $P$, and its residues are distinct since every nonzero step modulo $P$ has additive order greater than $h$. The target therefore comes from one source word. A word of step $a$ contributes exactly

$$
 (N-ha)_+ + (N-h(P-a))_+\le N
$$

target progressions in total. Each possible starting point determines one translation in the chosen orientation. If both terms are positive their sum is $2N-hP\le N$. At most $e$ surviving words are ordinary. Comparing the sum of the translated scores to $PC$ gives

$$
 N(m-c_P-s)-N(e+w)/t\le PC,\qquad
 t(c_P+s)+w\ge t(1-P/N)C. \tag{26}
$$

Take the $s$ sites saturated by the chosen collection. Every surviving active wrap was selected, since it could otherwise be added. The $ds$ incidences at saturated sites and at least one incidence per surviving word are disjoint charges to the $kf_P$ incidences. Hence $kf_P\ge ds+w\ge tC/16$.

There are $\gg_k N$ allowed periods by periodicity modulo $h!$. Each pair contributes to at most one $c_P$, so at most $16\binom m2/C=O_k(m)$ periods fail. For completeness, $m=o(N)$ at $H$ follows from the fixed-length Szemerédi theorem. At positive density choose a fixed length $J$ forcing a $k$-AP at one quarter of that density. For each stride up to a sufficiently small constant times $N/J$, a positive fraction of the length-$J$ progressions have that density, by counting interior sites in all $J$ positions. Each resulting $k$-AP occurs in $O_J(1)$ such progressions, since its step fixes the stride given the positions. This would force $e\gg N^2$, contradicting $ke\le HN$. Finally a nonzero absolute second difference of a wrap is less than $2N$, hence equals $P$ or $2P$. Those two ranges are disjoint and determine $P$ uniquely. This proves the simultaneous count.

**Boundary check.** For $N=7$, $P=6$, $k=3$, the target $(0,3,6)$ reuses residue zero. This breaks the source-word argument if the order condition is simply removed. A high modular count is compatible with a small ordinary count. Summing (25) as though these were ordinary edges would invalidate the proof.

#### I.2 · A complementary test at primes above the length

For a prime $p\ge N$ with $p>k$, let $w_p(B)$ count **all** wraps, with the same word convention. This differs from the signed row cost in C2. Put $M=p(p-1)$, $Q=N(p-1)$, $K=2e_k([N])$ and assume $N\ge k$. Apply each invertible affine map modulo $p$ and keep representatives below $N$. The images have total size $Qm$. Their total ordinary edge count is $K(e+w_p(B))$, since the first two sites fix a unique map to each oriented target progression. Deleting one point per edge proves for **every** $B$

$$
 Qm\le Mr+K(e+w_p(B)).
$$

For a maximizer at $t$, first delete $S\subseteq B$, $|S|=s$. Comparing all the mapped scores to $C_t(N)$ gives

$$
 tQs+K w_p(B\setminus S)\ge (M-K)e-t(M-Q)m+K(e-e_k(B\setminus S)).
$$

If $e>0$ and $p\le N(1+e/(8tm))$, the right side is at least $3Me/8$. Indeed $2K\le M$ by counting the first three sites of each progression and $t(M-Q)m\le Me/8$. Saturate as in I.1 with cap $\lceil tQ/K\rceil$. Any maximal collection has $8Kkf\ge3Me$. Across these primes the words are distinct by the same second-difference test. At the first contact in E the allowed relative width is at least

$$
 \frac{(k-1)\delta}{8k(1+2\delta)(1+\log H)(1+\log(1+\log H))^2}
$$

by the stated lower bound on $e/(tr)$ and $m\le k(1+2\delta)r/(k-1)$. I.1 avoids that price selection entirely.

#### I.3 · A counterexample to uniform improvement by an affine map

For $k=3$, $N=1000L$ and all sufficiently large $L$, there are sets $B$ of size $.003r\le m\le .018r$, $r=r_3(N)$, whose only progressions are $s=m/3$ disjoint consecutive triples. For **every** odd $P$ from $N$ to $N+L$, apply any affine permutation modulo $P$ and take least nonnegative representatives. After **any** $D$ deletions, including all points clipped outside $[N]$, the remaining image $B'$ satisfies

$$
 e_3(B')+8D\ge s-O((N/r)^2). \tag{27}
$$

Thus at $t\ge8$ the score gain is at most $O((N/r)^2/t)=o(r/t)$. These examples also pass the packing lower bound in I.2 at $t=H$ for large $N$. They rule out a uniform gain comparable to $s/t$ for disjoint triples at this size. Their size is below $r$, so they do **not** refute A1 or settle how optimizers behave.

**Construction.** Take a prime $2N<\ell<4N$ and put $\theta=r/\ell$. Even $r\gg N^{3/4}$ suffices here. To see this, take eight base-$2u$ digits less than $u=\lfloor N^{1/8}/2\rfloor$ and keep a most frequent squared norm. There are $O(u^2)$ norms and no carries in the midpoint equation. Strict convexity forces equal points in a progression on a sphere. In particular $L\theta^2\gg\sqrt N$ and $\theta^{-2}=o(r)$.

For each $i\in\{0,1,3,4\}$ independently apply a uniform invertible affine map modulo $\ell$ to a maximum free set of $[N]$. Retain the labels $u\in[-L,L]$ whose residues are in the image, forming $A_i$. These are free because $\ell>2N$ prevents false modular triples in the seed. For each $u\in A_i$ put the three sites

$$
 X_i(u)=c_i+5u+\{0,1,2\},\qquad c_i=100L(2i+1)
$$

in $B$. Call this triple a slot. The four blocks lie in $[N]$. In an ordinary progression a nonzero block second difference would have magnitude at least $200L$, exceeding the error $20L+4$. The indices themselves are free, so all three sites lie in one block. The low digits have second difference at most four in absolute value, forcing the labels to form a progression or coincide. Only one slot is possible.

**Two possible replacement triples.** Use the following assignments $(i,j,h,\sigma)$ of source, partner, center and sign, with $h$ now a block index.

$$
 (0,1,3,-1),\quad (1,4,0,+1),\quad (4,3,1,+1),\quad (3,0,4,-1).
$$

Each block occurs once in each role and $c_i+c_j-2c_h=\sigma N$. For $\Delta=P-N$, choose $0\le a\le2$, $0\le b\le1$ with $a-2b\equiv\sigma\Delta\bmod 5$ and put $d=(\sigma\Delta-a+2b)/5$. All five residues occur and $|d|\le(L+2)/5$. For $u\in A_i$, use witnesses $v\in A_j$, $z\in A_h$ with $|v|\le\lfloor3L/4\rfloor$ and $u+v-2z=d$. Put $x=c_i+5u$, $y=x+2$, $V=c_j+5v+a$, $Z=c_h+5z+b$. Then

$$
 x+V-2Z=y+V-2(Z+1)=\sigma P.
$$

After mapping, a modular midpoint of two endpoints in $[P]$ is their ordinary midpoint exactly when the endpoints have the same parity. The discrepancy can only be zero or $\pm P$, and $P$ is odd. If an intact source loses its original midpoint equality, its two endpoint images have opposite parity. One matches the parity of the image of $V$, giving an ordinary triple if the partner and center slots survive. Each such new triple identifies its witness. Its ordinary center is unique, the unordered endpoint block pair identifies the assignment, and the inverse images determine all three labels. It differs from every surviving original triple.

**Choosing the four sets simultaneously.** Each label is present with probability $\theta$. Two distinct labels in one block have joint probability $r(r-1)/(\ell(\ell-1))\le\theta^2$ by uniformity on ordered pairs. Hence with probability tending to one all four sizes lie between $L\theta$ and $3L\theta$ by the variance bound for sums. This gives the claimed size range.

For each assignment, fix one role and count possible pairs in the other two sets for each integer target $\tau$ in the box. The equations are $v-2z=\tau$, $u-2z=\tau$, $u+v=\tau$, respectively. Impose the same bounds on the two varying labels without testing membership of the fixed label. At fixed $\tau$ the candidate pairs form a matching. Distinct pair indicators have nonpositive covariance by independence across blocks and the preceding two-label estimate. The count $n_\tau$ has mean $\mu_\tau$ equal to the number of candidate pairs times $\theta^2$ and variance at most $\mu_\tau$. Sum over the four assignments, three roles and all attainable targets. Each box pair contributes once per role and there are $O(L)$ targets per role. Thus with $a_\tau=\lceil|n_\tau-\mu_\tau|\rceil$ the expected total $E=\sum a_\tau^2$ is $O(L^2\theta^2+L)$. Markov's inequality and the size bounds fix one choice with $E=O(L^2\theta^2)$. For each $P$ the targets $d-u,d-v,d+2z$ are injective separately in their fixed labels. The same $E$ works for every $P$ without summing over moduli.

Put $b_0=\lfloor L\theta^2/2\rfloor$. For any source, each allowed $v$ of the required parity gives $|z|\le L$ since $L+3L/4+(L+2)/5<2L$ eventually. There are at least $3L/4-2$ such choices. For a fixed partner there are at most $L+1$ choices of $u$ by parity, and for a fixed center at most $3L/2+1$ choices of $v$. Consequently the source mean is at least $5b_0/4$ and the other means are at most $(K-1/4)b_0$ for $K=3,4$ respectively, for large $L$. Using $4b_0 a_\tau\le b_0^2+4a_\tau^2$ gives

$$
 b_0^2\le b_0 n_\tau+a_\tau^2\quad\text{at a source},\qquad
 b_0 n_\tau\le Kb_0^2+a_\tau^2\quad\text{in the other roles}.
$$

**Charging deletions.** At most $D$ slots are touched. Among untouched slots let $I$ keep their midpoint and $J$ lose it. Sum the source bound over $J$. Witnesses meeting touched partners or centers cost at most $(3+4)b_0^2D$ plus their squared errors, since each block occurs once per role. All others yield distinct new triples, say $F$ of them. Thus

$$
 b_0^2 J\le b_0F+7b_0^2D+E,\qquad
 s\le D+I+J,\qquad I+F\le e_3(B').
$$

Since $b_0\ge1$ and $E/b_0^2=O(\theta^{-2})$, this proves (27).

Before mapping, use **all** untouched sources and keep the first wrap of each witness. The same injectivity and charges give $b_0^2s\le b_0 w_P+8b_0^2D+E$, where $w_P$ counts wraps avoiding the deleted sites. Delete the saturated sites of any maximal packing of cap $d'\le8b_0$. From $d'D+w_P\le3f$ we obtain $24f\ge d'(s-E/b_0^2)$. At $t=H$, the prime band in I.2 lies here since $e/(8Hm)=1/(24H)$. Its cap is of order $H=o(b_0)$, so this packing has size $\gg Hs$, more than the required $3Ms/(24K)=O(s)$. This comparison concerns I.2 only. The shorter periods in I.1 use a different operation that can duplicate sites.

**Status before J.** Further changes of affine order that use only disjointness and scale would encounter (27). The next question is whether the simultaneous families in (25), together with $m-e/H\ge(1+\delta)r$ and the optimizer's insertion and deletion constraints, force more **ordinary** progressions than the score permits. A bound using only one period or only a total number of wraps leaves this implication open.

### J. What (25) implies about ordinary progressions

**22 December 2026, second investigation.** There is a lower bound (29) at the original length and price. It needs an upper estimate for a specific deletion cost to prove A1. For triples the exact version of that upper estimate fails on almost all periods, including at a free maximizer. A separate comparison with the free maximum can improve a finite bound. J.4–J.5 show why the size excess and the modular tests alone are insufficient. No assumption on the variation of $r_k$ with length is made.

#### J.1 · Charge a pair only when it belongs to an ordinary progression

Fix $N,k$ and the allowed periods of I.1. Put $U_P=N-P$, $r=r_k(N)$, $C=C_H(N)$ and $R=HC$. Take one optimizer $B$ of size $m$ with $e=e_k(B)$, so $R=Hm-e$. Say a wrap is **supported** if two of its sites belong to a common ordinary $k$-AP anywhere in the original $B$. Call the other wraps **clean**. Keep this test fixed when deleting sites. Define

$$
 D_P=\min_{T\subseteq B\text{ injective modulo }P}
 \left[H(m-|T|)+\#\{\text{clean active wraps in }T\}\right].
$$

Choose a minimizing $T$ for each $P$ and write $b_P$ for the supported active wraps left in it. Applying the translated lifts of I.1 to $T$ gives

$$
 R U_P\le N(D_P+b_P),\qquad
 \sum_P b_P\le L_k m e,\quad L_3=9,\quad
 L_k=3k^4\binom{k}{2}\quad(k>3). \tag{28}
$$

For the second inequality, first fix any forbidden pair $x,y$. For triples choose the third site and the midpoint role. A nonzero second difference determines the period by I.1, giving at most $3m$ words over all periods. In general, assign $x,y$ to positions $i,j$. In a wrap some other position $l$ with value $z$ has

$$
 0\ne (j-i)(z-x)-(l-i)(y-x)\equiv0\pmod P.
$$

Its absolute value is at most $2(k-1)N$, giving at most $3(k-1)$ possible positive quotients by $P$ and hence that many periods. The assigned pair determines the word modulo each period since $j-i$ is a unit. The chosen $T$ fixes the representatives. Counting the three positions and $z$ gives at most $3k^4m$ choices. Sum over at most $\binom k2 e$ pairs. This proof works for any one collision resolution per period and for all wraps, even inactive ones.

For any nonempty selection of periods let $U=\sum U_P$ and take all sums in (29) over that selection. Rearranging (28) gives the ordinary count

$$
 \boxed{\displaystyle e\ge
 \frac{HmU-N\sum D_P}{U+N L_k m}.} \tag{29}
$$

Always retain $e\ge m-r$ as well. If $B$ has score shortfall $g/H$ with $Hm+g=R+e$, add $gU-Ng\cdot\#\{P\}$ to the numerator. Indeed the comparison for each $P$ becomes $RU_P\le N(D_P+b_P+g)$. Half sampling gives $4Hm\le8R+e$, so $3Hm\le7R+g$ and $3e\le4R+4g$.

**What would suffice.** At each alleged failure it would suffice to find one such $B$ with $g=o(R)$ and a collection of periods of size $\omega(m)$ such that

$$
 N\sum D_P\le(1+o(1))Hr U.
$$

Indeed $U\ge N\cdot\#\{P\}/8$ and the supported contribution divided by $U$ is $O_k(me/\#\{P\})=o(R)$. This would give $C\le(1+o(1))r$. J.2 explains the obstruction to this strategy.

**What survives excluding pairs.** Given a graph of $G$ forbidden pairs on $B$, resolve collisions and take any maximal degree-$H$ packing using only active wraps avoiding those pairs. If it has $f$ members, the saturated sites and remaining allowed wraps cost at most $kf$ as in I.1. With $16c_P\le C$ this gives $R\le16(kf+b_P)$, now counting the forbidden wraps. Since their sum is $O_k(mG)$, at most $O_k(G/(\epsilon H))$ such periods have $16kf<(1-\epsilon)R$, using $Hm\le2R$. In particular the ordinary pairs cost only $O_k(m/\epsilon)$ exceptional periods. Since $m=o(N)$, almost the full strength of (25) survives excluding every one of them.

For triples this also allows excluding pairs close to one another in the ordinary graph, even with a growing cutoff. Join sites on a common ordinary triple. The degree is at most $2H$. Greedy coloring gives $m\le(2H+1)r$. By the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353), $r/N\le\exp(-c(\log N)^{1/9})$ eventually. Even for distance $\lfloor(\log N)^{1/10}\rfloor$, the number of nearby pairs is at most $m(2H+1)^{1+\lfloor(\log N)^{1/10}\rfloor}=o(N)$. Thus a proof cannot assume the members of an arbitrary packing have short paths to one another within each word in the ordinary graph.

#### J.2 · Unit multipliers rule out the exact low-cost test for triples

Let $D_P^+$ count **all** clean wraps in its minimum. For $k=3$ every modular word is active, so $D_P^+=D_P$. For any exact optimizer, at most $14L_km$ allowed periods can have

$$
 ND_P^+\le HmU_P. \tag{30}
$$

For triples this is **at most $126m$ periods**. The bound applies even if the optimizer is free. In particular the exact upper test $ND_P\le Hr U_P$ cannot work at $\omega(m)$ periods for triples. The approximate test in J.1 would already require $m\le(1+o(1))r$ for exact optimizers of triples, by summing the stronger inequality below.

**Proof.** Precede the translated lift by a uniform unit multiplier modulo $P$. A modular word of step of additive order $q>1$ has $q\mid P$, $q$ odd, $q\ge k$. Its transformed step divided by $P$ is uniform on $a/q$ for the units $a$ modulo $q$. Reduction of units modulo a divisor is onto by the prime-power decomposition, with equal fibers. Summing both orientations and averaging translations gives at most

$$
 \lambda(q)=\frac{2}{\varphi(q)}
 \sum_{\substack{1\le a<q\\(a,q)=1}}\left(\frac43-\frac{2a}{q}\right)_+
 \le\frac{14}{15}
$$

ordinary images per word, using $N/P\le4/3$ and $k-1\ge2$.

Here is the constant calculation. Summing the linear terms through $\lfloor2u/3\rfloor$ without the unit restriction gives $4u/9-2/3+2{\bf1}_{3\nmid u}/(9u)$. Möbius inversion yields

$$
 \lambda(q)=\frac89+\frac4{9\varphi(q)}
 \sum_{\substack{u\mid q\\3\nmid u}}\frac{\mu(q/u)}u.
$$

Write $q=3^a v$, $3\nmid v$. The sum divided by $\varphi(q)$ vanishes if $a\ge2$. Otherwise it is
$(-1)^{a+\omega(v)}2^{-a}\prod_{\ell^j\parallel v}\ell^{1-2j}$, where $\omega$ counts distinct primes. A positive term when $a=1$ has magnitude at most $1/10$, and when $a=0$ at most $1/35$. Equality in the first bound occurs at $q=15$, attained for triples with $N/P=4/3$.

For a minimizer of $D_P^+$ let $w$ be its clean word count and $b_P$ its supported word count. The expected lifted size is $N|T|/P$, and the expected ordinary count is at most $14(e+w+b_P)/15$. Comparing the score with $C$ gives

$$
 15HmU_P+Pe+Nw\le15ND_P^+ +14P b_P. \tag{31}
$$

Here $15N-14P\ge N$ was used. If (30) holds and $e>0$, then $e\le14b_P$, proving the bound by (28). For $e=0$ one has $b_P=0$, so (30) forces $w=0$ and $N(m-|T|)=mU_P$. Thus $N\mid mP$, giving at most $\gcd(m,N)\le m$ choices in the band. Finally the sum of $14P b_P$ over any collection is $O_k(Nme)$, negligible against $HmU$ for $\omega(m)$ periods since $ke\le Hm$.

**Boundary of the proof.** For $k=4,N=13,P=11$ the inactive word $(0,5,10,4)$ becomes $(0,1,2,3)$ under multiplication by 9. The active-only cost for $k>3$ cannot be substituted in (31) on this reasoning.

**Finite optimizer check.** At $N=20,k=3$ replace $H$ by $t=3$. The free maximum is 9 and the optimal score is $28/3$. Each row has ten sites and two ordinary triples. The rank thresholds $tr U_P/N$ are $6.75$ and $4.05$.

| Optimizer | $D_{15}$ | $D_{17}$ |
|---|---:|---:|
| $\{0,1,2,5,6,11,13,14,18,19\}$ | 12 | 10 |
| $\{0,1,3,4,9,10,12,13,18,19\}$ | 6 | 9 |

The first set has no collision at 15, while the second has two. These are exact minima over all injective retained subsets. Price 3 tests the argument at finite scale only.

#### J.3 · Spend the excess once per original progression

Here is a second conversion using the exact free maximum. Use any period from I.1, any resolution of collisions, any affine permutation modulo that period and any subset $Y$ of the lifted image. Each target point has a source label. Require that every ordinary target progression in $Y$ comes from an ordinary progression in $B$ in the given order up to reversal. Subsets of the original $B$ are also allowed. Write $a_{Y,F}$ for the number of target progressions charged to original progression $F$, counting multiplicities. The target residues are distinct within each edge by I.1. Removing a point per target edge gives $(|Y|-r)_+\le\sum_F a_{Y,F}$.

For nonnegative weights $\alpha_Y$ with $\sum_Y\alpha_Y a_{Y,F}\le1$ for each $F$,

$$
 e\ \ge\ \sum_Y\alpha_Y(|Y|-r)_+. \tag{32}
$$

This follows by summation. A right side of $H(m-r)-o(Hr)$ would prove A1. Conversely, if a collection $\mathcal F$ of original edges already satisfies $\sum_{F\in\mathcal F}a_{Y,F}\ge(|Y|-r)_+$ for every allowed $Y$, no such weighted combination can exceed $|\mathcal F|$. This upper bound on the method says nothing by itself about how many other edges actually occur.

**A genuine finite improvement.** At $N=8,k=3,t=4$, $B=\{0,1,2,3,5,6,7\}$ maximizes the score, with $r=4$ and six triples. Using only subsets of $B$, the optimum of (32) is five. Each of the five triples other than $(1,3,5)$ can be isolated as the only edge of a five-site subset, and those five edges suffice for every subset inequality by enumeration. Resolve $0,7$ in favor of 0 modulo 7 and translate by 2. In $Y=\{0,2,3,5,7\}$ the only triple $(3,5,7)$ has source $(1,3,5)$. This supplies the sixth unit. The repeated source label at target sites 0 and 7 is allowed.

At $N=6,k=3,t=3$, $B=\{0,1,2,4,5\}$ also maximizes the score, $r=4$, and $e=2$. Even with every admissible affine lift, (32) gives exactly one. Enumeration of both choices at $0,5$ modulo 5 and all twenty affine maps leaves two qualifying lifted subsets of size above four, both charging $(0,1,2)$. That one edge pays every claim including the original subset. Both examples have a collision and illustrate (32) separately from the small-collision hypothesis of (25).

#### J.4 · Actual sets above the free maximum that defeat both estimates

For fixed $k\ge3$ and $0<\eta<1$, there are sets $B\subseteq[N]$ for all sufficiently large $N$ with

$$
 m=(1+\eta+o(1))r,\qquad
 D_P\ge(4/3-o(1))HmU_P/N\quad\text{for every allowed }P,
 \qquad \sup_{\alpha}\sum_Y\alpha_Y(|Y|-r)_+=O_k(m\log N). \tag{33}
$$

In particular (25) with $m$ in place of $C$ holds even for maximal packings restricted to clean active wraps when $c_P\le m/16$. Yet (29) has a nonpositive numerator here and (32) gives $o(Hr)$. **These sets have $e/(Hm)\to\infty$.** They show that a size surplus and the modular tests do not suffice for these two conversions. They are far from maximizing the true score.

**Blocks.** Use consecutive blocks of length $l=\lceil\log N\rceil$, truncating at the boundary of each quarter and at the interval ends. Select each block independently with probability $p$ in the first and last quarters and $p/2$ elsewhere. Take all its sites. Set $p=4(1+\eta)r/(3N)$. More generally the construction works whenever $p=o(1)$ and $p=N^{-o(1)}$, with $m=(3/4+o(1))pN$. The required rank estimates follow from Szemerédi's theorem and the sphere argument of I.3 using $j=\lfloor\sqrt{\log N}\rfloor$ digits less than $u=\lfloor N^{1/j}/2\rfloor$. One norm class has at least $u^j/(ju^2+1)=N^{1-o(1)}$ points.

For (32) use as $\mathcal F$ just the progressions within individual selected blocks. They number $O_k(lm)$. Remove a point per image edge charged to $\mathcal F$. Split the target interval into three consecutive parts of length at most $\lceil N/3\rceil$. In each part each label occurs at most once. Any original progression in one block represented there would have every target second difference divisible by $P$ and of magnitude below $P$, so would already have been removed. Thus each block contributes at most $3r_k(l)$ remaining sites. Together these give at most $3(m/l+O(1))r_k(l)=o(m)<r$ in the stated regime. The same argument covers the untransformed set. This proves the asserted upper bound on (32).

**A fixed pattern with two colors.** Given small $\epsilon>0$, take an arbitrarily large $J$ with $r_k(\lceil(1+\epsilon)J\rceil)\le(1+2\epsilon)r_k(J)$. Otherwise iteration would grow faster than the length, since the rounded length increases by a factor at most $1+3\epsilon/2$ eventually. This selects a fixed auxiliary pattern, with no regularity assumption at $N$. Let $A$ be maximum free in $[J]$. Some shift from 1 through $\lfloor\epsilon J\rfloor$ has intersection at most $|A|^2/\lfloor\epsilon J\rfloor=o(|A|)$ by counting pairs. Take $A$ in color 0 and the new part of that translate in color 1. Write $I$ for the union of indices, $s=|I|$, $M=\lceil(1+\epsilon)J\rceil$ and $\beta_i$ for the colors. Every progression in $I$ is mixed. A subset avoiding all mixed progressions therefore has at most $r_k(M)\le(1/2+O(\epsilon))s$ indices. For triples the eight indices with colors $00110011$ work with the exact fraction $1/2$.

**Realizations at a period.** Write $U=U_P$. Put the pattern at

$$
 x_i=a+id+\beta_iP,\qquad i\in I,
 \quad 4l<d\le\epsilon N/M,\qquad 0\le a,\quad a+(M-1)d<U,
$$

also using the complementary coloring. All sites lie in the end quarters, in distinct blocks. Every index progression becomes an active wrap, since a nonconstant binary word of length $k\ge3$ cannot be arithmetic. For $\epsilon$ sufficiently small the displacement of the low coordinates is below $P/4$.

Discard a realization if **any two** of its sites are together on an ordinary progression in $B$. Conditional on all its blocks being selected, this costs probability $O_{I,k}(p)$. Indeed a pair fixes only $O_k(1)$ possible completions. Each completion needs at least one block outside the pattern. Otherwise replace each site of the completed progression by its pattern representative in the same block. Each new second difference is bounded in magnitude by $4l$. Since $2Md+4l<P$, the color second difference must vanish, and since $d>4l$ so must the index second difference. This gives a monochromatic index progression, nonconstant because the given pair is distinct. This is impossible. The strict separation matters. At block length 4 and step 4 the eight-index example with $a=0,P=1001$ has sites 1025 and 1029 whose midpoint 1027 lies in an already occupied block.

Let $D$ be the number of allowed steps. For fixed pattern, $D\gg_\epsilon N$ with the constant also depending on $M$. Uniformly in $P$, the number of surviving realizations is at least $2D(U-O(\epsilon N))p^s-o(NDp^s)$ and the number at any one site is at most $(1+o(1))sDp^{s-1}$. For the latter bound, an index and step determine the start and only one coloring matches the given site. Count the other $s-1$ blocks without imposing the discard test.

**Justification of concentration.** These expectation bounds hold with the indicated slack simultaneously. For independent block variables, changing one block changes the total realization count by $O_{I,k}(Nl)$. This includes the discarded realizations, since for each step every possible completion coordinate has the start $a$ with coefficient one. At a fixed site, omit its own block from the test. Any other coordinate varies with a nonzero integer slope in the step, so one block affects $O_I(l)$ terms. There are $O(N/l)$ independent blocks. The bounded differences inequality with deviations $N^{2-1/10}$ and $N^{1-1/10}$ respectively gives exponentially small tails, enough for all polynomially many choices. These deviations are negligible since $p=N^{-o(1)}$ and the pattern is fixed. The same argument gives the size estimate and at least $c_k Np^{k-1}$ ordinary endpoint completions at **every** site using the other $k-1$ sites in $B$. For this last claim, use steps greater than $l$ toward the longer side of the interval. There are $\gg_k N$ choices, each using distinct blocks. This proves the large ordinary count in (33).

For any retained set $T$ of J.1 let $w$ count its clean active wraps. Each of these occurs in at most $2s^2$ realizations, since two assigned indices and their sites recover the step and start, with at most two colorings. All but $2s^2w$ realizations therefore lose at least $(1/2-O(\epsilon))s$ sites. Divide by the maximum load of a deleted site. As $H=o(Dp^{s-1})$, this gives

$$
 m-|T|+w/H\ \ge\ (1-O(\epsilon))pU-o(pN).
$$

The constants in the relative $O(\epsilon)$ are absolute since $U\ge N/8$. First fix the pattern, then let $N$ grow. A diagonal choice as $\epsilon\downarrow0$ gives (33) simultaneously. Saturating a maximal clean packing gives $D_P\le Hc_P+kf_P$, proving the assertion about (25).

**A further check on the example.** Precede the translation in I.1 by any unit multiplier. For any subset $Y$ of the lift let $w(Y)$ count target progressions with wrap sources. Then $|Y|-w(Y)/H\le m+o(m)$ uniformly for these examples. This compares with the size $m$. The actual initial score is much lower.

To verify this, write $z(x)=(ax+c)\bmod P$ in $[P]$. For source residues $x<U$ the possible original sites are $x,x+P$. The target copies have the form $z(x)+jP$ for $j=0,1$ on the domains $I_0=[U]$ and $I_1=\{x<U:z(x)<U\}$. For each domain repeat the preceding pattern count using steps $d$ as before with least absolute residue of $ad$ at most $\epsilon N/M$. There are still $\gg_{\epsilon,M} N$ such steps. Divide $[P]$ into $O(M/\epsilon)$ intervals of that width and count pairs among the residues $ai\bmod P$ for $0\le i\le\lfloor\epsilon N/M\rfloor$ falling in a common interval. Cauchy–Schwarz gives quadratically many pairs, each difference occurs at most linearly often, and dropping $d\le4l$ costs $o(N)$ differences.

For each step there are at least $|I_j|-O(\epsilon N)$ starts. Exclude starts near the ends of $[U]$ and those whose target residues are near the ends of the target range, using that $z$ is a permutation. The target pattern is then an ordinary affine copy of the indices. Each surviving mixed progression contributes to $w(Y)$ on that sheet. The same concentration estimates apply since the start restrictions are deterministic and there are polynomially many maps. Before deletions there are $2p|I_j|+o(pN)$ available labels, counting both original choices. The incidence bound, now with $U$ replaced by $|I_j|$ and additive error $O(\epsilon pN)+o(pN)$, leaves at most $p|I_j|+w_j/H+o(pN)$ selected target sites, with $w_0+w_1\le w(Y)$.

Residues outside $[U]$ initially supply $m-2pU+o(pN)$ sites. At most $p(U-|I_1|)+o(pN)$ extra copies arise there by concentration and the upper bound $p$ on selection probability. Adding the two sheet bounds proves the claim. Here and in (33) the diagonal choice can enforce all these estimates together.

#### J.5 · A comparison problem with an exact optimizer

This example identifies an assumption that a continuation must use. It **changes the edge family** and is neither a counterexample to A1 nor an example of an exceptional length for the original rank.

Fix $0<\eta<1/(k-1)$. Use the blocks in J.4 with $p=(C_H(N)/N)^{1/(2(k-1))}$, where $C_H$ still refers to the full interval problem. By I.1 and the sphere bound this tends to zero as $N^{-o(1)}$. Now $Np^{k-1}=\sqrt{NC_H}\gg C_H$ with ratio tending to infinity. Independently mark each selected block with probability $\beta=k\eta/(1+\eta)$. In each marked block take consecutive disjoint $k$-tuples. Together they form a matching of size $s=(\beta/k+o(1))m$. Keep **only** this matching among the internal progressions of $B$. Keep every progression meeting $[N]\setminus B$. Write $\widetilde r,\widetilde C_t$ for this edited problem.

Let $K$ be all sites in selected unmarked blocks. As in J.4, every exterior site completes $\gg_{k,\eta} Np^{k-1}$ original progressions with all other sites in $K$, since each required block has probability at least $(1-\beta)p/2$. These progressions are retained. For any $1\le t\le H$ compare $B$ with an arbitrary set $Y$, writing $X=Y\setminus B$ and $d=|K\setminus Y|$. In passing to $Y\cap B$, each lost matching edge saves at most one score unit and uses a distinct deletion outside $K$. The score loss is at least $d$.

- If $d\ge C_H(N)$, the exterior set $X$ alone scores at most $C_H(N)$ and crossing edges only lower the total.
- If $d<C_H(N)$, at most $\binom k2 d$ of the displayed completions per exterior point are lost, by the bound on the number of progressions through a pair. More than $H$ remain per point. They have exactly one exterior point, so the insertions cannot raise the score.

Thus $B$ is globally optimal at every such price. At price one, deleting a point per edge identifies the optimal score with the free maximum. Consequently

$$
 \widetilde r=m-s,\qquad \widetilde C_t=m-s/t,\qquad
 \widetilde C_H/\widetilde r\longrightarrow 1+\eta .
$$

These same sets meet the strong cut bound in J.4 using **all original ordinary pairs** to define support. Restricting support to the matching can only increase the clean count. Thus the numeric packing and cut requirements survive, as do the score comparisons in the edited problem. A target edge in a new arrangement may have an ordinary preimage that the edited problem left out. That breaks precisely the use of the complete progression family when transferring counts. As a finite check, in $[8]$ take $B=[8]\setminus\{2\}$ and retain just $(5,6,7)$ internally. The edited rank is 6, the true rank is 4, and $B$ is optimal at prices 1 through 5 but fails at 6.

**Where to stop.** Packings reaching nearly the bound in (25) can avoid all ordinary pairs. For triples, trying to upper-bound the cost in (30) repeats a comparison that forces the opposite inequality. Size excess alone does not guarantee enough independent rank claims in (32). The missing step must use the fact that *every* geometric progression within the actual low-degree optimizer counts. One concrete test for a new argument is whether it forces many ordinary progressions among the sites which the edited example leaves uncharged, with multiplicities controlled at the $H(m-r)$ scale. No such inference is proved here. Section K tests that requirement directly.

### K. Reconstructing ordinary completions from free subsets

**What survives the test.** Every genuine optimizer has small, disjoint free subsets whose yes/no answers recover the number of ordinary completions at every site, up to truncation and a small error. To handle ties, a small price perturbation gives a deterministic description of a *near* optimizer at the original price. This gives another equivalent form of A1, (36). For triples, even the correct sample sizes and agreement on every arithmetic progression and every Fourier frequency allow a false prediction of $(2+o(1))r$. The check against actual ordinary completions matters. **A1 remains open.**

#### K.1 · A test at every site, including sites outside the set

Write $C=C_H(N)$, $r=r_k(N)$, $h=k-1$. Let $\mathcal F$ contain **all** increasing ordinary $k$-APs in $[N]$. Define

$$
 E(p)=\sum_{F\in\mathcal F}\prod_{i\in F}p_i,\qquad
 d_p(x)=\sum_{F\ni x}\prod_{i\in F\setminus\{x\}}p_i .
$$

For sets use their indicators as subscripts. Thus $d_B(x)$ ignores membership of $x$. A pair determines at most $J=\binom k2$ edges, by fixing its positions. For triples, a pair in a free sample votes at both reflected endpoints and at the integral midpoint whenever these sites lie in the interval. Count at most one vote per sample per site. Set

$$
 u=\lceil b^{1/24}\rceil,\quad \delta=u^{-1},\quad\beta=u^{-2},\quad
 \epsilon=u^{-16},\quad
 s=\frac1{\lceil(10^4 k^4 H/\epsilon)^{1/h}\rceil},\quad
 \lambda=Hs^h,\quad L=\left\lceil\frac{10^6 b}{\lambda\epsilon^2}\right\rceil.
$$

Here $\lambda\asymp_k\epsilon$, $L=O_k(b^3)$ and $Ls=O_k(b^{-1-2/(3h)})$. For disjoint free samples $S_1,\ldots,S_L$ put $U=\bigcup_j S_j$ and

$$
 q_x=\min\left(2,\frac{\#\{j:d_{S_j}(x)>0\}}{L\lambda}\right).
$$

The raw data for a site consist of one bit from each sample, recording whether adding that site would create an ordinary progression. No shorter period is involved.

**Sampling claim.** Suppose $B$ has $m\ge r/2$ sites and $d_B\le 2H$ on $B$. There are disjoint free $S_j\subset B$ such that simultaneously

$$
 \max_x |q_x-\min(2,d_B(x)/H)|\le\epsilon,\qquad
 \left|\sum_{S_j} f-s\sum_B f\right|\le O_k(\epsilon sm). \tag{34}
$$

The second estimate holds for every $j$ and every $f$ in any preassigned family of polynomial size with $|f|\le1$, which may depend on $B$. Include $1$, every ordinary progression indicator of any length, and every phase $e^{2\pi i\theta x}$. For phases a grid of mesh $N^{-3}$ suffices by the derivative bound $2\pi N$.

**Proof.** Independently at each point of $B$, give it color $j$ with probability $s$ each, otherwise leave it uncolored. In each color erase all sites of every monochromatic edge. For a fixed $x$ test any $d'=\min(2H,d_B(x))$ of its links $F\setminus\{x\}$. In one color the probability of a raw hit is between
$d's^h(1-2Hs^h-hJs)$ and $d's^h$. Indeed, conditional on one present link, disjoint others cost at most $2Hs^h$ by a union bound. At most $hJ$ intersect it and each needs another site. The probability a present tested link touches a monochromatic edge is at most
$d's^h(2hHs^h+h^2Js)$. An edge sharing one link site needs $h$ more sites. Those sharing two or more number at most $h^2J$ and still need at least one more site.

Raw hits and damage are each increasing events in a single color. For disjoint color groups increasing functions have nonpositive covariance. For one site subtract the values at the zero vector, after which the two increments have zero product. Independent sites preserve the property by conditioning on one block and applying it again to the conditional means on the other block. Decreasing functions work too. Hence the exponential moment of each count across colors is bounded by the product of the marginal moments, for either sign. Apply the Bernoulli Chernoff bound with deviation $L\lambda\epsilon/5$ to each count. The means are at most $2L\lambda$, so the union over $N$ sites costs $o(1)$. Subtract damage for the lower bound. For the upper bound use raw hits when $d_B(x)\le2H$ and clipping otherwise. The two relative losses above are each less than $\epsilon/10$ eventually. This proves the first estimate without any independence claim about the surviving votes.

Each selected site is erased conditionally with probability at most $2Hs^h$. Changing one color choice changes a fixed sample sum by at most $1+2kH$ because only incident edges can change status. Bounded differences at scale $\epsilon sm$ gives an exponent $\gg_k\epsilon^2s^2m/H^2=N^{1-o(1)}$ using J.4. This handles all the stated sums, taking real and imaginary parts separately.

At an exact optimizer deletion gives $d_B\le H$ inside and insertion gives $d_B\ge H$ outside. Equality really can occur on both sides. At test price 1 in $[8]$, $k=3$, the maximizer $\{0,1,3,4,6\}$ scores 4, with completion counts $(1,0,5,1,0,3,1,1)$. A membership rule based only on that count cannot recover this optimizer.

#### K.2 · A deterministic score and its error

Use only the samples to compute the following quantities. Let $\Pr(G\ge j)=(1-\beta)^j$ for nonnegative integers $j$ and $v=1+\epsilon\min(G,u^{16})$. Put $p_x=1$ on $U$ and $p_x=\Pr(v>q_x+\epsilon)$ elsewhere. Write $M=\sum p_x$. In lexicographic order give edge $F$ the largest possible mass $a_F$ up to $\prod_{x\in F}p_x$ subject to cumulative load at $x$ at most $2kHp_x$. Let $W=\sum a_F$. Zero out saturated sites of $p$ to obtain $z$ and write $Z=\sum z_x$. Every surviving edge received full mass. On the support of $z$, $d_z(x)\le2kH$. Charging the removed sites gives
$2kH(M-Z)\le k(W-E(z))$, hence

$$
 M-W/H+(M-Z)\le Z-E(z)/H\le C .
$$

The upper bound follows by independently including sites with probabilities $z_x$. Set

$$
 T=\sum_x p_x(1-q_x/k),\qquad
 D=M-Z+\frac1k\sum_x z_x|q_x-d_z(x)/H|.
$$

The first term in $D$ charges discarded mass. The second charges disagreement between the votes and the true incidence counts on what remains.

**Claim.** Always $T-D\le Z-E(z)/H$ by $\sum z_xd_z(x)=kE(z)$. Some disjoint free samples simultaneously give

$$
 M\asymp_k C,\quad D=O_k(\delta C),\quad
 Z-E(z)/H\ge C-O_k(\delta C),\quad
 \left|\sum_{S_j} f-s\sum_x p_x f(x)\right|=O_k(\delta sM). \tag{35}
$$

The functions here include all the tests in (34) specified independently of $B$. They include in particular the size test. Thus $\max(T-D)=C+o(r)$, even restricting to $sM/2\le |S_j|\le 2sM$. To see that $\delta C=o(r)$, take $Q=\lceil 2H\log N\rceil$, $n=\lfloor N/Q\rfloor$. B1 gives $C\le(1+o(1))(N/n)r_k(n)$. The product in base $2n$ gives $r\ge r_k(n)r_k(\lfloor Q/2\rfloor)$ by checking consecutive second differences. The sphere estimate in J.4 yields $C/r\le\exp(O_k(\sqrt{\log b}))=b^{o(1)}$.

Consequently an equivalent remaining assertion for A1 is

$$
 T\le r+o(r)\quad\text{for all sequences of disjoint free samples satisfying the last estimate of (35) and }D=o(M),\ M>0. \tag{36}
$$

Here take just the size, progression and phase tests. If A1 holds, $T\ge(1-2/k)M$ and $T\le C+D$ first give $M=O_k(r)$ and then the bound. Conversely (35) gives $T=C+o(r)$ on a qualifying sequence. This reduction uses the complete edge family to evaluate $D$. It gives no improvement to the running time in A3.

#### K.3 · Why one description works at the original price

**Resolve ties first.** Give the sites independent copies $v_x$ of $v$. Maximize $\sum_B v_x-e_k(B)/H$, breaking ties by a fixed ordering of sets. This is an exact optimizer of the perturbed objective only. It has $m\ge C/2\ge r/2$, with $d_B(x)/H\le v_x$ inside and $\ge v_x$ outside. Also $ke_k(B)\le 2Hm$ gives $m\le kC_{2H}/(k-1)\le3C$ by thinning with probability $2^{-1/h}$.

With probability tending to one, $\sum_B(v_x-1)=O(\delta C)$. Indeed the expected number of sites anywhere with $v_x>1+\delta$ is at most $N\exp(-u^{13})=o(\delta r)$ by J.4. Also with probability tending to one, only $O(\delta C)$ chosen sites have $v_x-d_B(x)/H\le2\epsilon$. Fix the other prices. The best value with $x$ is $A+v_x$ and the best without it is a constant $B_0$. When chosen, the winning gap is at most $v_x-d_B(x)/H$ by deleting $x$. A small gap therefore restricts the price to an interval of length $2\epsilon$ starting at $B_0-A$. Each of the at most three winning uncapped bins there has mass at most $\beta$ times the conditional probability of selection, since every higher price wins. The final bin adds at most $\exp(-u^{14})$. Sum over sites and use Markov's inequality and $\beta=o(\delta)$.

Choose (34) for this optimizer. For these actual prices define
$Y=U\cup\{x:v_x>q_x+\epsilon\}$. The clipped estimate gives $Y\subseteq B$ because prices never exceed 2. Every omitted interior site has the small gap just bounded. Thus
$|B\setminus Y|=O(\delta C)$ and $|Y|-e_k(Y)/H\ge C-O(\delta C)$.

**Avoid selection bias.** The samples depend on the prices. Instead prove the following estimates simultaneously for every possible ordered sample list with $|U|\le6LsC$, which includes the list above. Their number has logarithm at most
$O(LsC\log(eN/(sC)))=o(\delta^2 C)$ by J.4 and the size of $Ls$. For a *fixed* list, $Y$ has independent indicators of means $p_x$, including the forced ones. Chernoff excludes $|Y|\le3C$ with $M>6C$ simultaneously. For $M\le6C$, all prescribed polynomially many sums with bounded coefficients, even coefficients determined by that fixed list, differ from their means by $O_k(\delta C)$ by Bernstein's inequality and the same union bound.

We also need lower tails for $X=\sum_F w_F 1_{F\subseteq Y}$ with deterministic $0\le w_F\le k$, $\mu=\mathbb E X=O_k(HC)$ and $\sum_{F\ni x} w_F\prod_{i\in F}p_i=O_k(Hp_x)$. Write $X_F$ for its summands and $X_{\sim F}$ for the sum over edges meeting $F$, including $F$. Then

$$
 \Delta=\sum_F\mathbb E[X_F X_{\sim F}]=O_k(H\mu).
$$

Indeed, conditional on $F$ present, edges sharing just one point cost $O_k(H)$ by dividing its load by its positive probability. Edges sharing two or more cost $O_k(1)$ by the pair bound. Ignore zero summands. For completeness, split $X=X_{\sim F}+X_{\rm far}$. For $t\ge0$ use $e^{-tX_{\sim F}}\ge1-tX_{\sim F}$. The far part is independent of $X_F$. The increasing variable $X_F X_{\sim F}$ and decreasing $e^{-t X_{\rm far}}$ have nonpositive covariance by conditioning successively on independent bits. This gives

$$
 \mathbb E[X_F e^{-tX}]\ge
 (\mathbb E X_F-t\mathbb E[X_F X_{\sim F}])\mathbb E e^{-tX}.
$$

When the coefficient is negative the inequality is trivial, otherwise use $X_{\rm far}\le X$. Sum, integrate the logarithmic derivative and apply Markov to get $\Pr(X<\mu-a)\le\exp(-a^2/(2\Delta))$ for $a>0$, with the zero case immediate. At $a=\delta HC$ this permits the same simultaneous choice for polynomially many systems per list.

**Transfer the score, then the local counts.** First take weights $a_F/\prod_{i\in F}p_i$ with zero for a zero denominator. Then $e_k(Y)\ge W-O_k(\delta HC)$, so $M-W/H\ge C-O_k(\delta C)$. The trimming inequality gives both $M-Z=O_k(\delta C)$ and the near-optimal score in (35). Size concentration gives $M=m+O_k(\delta C)$, and (34), the small omission count and concentration give the last assertion of (35).

Now take the deterministic set $I=\{x:z_x>0,\ d_z(x)>Hq_x\}$. Give edges supported by $z$ weight $|F\cap I|$ and the others zero. The load condition follows from the degree cap after trimming. The mean is $\sum_I z_xd_z(x)$. The realized count is at most $\sum_{Y\cap I}d_B(x)$ since $Y\subseteq B$. By (34) this is at most $H\sum_{Y\cap I}(q_x+\epsilon)$. Concentration of the latter bounded coefficients shows
$\sum_I z_x(d_z(x)/H-q_x)=O_k(\delta C)$.
Finally $\sum z_xq_x=\sum_B q_x+O_k(\delta C)=k e_k(B)/H+O_k(\delta C)$. Both $B$ and $z$ score within $O_k(\delta C)$ of $C$ with masses that close, so $e_k(B)/H=E(z)/H+O_k(\delta C)$. Subtracting the signed sum bounds the negative part too. This proves (35).

#### K.4 · A false prediction that passes all the linear tests

**Counterexample to dropping $D$ from (36), for $k=3$.** There exist disjoint free samples satisfying the size, progression and phase estimates there, with $p$ an indicator, $M=(2+o(1))r$ and $T=(2+o(1))r$. Nevertheless $M-Z=(1-o(1))M$. This is a statement about what observations suffice. The predicted set is very far from an optimizer. The construction does not assume an exceptional length.

The construction protects a union of residue classes from every vote. Independent affine maps in different columns make the samples look uniform on the linear tests while leaving those protected classes untouched.

For the proof $s\asymp u^{-104}$, $L\asymp u^{72}$, $\lambda\asymp u^{-16}$. Use the [Kelley–Meka bound for triples](https://arxiv.org/abs/2302.05537) only to ensure $N/r$ grows faster than every fixed power of $u$. J.4 gives $\log(N/r)=O(u^{12})$.

**Where the prediction will be one.** Choose a prime $Q$ between $u^{15}N/r$ and twice that, put $R=\lfloor 2Qr/N\rfloor\asymp u^{15}$ and take $R$ residues $D_0$ modulo $Q$ with normalized nonzero Fourier coefficients $O(\sqrt{\log Q/R})=o(\delta)$. Here and below normalize by set size. A uniform sample works by the bounded sum tail and a union bound, or take independent draws and exclude repetitions, which have probability $O(R^2/Q)$. Let $P_0=\{x\in[N]:x\bmod Q\in D_0\}$ and $m_0=|P_0|\sim2r$. Each sample will have size $\lfloor sm_0\rfloor$, will miss $P_0$ and will never vote on $P_0$. Outside $P_0$ every site will obtain at least $2L\lambda$ votes. Thus $p=1_{P_0\cup U}$ with $|U|=o(\delta m_0)$.

Here are two elementary uniformity facts used in the construction. For any nonempty set of residues of period $d=N^{o(1)}$ repeated on $[N]$, the difference between its normalized phase averages and those on $[N]$ is at most the largest normalized nonzero Fourier coefficient on the period plus $O(\sqrt{d/N})$. Indeed, discard the last incomplete block at cost $O(d/N)$. If $\|d\theta\|>\sqrt{d/N}$ the average over complete blocks is $O(\sqrt{d/N})$. Otherwise round $\theta$ to the nearest $j/d$ in the within-block factor only. For a progression whose step is coprime to $d$, complete cycles give discrepancy $O(d/N)$ in the two normalized proportions. For prime $d$ and a step divisible by it, the discrepancy is at most the reciprocal of the number of selected residues plus $O(d/N+1/d)$. Thus $P_0$ passes all the linear tests against uniform measure to $o(\delta)$.

**A free set with many distinct representations.** Fix a prime $\ell$ between $u^{11}$ and $2u^{11}$, let $t=u^3$, $n=\lfloor N/\ell\rfloor$. We will use $t$ different columns of length $n$ and omit the short remainder. For a large fixed constant $B_*=10^7$, set $v_*=B_* R s r/t$. We need a free $V\subset[n]$ with $v_*\le|V|\le2v_*$ and at least $c n$ distinct integers $z$ admitting $u^{26}$ pairwise vertex-disjoint representations $z=2v-w$ from $V$ with $v\ne w$. Constants $c>0$ below can decrease.

First, a maximum free $A\subset[m]$ has $|2A-A|\ge c m$. Write $d=|2A-A|$. Send $a$ to $\lfloor 20d\{\alpha a\}\rfloor$ with uniform $\alpha$ on the circle. Discard $a$ if $\|\alpha(a-y)\|\le 2/(20d)$ for some $y\in(2A-A)\setminus\{a\}$. Expected loss is at most $|A|/5$. The remaining bins are distinct since $A\subseteq 2A-A$. A progression of distinct bins would put its first original site $a$ within that tolerance of $y=2b-c$ after multiplication, with $a\ne y$ by freeness. Thus $r_3(20d)\ge4|A|/5$. If $m\ge80d$, two copies in base $40d$ with high digits 0 and 1 would beat $|A|$.

Take the largest $j$ with $2^j r_3(\lfloor n/(2\cdot3^j)\rfloor)\ge v_*$. Put $B=3^j$, $m=\lfloor n/(2B)\rfloor$, and take $V=2B A+V_j$ where $V_j$ has $j$ ternary digits in $\{0,1\}$. This is free by reducing the equation modulo $2B$ and then digit by digit. For the size estimates, subdivision gives $r_3(m)\ge c r/(\ell 3^j)$ as long as $n/(2\cdot 3^j)\ge2$. Hence $j\ge(81\log u-O(1))/\log(3/2)$ since $\ell v_*/r\asymp u^{-81}$. The chosen $m$ tends to infinity since $v_*=N^{1-o(1)}$ while $2^j\le N^{\log_3 2}$. Subdivision into at most four intervals of length $\lfloor m/3\rfloor$ now gives the upper bound $2v_*$ by failure at $j+1$.

Balanced ternary words of length $j$ give $B$ consecutive low values. Almost all have at least $j/5$ adjacent pairs $(-1,e)$ with $e=0,1$ in low-to-high order. Their number has mean $2(j-1)/9$ and variance $O(j)$ by independence at distance two. Such pairs never overlap. Independently replace any of them by $(2,e-1)$, preserving the value. Each digit in $\{-1,0,1,2\}$ has a unique expression $2i-h$ with $i,h\in\{0,1\}$. This gives at least $2^{j/5}$ different representations for each good low value. Combine with one representation of each high value in $2A-A$. The low intervals for distinct high values are disjoint. Each vertex occurs at most once per role for a fixed result, so after discarding at most one diagonal pair a greedy matching keeps at least a third. This exceeds $u^{26}$ eventually since $81\log 2/(5\log(3/2))>27$.

**How to draw a sample.** Proceed successively, excluding previously used sites. Their number is at most $Ls m_0$, which is $o(N/u^a)$ for each fixed $a$. The estimates below are uniform over the history.

1. Choose $t$ independent uniform column labels modulo $\ell$. Require distinct labels forming a set $J_0$ free modulo $\ell$, with nonzero normalized Fourier coefficients at most $u^{-5/4}$. Failure has probability $O(t^3/\ell)+O(\ell e^{-c t u^{-5/2}})=o(1)$. Condition on success. Translation invariance gives every label inclusion probability $t/\ell$.
2. On residues outside $D_0$ join distinct $a,b$ if any of $2a-b,2b-a,(a+b)/2$ lies in $D_0$ modulo $Q$. Maximum degree is $3R$ or less. Activate each vertex independently with probability $1/(100R)$, retaining only active vertices without active neighbors. Denote this set by $A_0$. No two sites in its classes can complete a site in $P_0$, even if the two residues coincide.
3. In each chosen column $a+\ell[n]$ independently send $V$ by a uniform invertible affine map modulo a prime $P\in(4n,8n)$, keeping images in $[n]$. Reinsert the column label, retain only residues in $A_0$ modulo $Q$ and exclude used sites. The union is free. A progression must be in one column by the labels, and pulling it back there gives a modular progression in $V$, hence an ordinary one since $P>4n$.
4. Subsample uniformly to $\lfloor sm_0\rfloor$. Restart the round if short or if the normalized size proportions on any progression or the normalized phase averages differ from uniform on $[N]$ by more than $10\delta$.

**Why restarts are rare.** Conditional on good labels, failure in steps 2–4 has probability $o(u^{-a})$ for every fixed $a$, as the following estimates show.

- For a vertex outside $D_0$ the expected retention is $(100R)^{-1}(1-1/(100R))^{\deg}$. All but $O(R^2+R)$ vertices have degree $3R$. Indeed the three neighbor lists indexed by $d\in D_0$ are $2a-d,(a+d)/2,2d-a$ with distinct slopes. A collision between lists or a hit on $D_0$ determines $a$. Changing one activation changes any bounded sum by at most $1+3R$. Bounded differences at scale $Q/(Ru^2)$ and a union over the $Q$ frequencies give $|A_0|\ge Q/(200R)$ and normalized nonzero coefficients $O(u^{-2})$ with the claimed probability.
- The allowed sites before the column maps are periodic with period $Q\ell$ apart from the remainder and used sites. The Fourier coefficients factor by the Chinese remainder theorem. For progression tests with step divisible by one prime, the mass in that single residue is at most $1/t$ or $1/|A_0|$, up to the incomplete block. The other steps use complete cycles. The omitted remainder and used sites are negligible even relative to the allowed mass $\gg Nt/(\ell R)$. Thus the allowed sites agree with uniform measure within $o(\delta)$ on all tests.
- Conditional on those sites, each column sum against a test of modulus at most one has expectation $|V|/P$ times the eligible sum there and variance $O(|V|)$ by uniform sampling of ordered distinct pairs. For the constant test require every column within $|V|/(Ru^2)$ of its mean. This fails with probability $N^{-1+o(1)}$. The resulting total is $\gg t|V|/R$, in particular at least $t|V|/(2000R)$ for large $N$ and hence enough for step 4. Each column contributes at most $2|V|/R$ using $|A_0|\le Q/(90R)$ from the same concentration. For a fixed other test the same deviation probability per column and independence imply probability at most $N^{-8+o(1)}$ of eight bad columns. Union over the progression tests and the phase grid. Seven exceptional columns contribute $O(1/t)=o(\delta)$ after normalization. Finally sampling without replacement preserves all these tests to $O(u^{-2})$ by the bounded sum tail, since $sm_0=N^{1-o(1)}$.

**Why every other site gets enough votes.** Fix $x\notin P_0$. Its column is selected with probability $t/\ell$. Write $x=a+\ell x'$ where even $x'=n$ is allowed. With probability at least $c$ its inverse image under the column map is a good result $z$ above. The good results stay distinct modulo $P$. Condition on that inverse image. The multiplier is uniform nonzero, so each of the $u^{26}$ chosen pairs maps to $x'+d,x'+2d$ for uniform nonzero $d$ modulo $P$. A constant fraction of signed steps toward the longer side place both in $[n]$. Used sites forbid $o(n)$ choices. For each $b_0\in D_0$ exclude the equations
$x+\ell d=b_0,\ x+2\ell d=b_0,\ 2x+3\ell d=2b_0,\ x+3\ell d=b_0$ modulo $Q$. These cost $O(R(n/Q+1))=o(n)$ choices and the remaining reflected endpoint is $x$ itself. Exclude equal residues as well.

We can insist the resulting pairs use **distinct** residues across all their endpoints. For two distinct original vertices the difference of their images is uniform nonzero modulo $P$. When both are kept in $[n]$, equality modulo $Q$ costs $O(1/Q+1/n)$. A union bound over the polynomially many pairs of vertices costs $o(1)$. By expectation and the trivial upper bound, with probability at least $c$ there are at least $cu^{26}$ usable pairs with disjoint residues. This argument needs no independence of the different mapped pairs.

Expose the residue activations last. Each usable pair survives isolation with probability $\gg R^{-2}$ and two distinct pairs simultaneously with probability at most $(100R)^{-4}$. The first two inclusion-exclusion terms give probability $\gg u^{26}/R^2\gg u^{-4}$ for at least one, since $u^{26}/R^2\to0$. The exceptional events above cost $o(u^{-4})$ conditional on the column labels. On good size outcomes the last subsampling keeps both members of a designated surviving pair with probability bounded below by a fixed positive constant since the pool has size $O(t|V|/R)=O(sm_0)$. Subtract any remaining bad test events before conditioning on acceptance.

Thus the conditional probability of a vote is $\gg(t/\ell)u^{-4}\gg u^{-12}\gg\lambda$ in each round. Iterating the conditional exponential moment for the negative of the count gives lower-tail failure at most $\exp(-cLu^{-12})$ per site. This beats $N$ since $\log N=O(u^{24})$. Hence some list has the asserted simultaneous votes. The linear tests follow by comparison with uniform measure, including the negligible forced mass. Since $q=0$ on $P_0$ and $q=2$ elsewhere, $T=m_0+|U|/3$.

**Why the full ordinary count rejects it.** If a fixed positive fraction of $P_0$ survived trimming, some residue in $D_0$ would retain that density up to a constant in an ordinary progression of length $m\sim N/Q$. Such a subset has $\gg m^2$ triples. Indeed choose a fixed length $j$ with free density below a quarter of that constant by Szemerédi. For each positive step up to a sufficiently small constant times $m/j$, averaging over all admissible starts loses only a small boundary fraction, giving $\gg m$ words of length $j$ containing a triple. Each triple occurs in $O_j(1)$ such words. But the surviving sites have degree at most $6H=o(m)$, a contradiction. This proves $Z=o(M)$.

**Limit of the example.** The votes on the samples themselves are all 2. Genuine samples satisfy an additional test. Include $f(x)=\min(2,d_B(x)/H)/2$ in (34), then use (34) to replace it by $q_x/2$ and K.3 to compare the total to $\sum p_x q_x/2$. This forces the average vote on each sample to agree with the predicted average to $O(\delta)$. The example fails that test by $2-o(1)$. In particular it says nothing against (36) with its stated hypotheses.

#### K.5 · A direct test on every ordered pair at an exact optimizer

Return to **any original, unperturbed optimizer** $B$ and write $m=|B|$. There is a further quantitative test of whether free samples could come from that same set. Define
$h_{ij}=|\{x\in S_i:d_{S_j}(x)>0\}|$ for $i\ne j$. In (34) one can ensure, simultaneously for every ordered pair,

$$
 h_{ij}=k s\lambda(m-C)+O_k(\epsilon s\lambda m),\qquad
 \frac{|S_i|}{s}-\frac{h_{ij}}{ks\lambda}=C+O_k(\epsilon m). \tag{37}
$$

In other words, count how many points in one free sample would create a progression in a second one. The same score can be estimated from every ordered pair, provided the samples were chosen together as in the proof.

Indeed condition at a fixed $x\in B$ on its initial color being $i$. For color $j$ all its $d_B(x)$ links have unchanged selection probabilities. The raw-hit and damage argument still works since forcing color $i$ at $x$ can only prevent monochromatic edges of color $j$. To lose $x$ itself to erasure after one specified link is present, a monochromatic edge of color $i$ must use $h$ additional sites outside that link. Its conditional union bound is $Hs^h=\lambda$. Thus the expected contribution of $x$ lies between $(1-O_k(\epsilon))s^{h+1}d_B(x)$ and $s^{h+1}d_B(x)$. Sum and use $\sum_B d_B=kH(m-C)$. Changing one initial color changes $O_k(H)$ sample sites. For this count only edges entirely in $B$ matter, so each changed site affects $O_k(H)$ tests. Bounded differences gives exponent $\gg_k(\epsilon s\lambda)^2m/H^4=N^{1-o(1)}$, enough for every pair together with (34). This estimate also holds with $m-C$ replaced by $e_k(B)/H$ for the perturbed set of K.3, adjusting constants for the degree bound $2H$.

Thus persistent excess would give, on the **same** exact optimizer, an entire list with
$h_{ij}\le k\lambda(|S_i|-sr)-\Omega_k(s\lambda r)$ for every distinct pair, with the constant depending also on the excess. This is a necessary condition. Freeness and disjointness alone cannot contradict it. For example partition part of a maximum free set into $L$ disjoint pieces of size $\lfloor2sr\rfloor$, possible since $Ls=o(1)$. Every $h_{ij}$ is zero. The estimate of $C$ in (37) requires the sampling hypotheses.

**Stopping point.** The outstanding step is a rank bound using simultaneous realization by the same optimizer. The example in K.4 excludes the indicated linear tests alone. The partition example excludes the pair inequality alone. Neither satisfies all the required conditions. Checking the candidate by simply counting its own ordinary edges again reduces to A1. L.1 now recovers all the internal edges using additional information about where the hits occur. L.2 separates this from the task of converting their cost into a free set.

### L. From simultaneous hits to a rank bound

**Result.** Keep a single exact optimizer at the original price. Several coordinated lists of the kind in (37) suffice to expose **every ordinary progression**, including its individual sites. Equation (39) gives a sufficient rank bound from these data. The unresolved costs are the excess of a fractional cover over the price budget and the cost of removing odd cycles before rounding. The nine-site example shows why an exterior replacement may be necessary. The ten-site example and the large construction show why a fractional cover alone does not suffice. **A1 remains open.**

#### L.1 · Recovering all incidences on one optimizer

Write $B$ for any optimizer of $C=C_H(N)$, $m=|B|$, $\mathcal E$ for its internal ordinary edges and $e=|\mathcal E|$. Thus $C=m-e/H$, $d_B\le H$ on $B$ and $m\le kC/(k-1)$. Use exactly $s,L,\lambda,\epsilon,h$ of K.1. A report for $(F,x)$, $F\in\mathcal E$, $x\in F$, means that in one list $x\in S_i$, $F\setminus\{x\}\subseteq S_j$, $i\ne j$, and $d_{S_j}(x)=1$. The sample coordinates identify the unique edge. Merely knowing the numerical matrix $(h_{ij})$ does not give these reports.

**Simultaneous claim.** For all sufficiently large $N$, there are

$$
 O_k(s^{-k}/L^2) \tag{38}
$$

lists of $L$ samples each, all drawn from this $B$, satisfying (34) and (37) in each list, such that **every** $(F,x)$ has a report. Disjointness is within each list. Different lists can reuse points. When $e\ge m/b$, one can additionally require $h_{ij}=(1+O_k(\epsilon))k s^k e$. This includes every fixed-excess sequence since $e\ge m-r$ by deleting one point per edge. Under this relative requirement the order in (38) is necessary. There are $ke$ required reports, and a list can supply at most $\sum_{i\ne j}h_{ij}=O_k(L^2s^k e)$. This is an incidence count, not a computational speed claim.

**Construction.** Put $D=1/s$. Choose a prime $D/2<q\le D$. In one round assign to each site of $B$ an independent uniform vector in $\mathbb F_q^h$ and an independent uniform label in $[D]$. For each nonzero linear functional up to scalar, use its $q$ values as colors. There are $(q^h-1)/(q-1)$ choices. Apply one of a bounded number of masks to the labels, leaving other labels uncolored. Each mask contains exactly $q$ labels and every set of at most $k$ labels lies in some mask. To construct them, partition $[D]$ into $4k$ nearly equal groups, take every union of $k$ groups and pad each to $q$. For a fixed direction and mask the probability of each color is exactly $s$. Erase all sites of monochromatic edges as in K.1.

Cover all pairs of colors by $O((q/L)^2)$ lists of length $L$. Partition the colors into groups of size at most $\lfloor L/2\rfloor$, take pairs of groups and pad with distinct colors. Here $q/L\to\infty$. Use a sufficiently large **constant** number of independent rounds depending only on $k$. This gives (38).

Fix $(F,x)$. Its $k$ vectors are affinely independent except with probability $O_k(1/q)$, by exposing a basis of differences. On success the other $h$ vectors span a hyperplane missing the vector of $x$. Choose its normal and a mask retaining all of $F$ using only the data on $F$. In that direction the other $h$ sites have one color and $x$ has a different color. Conditional on the data on $F$, an edge meeting $F$ in one site can erase that site with probability at most $q^{-h}$. There are at most $kH$ such edges. Only $O_k(1)$ other edges different from $F$ meet it twice or more, by pair codegree, and each needs at least one more site with a specified color. The same estimates exclude a second completion at $x$ in the chosen link color. Thus the chance of failure in one round is $O_k(1/q+Hq^{-h})=O_k(\epsilon)$. Erasure can destroy a completion but cannot create one.

**Why no exceptional edge need be left.** Here are details of the simultaneous probability argument. A union bound over the edges with only a constant number of rounds would be insufficient.

- Repeated failure of a given incidence is decided by the sites of $F$ and edges meeting $F$. This uses $O_k(H)$ sites, and a fixed site enters $O_k(H^2)$ such events. With enough rounds each probability is at most $b^{-A}$ for any prescribed fixed $A$.
- Use the raw-hit and damage deviations of (34) for each list and test site, with a predetermined choice of at most $2H$ links. These events depend on $O_k(H^2)$ sites even for an exterior test, and have probabilities at most $\exp(-100b)$ from the constants in K.1. Their total probabilities over $N$ sites and polynomially many lists in $b$ are $o(1)$.
- The sum and ordered-pair deviations in (34) and (37) are global events. Their individual probabilities are at most $\exp(-m b^{-a})$ for some fixed $a=a(k)$ by the bounded differences bounds there. For the relative claim use deviation $\epsilon s^k e$ when $e\ge m/b$. The expected hit count in K.5 already has the stated relative error. All these scales are inverse powers of $b$ times $m$ or larger. Include the same prescribed tests as in (34).

Join events using a common site variable. Give the three types respective weights $2b^{-A}$, $2\exp(-100b)$ and $\exp(-m b^{-a}/2)$. For either local type the neighboring weights sum to $o(1)$ by the support bounds, taking $A$ large. For a global event the total is $O_k(mH b^{-A})+o(1)=o(m b^{-a})$. Thus each probability is at most its weight times the product of one minus the neighboring weights. Indeed the local products exceed $1/2$ and the global product is at least the exponential of minus twice the total weight. These conditions give positive probability of avoiding all events. To see this, induct on the number of avoided events in a conditioning. First condition on avoiding non-neighbors, which does not affect the event. Adding avoidance of neighbors divides the upper bound by at most the reciprocal of the product just used, by the induction hypothesis applied successively. Each conditional probability is therefore at most its weight, strictly below one. This proves the claim.

**Consequence.** Merge identical reports by the original site coordinates. The resulting edges are exactly $\mathcal E$. Any proposed deletion can now be tested against the same data, even if chosen after seeing all lists. The following step uses that extra information beyond (37).

#### L.2 · A sufficient bound and a necessary obstruction

Allow a free set $X\subseteq[N]\setminus B$, possibly empty. For each ordinary edge $F\subseteq B\cup X$ require the nonempty set $F\cap B$ to be hit by a deletion. This includes every edge from L.1. When $X\ne\varnothing$ one must additionally check **all** mixed edges, even those using several exterior sites. Let $0\le y_x\le1$ on $B$ be a fractional deletion, meaning $\sum_{x\in F\cap B}y_x\ge1$ for every requirement. Write

$$
 a_X=\sum_B y_x-e/H-|X|.
$$

Choose $0<\gamma<1/(2k)$. Take all sites with $y_x\ge1-k\gamma$ for certain deletion and ignore requirements already hit. On the sites with $\gamma\le y_x<1-k\gamma$, join two whenever they occur in a common remaining requirement. Let $T$ be **any** set of vertices whose removal makes this graph bipartite. Then

$$
 \boxed{\displaystyle 0\le C-r\le a_X+k\gamma m+|T|.} \tag{39}
$$

In particular $a_X\le o(m)$, $\gamma=o(1)$ and $|T|=o(m)$ for the same choices suffice for A1 since $m\le kC/(k-1)$. No rank appears in these sufficient tests. They do not provide the choices.

**Proof.** Delete $T$ too. Each still unhit requirement contains at most two graph vertices, since three would make a triangle. The small coordinates contribute less than $k\gamma$, so at least one graph vertex is present. Increase the remaining graph coordinates by $k\gamma$, capped at one. Their sum in each unhit requirement is at least one. With a common uniform $\theta$ in $[0,1]$, delete a vertex on the first side if its increased coordinate is at least $\theta$, and on the other side if it is at least $1-\theta$. A singleton with weight one is always deleted. In a pair the two thresholds sum to one, so at least one member is always deleted. The expected cost including certain deletions is at most $\sum y_x+k\gamma m+|T|$. Keeping the other sites together with $X$ proves (39).

For $X=\varnothing$, the exact identity

$$
 H a_\varnothing=\sum_{x\in B}(H-d_B(x))y_x+
     \sum_{F\in\mathcal E}\left(\sum_{x\in F}y_x-1\right) \tag{40}
$$

has two nonnegative terms. It follows by counting incidences in the reports once. In particular the fractional cost can never be less than $e/H$. For an integral deletion leaving a free set together with $X$, the same right side divided by $H$, less $|X|$, is exactly the gap between $C$ and the resulting size. If $X$ contains even one point, at least $H/\binom k2$ original sites must be deleted. Insertion at the optimum gives at least $H$ completions there, and any one deletion destroys at most $\binom k2$ of them.

**What persistent excess would force.** Suppose $C-r\ge\alpha m$ for a fixed $\alpha>0$. For the original optimizer take a minimum fractional cover of its internal edges. Either $a_\varnothing\ge\alpha m/4$, or at $\gamma=\alpha/(4k)$ every odd-cycle transversal has at least $\alpha m/2$ sites by (39). If $a_\varnothing=o(m)$ along such a sequence, this second obstruction survives on sites of degree $(1-o(1))H$. Indeed (40) bounds the number of graph vertices below degree $(1-\eta)H$ by $a_\varnothing/(\gamma\eta)$. Choose $\eta\downarrow0$ sufficiently slowly.

In this last case the graph on the remaining sites contains $\Omega_\alpha(m/\log m)$ vertex-disjoint odd cycles of length $O_\alpha(\log m)$. For detail, greedily remove disjoint odd cycles of length at most $2R+1$, with $R=\lceil\log m/\log(1+\alpha/8)\rceil+1$. Every radius-$R$ ball in what remains is bipartite by distance parity. From any center some radius below $R$ has next layer of size at most $\alpha/8$ times the ball, or growth would exceed $m$. Keep that ball, discard its next layer and continue on the remainder. The kept balls have no edges between them. They cost at most $\alpha m/8$ discarded sites in total. Since the initial transversal bound was linear, the greedily removed cycles used a linear number of sites. The graph edges in these cycles are pairs from actual reported progressions.

**A second test available on the same data.** For $0<\theta<1$ repeatedly remove a site with residual degree at least $(1-\theta)H$ until there is none. Write $R_0$ for the remainder and let $v$ be the size of any maximal disjoint family of remaining edges. Each prior deletion lost at most $\theta$ in score. The endpoints of the family cover all residual edges, giving

$$
 C-r\le \theta(m-|R_0|)+kv-e_k(R_0)/H. \tag{41}
$$

Thus excess $\alpha m$ forces $v\ge\alpha m/(2k)$ at $\theta=\alpha/2$ in every such run. Even the fractional cover of $R_0$ now costs at least $e_k(R_0)/H+\theta v$, by applying (40) to $R_0$ and using the disjoint edges. The residual family is not necessarily induced, and $R_0$ need not be an optimizer. The point is that a highly saturated obstruction cannot indefinitely survive this removal process without leaving a different obstruction.

#### L.3 · Two counterexamples with genuine interval optimizers

These use small test prices $t$ in place of $H$. They test the inference from a single optimizer. They are not exceptional sequences at the asymptotic price.

- **An outside site can be necessary even at zero score gap.** In $[9]$ for $k=4$ take $B=[9]\setminus\{4\}$. The nine edges have site degrees $(2,3,5,5,6,5,5,3,2)$. Every eight-site set has at least three edges, with equality only for $B$. For $3<t<6$ its score $8-3/t$ beats both $7$ and $9-9/t$, so it is the unique optimizer. It is also optimal at $t=3$. The interval rank is 7, realized by $\{0,1,2,4,5,7,8\}$. Inside $B$ the two disjoint four-site end blocks force rank at most 6, attained by deleting 3 and 6. Inserting 4 then attains 7. Even as $t\downarrow3$ the cost of insisting on an internal solution stays one above the true minimum number of net deletions.
- **Fractional equality can miss an odd cycle.** For triples in $[10]$ at price 2, $B=\{0,1,2,5,6,8,9\}$ has precisely $(0,1,2),(1,5,9),(2,5,8)$. The minimum edge counts for sizes $5,\ldots,10$ are $0,1,3,6,12,20$. Hence $C_2=11/2$ and $r=5$. Weight $1/2$ at each of $1,2,5$ and zero elsewhere pays exactly $3/2=e/2$. The three chosen sites form a triangle in L.2. No single site hits all three edges. Two deletions are necessary and sufficient. This is the obstruction to discarding the graph term in (39).

#### L.4 · A large fractional obstruction at the actual price for triples

Here the degree bound, the complete ordinary edge set, (37), (38) and equality in the fractional budget hold simultaneously. **Global optimality is absent.** Write $t$ for the largest even integer with $2^t\le H$, $d=2t$. Work first in $[5^d]$ with $d$ digits in base 5. Let $U$ have all digits 0 or 2, so $u_0=|U|=2^d$. Identify it with binary strings.

Choose $H$ distinct masks of Hamming weight $t$, with $\lfloor H/3\rfloor$ disjoint groups of three of the form $a,b,a\mathbin{\oplus}b$, where $\oplus$ means coordinatewise addition modulo 2. Such triples exist by taking two $t$-sets meeting in $t/2$ sites. A uniform coordinate permutation makes each member uniform among the $\binom{2t}{t}>3H$ masks for large $t$. At every greedy step the union bound therefore allows a fresh triple. Fill the at most two remaining slots arbitrarily.

For each chosen mask add the points with digit 1 exactly on that mask and digits 0 or 2 elsewhere. Call their union $V$ and put $P=U\cup V$. Every ordinary triple has endpoints in $U$ and midpoint in $V$. Indeed the digit equations have no carry since discrepancies are at most four. Endpoints have the same 1-mask by parity. If this mask is nonempty and the endpoints differ, their midpoint would have more than $t$ ones. With both endpoints in $U$, their differing positions must be a chosen mask. Thus each $U$-site has degree $H$ and each $V$-site degree $2^{t-1}\le H/2$. In particular

$$
 |P|=(1+H/2^t)u_0\le5u_0,\qquad
 e_3(P)=Hu_0/2,\qquad y=\tfrac12 1_U .
$$

This $y$ covers each edge exactly and pays $e_3(P)/H$. Nevertheless **every** free subset of $P$ is smaller than its score by at least $u_0/8\ge |P|/40$.

To prove this let $a_0,b_0$ count deleted sites of $U,V$. Each three-mask group partitions the binary strings into four-site cliques on cosets of the span of its two generators. In each clique all six pairs have a chosen mask. In a clique with $j$ deleted sites, at least $5-2j$ endpoint pairs remain, by evaluating $\binom{4-j}{2}$. Different groups use different pairs. Each remaining pair requires its midpoint deleted. Consequently

$$
 \lfloor H/3\rfloor(5u_0/4-2a_0)\le 2^{t-1} b_0\le Hb_0/2.
$$

Since $\lfloor H/3\rfloor\ge H/4$ here, $a_0+b_0\ge5u_0/8$, treating a negative parenthesis separately. This proves the gap.

To realize sets of size $N^{1-o(1)}$, take $A$ maximum triple-free in $[\lfloor N/(2\cdot5^d)\rfloor]$ and use $2\cdot5^d A+P$. The guard in this base forces any triple to have identical high digits. The example therefore repeats with no edited edges and the same relative gap. Its size follows from J.4 since $5^d$ is polynomial in $b$. The sampling arguments apply here because they need only degree at most $H$ and size $N^{1-o(1)}$, with $m-C$ in (37) replaced by $e/H$. This verifies the simultaneous sampling property on the model, without asserting the insertion test outside it. The next argument shows why the scale $N^{1-o(1)}$ alone is misleading.

#### L.5 · A rank gain that excludes the common-spacing example

Let $W_d=\{0,2,\ldots,2\lfloor(5^d-1)/4\rfloor\}$, with $U$ as in L.4. Suppose $p_i+aU$ are disjoint copies in $[N]$ for one positive integer $a$ and their union is free. The following bound uses the whole interval, with no nesting or unknown rank at a comparable length. If there are $J_0$ copies then

$$
 r_3(N)\ge J_0\,r_3(|W_d|). \tag{42}
$$

**Proof.** The two patterns have the same endpoints. Moreover
$U+U-2U$ contains every even integer between $-(5^d-1)$ and $5^d-1$. After dividing by two each digit can be any of $-2,-1,0,1,2$, from the expressions $i+j-2l$ with binary digits. Balanced base 5 gives the whole range. This contains all discrepancies needed for $W_d+W_d-2W_d$.

Replace every copy by $p_i+aW_d$. A progression using different copies would supply a discrepancy of three offsets. Represent that same discrepancy by three offsets in $U$. The common spacing gives an original progression, necessarily nonconstant by disjointness. The same argument rules out a collision of expanded copies by taking a constant triple with sites assigned to different copies. Thus the expanded copies are disjoint with no mixed progression. Take a maximum free subset in each to obtain (42).

In particular, inside a genuine optimizer at the original price, if the endpoint sets of these copies have free union, their total size is at most
$2^d r_3(N)/r_3(|W_d|)\le(2/5)^d\exp(O(\sqrt d))m$
by the sphere bound. In L.4 their fraction is at least $1/5$. In fact the entire guarded model has size $o(r_3(N))$ by (42). This rules out explaining a fixed score excess by that example. In the same situation if $J_0 r_3(|W_d|)\ge C-o(C)$ then (42) directly gives A1 along the lengths in question.

**Spacing matters.** Already at $d=2$ take $U=\{0,2,10,12\}$ and $9+2U=\{9,13,29,33\}$. The union is free. Expanding the first pattern introduces 6 and the mixed triple $(6,9,12)$. The argument does not extend unchanged to separate spacings.

**Where to stop.** All the original incidences can be recovered, so adding more lists to improve (37) repeats a completed step. The remaining question is whether one can obtain the small combined cost in (39) for actual optimizers. One concrete test is to start with the residual disjoint edges in (41) and find an exterior gain when the internal cover costs too much. This must allow many edges among their endpoints and check every mixed edge with the proposed exterior sites. The common-spacing proof handles a particular family of obstructions. It gives no classification of arbitrary odd cycles or residual edges.

### M. Joint deletion costs on one optimizer

**Result and limit.** Keep $B,C,m,e,H,r$ from L, with $B$ a genuine score optimizer, and keep the same free exterior set $X$ throughout each test. There are two improvements to (39). One can repair a cycle at **any site of a progression witnessing it**. Alternatively, a cut and a weighted path problem give simultaneous bounds for a chosen pair from every requirement. Persistent excess would force many short witnesses for **every** such choice. Neither argument yet excludes these witnesses for all large intervals.

#### M.1 · Charge whole progressions in (39)

For the original $y,\gamma$ of L.2, label each graph edge by a witnessing progression, retaining parallel labels. A labelled cycle uses the union of the full progressions on its edges, including sites in $X$ and sites with zero weight. Let $L\subseteq B\cup X$ meet every such union for odd cycles of length at most $2R+1$, $R\ge1$. Then

$$
 C-r\le a_X+k\gamma m+|L\cap X|+\sum_{x\in L\cap B}(1-y_x)
        +m(m^{1/R}-1). \tag{43}
$$

Delete $L\cap B$, forgo $L\cap X$, and discard all requirements meeting $L$. On the remaining graph every radius-$R$ ball is bipartite. Otherwise two adjacent sites at the same distance give an odd cycle of length at most $2R+1$ using a breadth-first tree. From any center some radius below $R$ has next layer of size at most $(m^{1/R}-1)$ times the ball, by multiplying the growth ratios. Keep that ball, discard the next layer and repeat. No two retained balls are joined. The total discarded is bounded by the final term of (43). Apply the threshold rounding of (39) to the survivors. If $L$ meets all odd cycles the last term is unnecessary.

For example, with $\nu_R$ the largest number of these short cycles disjoint in **all their sites**, one can take $|L|\le k(2R+1)\nu_R$ by taking the unions from a maximal disjoint collection. Consequently if $C-r\ge\alpha m$ and $a_X+k\gamma m\le\alpha m/2$, taking $R=\lceil\log m/\log(1+\alpha/4)\rceil+1$ forces $\nu_R\ge\alpha m/[4k(2R+1)]$. The graph-vertex version in L.2 alone would allow every cycle to use a common midpoint outside the graph.

#### M.2 · A cut measures the fractional cost of a pair selection

For every progression $F\subseteq B\cup X$ select two sites of $F\cap B$, or its only site if forced. Call this selection $\pi$. A deletion must hit each selected pair or singleton. Write $\tau_\pi$ for the fewest such deletions. Fixing $\pi$ can strengthen the original requirements. Minimizing $\tau_\pi$ over selections gives exactly the minimum deletions with $X$ retained, since any feasible deletion can be included in the selection on each edge.

An internal progression has weight $w_F=1/H$, a mixed one weight zero. Give site $i\in B$ the unused capacity $c_i=1-\sum_{F:i\in\pi(F)} w_F\ge0$ by $d_B(i)\le H$. For a fractional cover $p$ of the selected requirements define

$$
 E(p)=\sum_i c_i p_i+\sum_{F\subseteq B}w_F(p_i+p_j-1)
     =\sum_i p_i-e/H,\qquad \{i,j\}=\pi(F).
 \tag{44}
$$

The second sum runs over internal progressions only. Both terms are nonnegative. At integral $p$ the second term charges exactly the pairs with **both** sites deleted. Denote the minimum by $\delta_\pi$. In (39) this choice pays $a_X=\delta_\pi-|X|$. The unrestricted fractional optimum of L.2 can be smaller.

Use literals $K_i,D_i$ meaning keep and delete, opposite to each other, and terminals $s,t$. A hard arc cannot leave the source side of a cut. A soft arc pays its capacity if it does. Use the following network.

| Requirement | Hard arcs | Soft arcs and capacities |
|---|---|---|
| Pair $i,j$ | $K_i\to D_j,\ K_j\to D_i$ | $D_i\to K_j,\ D_j\to K_i$, each $w_F$ |
| Singleton $i$ | $s\to D_i,\ K_i\to t$ | None |
| Site $i$ | None | $s\to K_i,\ D_i\to t$, each $c_i$ |

Omit zero-price soft arcs. Each pair of soft arcs shares a label. The minimum cut is exactly $2\delta_\pi$, and a minimizing $p$ can be chosen in $\{0,1/2,1\}^B$. Indeed, let $a_i,b_i$ indicate source-side membership of $K_i,D_i$. Put $2p_i=1-a_i+b_i$. The hard arcs give $a_i\le b_j$ and $a_j\le b_i$, or $p_i=1$ at a singleton. The two soft pair arcs contribute $w_F(b_i-a_j+b_j-a_i)$ and the site arcs contribute $2c_i p_i$. Conversely assign potentials $1-p_i,p_i$ to $K_i,D_i$ and $1,0$ to $s,t$. Thresholding at one common uniform level gives no hard crossings and expected cut price $2E(p)$. The same cut calculation holds if some costs in (44) are set to zero with the corresponding hard constraints retained.

As $\pi$ varies, the least $\delta_\pi$ is precisely the minimum over **half-integral** covers of the full requirements, less $e/H$. A half-integral cover either pays a whole site or pays two halves on every edge, which supplies the selection. This is a structural restriction on the test, with no claim of half-integrality for general progression hypergraphs.

#### M.3 · What an odd cycle actually costs

On a set of $u$ sites use just the pair rows of the table, with arbitrary nonnegative weights. Keep hard arcs at length zero. Give both soft arcs of a positive-weight pair the same length $z_F\ge0$. Write $\bar l$ for the opposite of a literal, $d$ for directed shortest-path distance, infinite if unreachable. Define the linear program

$$
 Z=\min\left\{\sum_F w_F z_F:
 d(l,\bar l)+d(\bar l,l)\ge1\ \text{for every literal }l\right\}. \tag{45}
$$

Equivalently impose the inequality on each pair of opposing paths, counting lengths with multiplicity. Simple paths suffice for this finite program. Let $Q$ be the minimum total weight of pairs deleted at both ends over covers of all the pairs. Then

$$
 Z\le Q\le 12\log(1+2u)Z.
$$

**Proof.** Give length one to each doubly deleted pair and zero to the rest. One opposing path goes from a true literal to a false one and must traverse a violated soft clause. This proves the lower bound.

For the upper bound the empty case is immediate. In the remaining graph choose a literal $a$ with $d(a,\bar a)\ge1/2$. At least one orientation works and removing variables can only increase distances. For $0<t<1/4$ take the forward ball $d(a,l)<t$. It contains no complementary pair, since reversing and negating one path would give $d(a,\bar a)<2t$. No hard arc leaves. Pay once per soft label with an arc leaving, set all ball literals true and their opposites false, then remove these variables. Every incident unpaid clause is satisfied regardless of later choices. A fixed false member of a clause forces its partner into the ball by the corresponding implication. When $Z=0$ no payment occurs.

For $Z>0$ use the volume
$$
 V(t)=Z/u+\sum_{\text{remaining soft arcs }i\to j}
              w_F\min\{z_F,(t-d(a,i))_+\}.
$$
Here $u$ stays at its initial value and unreachable tails contribute zero. Away from breakpoints the derivative dominates the crossing price, by $d(a,j)\le d(a,i)+z_F$. Since $V(1/4)\le Z/u+2Z$, integrating $(\log V)'$ gives a radius with price at most $4\log(1+2u)V(t)$. Across all rounds the base terms sum to at most $Z$, and positive contributions from an arc occur only in the round removing its tail. The two arcs per label contribute at most $2Z$ in total. This proves the bound.

**Use on the same optimizer.** Take a minimizing half-integral cut in M.2. Let $U=\{i:p_i=1/2\}$, $u=|U|$. Fix all the zero and one sites, leaving only pairs on $U$ to enforce. Use (45) on these pairs with their original prices, writing $Z_U$ for the result and $Z_B$ for (45) on all pairs, omitting terminals. Then

$$
 \boxed{\displaystyle
 C-r+|X|\le\tau_\pi-e/H
 \le 2\delta_\pi+12\log(1+2u)Z_U,\qquad
 \max(\delta_\pi,Z_B)\le\tau_\pi-e/H.} \tag{46}
$$

Indeed a site charge or a pair charge outside $U\times U$ costs at most twice its fractional charge. For a positive-weight pair with zero fractional charge and a fixed endpoint the other endpoint is fixed at the opposite value. The only additional charges are the doubly deleted pairs on $U$. The lower bounds follow from (44) and (45), and $Z_U\le Z_B$. This argument produces an integral deletion, so (39) can also be used with that deletion and empty graph. In particular at $X=\varnothing$ it suffices to find one selection with $\delta_\pi=o(m)$ and $Z_U=o(m/\log m)$ together. A poor selection can fail even when the original rank is large.

**A sharper version when the exterior credit matters.** Fix any $A\subseteq B$ with $S=A\cup X$ free. In $B\setminus A$ let $P$ consist of sites completing an edge with $S$ and $U=B\setminus(A\cup P)$. Put $u=|U|$. Giving $A,P,U$ values $0,1,1/2$ is feasible since each edge avoiding $P$ uses at least two sites of $U$. For fixed zero set $A$ this is cheapest among half-integral choices. Call $A$ the anchor. Maximize $2|A|+u$, equivalently minimize
$\sigma=C-|S|-u/2$. Choose any pair in $U$ on each remaining edge, forming a graph $G$.

Every independent $I$ in $G$ can join $A$. New blocked sites belong to $N_G(I)$, since the selected pair on a newly blocking edge must use its sole site outside $S\cup I$. The objective gain is at least $|I|-|N_G(I)|$. Thus $|N_G(I)|\ge |I|$. For arbitrary $Y$ apply this to $I=Y\setminus N_G(Y)$ with $N_G(I)\subseteq N_G(Y)\setminus Y$. This gives $|N_G(Y)|\ge|Y|$, so the bipartite double of $G$ has a perfect matching. Indeed an unmatched left vertex in a maximum matching would reach a deficient left set by alternating paths. Put weight $1/2$ on an original pair label for each directed match. The total incident weight at every vertex is one.

For these new weights a cover $D$ of $G$ has double-deletion price exactly $|D|-u/2$ by counting incidences. Hence with $Z_*$ from (45) for these weights,

$$
 C-r\le \sigma+12\log(1+2u)Z_* . \tag{47}
$$

This preserves the whole signed credit in $\sigma$. A nonbipartite graph can have $Z_*=0$. More generally (47) applies to any such choice admitting unit incident weights. The best extension containing $S$ has size $|S|+u-\min_\pi\tau(G)$, minimizing over remaining pair selections, since an actual extension supplies a deleted site on each remaining edge. The restriction to extensions of $S$ can lose rank.

#### M.4 · A necessary packing for every selection

Fix $0<\alpha\le1$, $C-r\ge\alpha m$. Work at the integer price $H$. Split each site label into $Hc_i$ parallel copies of price $1/H$ each, keeping its two arcs together. Internal pair labels already have that price. The total soft price is $m-e/H\le m$. Count **soft traversals**, with repetitions. Use two kinds of witnesses.

1. A path from $s$ to $t$ with at most $\ell_1=\lceil8/\alpha\rceil$ soft traversals.
2. A pair of opposing literal paths in (45) on $B$ with at most $\ell_2=\lceil24\log(1+2m)/\alpha\rceil$ soft traversals altogether.

Each progression arc uses all $k$ original sites of its label, even for a mixed singleton. A site arc uses its single site. Hard and soft arcs alternate, so a witness of type $i$ uses at most $3k\ell_i$ sites. It needs at least one soft arc.

**Hitting inequality.** Suppose $L\subseteq B\cup X$ and a set $Y$ of soft labels meet all witnesses, either at a site or at a **soft** traversal of a label in $Y$. Then

$$
 2|L|+|Y|/H\ge\alpha m/2. \tag{48}
$$

Discard requirements and site terms meeting $L$, and set the prices of $Y$ to zero, removing just those soft arcs. Keep all other coefficients unchanged. In this reduced problem the first cost expression of (44) still has its cut interpretation. Give every remaining soft arc length $1/\ell_1$ and hard arcs length zero. The distance from $s$ to $t$ is at least one. A uniform threshold in $(0,1)$ on distance from $s$ has expected cut price at most $2m/\ell_1$ because each soft label has two arcs. Thus the reduced minimum fractional charge is at most $m/\ell_1$. For (45) on the remaining half sites constant lengths $1/\ell_2$ are feasible, with cost at most $e/(H\ell_2)\le m/(2\ell_2)$ by the degree bound. The rounding proof of (46) gives a reduced integral charge at most
$2m/\ell_1+6m\log(1+2m)/\ell_2\le\alpha m/2$.

For precision, extend this deletion $D$ by zero on $L\cap B$ before restoring costs. The algebraic identity (44) holds even for an unhit erased pair, whose contribution is negative. Restoring soft labels adds at most $|Y|/H$. At most $H|L|$ internal progressions met $L$, adding at most $|L|$. Finally delete $L\cap B$ and forgo $L\cap X$ for at most $|L|$ more. The resulting set is free, giving (48) even after dropping the favorable $-|X|$.

**Consequence.** For every $X,\pi$, for all sufficiently large $m$ one of the two types $i$ admits at least $H/2$ families of at least
$$
 \left\lceil \alpha m/(48k\ell_i)\right\rceil \tag{49}
$$
witnesses each. Within each family the full site supports are disjoint. Across all the families a soft label is used softly by at most one witness. Hard labels can recur across families.

To prove it, build $H$ families successively. Retain as $Y$ all previously spent soft labels. Within a new family greedily choose witnesses avoiding both $Y$ on soft steps and the sites already used in that family. Stop as soon as either type reaches (49), keeping only that type. Before this happens the used sites number less than $\alpha m/8$. Previous families used at most $H(\alpha m/(48k)+\max_i\ell_i)\le H\alpha m/4$ soft labels for large $m$. By (48) another witness exists. A majority type now works. This gives a constant length bound for the first alternative and a logarithmic one for the second. It requires neither an induced matching as in F nor a hypothesis that the initial fractional cover is cheap.

**Where arithmetic must enter.** The threshold and packing arguments to this point used the genuine optimizer only through its score and degree bound. They do not exploit the insertion tests at all outside sites. A contradiction would follow by choosing **one** $X,\pi$ that precludes both packings at the stated scales for each putative fixed gap. A large packing for a single bad selection has no converse implication.

#### M.5 · Genuine interval checks and counterexamples

- In L.3 on $[10]$ at price 2 take $A=\{0,6,8,9\}$ and $X=\varnothing$. The remaining sites $1,2,5$ form a triangle, $\sigma=0$. Put weight $1/2$ on each pair. Opposing paths around the triangle together use each of the three soft labels once, forcing $Z_*\ge1/2$. Two deletions attain equality.
- A triangle can also cost **nothing** above the half price. In $[17]$ for triples at price 2 take $B=\{0,1,3,4,5,12,13,15,16\}$. Its only progressions are $(1,3,5),(3,4,5)$. The verified inequality $2|Y|\le16+e_3(Y)$ for all $Y\subseteq[17]$ proves optimality. Take $X=\{10,11,14\}$, $A=\{0,1,3\}$. Then $P=\{5,12\}$, $U=\{4,13,15,16\}$ and $\sigma=0$. This is one of four maximizing anchors for that $X$. The distinct residual pairs are $(4,16),(13,15),(13,16),(15,16)$. The graph in (39) needs a vertex removed. Give unit weight to $(4,16),(13,15)$ only. Deleting $15,16$ on $U$ pays no double charge. Thus $Z_*=0$ and $\{0,1,3,4,10,11,13,14\}$ attains $r=C_2=8$.
- **Minimizing the half cost first can lose rank even at the prescribed price.** For triples on $[21]$, $H=8\cdot6^8=13{,}436{,}928$ exceeds the full degree bound 20, so every insertion strictly improves score and $B=[21]$ is the unique optimizer. Among the 30,848 free sets, the unique maximizing $A$ for $2|A|+u$ is $\{0,5,15,20\}$, with $P=\{10\}$ and $u=16$. For a free $A'$, write $x_i$ for membership and $y_i$ for being blocked. Then $x_i+y_i\le1$ and $x_i+x_j\le1+y_l$ for each orientation of a progression with third site $l$. For $A'\ne A$ we also have $1+\sum_A x_i\le4+\sum_{i\notin A}x_i$. AnTT proves from these inequalities that $\sum x_i\le2+\sum y_i$, while $A$ has difference three. Since $2|A'|+u'=21+|A'|-|P'|$, this proves uniqueness. The best free extension of $A$ has eight sites, witnessed by adding $1,4,11,14$. The interval rank is nine, witnessed by $0,1,3,4,11,13,14,16,20$. The upper bounds use the residual and full indicator constraints, respectively. This is a finite obstruction to freezing the zero sites, with no claim that $\sigma$ is small here.
- **Limits of (45).** On $K_4$ the least double charge is one for any unit incident weights. The path minimum is $2/3$ with weight $1/2$ along a four-cycle and zero elsewhere, but $1/2$ with unit weights along a perfect matching only. On $K_6$ missing edge $\{3,5\}$, with vertices numbered from zero, the tested matching and ball choices delete five vertices where four suffice. These are graph tests. Neither the relaxation nor a particular rounding order should be treated as an exact rank calculation.

#### M.6 · Identical graphs can conceal different repair costs for triples

**Scope.** These are complete ordinary progression systems at the prescribed $H$, with the internal degree cap. They are **not asserted to be global optimizers**. The examples have the same size, edge count, unique optimal fractional weights up to relabelling, and isomorphic graphs in (39). Even the fraction of graph edges needed to make each graph bipartite is at most $1/H$. Yet the internal loss above the fractional price ranges from a positive fraction of the size to a vanishing fraction.

Take $t,d,U$ from L.4, $u=2^d$. Reserve coordinate zero. In the next $t$ coordinates group the positions into consecutive pairs. For even $2\le s\le t$, let $c_s$ flip the first $s$ positions of these $t$ coordinates. A good mask has weight $t$, includes coordinate zero and takes one position from each grouped pair. There are $2^{t/2}\binom{t-1}{t/2-1}>H$ choices for large $t$, since $2^t\le H<4\cdot2^t$. They come in pairs differing by $c_2$. Choose $J=(H-2)/2$ such pairs and one additional good mask.

Apply the binary linear involution $T_s x=x\oplus x_1(c_s\oplus c_2)$, where $x_1$ is the first grouped bit. It preserves the class of good masks and takes $c_2$ to $c_s$. Use the resulting $H-1$ good masks and the single exceptional mask $c_s$. Add all midpoint sites as in L.4. The masks form an antichain, since no good mask contains $c_s$. The same digit argument therefore excludes every other triple. To compare equal sizes, pad the system with $u/4-u/2^s$ isolated points from $2\cdot5^d+U$. The added sites are free, the two block indices are free and the base prevents carries between blocks. The common padded size is $u+u/4+(H-1)u/2^t$.

The endpoint graph on $U$ joins binary strings differing by one of the masks. The maps $T_s$ give graph isomorphisms, and deleting the $c_s$ matching leaves a bipartition by coordinate zero. Each endpoint has degree $H$, each good midpoint has degree $g_0=2^{t-1}$, and each exceptional midpoint has degree $M=2^{s-1}$. The fractional optimum is $u/2=e/H$. Equality in (40) forces zero at every nonendpoint and sum one on every endpoint pair. Each of the $J$ mask pairs together with $c_s$ partitions $U$ into four-site cliques, so the endpoint values are all $1/2$. Every odd-cycle transversal in (39) has size at least $u/2$.

**Exact cost.** For the full ordinary system just constructed, the minimum number of deletions is

$$
 \boxed{\displaystyle u/2+u/2^{s+1}.} \tag{50}
$$

Delete the endpoints with coordinate zero equal to one. The surviving exceptional pairs all have this coordinate zero, and their midpoints number $u/2^{s+1}$. Deleting these suffices. Equivalently the exceptional midpoints with that coordinate zero repair this particular rounding, while all $u/2^s$ exceptional midpoints meet every odd cycle for (43).

For the reverse inequality let $a,b,h$ count deletions of endpoints, good midpoints and exceptional midpoints. The $2J$ paired good matchings leave at least $2J(u/2-a)$ pairs, so $g_0 b\ge 2J(u/2-a)$ and $a+b\ge u/2$ since $g_0\le2J$. In a four-site clique with $j$ deletions at least $5-2j$ pairs survive. Sum over the $J$ partitions. Each good pair occurs at most once and each exceptional pair occurs $J$ times. Thus

$$
 J(5u/4-2a)\le g_0 b+JMh,\qquad
 2(a+b)+Mh\ge5u/4.
$$

Add $(M-2)(a+b)\ge(M-2)u/2$ to obtain $a+b+h\ge u/2+u/(4M)$. This proves (50). For $s=2$ the extra price is $u/8$. For $s=t$ it is $O(u/H)$. This also explains why M.4 permits hard labels to recur. In the endpoint graph all odd cycles use the single exceptional matching. Counting its edges alone loses the multiplicity at the **other** site of each progression. The guarded replication in L.4 is possible here as well, and L.5 still excludes the common-spacing construction as evidence for a global gap.


#### M.7 · The global score and mixed progressions

The following strengthening uses the score of other subsets of the same interval. It applies even when $X$ has linear size. First suppose $S,U$ are as in the half-integral construction of M.3. Maximality of $2|A|+u$ is unnecessary. Keep **all** residual progressions in $S\cup U$, choose two sites in $U$ from each, and now charge $1/H$ to **every** soft label, mixed ones included. For a set $L\subseteq S\cup U$ erase the progressions meeting $L$. Let $d_i^\pi$ count surviving selected pairs at $i$ with multiplicities, and set
$$
 D_\pi(L)=H^{-1}\sum_{i\in U\setminus L}(d_i^\pi-H)_+ .
$$
One may also discard a list $Y$ of soft labels, retaining their hard arcs. Let $Z'$ be (45) on the surviving sites with these conventions. Then

$$
 \boxed{\displaystyle C-r\le 2\sigma+2|L|+D_\pi(L)+|Y|/H+
        12\log(1+2u)Z'.} \tag{51}
$$

**Proof.** Write $f$ for the number of surviving progressions. Global optimality tested on $(S\cup U)\setminus L$ gives $f/H\ge |S|+u-|L|-C$. Round (45) on $U\setminus L$ and let $I$ consist of the kept sites. Each of the $f$ selected pairs meets $I$ at most once. Thus
$$
 f/H\le |I|+D_\pi(L)+|Y|/H+12\log(1+2u)Z'.
$$
The set $(S\setminus L)\cup I$ is free. Combining its size with both estimates gives (51). In particular overload is measured only at the selected surviving endpoints. Even a very high degree on $S$ does not enter this charge.

**An optimizer test for the overload.** For $V=B\cup X$ put $e_V=e_k(V)$, $s_V=C-|V|+e_V/H\ge0$ and $\Delta_V=H^{-1}\sum_{i\in V}(d_V(i)-H)_+$. Then
$$
 D_\pi(L)\le\Delta_V\le 2\sqrt{\binom{k}{2}(e_V/H)s_V}. \tag{52}
$$
Delete each overfull site of $V$ independently with probability $p$. For an edge with $j$ such sites its hit probability is at least $jp-\binom j2p^2$. The expected score gain is at least $p\Delta_V-p^2\binom{k}{2}e_V/H$, and at most $s_V$ by global optimality. Maximize the quadratic. Its maximizing probability is at most $1/(k-1)$ since $H\Delta_V\le k e_V$, with zero edges immediate.

Here $Hs_V=e_V-e-H|X|$ is precisely the surplus of mixed progressions above the insertion price. If $s_V=o(m)$ then $e_V/H=O(m)$ since $|X|\le r\le m$. Thus $\Delta_V=o(m)$. In fact $\Delta_V=0$ at $X=\varnothing$. A cheap cover alone does not imply the surplus condition.

For any fractional cover $y$ in (39), extend it by zero on $X$. Counting incidences on $V$ as in (40) gives
$$
 \sum_{i\in B}(1-d_V(i)/H)_+ y_i+
 H^{-1}\sum_{F\subseteq V}\left(\sum_{i\in F}y_i-1\right)
 \le a_X-s_V+\Delta_V. \tag{53}
$$
The sum is over progressions. In particular for $a_X\le o(m)$ and $s_V=o(m)$ the two nonnegative terms are simultaneously $o(m)$. This includes mixed edges. At half weights the number of residual edges with three or more half sites is then $o(Hm)$. As M.6 illustrates, small relative edge count by itself need not make the site repair cheap.

#### M.8 · A stronger alternative for every cheap fractional cover

Suppose $C-r\ge\alpha m$ with fixed $0<\alpha\le1$, $s_V=o(m)$, and $a_X+k\gamma m\le o(m)$ for the cover in (39). In particular the following statement applies to **any** cheap fractional cover on the optimizer itself. Call the sites used as graph vertices in (39) intermediate. For all sufficiently large $m$, one of the following must occur.

1. At least $\alpha m/(32k)$ pairwise site-disjoint unhit progressions each contain at least three intermediate sites.
2. There are $H$ families of labelled simple odd cycles in the graph of (39). Each cycle has length at most $2\ell+1$, where $\ell=\lceil48\log(1+2m)/\alpha\rceil$. In each family the full progression supports of distinct cycles are disjoint and the sum of cycle lengths is at least $\alpha m/(8k)$. In each cycle one can mark at least $\lfloor\text{length}/2\rfloor$ alternating edges so **all marked progression labels across all families are distinct**. Thus at least $\alpha Hm/(24k)$ different labels are marked. Unmarked labels may recur between families.

**Reduction from arbitrary weights.** If the first alternative fails, let $L_0$ be the union of a maximal disjoint collection of those progressions. It has size below $\alpha m/32$. Forgo $L_0\cap X$, delete $L_0\cap B$ and the certain deletions in (39). Each surviving edge must have two intermediate sites. Zero or one would give total weight below one since the small sites contribute less than $k\gamma$. Three or more would contradict maximality. Increase each intermediate weight by $k\gamma$ capped at one and reset small weights to zero. This covers the pairs. The cut proof of M.2 with unit site costs and zero pair costs yields a half-integral pair cover of no greater cost. Including all previous charges gives a half cover with
$\sigma\le a_X+k\gamma m+|L_0|$.
Here $S$ consists of the retained exterior and the new zero sites, $U$ of the half sites. Any extra sites paid in full may stay deleted. Every remaining progression uses precisely two sites of $U$, and its label is present in the original graph. By (52) we have $2\sigma+\Delta_V\le\alpha m/4$ for large $m$.

**Packing proof.** Apply (51) to this system. For any further $L,Y$ with $2|L|+|Y|/H<\alpha m/2$, there must be opposing paths using at most $\ell$ soft steps in total. Otherwise the constant length $1/\ell$ is feasible, and the last term of (51) is at most $\alpha m/4$ because the residual pair count divided by $H$ is at most $(u+\Delta_V)/2\le m$ for large $m$. This contradicts the gap.

A path between complementary literals projects to an odd closed walk, with alternating hard and soft steps and length at most $2\ell+1$. Cut out even closed portions, or retain a shorter odd closed portion, until a simple odd cycle remains. Alternation along the resulting linear list persists, with at most one seam when closed. Mark a nonadjacent subset of $\lfloor\text{length}/2\rfloor$ soft steps. The progression labels within a simple cycle are different because each label selected only one pair.

Build the families in order. Use as $Y$ all earlier marked labels and as $L$ the full supports already used in the current family. Before the target total length is reached, $|L|<\alpha m/8$. Allowing overshoot by one cycle per finished family, $|Y|/H\le\alpha m/(8k)+2\ell+1<\alpha m/4$ for large $m$. Thus another cycle is available. Each cycle marks at least one third of its edges. This proves the claim. The same proof works if $2\sigma+D_\pi(L)\le\alpha m/4$ is established directly for the required erasures and the surviving pair count is at most $Hm$.

**Why the internal degree cap cannot exclude the second alternative.** In M.6 every site-disjoint family of labelled odd cycles has at most $u/2^s$ cycles since each uses an exceptional midpoint. Conversely one can build $H$ families, each with $\lceil u/(128M)\rceil$ disjoint four-site cliques including their full progression supports, using distinct good edges throughout. There are $Ju/4$ candidate cliques across the partitions. Each uses at most ten sites. An endpoint occurs in $J$ cliques, a good midpoint in at most $g_0$, an exceptional midpoint in at most $MJ$. A new clique therefore excludes at most $10MJ$ candidates within its family. Permanently exclude just the chosen clique between families, since each paired good edge occurs in only one candidate. Greedy choice works for large $t$ because
$$
 (H+10MJ)\lceil u/(128M)\rceil < Ju/4
$$
using $H\le3J$, $M\ge2$ and $M=o(u)$. With vertices $x,y=x\oplus a,z=x\oplus b,h=x\oplus c_s$ for a paired $a,b$, the two paths
$K_x\to D_h\to K_y\to D_x$ and $D_x\to K_y\to D_z\to K_x$ use only good soft steps. Their triangles permit the required markings. For $s=2$ these families have linear total cycle length per family despite the exceptional matching having only $u/2$ edges. For $s=t$ even the upper bound multiplied by $O(\log N)$ is $o(u)$ since $2^t>H/4$. This is an obstruction to deducing the desired exclusion from the degree bound and fractional equality alone.

**Remaining step.** Neither the required cheap cover nor the exclusion of the two alternatives has been proved for genuine optimizers at exceptional lengths. The full-site multiplicities matter even for the unique minimizing weights. Repeating an unlabelled odd-cycle count or improving the fractional price in isolation misses that issue. A useful new test would bound how many *different* ordinary progressions can serve as the marked edges while the complete supports stay disjoint within each family. It must also handle the first alternative and the possibility that every fractional cover is expensive.

### N. A change of price and a test at every cardinality

**Result.** A1 failure at the original price forces a different kind of witness on the **same interval**. There is a genuine optimizer at a real price $v\le H^{1+o(1)}$ for which the progression count has a supporting power of growing exponent. In particular, cheap internal fractional deletion is impossible there. At that price no exterior set simultaneously gives a cheap fractional deletion and small insertion surplus as in M.8. This identifies a missing case in the proposed route through (39). It does not establish failure or prove A1. The new price may be above $H$.

#### N.1 · Comparing two prices at the same length

For real $t>0$ write $F(t)=C_t(N)$. Then $F(t)=r$ for $t\le1$, since deleting one site per edge suffices. Uniformly for $t>0$ and $u\ge1$,

$$
 F(ut)\le F(t)\exp\!\big(O(\sqrt{\log(2u)})\big). \tag{54}
$$

Here is a direct proof. Let $M=\lceil u\rceil$ and choose a triple-free $A\subseteq[M]$ of size $M\exp(-O(\sqrt{\log(2M)}))$. For completeness, take $j=\lceil\sqrt{\log M}\rceil$ for large $M$ and $a=\lfloor M^{1/j}/2\rfloor$. In base $2a$ take $j$ digits from $[a]$ and keep a largest level of the sum of their squares. There are at most $ja^2+1$ levels. Equal squared norms forbid a nonconstant midpoint by strict convexity, and addition has no carries. Bounded $M$ is absorbed by the constant.

On the unit circle use intervals $[i/(4M),i/(4M)+1/(16M))$ for $i\in A$. Choose independent uniform phases $\alpha,\beta$ and retain a site $x$ of an optimizer for $F(ut)$ when $\alpha x+\beta$ belongs to their union modulo one. Its retention probability is $p=|A|/(16M)$. In any surviving progression the first three interval indices must satisfy the exact midpoint equation. After scaling by $4M$ the error is less than $1/2$, and the index discrepancy is smaller than $4M$, excluding wraparound. Thus the first two indices agree. The two phases at distinct sites are independent uniform, since their difference is uniform and the first is uniform conditional on $\alpha$. The survival probability of an edge is at most $p/(16M)\le p/u$. The expected score at $t$ is at least $pF(ut)$. This proves (54).

#### N.2 · Selection and the supporting power

Assume $F(H)\ge(1+\delta)r$ on an unbounded sequence, with fixed $\delta>0$. Write $L=\log H$. Take an integer $J\to\infty$ with $J^2=o(L)$, for instance $\lfloor\sqrt L/\log L\rfloor$ eventually. Write $D=J+1$, $s=1/J$, $\lambda=\min(\delta/8,1/8)$ and
$$
 W(t)=1+\lambda\left(\frac{\log(1+t^s)}{\log(1+H^s)}+(t/H)^s\right).
$$
Choose $v>0$ maximizing $F(t)/W(t)$. A maximum exists by comparison with $H$, the limit $r$ at zero, and the limit zero at infinity. Thus $v>1$, and $F(v)\ge F(H)/(1+2\lambda)\ge(1+\delta')r$ for some fixed $\delta'>0$. If $v>H$, (54) gives
$\lambda(v/H)^s\le(1+2\lambda)\exp(O(\sqrt{\log(2v/H)}))$.
Hence $\log^+(v/H)=O_\delta(J^2)$.

Take **any** optimizer $B$ at $v$ and write $m=|B|$, $e=e_k(B)$, $d=e/v$, $C=F(v)$, $\beta=d/C$. Its own smooth ratio $(m-e/t)/W(t)$ attains its maximum at $v$. Differentiating this one branch, without differentiating the envelope, gives

$$
 \beta=\frac{vW'(v)}{W(v)},\qquad
 \frac{c_\delta}{L}\le\beta\le\frac1J. \tag{55}
$$

The upper bound follows from $x/(1+x)\le\log(1+x)$. For $1<v\le H$ the derivative of the log term in log price is at least $s/(2\log(1+H^s))\gg1/L$ before multiplication by $\lambda$, and $W(v)\le1+2\lambda$. For $v\ge H$ the log ratio in $W$ is at most $(v/H)^s$ by concavity. The power term alone then gives $\beta\gg_\delta 1/J$. All optimizers have the same $e,m$.

Since $W$ is concave as a function of $t^s$, its tangent gives for **every** $t>0$
$$
 F(t)\le C+Jd\big((t/v)^{1/J}-1\big). \tag{56}
$$
For any $Y\subseteq[N]$ write $j=|Y|$. In (56) put $t=vz^J$ and use its lower bound $j-e_k(Y)/t$. Maximizing $z^J(j-m+Dd-Jdz)$ over positive $z$ gives

$$
 \boxed{\displaystyle e_k(Y)\ \ge\ e\left(1+\frac{j-m}{Dd}\right)_+^D.} \tag{57}
$$

For a positive bracket the maximizing $z$ is the bracket itself. Otherwise the lower bound is zero. Conversely (57) for all $Y$ implies (56) by optimizing the resulting score over real cardinalities. Thus the finite test is a supporting line to the minima of $e_k(Y)^{1/D}$ at size $m$. Unlike a test on the two adjacent sizes it compares all cardinalities at once. Taking a maximum free set and using $e\ge m-r$ gives
$$
 m-r\ge Dd,\qquad D\le v\le H\exp(O_\delta(J^2)).
$$
In particular $d=o(m)$ and $m-r\gg_\delta m$. By (54) and the sphere lower bound for $r$, $d=N^{1-o(1)}$. The bound $m=o(N)$ follows as in I.1 at polylogarithmic prices.

#### N.3 · Consequences for (39) and M.8

Apply L and M at the selected real price $v$ wherever integrality of the price is unnecessary. The ordinary fractional cover of the internal edges has cost at least $(m-r)/k$ by taking every site with weight at least $1/k$. Thus any fractional deletion for a free exterior $X$ obeys
$$
 a_X\ \ge\ (m-r)/k-d-|X|.
$$
Define $V=B\cup X$ and $s_V=C-|V|+e_k(V)/v$. By (57), with $x=|X|$,
$$
 s_V\ \ge\ d\left[\left(1+\frac{x}{Dd}\right)^D-1\right]-x
 \ \ge\ \frac{D-1}{2D}\frac{x^2}{d}. \tag{58}
$$
Consequently $s_V=o(m)$ forces $x=o(m)$ and $a_X\gg_{\delta,k}m$. Conversely $a_X\le o(m)$ requires $x\gg_{\delta,k}m$ and $s_V/m\to\infty$. This holds simultaneously for every optimizer at this price. It rules out using the two small-cost assumptions of M.8 together on these witnesses. The original-price implication in M.8 is intact.

The obstruction concerns many progressions even if prices are capped. Put $b_k=(1-1/k)^k$, $q=1/b_k$, $\kappa=q-1$. For arbitrary $0\le y_i\le1$ on $B$, put $R=\sum_{F\subseteq B}(1-\sum_{i\in F}y_i)_+$ over the internal edges. Then

$$
 \sum_i y_i+\frac{\kappa R}{v}
 \ \ge\ J(1-q^{-1/J})d
 \ =\ \big(k\log(k/(k-1))-o(1)\big)d. \tag{59}
$$

Indeed delete independently with probabilities $y_i$. For a sum of probabilities $z$ on an edge its survival probability is at most $(1-z/k)^k$ by arithmetic-geometric mean. The chord on $[0,1]$ and monotonicity thereafter bound this by $b_k+(1-b_k)(1-z)_+$. Compare the expected score at $v/q$ to (56), using $q b_k=1$. Rearranging gives (59). By finite linear programming duality the minimum on the left equals the maximum total edge weight subject to incident weight at most one per site and individual weights in $[0,\kappa/v]$. Indeed introduce one nonnegative slack per edge with coefficient $\kappa/v$ to complete the cover. Site variables can be truncated at one. The uniform assignment $1/v$ has mass $d$ by the degree bound. The factor in (59) exceeds one by a fixed amount. This is stronger than just finding a large matching of sparse, isolated edges.

#### N.4 · Growth of mixed progressions and wrap counts

There is an all-subsets consequence of (57) beyond the linear fold test (25). Fix $0<c<1$ and let $Y$ be any random subset of the same interval, with no independence assumed, such that $\mathbb E|Y|\ge (1+c)m$. By convexity,

$$
 \mathbb E e_k(Y)\ \ge\ e\left(1+\frac{cm}{Dd}\right)^D
 \ \ge\ \frac{vm}{D}(1+c)^D \qquad(c(D-1)\ge1). \tag{60}
$$

Indeed $z=Dd/m\le1$ and $z(1+c/z)^D$ is decreasing on $(0,1]$ under this condition. Thus the lower bound exceeds $vm$ by a factor tending to infinity, despite the possibility that $e/(vm)$ tends to zero.

Use the periods and active words from I.1. Delete the $c_P$ collisions and at most $m/32$ further sites arbitrarily, assuming $c_P\le m/32$. Translate the remaining residues uniformly and take **all** representatives as in I.1. The expected size is at least $(8/7)(15/16)m=(15/14)m$. Every remaining ordinary progression or active wrap contributes at most $N$ target progressions over the $P$ translations. Thus with $w$ the number of remaining active wraps,
$$
 w\ \ge\ \frac{vm}{D}\left[\frac34(15/14)^D-1\right]. \tag{61}
$$
The $e$ ordinary progressions contribute at most $vm/D$ after division by $N$. This estimate holds simultaneously after **any** such further deletions. In particular put $A_D=[(3/4)(15/14)^D-1]/D$. For large $D$ a maximal wrap packing with degree cap $\lceil v A_D\rceil$ has at least $vm A_D/(32k)$ words. Otherwise fewer than $m/32$ sites are saturated, and removing them leaves at most the number of selected words, contrary to (61). Only $O(m)$ periods can have too many collisions, by counting pairs. This improves the forced wrap multiplicity at the selected price. The boundary word counts can be much larger still, so this supplies no contradiction by itself.

#### N.5 · A simultaneous comparison across lengths

One can instead select a nearby interval and get (57) and a strengthened partition comparison on **one** optimizer. This second choice changes the length. Start from a failing $N_0$, use $H_0=H(N_0)$ in $W$, $L=\log H_0$, and maximize
$$
 \frac{C_t(n)}{r_k(n)W(t)}\exp(-\zeta|\log(n/N_0)|),
 \qquad n\ge1,\quad t>0,\quad \zeta=(\log N_0)^{-1/2}.
$$
By (54) with base price one, the ratio without the length penalty is uniformly bounded for fixed $H_0$, and tends to zero as $t\to\infty$. Prices at most one cannot win. A maximum is attained. At the winning length $N$, comparison with price $H_0$ gives the same upper bound on $v$ as in N.2. Using (54) once more, $|\log(N/N_0)|=O_\delta(\sqrt{L\log N_0})$, so $H(N)/H_0=1+o(1)$. The proof of (55)–(59) on this interval is unchanged. Here it is $C_v(N)/r_k(N)$ that retains a fixed excess. We do not assume excess at $H(N)$ on this new length.

Partition $[N]$ into arithmetic progressions of lengths $n_i$. Write $m_i,e_i$ for the optimizer's size and internal edge count within part $i$, $p_i=e_i/e$, and
$$
 w_i=\frac{r_k(n_i)}{r_k(N)}\exp(\zeta|\log(n_i/N)|),\qquad
 W_0=\sum_i w_i,\qquad \xi=Dd/m.
$$
Every part can be tested at its own price $t_i>0$. From maximality and the same tangent as (56),
$m_i-e_i/t_i\le w_i[C+Jd((t_i/v)^{1/J}-1)]$.
Optimizing with $t_i/v=(p_i/w_i)^{J/D}$, or taking the limit at zero, yields

$$
 \frac{m_i}{m}\le(1-\xi)w_i+\xi w_i^{1-1/D}p_i^{1/D},
 \qquad
 1\le(1-\xi)W_0+\xi\sum_i w_i^{1-1/D}p_i^{1/D}. \tag{62}
$$

Hölder bounds the sum by $W_0^{1-1/D}(\sum p_i)^{1/D}$. In particular with $\pi=\sum_i p_i$ the fraction of edges that stay within parts, $W_0-1\ge \xi(1-\pi^{1/D})$ since $W_0\ge1$. This uses the whole distribution of the internal edges before the Hölder step. For block lengths with $|\log(n_i/N)|\le(\log N_0)^{1/3}$ the inflation in $w_i$ is $1+o(\beta)$ uniformly. As $\pi$ decreases, the improvement in (62) over pricing every part at $v$ can be large. The inequality does not say that the sum of the smaller ranks is close to the original rank.


#### N.6 · Minima anchored at or above the free maximum

There is a finite formulation that avoids choosing a differentiable weight. For $r\le a<N$, real $D>1$, choose $B$ minimizing
$$
 \frac{e_k(Y)}{(|Y|-a)^D}\quad (|Y|>a),\qquad
 x=m-a,\quad v=\frac{De}{x},\quad J=D-1. \tag{63}
$$
Every minimizer is a genuine optimizer at its own price $v$. Indeed (57) holds by definition with $Dd=x$. The tangent to the convex power gives the score bound at $v$, with strict loss at every other cardinality. More precisely
$$
 \max_{t>0}\frac{F(t)-a}{t^{1/J}}=
 \frac{J}{D}\left(\frac{x^D}{De}\right)^{1/J},\qquad
 F(t)-a\le\frac{Jx}{D}(t/v)^{1/J}. \tag{64}
$$
For each positive excess $j-a$ maximize $(j-a-g/t)t^{-1/J}$ at $Dg/(j-a)$, where $g=e_k(Y)$. The finite maximum over sets commutes with the maximum over prices. Sizes at most $a$ cannot win. Ties in (63) between different sizes thus give different prices.

**Anchoring exactly at $r$.** Under A1 failure take $a=r$. For every $J\ge L$ with $J^2=o(\log N)$, (64) gives
$F(v)-r\ge(F(H)-r)(v/H)^{1/J}\ge\delta r/\exp(1)$
since $v\ge D$. For $v\ge H$ the same comparison and (54) give $\log(v/H)=O_\delta(J^2)$. Hence $v=N^{o(1)}$, $m-r\gg_\delta m$, and $d=(m-r)/D$. The inequality (57) now passes through the exact free maximum. This permits much larger exponents at the cost of a weaker upper bound for $v$. The optimizer is interior eventually, since the full interval has order $N^2$ edges and $v=N^{o(1)}$.

**A positive measure of choices at smaller exponents.** Put $h=\delta r/2$ and take $a\in[r,r+h]$. For all these choices $F(H)-a\gg_\delta F(H)$. Thus $D\le v\le H\exp(O_\delta(J^2))$ for every minimizer. Define $P(a)=\max_{|Y|>a} (|Y|-a)/e_k(Y)^{1/D}$. This is a positive maximum of finitely many affine functions, also allowing nonpositive branches from sets with positive edge count. Its logarithmic derivative off the finitely many corners is $-1/(m-a)$. Winning sizes are nondecreasing with $a$, since the slopes $-e^{-1/D}$ increase and the minimum count is nondecreasing in size. At a switch the two excesses and counts satisfy $e_2/e_1=(x_2/x_1)^D$, so the price jumps by $(x_2/x_1)^{D-1}$. Between switches it increases as $1/(m-a)$.
$$
 \int_r^{r+h}\frac{da}{m(a)-a}
 =\log\frac{P(r)}{P(r+h)}
 \le \log 2+\frac{L}{J}. \tag{65}
$$
To see the bound, if a minimizer at $r$ has $m-r\ge2h$, using it at $r+h$ gives ratio at most two. Otherwise $e\ge m-r$ gives $P(r)\le (2h)^{J/D}$. At $r+h$, (64) tested at $H$ gives $P(r+h)^D\ge D(Dh/J)^J/H$. This proves $\log 2+L/J$ in (65).

For $1\le J\le L$, on at least half this interval of anchors in Lebesgue measure one has $m-a\ge h/[2(\log 2+L/J)]$. Since $m=(m-a)+a$, this yields $d/m\gg_\delta 1/L$ there. Thus for $J\to\infty$, $J^2=o(L)$ one recovers the size and price estimates of N.2 on a whole range of choices. Multiple choices may describe the very same set. Neither this argument nor N.2 guarantees a contact at $H$.

One may start with the already selected lengths in B1 before applying either fixed-length construction. The shorter-length density inequalities of B1 persist at those lengths. The additional comparisons of N.5, which choose a new length, do not follow from this observation.

#### N.7 · A necessary endpoint inequality and two failed shortcuts

Write $E= e_k([N])$. At any interior contact in (57), $r<m<N$, the inequality at $j=N$ and $Dd\le m-r$ imply
$$
 e(N-r)^D\le E(m-r)^D. \tag{66}
$$
Thus a strict reverse inequality at every interior size excludes the contact. By (63) at $a=r$, the strict reverse inequality at every interior size is **equivalent** to the full set being the sole minimizing size in (63). A single interior set meeting (66) guarantees an interior minimizing size, even if that particular set is not a minimizer. This statement has no bound on the resulting price.

**Checking nearby sizes is insufficient.** For triples on $[8]$ the minima at sizes four through eight are $0,1,2,6,12$. Take $B=\{0,1,3,4,6,7\}$, $m=6$, $e=2$. It wins throughout $1\le v\le4$. At $v=2$, $D=4$, both neighboring sizes pass (57), but the free maximum fails it. At $v=4$ every smaller size passes, yet size seven fails since $6<2(3/2)^4$. These are tests on genuine optimizers.

**A uniform packing is insufficient.** Without (56), the same deletion proof as for (59) still gives a lower bound $v(F(v)-F(v/q))$ on packing mass in units with site budget $v$ and edge cap $q-1$. At $N=8$ and $v=4$, $q=27/8$, the two disjoint edges attain this bound $19/4$ by using the full cap on both. Here $F(4)=22/4$ and $F(32/27)=138/32$.

At $N=19$ take $B=[19]\setminus\{8,9\}$, with 49 triples and largest degree 13. Then $F(14)=189/14$ is attained by $B$ and $F(112/27)=1078/112$ by $[19]\setminus\{6,7,8,9,10,14\}$. The necessary mass is $217/4$, exceeding the best uniform mass $49\cdot14/13=686/13$. The nonuniform feasible weights are in the certificate file for triples. This refutes uniform allocation as a general proof of the comparison.

#### N.8 · Dense triples and a counterexample to extending the cubic test

Here $k=3$, $E=\lfloor(N-1)^2/4\rfloor$. At $N=81$ the independently computed rank is 22. Delete just site 40 from the full interval. The result has size 80 and $1520$ triples. It is the unique optimizer at price 79. Site 40 has degree 80 and every other site has degree at most 78, so any further deletion costs more than it saves, even before accounting for repeated hits. Yet
$$
 1520\cdot59^3 < 1600\cdot58^3.
$$
This disproves the strict reverse of (66) for $D=3$. It also forces some interior minimizer in (63) at $D=3$, without identifying that minimizer with the price-79 example.

**An exact dense range.** For $h\ge1$ and $N\ge7h+3$, deleting $h$ consecutive sites as centrally as possible minimizes the remaining triple count among **all** deletions of size $h$. Let $M_h$ be the sum of the $h$ highest full-interval degrees. The minimum is
$$
 E-M_h+h(h-1). \tag{67}
$$

Here are the details. For a deletion set $Z$ let $O$ count ordered pairs of distinct sites $i,j\in Z$ with $2i-j\notin[N]$, and let $P$ count unordered same-parity pairs in $Z$. Pair inclusion-exclusion gives the remaining count
$$
 E-\sum_{i\in Z}\deg(i)+h(h-1)-O+P-e_3(Z).
$$
Each same-parity pair can serve as endpoints only once, so $P\ge e_3(Z)$. For a central interval of deletions equality holds and $O=0$. The degree at $i$ is $\lfloor i/2\rfloor+\lfloor(N-1-i)/2\rfloor+\min(i,N-1-i)$. It is nonincreasing in distance $d_i=|i-(N-1)/2|$ from the center. Apart from a common constant it equals $-d_i$ plus an error in $[-1,0]$. Match missing central sites to displaced ones. Each missing central site has distance at most $h/2$. Consequently
$$
 M_h-\sum_{i\in Z}\deg(i)\ \ge\ \sum_{i\in Z}(d_i-R)_+,\qquad R=h/2+1.
$$

It remains to bound $O$ by the right side. Put $b=h-1/2$, $u_i=(d_i-R)_+/b$, $t_i=\min(1,3u_i/2)$ and take signs $\epsilon_i$ by side of the center, assigning a central site either sign. For each unordered pair let $o_{ij}$ count its failed extrapolations in both directions. We claim
$$
 o_{ij}\le u_i+u_j-\tfrac23\epsilon_i\epsilon_j t_i t_j.
$$
Indeed a failure at $i$ implies $2d_i+d_j\ge(N+1)/2\ge3R+2b$, whence $2u_i+u_j\ge2$. On the same side there can be at most one failure and it requires $2d_i\ge(N+1)/2$, giving $u_i\ge1$. The subtracted term is at most $u_j$, which also handles no failures. On opposite sides a single failure is covered by $u_i+u_j\ge1$. For two failures order $u_i\le u_j$. Then $u_j\ge2/3$ and $2-u_i-u_j\le\min(u_i,2/3)=(2/3)t_i t_j$.

Sum over unordered pairs and use $(\sum_i\epsilon_i t_i)^2\ge0$. This gives $O\le(h-1)\sum u_i+\sum t_i^2/3\le b\sum u_i$, as required. The formula need not persist far outside the stated range. At $N=44$, $h=12$ the central deletion leaves 120 triples, while deleting $\{16,\ldots,26,35\}$ leaves 119.

**Even the fourth power eventually fails on genuine optimizers.** Take $v=39N/40$ and $N\to\infty$. If an optimizer omits $h$ sites, its score gain over the full set, multiplied by $v$, is at most $Nh/40-(h^2-1)/4$. This follows from $\deg(i)\le N-d_i$ and the sum of the $h$ smallest distances. Hence $h\le N/10+O(1)$, where (67) applies eventually. Uniformly there $M_h=Nh-h^2/4+O(N)$ and the optimal gain divided by $N^2$ in the same units is the maximum of $y/40-5y^2/4+O(1/N)$, $y=h/N$. Thus every optimizer has $y\to1/100$. Since $r/N\to0$, the two normalized sides in (66) tend respectively to $1-4y+5y^2$ and $(1-y)^4$ at $y=1/100$. The former is strictly smaller. These prices are of order $N$, well outside N.2.

**Every fixed exponent has a limitation.** For any fixed $D>1$, take a large fixed $M$ and a triple-free $A\subset[M]$ of size $s=M\exp(-O(\sqrt{\log M}))$ as in N.1. In $N=2MT$ use $Y=2T A+[T]$. A triple must have all three high digits equal because the error in the low digits is at most $2(T-1)$. Thus $e_3(Y)=s\lfloor(T-1)^2/4\rfloor$. As $T\to\infty$ its fraction of all triples tends to $s/(4M^2)$, strictly below $(s/(2M))^D$ for sufficiently large $M$. The last quantity is the limit of $((|Y|-r)/(N-r))^D$. Hence (63) has an interior genuine optimizer for arbitrarily large $N$ at every fixed $D$. Taking a diagonal sequence even permits $D\to\infty$. No bound of the required scale on $v$ follows. One must use the price restriction or other information in addition to the mere existence of a supporting power.

#### N.9 · Two ways to certify finite ranges for triples

**Retaining parity counts.** To lower-bound $e_3(Y)$, keep a table indexed by the number of even and odd occupied sites. The progressions of even step contribute the internal counts in the two parity rows. For odd step and even endpoints, write the endpoints as $4i,4j+2$. Their midpoint is $2(i+j)+1$. Thus a pair of occupied endpoint classes of sizes $a,b$ gives at least
$$
 \max_{0\le t\le\min(a,b),\ t\text{ integer}} t(a+b-h-t) \tag{68}
$$
such triples, where $h$ is the number of unoccupied odd sites. Order both lists increasingly. In their rectangular array of sums take the top row followed by the rest of the right column, then repeat in the remaining rectangle. In each disjoint path the sums strictly increase, so at most $h$ are forbidden. The first $t$ paths have $t(a+b-t)$ entries. For odd endpoints the argument is identical with a shift of one in the midpoint index.

For each parity row minimize its internal bound plus (68) over all splits into the two endpoint classes, using the known hole count in the opposite row. Add the two minima. Also split the full interval into two consecutive parts in every possible way. For each cut minimize the sum of the shorter scalar bounds over the size split, then maximize over cuts. Take the strongest of these bounds, $m-r$, (67) when applicable and exact minima when available. This proves by induction the recursion in `propagate.py`. A failed lower bound merely leaves a cell undecided.

**A much longer range at higher powers.** The following proof uses only two short rank tables and elementary arithmetic. Write $\alpha=m/N$, $z=(m-r)/(N-r)$ and $g=e_3(Y)$ for $r<m<N$. In particular $0<z\le\alpha<1$.

Take a block length $\ell$ and put $\rho=r_3(\ell)/\ell$, $p=\lfloor(\ell-1)/2\rfloor$ and $b\ge\max_{0\le i<\ell}(r_3(i)-\rho i)$, $b>0$, with $r_3(0)=0$. Partition each residue class of stride $j$ into full consecutive blocks of length $\ell$ and a remainder. At least $f-bj$ triples are internal to these blocks, where $f=m-\rho N$, by deleting one site per triple in each block. For different $j$ the same triple of step $d$ is counted at most $p$ times since $d=ji$ with $1\le i\le p$. For $f>0$ sum over $1\le j\le Q=\lfloor f/b\rfloor$ to get
$$
 pg\ge Qf-bQ(Q+1)/2\ge f(f-b)/(2b).
$$
The last inequality uses $0\le f-bQ<b$. If $f\ge2b$ use $E<N^2/4$. If $0<f<2b$ use $g\ge1$. Together they yield
$$
 g/E\ge (\alpha-\rho)^2/\max(pb,b^2). \tag{69}
$$

For smaller densities fix $a<1$ with $\alpha\le a$ and put $t=z/\alpha$, $y=r/m$. A random subset of $Y$ obtained with retention probability $u$ gives $r\ge um-u^3g$. Testing $u=3r/(2m)$ when $y\le2/3$, and using $g\ge m-r$ otherwise, gives
$$
 g\ge \frac4{27}\frac{m-r}{y^2}
 =\frac4{27}Nz\,\frac{(1-\alpha)(1-\alpha t)}{(1-t)^2}
 \ge\frac4{27}Nz\,\frac{(1-a)^2}{(1-t)^2}.
$$
Here $y=(1-t)/(1-\alpha t)$. Since $t^{D-1}(1-t)^2$ is maximized at $(D-1)/(D+1)$, this proves $g>E z^D$ whenever
$$
 N\le \frac4{27}(1-a)^2(D+1)^2
       \left(\frac{D+1}{D-1}\right)^{D-1} a^{1-D}. \tag{70}
$$
Strictness uses $E<N^2/4$.

For the remaining densities set $D\ge24$. Use the first row below on $[a,3/5]$ and the second on $[3/5,4/5]$. At both endpoints of each range (69) strictly exceeds $\alpha^{24}$ by rational comparison. The ratio of the right side of (69) to $\alpha^{24}$ has no interior minimum, by logarithmic differentiation. For $\alpha\ge4/5$ and $N\ge10$, the maximum degree is at most $N-1$ and $N(N-1)/E\le9/2$. Thus $g/E\ge1-(9/2)(1-\alpha)>\alpha^{24}$ by concavity of the difference and equality at one. For smaller $N$ use $16(8/9)^{24}<1$.

<!-- RANGE -->
| $\ell$ | $r_3(\ell)$ | $b$ | $p$ |
|---|---|---|---|
| 142 | 33 | 7 | 70 |
| 21 | 9 | 2 | 10 |

Use $a=33/142+1/4000=66071/284000$. Substitution into (70) at $D=24$ excludes every interior contact through **$N=136,622,166,673,067,056$** for triples. Larger exponents only weaken the right side of (66), so the exclusion persists on that range. This is a deduction from finite rank computations, without enumeration at the final length. It gives no asymptotic bound at the exponents selected by N.2. The failure mechanism at the end of N.8 prevents fixing the exponent permanently.

#### N.10 · Many ordinary progressions with controlled degrees at once

**A finite comparison.** Fix any $B$ of size $m$ and any $w>0$, and write $\Delta_w=(m-F(w))_+$. In the internal hypergraph give each site capacity one and each edge capacity $1/(kw)$. Then
$$
 \min_{0\le y_i\le1}\left(\sum_i y_i+\frac{1}{kw}
       \sum_F(1-\sum_{i\in F} y_i)_+\right)\ge\frac{\Delta_w}{k}. \tag{71}
$$
Indeed take one uniform random threshold on $[0,1/k]$ and delete sites with $y_i$ above it. The expected deletion count is at most $k\sum_i y_i$. An edge survives with probability $(1-k\max_{i\in F}y_i)_+\le(1-\sum_{i\in F}y_i)_+$. Compare the expected remaining score at $w$ with $F(w)$. This proof uses all the edges and a **shared** threshold. The coefficient $1/k$ cannot increase uniformly over intervals, even for genuine optimizers. For $w=1$ and $B=[N]$ the constant choice $y_i=1/k$ costs $N/k$, whereas $\Delta_1=N-r$. The full interval is optimal at prices above its maximum degree.

There is also an integral statement. For every positive integer $T$ and **every** inclusion-maximal collection $G_T$ of distinct ordinary edges of $B$ with degrees at most $T$,
$$
 |G_T|\ge (T/k)\Delta_{T/k}. \tag{72}
$$
If $s$ vertices have saturated degree, at least $Ts/k$ selected edges touch them. Every edge avoiding them is selected, and there are at least $(T/k)(m-s-F(T/k))$ such edges. These two counts are disjoint. One may choose all $G_T$ nested simply by extending a previous collection as the cap increases, with no nesting assumption on optimizers.

**Making this substantial over many caps.** Return to failure of A1 and $J=\lfloor\sqrt{L}/\log L\rfloor$ for large $L$. In the fixed-length selection of N.2 use
$$
 A(t)=\log(1+\log(1+t)),\quad U=A(H),\qquad
 \widetilde W(t)=W(t)+\lambda A(t)/U.
$$
Since $\widetilde W(H)=1+3\lambda<1+\delta$, a fixed excess persists at the winning $v$. The earlier price upper bound still holds by (54). Differentiation at $v$ gives $d/C=O(1/J+1/U)=o(1)$ since $tA'(t)\le1$. Therefore $v\to\infty$ by $e\ge m-r\gg_\delta m$.

In fact (56) and (57) hold here with $J$ replaced by $K=\min(J,\lfloor\log v\rfloor)$ and $D=K+1$. For the old terms the tangent bound follows by concavity in $t^{1/K}$. For the new term $A(\exp u)$ has decreasing derivative for $u\ge1$ since $\exp u\ge1+\log(1+\exp u)$ there. Thus for $t\ge\exp(1)$ use its tangent in log price and $\log(t/v)\le K((t/v)^{1/K}-1)$. For smaller $t$, $A(v)-A(\exp(1))\to\infty$ while $K vA'(v)\le1$, so the same upper tangent holds. This gives the supporting power on the very same witness.

For every $0<\epsilon\le1$ simultaneously we have
$$
 \Delta_{v^{1-\epsilon}}\ \gg_\delta\
       \frac{\epsilon m}{U},\qquad U\sim\log\log H. \tag{73}
$$
For $v\le H$, $A(v)-A(v^{1-\epsilon})\gg\epsilon$ by the derivative at $\log v$ integrated over at least the last $\epsilon\log v/2$ units of log price. Use the maximum ratio comparison with $\widetilde W(v)\le1+3\lambda$. For $v>H$ the power term is a fixed fraction of $\widetilde W(v)$ by concavity of the two log expressions in $t^{1/J}$ above $H$ and their tangent bounds there. Its proportional drop is $1-\exp(-\epsilon\log v/J)\gg\epsilon$. In both cases $C\sim m$.

Consequently the **same** optimizer admits nested collections with $|G_T|\gg_{\delta,k} T m/U$ for every integer $1\le T\le\sqrt v$. More generally replace $\sqrt v$ by $v^{1-\epsilon}$ and include the factor $\epsilon$. For fixed $\epsilon$ one can also obtain $\lfloor v^{1-\epsilon}\rfloor$ matchings with no repeated edge between them, each of size $\gg_{\delta,k,\epsilon}m/U$. Indeed put $w=v^{1-\epsilon}$ and ask for $\lfloor\Delta_w/(k+1)\rfloor$ edges per matching. Remove previously used edges. If a maximal new matching is too small, its sites meet all unused edges. Removing those sites leaves fewer than $w\lfloor\Delta_w/(k+1)\rfloor$ edges, whereas the score bound forces at least that many. The same sites can recur in different matchings.

**Testing the coefficient in (72).** Replacing $T/k$ outside the gap by $T/(k-1)$ fails even on a genuine optimizer. Take $B=[7]$, $k=T=3$ and the four triples $(1,2,3),(2,3,4),(2,4,6),(3,4,5)$. Sites $2,3,4$ are saturated, and every unselected triple meets them. Here $F(1)=4$, so the proposed strengthened bound is $9/2>4$. The full set wins for instance at price 7.

This gives a sufficient way to finish A1. Rule out (73) or its matching consequence for every such optimizer. The loss $U$ is unbounded, and none of these bounds forces a free set of size $m-o(m)$. The degree cap and the supporting power alone give no such rounding step.

#### N.11 · Why a subpolynomial price alone is insufficient

**A counterexample to a stronger target, for triples.** Replacing the specific price in A1 by an arbitrary $N^{o(1)}$ is false. There are genuine optimizers with a growing supporting exponent as in (57), the simultaneous packing conclusion of N.10 and $m=o(N)$, for which $C_v(N)/r_3(N)$ tends to infinity. The prices obtained below grow faster than every fixed power of $\log N$. This construction does **not** test the original polylogarithmic price.

First, there is an exact finite transfer. Take positive integers $T,M$, a set $A\subseteq[M]$ and $Y=2T A+[T]\subseteq[2TM]$. Write $E_T=e_3([T])$. Then
$$
 |Y|=T|A|,\qquad e_3(Y)=E_T|A|+(T+2E_T)e_3(A). \tag{74}
$$
Indeed projection onto the large digits preserves the midpoint equation because the discrepancy from the low digits has absolute value less than $2T$. Equal high digits give the internal term. For each increasing high-digit triple the low digits may be constant or progress in either direction. In particular for $v>E_T/T$,
$$
 C_v(2TM)\ \ge\ (T-E_T/v)\, C_{(Tv-E_T)/(T+2E_T)}(M).
$$
At $v=T$ just using a free maximum in $[M]$ gives $C_T(2TM)/(2TM)\ge(3/8)\rho_3(M)$.

For the infinite sequence use the [Bloom–Sisask bound for triples](https://arxiv.org/abs/2309.02353), $\rho_3(n)\le\exp(-c(\log n)^{1/9})$ eventually. Here is the weaker simultaneous density drop already noted in B1, now combined with the score transfer. Choose successive record highs of
$-\log\rho_3(n)-(c/2)(\log n)^{1/9}$.
It tends to infinity, so these lengths $N$ are unbounded. Write $X=\log N$. For **every** $1\le M<N$, the record property and concavity give
$$
 \log\frac{\rho_3(M)}{\rho_3(N)}
 \ge\frac c2(X^{1/9}-(\log M)^{1/9})
 \ge\frac{c}{18 X^{8/9}}\log(N/M).
$$
On these same lengths, for every integer $1\le T\le N/2$, take $M=\lfloor N/(2T)\rfloor$. Embedding the product into $[N]$ gives
$$
 \frac{C_T(N)}{r_3(N)}
 \ge \frac38\frac{2TM}{N}\frac{\rho_3(M)}{\rho_3(N)}
 \ge \frac38(1-2T/N)(2T)^{c/(18X^{8/9})}.
$$
Already $T=\lceil\exp(C X^{8/9})\rceil$ for a sufficiently large fixed constant $C$ yields fixed excess. For a diverging ratio take $T=\lceil\exp(X^{8/9}\log X)\rceil$, giving $C_T(N)/r_3(N)\gg X^{c/18}$.

Now run the fixed-length selection in N.10 with reference price $T$ in place of $H$, and with fixed $\lambda=1/8$. It uses only comparison with that reference, (54) and the displayed weights. It retains at least a fixed fraction of $C_T(N)$ and gives $v\le T^{1+o(1)}$. Conversely (54) from price one implies $\log v\gg(\log X)^2$. Consequently
$$
 (\log\log N)^2\ \ll\ \log v\ \ll\ (\log N)^{8/9}\log\log N,\qquad
 \frac{C_v(N)}{r_3(N)}\longrightarrow\infty. \tag{75}
$$
Here $K\to\infty$, $e_k(B)=o(vm)$ and $m=N^{1-o(1)}$ by the sphere construction. Also $m=o(N)$, since a fixed positive density would give order $N^2$ triples by (69) using one sufficiently large fixed $\ell$, whereas $v=N^{o(1)}$. In (73) the denominator is now $A(T)$, larger than $A(H(N))$. For a fixed subdivision the density gain proved here is of order at least $X^{-8/9}$ in the logarithm. The B1 lower bound on an A1 failure sequence is of order $1/\log X$. This difference in the guaranteed rates and the larger price leave A1 and #142 open.

**The slope distinguishes these examples.** Put $L_0=\log H(N)$ with the original price from A1. For (75), both $\log v$ and the parameter $J$ formed from $T$ are $\gg(\log\log N)^2$, so $K\gg L_0^2$. Testing the supporting power at a free maximum gives $d/m\le1/(K+1)=O(L_0^{-2})$. In contrast (55) for a failure at the original price gives $d/m\gg_\delta L_0^{-1}$.

#### N.12 · A precise next test

Use the B1 lengths and then N.2, keeping the original $H(N)$. To establish A1 it would suffice to prove the following uniform statement for each fixed $\eta>0$. At $1<v\le H(N)^2$, consider genuine optimizers with $C_v(N)\ge(1+\eta)r$ satisfying (57) for $D=1+\lfloor\sqrt{L_0}/\log L_0\rfloor$. Show that
$$
 \frac{L_0}{v m}\sum_{i\in B}\deg_B(i)\longrightarrow0.
$$
Indeed the sum is $k e$ and (55) contradicts this assertion on the selected sequence. The price range may be narrowed to $H(N)^{1+o(1)}$ with the allowance in N.2. If one uses B1 in this test, take its density-gain constants from the initial failure and retain the resulting smaller fixed excess when choosing $\eta$. This is a sufficient test, still unproved. Counting edges only up to the optimizer's degree cap gives an upper bound of order $L_0$ on this expression. The high-price examples above show why it matters which logarithm appears.

### O. Complementary exchanges at a single price

**Scope.** The audit below concerns the implication from N.12 back to A1. The exchange argument is new to this record. It gives constraints at one length and one price, with a quantified cost for using approximate copies. The reduction to a graph and the shifts in O.4 concern triples. The required small average degree is still open.

#### O.1 · Audit of the selection

Let $L=L_0=\log H(N)$ and take the exponent in N.12. Suppose A1 fails by a fixed amount. On the B1 subsequence use the retained excess in N.2. The following checks matter.

1. The maximum of $F/W$ is strictly above the limiting value at zero since $W(H)=1+2\lambda<1+\delta$. Every active branch touches the same upper function $C W(t)/W(v)$ from below. Differentiating at this interior point fixes $e/v$ separately on **every** active branch. Hence $e$ and $m$ are common, even at a tie of sets. This step needs no derivative of the envelope.
2. The growth estimate gives $x/J\le O_\delta(1+\sqrt{x})$ for $x=\log^+(v/H)$, hence $x=O_\delta(J^2)=o(L)$. The tangent in (56) is taken in $t^{1/J}$. The zero bracket in (57) must be clipped. At a free maximum it gives $m-r\ge Dd$. Since $e\ge m-r$ and $e>0$, this implies $v\ge D$.
3. The exact obstruction is $L\sum_{i\in B}\deg_B(i)/(vm)=kL\beta/(1+\beta)$, bounded away from zero by (55). A uniform little-oh in N.12 would contradict this on precisely the selected sequence. N.5 and N.10 involve further choices. They are not used simultaneously here. The examples in (75) have the wrong slope scale.

The uniform version over all lengths actually needs no B1 selection. One may apply N.2 directly to any unbounded A1 failure. B1 becomes relevant if N.12 is proved only with its extra density inequalities. In N.1 the two retained phases are independent at distinct sites, and the first three retained interval indices agree, giving the needed edge probability at most $p/(16M)$. No independence of three phases is being assumed. This checks sufficiency and supplies no estimate in the missing direction.

For completeness, the large-size step in A1's reverse implication can be made uniform. At $m\ge2r$ sample a uniform $2r$-subset. Its probability of keeping a prescribed edge is at most $(2r/m)^k$. The test at $\eta=1$ therefore forces $e_k(B)/(Hr)\ge(1-o(1))(m/(2r))^k$. For $x\ge2$ the function $x-(1-\varepsilon)(x/2)^k$ is decreasing once $\varepsilon<1-2/k$, giving an upper bound $1+\varepsilon$. On $[1,2]$ sample down to the preceding point of a fixed grid in $m/r$ and then let the mesh go to zero. This audit does not reprove the separate approximation algorithm in A3.

#### O.2 · A signed cut on two actual optimizers

Fix $k=3$. For two optimizers $A,B$ at the same $N,v$ put $I=A\cap B$, $V=A\triangle B$, $s_i=1$ on $A\setminus B$ and $s_i=-1$ on $B\setminus A$. Exchange membership at every site of $S\subseteq V$, obtaining $A',B'$. Keep $I$ in both layers. For $i,j\in V$, give an ordinary triple in $A\cup B$ containing them weight 2 if its third site is in $I$, and 1 if in $V$. Sum those weights to obtain $W_{ij}$. Define
$$
 Q(f)=-\sum_{i<j\in V}s_i s_j W_{ij}(f_i-f_j)^2 .
$$
Then
$$
 Q(1_S)=2\big(e_3(A')+e_3(B')-e_3(A)-e_3(B)\big)\ge0. \tag{76}
$$
Indeed a triangle of variable sites contributes twice its monochromatic indicator plus the number of opposite pairs, always 2. Two variable sites with a common third site give the same invariant with the pair counted twice. All other contributions are constant. Subtract the invariants and use the preservation of total size. Thus the original signs give a maximum cut, even among unbalanced recolorings.

Assume now the common $m,e>0$ of N.2 and (57). Write $t=|\sum_{i\in S}s_i|$. The new sizes are $m\pm t$. For integer $D\ge3$,
$$
 Q(1_S)\ge 2e\left[(1+z)^D+(1-z)_+^D-2\right]
 \ge \frac{2(D-1)v^2}{De}\,t^2,\qquad z=\frac{vt}{De}. \tag{77}
$$
Expand the symmetric sum. For $z>1$ clipping helps at odd exponents. At even $D\ge4$ the term $2z^D$ already covers the loss $(z-1)^D$. For $D=2$ the last bound holds when $z\le1$. The comparison before the quadratic bound works for every $k$ with the actual change in edge counts on the left.

**Real weights.** Put $\gamma=2(D-1)v^2/(De)$. At thresholds $a$ use $S_a=\{i:f_i>a\}$ and $t_a=|\sum_{i\in S_a}s_i|$. For nonconstant $f$ and when (77) holds at those thresholds,
$$
 -\sum_{i<j}s_i s_j W_{ij}|f_i-f_j|
 \ \ge\ \gamma\int t_a^2\,da
 \ =-\gamma\sum_{i<j}s_i s_j|f_i-f_j|
 \ \ge\ \gamma\frac{(\sum_i s_i f_i)^2}{\max f-\min f}. \tag{78}
$$
The first step integrates the binary inequalities. The identity follows by multiplying the signed sums on opposite sides of a cut, since the total sign is zero. The last step uses Cauchy–Schwarz on the signed sums. The integrals are finite sums over gaps of the ordered values.

**Failed strengthening.** Squared distances in place of absolute distances in the first two expressions of (78) would imply $Q(f)\ge\gamma(\sum_i s_i f_i)^2$. At $N=12$, take $A=\{0,1,2,3,7,8,10,11\}$ and its reflection $B$. Here $m=8,e=3,v=3,D=2$. Every set of size $j$ with $g$ triples satisfies $j\le6+g,\ 4j\le29+g,\ 8j\le68+g$. These imply $4g\ge3(j-6)_+^2$ for $0\le j\le12$, precisely (57). The score 7 is maximal by the tangent at 8. On $V=(2,4,7,9)$ the signs alternate and the only edges form a path of weight 4 per edge. All binary imbalances are at most $2=2e/v$. Yet $f=(3,0,1,0)$ gives $44<48$. This disproves a real quadratic inference from the finite hypotheses. It says nothing against N.12 with growing $D$.


Even $Q(f)\ge0$ can fail for genuine optimizers without (57). Take $N=10$, $A=\{0,1,3,4,7,9\}$ and its reflection. Both have size 6 and one triple. The bound $3j\le16+2g$ certifies optimality at $v=3/2$. On $V=(1,\ldots,8)$ the vector $(0,0,2,0,1,2,1,0)$ gives $Q=-2$. This is a different obstruction, since $v<D$ here for every $D\ge2$.

**The same pair can change verdict with the price.** At $N=23$ take $A=[8]\cup\{14,15,16,17,19,20,21,22\}$ and its reflection. They have $m=16,e=23$. Exhaustion over all $2^{23}$ subsets checks (57) for $D=2$ at both $v=27/4$ and $v=7$. For an independent arithmetic check the requirement is $184^2g\ge23(184+4v(j-16))_+^2$. All exchanges fall within $t\le2e/v$. The four variable sites $(4,8,14,18)$ again form the alternating path of weight 4. For successive differences $a,b,c$ the real comparison is
$$
 4(a^2+b^2+c^2)\ \ge\ (v^2/23)(a+c)^2.
$$
It holds for every displacement exactly when $v^2\le46$, by Cauchy–Schwarz with equality at $a=c$, $b=0$. Thus it holds at the first price and fails at the second. The binary inequality holds at both.


#### O.3 · Exchanges that survive repairs

Let $A,B$ now be **disjoint**, each of size $m-b$, each containing at most $e$ triples. The reference optimizer with $m,e,v$ satisfies (57). For an arbitrary exchange let $R$ count old triples split by the exchange and $\mathcal U$ consist of newly monochromatic triples. Let $t$ be the absolute imbalance as above. These are counts on the disjoint pair before any repairs.

Let $G\subseteq\mathcal U$ be any inclusion-maximal family of degree at most $T=\lceil 2v\rceil$. With $\alpha=(D-1)/(2D)$ define
$$
 \Phi(x)=
 \begin{cases}
 \alpha x^2/d & 0\le x\le d/(2\alpha),\\
 x-d/(4\alpha) & x\ge d/(2\alpha).
 \end{cases}
$$
Then for **every** exchange, including those selected after seeing the copies,
$$
 \boxed{R+v\Phi((t-b)_+)\le 3|G|+2vb.} \tag{79}
$$

To prove this, remove any $u$ sites from the two outputs in total. By optimality their remaining triple count is at least $2e-v(2b+u)$. The larger output before removal has remaining size at least $m+t-b-u$. For nonnegative excess above $m$, (57) and the first three binomial terms improve its linear lower bound by at least $v\alpha(t-b-u)_+^2/d$. The upper bound is $2e-R$ plus the number of new triples avoiding the deletions. Now delete the saturated sites of $G$. Every avoiding new triple lies in $G$, while $2vu\le Tu\le3$ times the number of members of $G$ meeting a deletion. After paying the deletion cost $vu$, one retains $vu$ on the left. Minimize $u+\alpha(x-u)_+^2/d$ over real $u\ge0$ with $x=(t-b)_+$ to get $\Phi(x)$. If only $R$ is needed one may drop $\Phi$ and lower the cap to $\lceil v\rceil$. Using that lower cap in the proof of the full estimate would spend the same capacity twice.

The exact birth rule is useful. For $f$ on the union and a threshold cut, an old triple is lost over a total threshold length $\max_F f-\min_F f$. A mixed triple is born over a length equal to the distance of its minority value from the closed interval between its two majority values. For $f_i=i/N$ this excludes every minority midpoint. An eligible minority endpoint contributes just the step divided by $N$. These are lengths for individual triples. Replacing $\int |G_a|\,da$ by the number of distinct triples ever packed would in general lose the dependence on the threshold.

#### O.4 · Copies at the original price

In the N.12 range one can apply (79) with $b=o(m/L^A)$ for **any fixed** $A>0$ on almost all shifts in a growing window. Here are the details for triples. Start with a reference optimizer $B_0$ and let $B_1$ be either itself or its reflection. Set $h_0=\lfloor N\exp(-L^{2/3})\rfloor$. The degree bound gives $e_3(P)\le v|P|/3$ for the part $P$ of either optimizer in an interval of length $h_0$. By (54),
$$
 |P|\le \tfrac32 C_v(h_0)\le r_3(h_0)\exp(O(\sqrt L)).
$$
Use free sets on the low and high digits in base $2h_0$. The low digit lies in $[h_0]$, so a zero progression equation modulo $2h_0$ vanishes over the integers there. This gives $r_3(N)\ge r_3(h_0)r_3(\lfloor N/(2h_0)\rfloor)$. The sphere bound from N.1 and $m\ge r_3(N)$ make the boundary loss at most $m\exp(-L^{2/3}+O(\sqrt L))$.

For $1\le h\le h_0$ translate $B_1$ by $h$ and discard out-of-range sites. The sum of the overlaps with $B_0$ over these shifts is at most $m^2$. By (54), $m\le 3C_v(N)/2$ and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353), $m/h_0=o(L^{-A})$ for every fixed $A$. Discard shifts with overlap exceeding $m/L^{A+1}$, a vanishing fraction. Remove the common sites from both copies and trim the larger to match. Each copy has lost $b=o(m/L^A)$ sites and has at most $e$ triples. These choices precede the exchange and work simultaneously for every cut.

For $f\in[0,1]$ integrate (79) over the threshold $a$. The old triples removed in forming the copies number at most $2vb$. In particular a test that splits a fixed fraction of old triples in expectation gives a route to N.12 **if** the mean packed count is $o(vm/L)$ at the same time. Independent fair bits on sites split each old triple with probability $3/4$. This last observation by itself gives no upper bound on the mixed packing.


#### O.5 · Why independent bits cannot give the small packing

Take the copies in O.4 and a maximal family $K$ of **all mixed triples** subject to cap $T=\lceil2v\rceil$. Remove its saturated vertices. If $|K|\le Tm/16$, this removes at most $3m/16$ sites. More than $3m/2$ remain, with at most $2e+|K|$ triples, since every untouched mixed triple was selected. This contradicts (60) for large $D$. Thus $|K|>Tm/16$.

Now choose independent fair exchange bits. Each member of $K$ becomes monochromatic with probability $1/4$. Every one so born either meets a saturated vertex of the post-exchange packing $G$ or already belongs to $G$. The cap on $K$ bounds the former count by three times the number of members of $G$ meeting those vertices. Thus $\mathbb E|G|\ge|K|/12>Tm/192$. This applies even when the maximal packing is chosen after the exchange. The same argument only needs the three bits on each member of $K$ to be independent and fair.

### P. Counting entire families at a supporting price

**Result.** At a putative N.2 witness the number of genuine optimizers on the whole interval is at most $\exp(O_k(d))$. The bound uses ordinary progressions of every step. It also controls near-optimal sets with an explicit loss for score slack. This limits the entropy of possible exchanges. Its direction is important. A large family would force a **lower** bound on $d$. A small family alone does not imply the upper bound in N.12.

#### P.1 · Statement

Let $e>0,\ d=e/v\ge1,\ v\ge1$, $m\le N$ and $D\ge 2k+2$ an integer. Assume (57) for every subset, with equality at some set of size $m$. Write
$$
 \mathcal F_s=\{Y:\ |Y|-e_k(Y)/v\ge m-d-s\},\qquad 0\le s\le d.
$$
Then
$$
 \log|\mathcal F_s|\ \le\ O_k\!\left(d+s\log(2m/s)\right). \tag{80}
$$
Use zero for the second term at $s=0$. Only the bound $P=\binom{k}{2}$ on the number of edges through a pair uses arithmetic. Two prescribed positions of the pair in an increasing progression determine the whole progression. The proof also works for any $k$-uniform system with bounded pair multiplicity, with the constant allowed to depend on that bound.

By the tangent to (57), the reference score is maximal and $m\ge Dd$ by testing the empty set. For $Y\in\mathcal F_s$ of size $j$, nonnegativity gives $j\ge m-2d$. For $j\ge m$, the quadratic term as in (58) gives $(j-m)^2\le4ds$. Thus $j\le m+2d$ and $e_k(Y)\le4e$. For $s=0$ strict convexity at positive bracket and the strict tangent gap at zero force $j=m$.

#### P.2 · Decisions at large excess

Start with $W=[N]$. Keep some sites permanently, discard others from $W$, and leave the rest undecided. Follow the membership of an arbitrary $Y\in\mathcal F_s$. At all times the kept sites lie in $Y\subseteq W$. For $\Delta=|W|-m$ divide the process into stages
$$
 Xd\le \Delta<2Xd,\qquad X=2^a\ge X_0(k),
$$
where $X_0$ is a sufficiently large fixed power of two. For $1\le i\le k$ set $a_i=vX^{2i}$. A site is eligible at index $i$ when it is undecided and occurs in at least $a_i$ edges of $W$ having exactly $i$ undecided sites. Choose the **least** available index and then the least eligible site. Record one bit for keep or discard. Only discarding decreases $\Delta$.

There is always a choice on a valid path. Indeed $|W\setminus Y|\le(2X+2)d$. With no eligible site, every edge outside $Y$ is counted at least once at these undecided missing sites, giving
$$
 e_k(W)\le 4e+(2X+2)d\sum_{i=1}^k a_i\le e(4+4kX^{2k+1}).
$$
But (57) gives at least $e(1+X/D)^D\ge e(1+X/(2k+2))^{2k+2}$ by monotonicity in the exponent, which is larger for $X\ge X_0$.

**The charge for keeping a site.** For each keep at index $i$ charge all its incident edges then having $i$ undecided sites. Within an index, each edge is charged at most once, since the number of undecided sites strictly decreases. Charge edges inside $Y$ to the budget $4e$. Assign each other charged edge to its first eventually discarded site, using a fixed completion of the decisions according to $Y$ after stopping. Consider the **last** charge assigned to a particular missing site $y$ at this index in this stage. Immediately before it, every earlier edge assigned to $y$ at this index is still present, contains undecided $y$, and has strictly fewer than $i$ undecided sites. By the choice of least index there are at most $\sum_{\ell<i}a_\ell$ such edges. The last decision itself can add at most $P$, since its site and $y$ are distinct. This counts even charges whose edges survive the entire stage.

Consequently the number $h_i$ of keeps at index $i$ obeys
$$
 h_i a_i\le 4e+(2X+2)d\left(P+\sum_{\ell<i}a_\ell\right),
 \qquad \sum_i h_i=O_k(d/X). \tag{81}
$$
Here $\sum_{\ell<i}a_\ell\le k a_i/X^2$ and $P\le P a_i/X^2$. The number of discards in the stage is at most $2Xd+2d$. The number of discards required to leave a stage is fixed by its starting size, so the bit record can be decoded without identifying any sites separately. The elementary binomial bound for at most $O_k(d/X)$ ones among $O_k(Xd)$ positions gives log count $O_k((d/X)\log(2X))$, with just one path when no keep is possible. Summing over dyadic stages costs $O_k(d)$ even if $N/m$ is very large. At the end there are at most $\exp(O_k(d))$ possible sets $W$, each of size below $m+X_0d$.

**Order matters in (81).** Consider the local charging rule alone with $k=3$, thresholds $(4,16,64)$, all ordinary triples in $[175]$, and a target omitting just site 0. If the greatest index is processed first, breaking ties by greatest site, the sites $174,173,\ldots,128$ are all kept at index 3. At decision $i$ the remaining undecided interval is $[i+1]$, so its last site has $\lfloor i/2\rfloor\ge64$ triples in that interval. Every even $i$ charges $(0,i/2,i)$ to 0, for 24 charges against an allowance of $3+4+16=23$. This tests the local rule independently of any optimizer hypothesis.

#### P.3 · The last deletions

Fix a terminal $W$ and size $j$. For a candidate $Y\subseteq W$ put $l=|W|-j$. As long as $l>2s$ choose a uniformly random edge of $W$, then a uniformly random site on that edge and discard it. Conditional on $Y$ still being present, optimality and the slack of $Y$ give
$$
 e_k(W)-e_k(Y)\ge v(l-s)\ge vl/2 .
$$
Since $e_k(Y)\le4vd$, the probability that the deleted site lies outside $Y$ is at least $l/[k(8d+l)]$. There is an edge whenever the lower bound is needed. Stop with $l\le2s$. The probability of retaining this particular $Y$ is at least $\exp(-O_k(d))$. Indeed with $n\le(X_0+2)d$ initial excess over $j$, even the product down to $l=1$ is at least $k^{-n}/\binom{n+\lceil8d\rceil}{n}$. A path losing all candidates can be stopped and counted as a failure.

At termination at most $\binom{j+l}{l}$ candidates of size $j$ remain. Taking expectations bounds the initial number by $\exp(O_k(d))$ times the maximum of this binomial coefficient for integer $0\le l\le2s$. Its log is $O(s\log(2m/s))$ for $s>0$. There are at most $4d+1$ possible sizes, proving (80). In particular the log count is $O_k(d)$ for exact optimizers. Bounding the last stage by arbitrary deletions of $O_k(d)$ sites would have lost a factor of order $\log(m/d)$.

**Exchange consequence.** For two disjoint copies from O.4, suppose $|G|\le g$. Removing the saturated sites deletes at most $3g/T$ sites and leaves at most $2e+g$ edges in total. The sum of the two score slacks is therefore at most $s=2b+3g/T+g/v$. Each slack is nonnegative. If $s\le d$, (80) bounds the number of ordered repaired pairs by $\exp(O(d+s\log(2m/s)))$. Given a repaired pair the missing sites are determined by the fixed union. Their original output labels take at most $2^{3g/T}$ choices. Thus the same log bound holds for the number of such cuts. This applies to cheap **repaired** exchanges without imposing a raw bound on the number of new edges.


#### P.4 · A countermodel for a proof using only bounded pair counts

There are abstract triple systems satisfying (54), (57), the original price range, a fixed score excess, and even pair multiplicity at most **two**, for which the conclusion of N.12 fails. The construction uses the same $H(N),L,D$ as for triples. Its edges are not the ordinary progressions of an interval.

Take large even $M$, $N=5M$. On a core of $3M$ vertices place $M$ disjoint triples. On the remaining two parts $A,B$ of size $M$ use the following mixed triples, with no interactions with the core. Partition the pairs of $A$ into $M-1$ perfect matchings, repeat one matching once and label these $M$ matchings bijectively by $B$. Append the label to each pair in the matching. Repeat with $A,B$ exchanged. To form the matchings use $\{\infty\}\cup\mathbb Z/(M-1)$, matching $\infty$ to $a$ and $a+i$ to $a-i$ for $1\le i\le(M-2)/2$. The unique midpoint of a finite pair determines its matching. Each cross pair lies in one triple from each direction. A same-part pair occurs at most twice, including the repeated matching.

If $x\ge y$ sites are chosen from the larger and smaller part respectively and $x+y=M+u$ with $u>0$, every label from the smaller side supplies at least $x-M/2$ internal pairs.

Thus the mixed count is at least $Mu/4$, since
$$
 4y(x-M/2)-Mu=(2y-u)(x-y)+u^2\ge0.
$$
In particular the free rank is exactly $3M$, realized by two vertices per core triple and all of $A$. All of the core together with $A$ has $m=4M$ and $e=M$.

Here is a direct check of (57). If the set size is $m-t$ for $t\ge0$, its edge count is at least $(M-t)_+$. Indeed if $z$ core vertices are missing, at least $M-z$ core edges remain, and any $z>t$ forces at least $M(z-t)/4$ mixed edges. For size $m+t$, $0<t\le M$, one similarly gets at least $M+Mt/4$. For $v=L$ we have $v\ge D$ eventually, so the negative side dominates $M(1-vt/(DM))_+^D$. On the positive side convexity on $[0,M]$ bounds the required power by its endpoint chord. Its slope $(1+L/D)^D-1$ is $M^{o(1)}<M/4$. Thus (57) holds, and its tangent certifies optimality. The score ratio tends to $4/3$, while $L\sum\deg/(vm)=3/4$.

Even selecting the price again by N.2 cannot rescue a purely abstract argument. The free rank and total size give (54) with an absolute constant, and $C_H/r\ge(4-1/H)/3$. The same selection therefore yields the lower slope in (55). This example lacks the interval geometry, including the small density and the B1 comparisons. It rules out an inference from bounded pair counts and the one-length score data alone.

**Direction of the implication.** To use the family bound for N.12 one would need an interval-specific reason for more than $\exp(O_k(d))$ genuinely optimal alternatives or a corresponding excess over (80) at a specified slack. Counting the translates of one set cannot attain that scale on the selected sequence. Repeating the independent-bit experiment in O.5 or replacing binary cuts by a real quadratic form cannot provide that reason.


#### P.5 · A small covering family and independent deletions

There is a version at larger slack. Under P.1 let $d\le b\le m$. There is a family of subsets of $[N]$ covering every set of score at least $m-d-b$ by containment, with
$$
 \log\#\{\text{hosts}\}=O_k(d\log(2b/d)),\qquad
 \max_W |W|\le m+O_k(\sqrt{bd}). \tag{82}
$$
In particular $b=m$ covers **all free sets** and all nonnegative-score sets. These hosts need not be free. The size is measured against the selected $m$, which exceeds $r$ by a fixed proportion on a failure sequence. Thus this does not supply the free templates required in G.

**Proof.** Write $R=b/d\ge1$. For such a target $Y$, the linear bound and (58) give $m-2b\le|Y|\le m+2\sqrt{bd}$ and $e_k(Y)\le4vb$. Run P.2 only for $X\ge C_k\sqrt R$, rounding the threshold up to the next power of two. There are at most $2d(X+R)$ missing sites per stage. In the absence of an eligible site,
$$
 e_k(W)/e \le 4R+2k(X+R)X^{2k}.
$$
Dividing by $X^{2k+2}$ gives a bound tending uniformly to zero as the fixed $C_k$ increases, since $R/X^2\le C_k^{-2}$. This contradicts the same lower bound as in P.2 for sufficiently large $C_k$. The last-charge argument with the new budgets gives
$$
 \sum_i h_i=O_k(d(X+R)/X^2).
$$
Indeed $4vb/a_i\le4b/X^2$ and each missing site costs at most $(P+k)/X^2$ after dividing by $a_i$. With at most $O(d(X+R))$ positions, the log count at this stage is $O_k(d(X+R)\log(2X)/X^2)$. Summing the two geometric series from the first allowed dyadic scale proves (82). Take the terminal sets themselves. No random deletion is needed to construct the family.

**A consequence at the original length.** Suppose $b/d\to\infty$. Form $U$ by deleting each site independently with probability $p=b/m$. With probability tending to one,
$$
 \max_{Y\subseteq U}\big(|Y|-e_k(Y)/v\big)
       =m-b+O_k\!\left(\sqrt{bd\log(2b/d)}\right)=m-b+o(b). \tag{83}
$$
For the lower bound intersect a fixed optimizer with $U$. Its edge cost can only decrease, and the number of deleted sites in it has mean $b$. For the upper bound a score below $m-d-b$ already suffices. Otherwise use (82). The intersection of each fixed host with $U$ has mean at most $m-b+O_k(\sqrt{bd})$ and variance at most $O_k(b)$. To see the needed tail directly, for a sum of independent centered Bernoulli variables of total variance $V$ the log moment generating function at $|\lambda|\le1$ is at most $\lambda^2 V$, by $e^x\le1+x+x^2$ on $[-1,1]$. Taking $\lambda$ of order the desired deviation divided by $b$ gives an exponentially small tail in $d\log(2b/d)$ with arbitrarily large constant in the exponent. A union bound over the hosts gives (83). This uses $d\ge1$ and $\log(2b/d)=o(b/d)$.

**Limit.** At the scale $b=O(d)$ the error in (83) can be of the same order as the quantity under study. Independent deletions also give no uniform assertion for an interval, a prescribed residue class or a progression selected in B1.


#### P.6 · A linear triple system and a failure of pairwise independence

One can strengthen P.4 to **at most one** triple through each pair. This also gives a counterexample to extending (83) to pairwise-independent deletion bits under the same abstract assumptions.

Take $M=2^{2h}$, $h\to\infty$, $N=5M-1$. Keep the core of $M$ disjoint triples. Replace the two mixed parts by the $2M-1$ nonzero vectors of $V=\mathbb F_2^{2h+1}$, with triples $\{x,y,x+y\}$ for $x\ne y$. There are no edges between the core and this block. A pair in the block determines its third site. The level set of a nonzero linear functional at 1 is free of size $M$. If $S$ in the block has size $M+u$, $u>0$, then for each $x\in S$,
$$
 |S\cap(x+S)|\ge 2|S|-|V|=2u.
$$
The terms count ordered representations of a triple. There are exactly six per unordered triple since zero is absent. Hence $e_3(S)\ge(M+u)u/3\ge Mu/4$. All the score and power estimates in P.4 follow with this lower bound, including $m=4M$, $e=M$, $r=3M$ and the slope $3/4$ at $v=L$ for the new $N$.

Here is an explicit mask. Give the nonzero block vectors labels $(x,0,0)$ in $V\oplus\mathbb F_2^2$. Let $E$ be the subspace of $V$ with last coordinate zero and $T$ act on each successive coordinate pair of $E$ by $(a,b)\mapsto(b,a+b)$. Both $T$ and $I+T$ are invertible. Label the three sites of the core triple indexed by $w\in E$ by
$$
 (w,1,0),\quad (Tw,0,1),\quad (w+Tw,1,1).
$$
All labels are distinct and nonzero. Every included edge has zero label sum. We impose only the specified edges, with no claim that all zero sums are edges.

Retain the sites where a uniform random linear functional on the label space takes the value 1. The bits are fair and pairwise independent because two different nonzero binary vectors are linearly independent. The retained set is always free, since three ones sum to 1 in $\mathbb F_2$. Its size has mean $N/2$ and variance $N/4$. With probability tending to one its best score is therefore $(5/2+o(1))M$. Full independence in (83) at $b=m/2$ gives $(2+o(1))M$. Thus even perfectly uniform pair probabilities can miss the score by a fixed proportion. This explains the need to track higher correlations before using (83) on structured arithmetic samples. It gives no counterexample for ordinary progressions on $[N]$.


#### P.7 · Higher exponents reduce the necessary independence

There is a sharper version of (82) when the exponent is large. For any fixed integer $a\ge1$, put $q=2a+4$. Suppose $D\ge qk+2$ and retain the notation $R=b/d\ge1$ of P.5. Then the same targets have hosts with
$$
 \max_W |W|\le m+O_{k,a}(\sqrt{bd}),\qquad
 \log\#\{\text{hosts}\}\le O_{k,a}\!\left(d R^{-a-1}\log(2R)\right). \tag{84}
$$
Indeed keep the same stages $X\ge C_{k,a}\sqrt R$ but set $a_i=vX^{qi}$. In the absence of a choice the upper bound divided by $e$ is $4R+2k(X+R)X^{qk}$, smaller than $(1+X/(qk+2))^{qk+2}$ for a sufficiently large fixed cutoff constant. In the charge estimate each lower threshold and the pair allowance now cost at most a constant times $X^{-q}$ after division by $a_i$. Thus the number of keeps is $O_{k,a}(d(X+R)X^{-q})$ per stage. The binomial count costs another factor $\log(2X)$ in the logarithm. The dyadic sum is bounded by a constant times $d R^{1-q/2}\log(2R)$, as claimed.

**Application.** Suppose $d\to\infty$ and $R\to\infty$. With the same deletion probability as (83), independence of every group of at most $2l$ bits for $l=\lceil d R^{-a}\rceil$ suffices to give, with probability tending to one,
$$
 \max_{Y\subseteq U} (|Y|-e_k(Y)/v) = m-b+O_{k,a}(\sqrt{bd}). \tag{85}
$$
In particular this improves the error for fully independent bits. To check the weaker hypothesis, take a fixed host or the reference optimizer and let $Z$ be its centered retained count. The $2l$-th moment agrees with the independent one by expansion. For the latter use the moment generating function estimate in P.5 with $\lambda=\sqrt{l/b}\le1$ eventually. The nonnegative terms of the hyperbolic cosine series give
$$
 \mathbb E Z^{2l}\le (2l)!\,(b/l)^l \exp(O_{k,a}(l))
       \le (C_{k,a} b l)^l .
$$
By Markov's inequality the probability of a deviation greater than $K\sqrt{bd}$ is at most $(C_{k,a}l/(K^2d))^l$. Here $l/d\to0$, and (84) has log count $o(l)$. The union bound therefore works even if $l$ stays bounded. Intersect the optimizer and apply the same score comparison as in P.5. The constants depend on **fixed** $a$. No uniform assertion for $a$ growing with $N$ follows.

At a selected failure one may take $b=m$ in (84). Since $m/d\ge D$ and $D=1+\lfloor\sqrt{L}/\log L\rfloor$, for every fixed $A>0$ the log count is $o(m/L^A)$ by choosing a sufficiently large fixed $a$. This statement concerns the number of hosts. Their allowed excess in size is still $O_{k,a}(\sqrt{md})$, larger than $d$ when $d=o(m)$. Thus it does not bound the slope in N.12. P.6 also explains why one cannot simply substitute the two phases from N.1 in (85).


#### P.8 · Vanishing density does not remove the abstract obstruction

One can also require $m/N$ to decay faster than every negative power of $\log N$, retain (54) at all prices and keep pair multiplicity at most three. This construction has a genuine interval of ordinary progressions on $N-o(N)$ sites. The exceptional part and the triples joining it to that interval are artificial. Consequently this is **not** a counterexample for the interval problem.

Take the system of P.6, now called the base, with $5M-1$ sites. Let
$$
 N=\left\lceil M\exp((\log M)^{1/12})\right\rceil,\qquad
 K=2\left\lfloor M^2/(20N)\right\rfloor.
$$
Put all ordinary triples on a separate interval of $N-(5M-1)$ new sites. For each new site choose a matching of $K$ pairs between the first and second positions of the $M$ disjoint core triples, avoiding pairs in the same triple. Require that no pair is used for two new sites. This is possible by taking the $M-1$ nonzero cyclic shifts of the $M$ indices and splitting each matching into groups of $K$ pairs, discarding remainders. There are $(M-1)\lfloor M/K\rfloor>N$ groups eventually. Append each new site to its assigned pairs. An old-new pair occurs at most once, a base pair at most once and a pair inside the new interval at most three times.

Again let $m=4M,e=M$, taking the core and a free half of the vector block. Use the **new** $H(N),L,D$ and $v=L$. To prove (57) write $|Y|=m+t$, let $s$ be its number of new sites, $z$ its number of missing core sites and $g$ its edge count.

1. If $s\le K/4$, then the inserted matchings and P.6 give
$$
 g\ge M-z+s(K-z)_+ + (M/4)(t+z-s)_+ .
$$
For $z\le K/2$ the last two terms total at least $(K/2)(t+z)_+$. For $z>K/2$ the last term alone is at least $K(t+z/2)_+$. Thus in both cases
$$
 g\ge M-2(-t)_+ +(K/2)t_+. \tag{86}
$$
On the negative side use $v\ge2D$ eventually and $g\ge0$. On the positive side $t\le2M$. The chord as in P.4 has slope $((1+2v/D)^D-1)/2<K/2$ eventually. This proves the required power.

2. If $s>K/4$, put $P_*=\exp((\log N)^{1/10})$. By (54) for the ordinary interval and the [Bloom–Sisask estimate](https://arxiv.org/abs/2309.02353), its optimum at $P_*$ is at most $N\exp(-c(\log N)^{1/9}+O((\log N)^{1/20}))=o(K)$. Hence $g\ge P_*(s-o(K))\ge P_* K/8$. This exceeds the required power even at $|Y|=N$, since
$$
 \log\!\left[(1+vN/(DM))^D\right]=O(D((\log N)^{1/12}+\log L))=o((\log N)^{1/10})
$$
and $\log(M/K)=O((\log N)^{1/12})$.

The free rank lies between $3M$ and $3M+o(M)$ by restriction to the two parts. The complete score is at least either separate score and at most their sum, because joining edges only cost points. Thus (54) for both parts implies (54) for the union, absorbing a factor of two. The tangent to (57) again gives a genuine optimizer at $L$, score excess tending to a factor $4/3$ over the rank, and normalized degree sum $3/4$. Even $C_H$ exceeds the free rank by a fixed proportion. The same price selection as N.2 applies. The example has vanishing density but does not attain the full quantitative density bound for ordinary intervals. The mechanism concentrates the witness on the exceptional sites. Any argument discarding an arbitrary $o(N)$ set of sites without controlling its intersection with the optimizer would miss this distinction.

## Evidence and recovery

### Checks for O and P on 22 December 2026

**Archive.** The private sibling `../erdos142-exchange-2026-12-22/` has the before and after files, proof source, standalone proof, search inputs, completed rows, programs and logs. Run `ANTT=/absolute/path/to/rattle/antt ./run.sh` there with the same revision and prerequisites as for N. Use `./rebuild.sh` for the expensive enumerations. The 43 previously listed checksums for N passed and the previous verification script regenerated the same standalone proof. These are checks of the saved inputs and reductions. They cannot certify an all-length conclusion.

- **Formal scope.** AnTT admitted 65 declarations with no holes. The standalone replay checked 1,264 items, 206 using native natural numbers. All 38 changed statements failed in the intended declarations. The checks cover the local cut arithmetic, power comparison including clipping, threshold identities, repair bookkeeping, finite inequalities for the 10- and 12-site examples, charge sums and stage bounds, deletion probability arithmetic, the power chord and mixed counts in P.4, the incidence and parity arithmetic in P.6, the higher threshold and geometric step in P.7, and the sparse slope accounting in (86) given the inputs. The real analysis, enumeration algorithms, selection and charging rules on actual sets, probability arguments, asymptotic counting and matching construction are written proofs or separate computations. The replay uses the same kernel.
- **Coverage of the optimizer search.** For triples, take every nonfree, nonfull size that strictly beats the other sizes on some open price interval. Retain every minimizing set at that size. At sizes with positive minimum, a minimizer using only a consecutive run of its own size $m<N$ cannot win. Removing a middle site from $[m+1]$ destroys more than $\lfloor m/2\rfloor$, the increase in count over $[m]$. Every other minimum still wins strictly at its own span. The search fixes the endpoints and recovers all translations for longer lengths with unchanged minimum. It prunes using the N minimum table for the remaining interval and the cheapest costs from two already selected sites. Those two types of edges are disjoint. Direct subset enumeration with both endpoints present agreed on all 1,645 span records through 39. Both searches use the same saved table to identify target sizes. Neither includes all ties at isolated linear prices.
- **Real comparisons.** Through length 52 there are 605 such length and size choices, 4,212 sets and 247,949 distinct unordered pairs within choices. Exact elimination gave a negative real direction for 80,130 pairs. Among 483 pairs with a quadratic support there was no negative direction for the uncorrected $Q$. Of these, 16 have no supporting price satisfying $v|V|\le4e$. Within the remaining price intervals the strengthened real comparison fails everywhere for 34 pairs, fails on part of the interval for 4, and holds throughout for 429. For this test solve $Mz=s$ for the matrix of $Q$. When $M$ is positive semidefinite and a solution exists, Cauchy–Schwarz gives the exact threshold $v^2\le e/(s^Tz)$, attained by testing $z$. A null direction nonorthogonal to $s$ would preclude any positive price. The calculation uses rational elimination, a second matrix check at the threshold, and enclosing rational intervals for the roots in (57). No paired choice tested here admits $D=3$. This also excludes higher powers on those pairs since $(1+x/D)_+^D$ is nondecreasing in $D$ for fixed real $x$ by differentiating on the positive branch. It gives no exclusion for single optimizers or lengths beyond the table.
- **Exchange tests.** Through 48, direct recounts of both outputs agreed with the incremental signed cut for 13,883,668,258 binary choices on 39,767 pairs, counting complements once. The quadratic comparison was checked at a certified price in the applicable range on 34,727 cuts. There were 16,000 separate threshold tests. The two prices in the 23-site example were independently checked on 8,388,608 subsets.
- **Charge and model tests.** On all nonempty subfamilies of the ordinary edges and every target set at $(N,k)=(9,3),(11,4),(12,5),(14,6)$, 251,635,200 paths passed the charge checks with small varying thresholds and uncharged fallback decisions. This tests the local counting rule independently of existence of a power contact. Exact deletion probabilities at $N=12,v=3$ were checked for 362 targets with slack at most one, over 5,262 nonterminal states. For P.4 the matching construction was checked over all subsets of the two mixed parts at $M=4,6,8$. The size bounds were minimized over core sizes and checked at every cardinality for $(M,D,v)=(12,2,2),(1024,8,8)$. These last examples are abstract systems only.

- **Linear mask check.** In P.6 all linear functionals on the chosen label spaces were checked at $N=19,79,319,1279$, including the zero functional. At the largest size all 817,281 pair frequencies and 43,691 edges were checked across 2,048 masks. The block inequality also passed over all subsets at $M=2,4,8$.
- **Moment check.** Uniform even-parity bit vectors gave 399 matching centered moments and seven failures at the first unsupported full-degree moment. The exact dyadic inequalities passed 4,125 terms. These finite checks are separate from the written moment estimate.
- **Sparse example.** The cyclic assignment and (86) were tested on 11,505 matching groups and 1,603,952 size choices. The large-subset estimate for the ordinary interval uses the cited theorem and is not formalized. The span search reached its time limit during length 53. Only rows through 52 were retained.

### Checks for N on 22 December 2026

**Local evidence.** The sibling folder `../erdos142-price-2026-12-22/` contains the sources, complete rows used, witnesses, rational certificates, formal proof and logs. Run `ANTT=/absolute/path/to/rattle/antt ./run.sh` there with Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`, Python 3.11 or newer and Apple Clang. This checks the saved tables and regenerates the formal proof. The optional `./rebuild.sh` recomputes the expensive exhaustive searches. The table checks by themselves certify the exhibited sets and the comparisons, while the minimum and rank upper bounds rely on the search algorithms.

- **Formal scope.** AnTT accepted 56 declarations without holes. The standalone proof replayed 1,240 items with the same new kernel and native naturals. The uncached report with advice disabled recorded zero assumptions and 582 items with native answers. The separate proved kernel requires Linux and did not run in this macOS build. All 51 targeted changes failed inside the intended proofs. A rerun from the saved folder reproduced the standalone proof byte for byte. The statements cover arithmetic with cleared denominators, supporting powers in both directions at rational test points, the endpoint and insertion estimates, the triple survival inequality, threshold and packing comparisons, the central pair calculation, the stride and path sums, sampling arithmetic, digit separation and the four small score bounds in N.7. The real maximization, asymptotic arguments, geometric and combinatorial counting steps and search programs remain outside the formal proof.
- **Progression minima.** For $k=3,4,5,6,7$ respectively the completed ranges end at $N=54,48,58,58,62$. These are 8,316 size cells. Any strict improvement over the previous length needs both endpoints. The recursion charges completed edges, the minimum internal count on the undecided suffix and the cheapest forced costs for its chosen sites. Those edge classes are disjoint. Independent bit shifts over all masks through length 35 agreed on all 3,325 common cells. Every one of 2,384 interior nonfree cells strictly reversed (66) at $D=k$. This limited pattern at $k=3$ fails by length 81.
- **Ranks and propagation.** Two searches using different representations of past sites and future conflicts agreed through length 142. Two further implementations agreed through 128. All reported witnesses passed a direct progression check. For an increase both endpoints are necessary, and a remaining interval cannot contribute more sites than its shorter rank. The searches use small-mask tables for additional pruning. One implementation finished 143, where the other timed out. Only their common range is used. A sample rebuild with undefined-behavior checks (`sample.sh`) reproduced all five minimum-count tables through 35, all four ranks through 118 and the direct scan through 28. For (68) every set through length 18 was tested against the parity bounds. The propagated lower bounds strictly reverse (66) at $D=4$ through 130 and $D=5$ through 142. At $D=4,N=131,m=73$ the lower bound 123 is inconclusive. The much larger $D=24$ range in N.9 uses (69)–(70) and exact rational endpoint checks.
- **Anchors and examples.** Testing (63) at $a=r,r+1/3,r+2/3$ and $D=2,3,4,5,8,13,24$ gave 5,478 minimizing size cases including ties, of which 550 were interior. Each beat all other sizes strictly at its own derived price. The verifier also checked 4,662,516 central pair inequalities and 73,710 instances of the product identity (74).
- **Fractional and integral checks.** For each nonfree interior size winning on an open price interval, take one minimizing set and test the two endpoints and midpoint. Among 5,568 such cases the two-price bound in N.7 exceeded the best uniform packing in 277. SciPy proposed scaled primal and dual solutions. Integer checks verified both sides, the required lower bound and width at most $10^{-5}$ in all cases. A second checker (`audit.py`) recomputed the price intervals against every size, reconstructed the edges by endpoint pairs and verified every integer certificate independently of the hull and LP routines. The objectives agreed exactly in 2,412. The separate exhaustive check of (72) covered 47,963 maximal collections for $3\le N\le10$, $3\le k\le\min(7,N)$, nonempty induced edge sets and caps from one through the induced maximum degree. The stronger coefficient failed 1,233 times.
- **Limits.** Only completed lengths enter these claims. The computations do not verify A1. The long-range result is conditional on the stated finite rank checks. The lower-price obstruction in N.12 still needs a new argument.

### Checks for M on 22 December 2026

Private sibling `../erdos142-joint-2026-12-22/` contains the before and after versions, AnTT source, standalone core proof, Python checks, negative tests, verification log and checksums. Set `ANTT` to Rattle's `antt` directory at revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` with the executables built, then run `./run.sh`. Python uses the standard library.

- **Formal scope.** AnTT accepted 73 declarations with zero holes. The standalone replay checked 1,266 items with the same new kernel and native naturals. A fresh run from the saved folder reproduced the standalone proof byte for byte and all the finite totals. All 65 deliberately altered tests failed in the targeted proofs. The checks include the finite indicator inequalities in M.5, the uniqueness and rank bounds on 21 sites, incidence sums, cut and path arithmetic, scaled volume and packing implications, the lower bound in (50) given its two counts, and the arithmetic underlying (51)–(53). The network construction, integration over radii, matching argument, combinatorial packing, digit construction and asymptotic conclusions remain written proofs. The replay shares the kernel and is separate from the Python enumeration.
- **Exact examples.** Python checked the score inequalities on 132,608 subsets across 9, 10 and 17 sites. The 17-site AnTT upper bound needs just 44 of the 64 progressions. On 21 sites Python enumerated all 2,097,152 subsets and compared the AnTT conditions with 100 full triples, 80 residual constraints and all 300 oriented blocking implications. It verified both lower witnesses.
- **Graph and interval checks.** Exact rational path programs with primal and dual checks were tested on 2,124 graphs including forced singletons. Among these, 109 had an odd cycle on the half sites with zero path cost and eight had a strict gap between the path relaxation and the minimum double charge. An independent walk test on 59,808 systems of at most five sites found 23,809 with contradictory implications, checked them against all assignments and extracted 217,496 simple odd cycles. The ball implementation uses rational radii and prices, with floating point only for the logarithmic comparison.
- **Optimizer scope.** For $5\le N\le11$, $k=3,4,5$ and test prices $2,3,4,6$, the search covered 257 maximizing sets including ties, 1,279 choices including the exterior, and 6,479 maximizing anchors. It exhausted pair selections on 6,439 of those anchors, testing 11,092 graphs with repetitions. Forty anchors exceeded the seven-site or 160-choice limits. A separate check of the cut and repair inequalities used 2,752 selections and 7,401 repairs. Both costs in (46) were positive on 244 selections. The mixed calculation included an extra $[12]$ example with negative $\sigma$, checked 13,206 instances of the endpoint estimate, 2,186 deletion expectations and 11,410 covers on a thirds grid at $N=5$.
- **Arithmetic models.** Direct interval arithmetic recovered all triples in the eight tests of (50). For $t=6,H=64$ the three cases $s=2,4,6$ had identical endpoint graphs and 131,072 triples each, with extra deletion prices $512,128,32$. The program built 64 families with $16,4,1$ disjoint cliques per family respectively. These are construction tests, with parameters chosen for finite verification. They do not establish optimizer status.
- **Corrections during verification.** An exploratory subset loop dropped submasks. The corrected loop agreed with a Cartesian-product enumeration on all 2,047 masks through ten sites. Forced singletons must cost one. A half-cost treatment was corrected before the final graph tests. AnTT rejected a rounding inequality missing binary bounds. The corrected version and both weight choices on $K_4$ are covered in the saved checks.

### Checks for L on 22 December 2026

The private sibling folder `../erdos142-incidence-2026-12-22/` contains the two document versions, `src/Incidence.antt`, the standalone core proof, the finite Python and C++ checks, mutation tests, `verification.txt` and SHA-256 checksums. Use the `ANTT` path and Rattle revision specified under I and run `./run.sh` with Python 3 and a C++17 compiler.

- **AnTT.** The module checked 45 declarations with zero holes, including the indicator inequalities $3|Y|\le21+e_4(Y)$ in $[9]$ and $2|Y|\le11+e_3(Y)$ in $[10]$. Python independently compared the encoded edge lists to all increasing tuples. The standalone core replay checked 1,182 items using the same new kernel and native naturals. A fresh run from the saved folder reproduced the standalone proof byte for byte, the finite totals and the first-price table. All 40 final negative tests failed in their intended proofs. A preliminary signed-digit formula counted the top case twice. AnTT rejected it at digit 4. The corrected expression was independently checked on all five digits.
- **Scope.** Formal checks include finite sums and incidence charging, product and conditional probability arithmetic under its inputs, the cover budget identity, opposite threshold arithmetic, the rank bound given the per-site deletion counts and freeness bounds, the residual inequalities, four-site counts and base-5 lifting identities. The sample existence proof, graph construction and odd-cycle argument, geometric realization, mask packing and asymptotics are written mathematics. The kernel replay is not an independent second kernel. No formal proof of A1 is claimed.
- **Finite rank checks.** Python verified the two examples on 1,536 subsets. A C++ search through $N=23$ and $3\le k\le\min(7,N)$ found eight cases where all optimizers immediately above the first price giving excess have internal free rank below the interval rank. The table is `contact.txt`. At $5\le N\le12$, $k=3,4,5$ and test prices $1,2,3,4,5,8$, Python examined 598 optimizer cases, 4,186 covers including 2,541 with outside points, and 334,880 discrete thresholds. It also checked 3,588 runs of (41), including 721 positive residual matchings. Simple graph tests up to six vertices covered 33,864 graphs on three through six vertices.
- **Sampling and construction checks.** Tests covered 4,889 finite-field tuples with 6,744 oriented separation checks on the independent ones. In five small optimizer systems 20,560 lists recovered all 70 required oriented incidences after repeated rounds. There were 118 ambiguous reports, excluded from the recovery. These tests use small field and list sizes, not the asymptotic parameters. Five digit examples gave exactly 7,648 ordinary edges on 1,872 sites in total. A smaller example at test price 3 gave rank 18 against fractional prediction 20 by enumerating all 65,536 choices on its endpoint side. Signed-sum checks covered 335,922 combinations. Of 6,000 triples of translated patterns, 2,196 passed the free and disjoint hypotheses. The checks verified expansion on those cases and found the mixed-spacing failure in L.5.

### Checks for K on 22 December 2026

The private sibling folder `../erdos142-stars-2026-12-22/` contains the two document versions, `src/Stars.antt`, the standalone replay, independent finite tests, negative tests, `verification.txt` and SHA-256 checksums. Set `ANTT` as for I and run `./run.sh` there.

- **AnTT scope.** The module checked 47 declarations with zero holes. The standalone proof replayed 1,198 items using the same new kernel with native naturals. A second run from the saved folder produced a byte-identical standalone proof and matching finite test totals. All 38 final proof mutations failed at their intended declarations. In a preliminary test the signed digit range also accepted the fourth value, as it should since $2(1)-0=2$. The final statement includes that value and the next enlargement failed.
- **What was verified.** The formal work covers integer arithmetic with denominators cleared, finite sums, insertion and deletion inequalities, the tally of sampling losses given the bounds, capped incidence accounting, transfer of the score and signed errors, digit and congruence identities, and the pair estimate given its input errors. The identification of the edges, probabilistic estimates, existence of samples and large constructions, and asymptotic implications remain written proofs. The replay is not a second implementation of AnTT.
- **Independent enumeration.** Python checked 591 original maximizers including ties at $5\le N\le13$, $k=3,4,5$ and test prices $1,2,3,5,9$. In 170 cases the score exceeded the free rank. In 26 the price cutoff was attained both inside and outside. Further checks covered 56,250 conditional price tables, 180,792 two-color cases, 400 capped allocations with 214 positive removals, and 13,282 outcomes of 782 weighted systems. Increasing the guaranteed trimming gain from one to two times the removed mass failed. One example in units of $1/64$ has $k=3,H=1,M=816,Z=448,W=1352,E(z)=256$, giving gain $728<736$ in those units.
- **Pair and construction checks.** Exact integer probability sums for (37) covered 148,554 color assignments on 60 chosen optimizers, $5\le N\le9$, $k=3,4,5$, test prices $1,2,4,7$ and color probability $1/500$. The raw incidence expectation strictly exceeded the surviving hit expectation in 32 cases. At $N=5,k=3$, price 4, the two numerators were $3{,}000{,}000$ and $2{,}992{,}001$ over $500^5$. The digit checks covered 349,524 pairs and 110,739 representations over 29,523 signed words. There were 642,660 residue tests. In 300 small two-column trials the direct ordinary-edge count agreed with the pair construction on 954 votes, missing all 75 protected sites. Only 511 of the 700 other sites received a vote across those trials. These trials test the maps and exclusions, not the large-scale coverage claim or the asymptotic price.

### Checks for J on 22 December 2026

The separate evidence folder is `../erdos142-excess-2026-12-22/`. It contains the two document versions, `src/Excess.antt`, a standalone replay, independent test programs, negative tests, `verification.txt` and SHA-256 checksums. To rerun, use the same Rattle revision and `ANTT` setting as for I, then run `./run.sh` inside this folder.

- **AnTT.** The new module checked 40 declarations with zero holes. The standalone replay checked 1,173 items with the same new kernel and native naturals. All 35 final targeted mutations failed in their intended declarations. In a preliminary check the exchange argument still passed after restricting an assumption to strict inequality. Equality is covered by the exterior score bound, so the final statement uses the weaker hypothesis and tests a further one-unit change.
- **Scope.** The formal statements cover finite sums and charge budgets, the ordinary-count and shortfall algebra, the quotient bound, averaging constants after arithmetic inputs, exceptional-period estimates, block and pattern charges, and the edited score comparison with cleared denominators. The identification and counting of progressions, Möbius inversion, probabilistic choices, simultaneous concentration, and asymptotic conclusions are written arguments. Neither A1 nor the entire construction is formalized.
- **Independent checks.** Python enumerated 1,844,388 collision-free cuts across 936 optimizer and price cases, including 469 strict score excesses. It checked the stronger multiplier inequality on 1,228,452 triple cuts. The ranges were $5\le N\le16$, $k=3,4,5$ with eligible periods and prices $1,2,3,4,7,11,100$, plus $N=20,k=3$ at $1,2,3,4,5,7,9$. These are test prices. With all eligible periods in each case, (29) never improved on $m-r$ at a strict excess. Direct comparison of the unit sum and its product expression covered the 2,047 odd orders from 3 to 4,095. There were 13,362 step tests and 420 direct enumerations over all lifts. The three small optimizer examples in J.2–J.3 were checked against exact ranks.
- **Construction checks.** The programs also tested the two-color pattern on 24,552 mixed wraps and 65,022 candidate completions, checked 5,032 affine maps, 460,800 block inequalities and 118,543 finite exchange cases, and tested patterns from small maximum sets at $k=3,4,5$. The finite examples test the geometry and arithmetic only. No second kernel or independent outside review is claimed.

### Checks for I on 22 December 2026

The private sibling folder `../erdos142-evidence-2026-12-22/` contains the before and after documents, `src/Orbit.antt`, the standalone proof, independent finite tests, mutation tests, `run.sh`, `verification.txt` and SHA-256 checksums. It is separate from the 21 December archive. To reproduce the checks, set `ANTT` to the absolute path of a built `rattle/antt` checkout at revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` and run `./run.sh` in the evidence folder.

- **Formal scope.** AnTT checked 24 declarations with zero holes. The standalone replay accepted 1,127 items using the same new kernel and native naturals. All 14 targeted edits failed at the intended proof. The macOS run did not use the separate Linux kernel. The statements cover arithmetic consequences of the count and score hypotheses, period uniqueness in the two possible ranges, the parity replacement, digit arithmetic, squared-error summation and the deletion and packing inequalities. Rational prices are encoded after clearing denominators. The affine counting bijections, choice of maximal families, contact at a real price, probabilistic construction, distinctness of charged triples and limit arguments are written proofs.
- **Separate enumeration.** For $5\le N\le13$, $k=3,4,5$ and primes $N\le p<N+8$ with $p>k$, Python compared preimages under all affine maps with modular counts in 144,832 cases. It tested 694,128 optimizer cuts across six prices and 212 packing orders, 72 with saturated sites. For shorter periods through $N=16$ it checked 63,328 residue sets, 1,888 direct translation comparisons and 39 packing cases, four at composite periods. The independent parity check covered 209,627 endpoint and partner assignments at odd moduli through 35. A seeded test of the four blocks used a maximum free seed in $[13]$, 3,360 maps with clipping and deletions, and checked 19,639 distinct-within-map replacements. These tests cover finite instances of the mechanism. They cannot certify the asymptotic example or A1.

### What was checked

| Record | Coverage | Limits |
|---|---|---|
| Lean | Finite cut and crossing lemmas, score-to-quadratic comparison, fixed-excess reduction and selected arithmetic statements. | The missing liminf in A1, the complete estimator algorithm and analytic iteration are outside those results. |
| AnTT up to the original-dilation work | The whole-library log reports 722 declarations with no holes, 36 standalone replays and 283 rejected mutations. | The replays use the same kernel and native naturals. The real interpretation of interval names and several matching, selection and limit arguments are written separately. |
| AnTT for D4–D5 | The later 16-module project reports 263 declarations, including 76 reused ones, with zero holes. Both kernels accepted the 1,619-item proof with native naturals. All 29 targeted mutations were rejected. | The finite failed-list theorem and cancellation are covered. The asymptotic deductions and the value of $W$ remain separate. The project totals overlap. |
| Exhaustive examples | Small ranks, signs, rounding, endpoint failures, host examples and subset tests check precise finite claims. | A finite search cannot supply the missing quantifier over all sufficiently large lengths. |

The table above reports earlier runs. The original consolidation checked the source references and the archived tree. It did not rerun the mathematical proof suites. The detailed logs are `antt19/verification-722.txt`, `carry21/direct/verification.txt`, `inverse21/verification.txt` and `inverse21/VERIFY.md`. Use `docs/audits/REVIEW_21.md` for the 21 papers and `research/continuation/PROOF_DEPENDENCIES.md` for their later extensions.

### How to continue

Keep the research paused until explicitly resumed. For each new result, update the appropriate section of this file with its exact hypotheses, conclusion, proof or evidence, limits and the next step it permits. Keep a counterexample beside the inference it blocks. Mark superseded statements with the correction. Preserve any original proof and verification artifacts in a dated snapshot.

Before combining results, check the same $k$, interval, prime or stride, dilation, optimizer, permitted deletions, and error scale. Distinguish one chosen near-maximum set from every such set. Check whether two assertions hold simultaneously or only after different selections. Stop a repeated approach unless it changes an assumption, improves the necessary rate, or resolves a missing implication.

| If the next result establishes… | Then use it here |
|---|---|
| A cheap cover in (39) on an exceptional sequence | Use (43) or (51). For M.8 check the mixed surplus in (52), keep full progression supports and distinguish marked from unmarked labels. |
| An exchange on the copies of O.4 | Compare the **same** exchange with (79). Track the degree cap, the removed boundary and common sites, and the actual imbalance. |
| A proposed sampling argument at N.12 | For near optimizers use (80). For random restrictions check the independence order and host error in (84)–(85). P.6 rules out pairwise independence alone. |
| A competing set with too few progressions at a different size | Use (57) with the same selected optimizer, price and length. A first-contact optimizer from E need not satisfy (57). |
| A cover and exterior set for (39) | Check all mixed edges. Verify that the price excess, threshold cost and graph repair together are at most $o(m)$ for the same choices. |
| A structural restriction on residual matchings in (41) | Retain the original length and price. A maximal disjoint family need not be induced. |
| An improvement of (29) or (32) at a genuine optimizer | Verify the coefficient $2^k\eta$ in A1. Check (31) and identify exactly which ordinary edges excluded by J.5 the proof has to use. |
| A sufficiently small density gain on a subsequence with persistent excess | Apply B1–B2, then A1–A3. |
| Joint row samples with the C3 errors on typical primes | Deduce small $P$. Still bound $y-s$ and find the contradiction beyond C1. |
| A universal lower bound for the original $W_p(A,q)$ | Check whether it excludes C2. An independent argument is required for all joint samples. |
| An enlargement of a near-maximum row | Verify that the enlarged free set stays in the allowed interval and the gain exceeds the deficit plus boundary and cleanup losses. |
| A matching gap or small template library | Supply the missing link from the actual exceptional sequence with the required rank, edit and cut hypotheses. |

### Local snapshot

The source inventory covered 102,192 regular files, 8,144 directories below the root and 22 symbolic links, including Git metadata, local work, dependencies, earlier runs, render outputs, histories and duplicate snapshots. This document consolidates findings relevant to #142. The archive preserves the complete earlier material, including the superseded claims, separate group paper, raw evidence and the original handoff.

The project uses a local one-file sparse checkout. The starting revision was `a7b1ae9a85961b61388ea6e60ca9bef9df2559fd`. Original local edits and untracked research are also in the Git stash labeled `Erdos 142 before the one-file view, 21 December 2026`. The archive retains ignored files and original permissions. Keep it private.

**Read a proof without restoring the tree.** In this repository the command below reads D4 from the local stash snapshot. For the other sources, use the same prefix ending in `^3` for originally untracked notes, the hash without that suffix for the three edited root documents, or the starting revision for unchanged tracked files.

    git show 'a28175b20cdf4db27e2c4a8a1bbed08b29ba16a9^3:research/continuation/inverse21/README.md'

The one-file view is local. The compressed snapshot preserves all sources independently of the stash.

**Exact recovery.** From the project root, the following commands verify the archive and extract it into a new, private sibling directory. They leave this working document in place. The archive has its own original Git history and working state.

```sh
(
  set -euo pipefail
  umask 077
  cd ../erdos142-archive-2026-12-21
  shasum -a 256 -c SHA256SUMS
  destination=$(mktemp -d ../erdos142-restored-XXXXXX)
  zstd -dc original.tar.zst | tar -xpf - -C "$destination"
  printf '%s\n' "$destination"
)
```

The original root handoff is `NEXT_AUTONOMOUS_ACTION.md`. The predecessor map is `research/continuation/PROOF_MAP.md`. The snapshot was test-extracted and compared by path, type, permission bits, file size, SHA-256 digest and symbolic-link target. For mathematical use, start with this document and consult the original derivations only where needed.
