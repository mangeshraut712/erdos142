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

**Stopping point.** Further changes of affine order that use only disjointness and scale would encounter (27). The next question is whether the simultaneous families in (25), together with $m-e/H\ge(1+\delta)r$ and the optimizer's insertion and deletion constraints, force more **ordinary** progressions than the score permits. A bound using only one period or only a total number of wraps leaves this implication open.

## Evidence and recovery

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
| A way to turn (25) into an ordinary progression bound | Check the excess above $r$, the same optimizer at $H$ and the coefficient $2^k\eta$ in A1. |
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
