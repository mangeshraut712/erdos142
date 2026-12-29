### AZ. One odd height at a time and all pairs of shorter optimizers

Instead of the many simultaneous differences of AY, one can pay for successive doublings using just a **single odd height per doubling**. This gives a lower bound on prime weight from repair costs, and a necessary packing theorem for every B1 sequence. The shorter length in the packing theorem is fixed **before** choosing the two optimizers and the height.

#### AZ.1 · The two rows and the gap

Let $l\ge2$, $n=\lceil l/2\rceil$, $w>0$, $A,C\subseteq[n]$ and $h$ a positive odd integer. Use the even and odd copies
$$
                 2A,\qquad 2C+h
$$
on the integer line before clipping. Write $M_h(A,C)$ for the number of increasing progressions of their union using both copies. They have odd step and alternate. In source coordinates $(y_0,\ldots,y_{k-1})$ their signed second differences alternate between $h$ and $-h$, with the first sign positive when the first site is even. Conversely this condition with the prescribed alternating memberships gives a progression on restoring the two copies. Require positive target step, or count both orientations and divide by two. This is an exact count including possible repetitions of a source coordinate in different copies.

Put $f_w(A)=|A|-e_k(A)/w$, $g=C_w(n)$, $g'=C_w(l)$ and $D=2g-g'$. Then $0\le D\le g$ by restriction and inclusion. For any $U\subseteq A$, $V\subseteq C$,
$$
 \begin{split}
 D\le {}&(g-f_w(A))+(g-f_w(C))+\lfloor h/2\rfloor+1\\
       &+|U|+|V|+ M_h(A\setminus U,C\setminus V)/w .             \tag{230}
 \end{split}
$$
Indeed $2A$ fits inside $[l]$ and at most $\lfloor h/2\rfloor+1$ odd sites can fall off the right end. Ordinary edges internal to the two copies can only disappear under deletion and clipping. The surviving set scores at most $g'$. The bound holds with the actual number of lost sites in place of the rounding allowance. Subtracting the internal edge saving divided by $w$ is also valid when counted on the actual surviving two rows.

For clarity the exact minimum with no shift freedom beyond $h=1$ is
$$
 D=\min_{\substack{A,C\subseteq[n]\\2C+1\subseteq[l]}}
       \{(g-f_w(A))+(g-f_w(C))+M_1(A,C)/w\}.
$$
This follows by splitting every full competitor into its two parity rows. Formula (230) is useful because it allows other shifts and tests arbitrary pairs, including two copies of the same set.

#### AZ.2 · A lower bound for the prime weight

Take $v,t,F,w,c$ as in AY.2. For $Q=2^b$, $b\ge1$, put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$, $0\le j\le b$. At step $j$ let $E_j$ be **any** upper bound on $2g_j-g_{j-1}$ obtained from (230), choosing the two sets, the odd height and the deletions separately at each step. Define
$$
   l_j=\min\{1/2,E_j/(2g_j)\},\qquad
   \mathcal I_Q=\{p\text{ prime}:p\lceil Q/p\rceil\le(1+\epsilon)Q\}.
$$
For $0<\epsilon<1$, $(1+\epsilon)Q\le N$ and $F>c$,
$$
 \boxed{\displaystyle
 \sum_{j=1}^b -\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
      W(t,\eta)\ge\sum_{p\in\mathcal I_Q}\log p .}               \tag{231}
$$
The actual fractional losses $\lambda_j=(2g_j-g_{j-1})/(2g_j)$ lie in $[0,l_j]$. Telescoping gives $Q g_b=g_0\prod_j(1-\lambda_j)^{-1}$. Hence $(1+\epsilon)Q g_b<F-c$. Split the $p$ rows into pieces of length at most $n_b$ as in (227). Every indicated prime qualifies at the **same** $v$. Thus the weight on the right reaching (228) is enough for a contradiction. This lower bound uses the original site sets at every two-row test. It does not require the winning sets at different lengths to be nested.

**A positive finite test.** For triples take $N=6$, $v=t=3$, $Q=2$, $\epsilon=1/50$ and $c=1/6$. Here $F=13/3$ by AQ.4, and $c$ is allowed since $\Delta\ge1/3$. Both shorter winners at $w=1$ can be $\{0,2\}$. At $h=1$ their union is $\{0,1,4,5\}$, free with no clipping, hence $l_1=0$ using the actual boundary cost. Now $(1+\epsilon)C_1(6)=102/25<25/6=F-c$. Equation (231) certifies the prime two. Its weight alone is below (228).

#### AZ.3 · A necessary obstruction on every B1 sequence

Take $F=C_H(N)$, $\tau,w,t,\eta,\epsilon$ as in AY.3. Let $Q=2^b$ be the least power of two at least $2t\log N/K_\epsilon$. Then $b=O_k(\log\log N)$ for fixed $\tau$, and AN.1 gives $\sum_{p\in\mathcal I_Q}\log p>t\log N$ eventually. In particular $(1+\epsilon)Q g_b\ge F-c$. Define
$$
 L_\tau=\log\frac{1-\tau/4}{(1+\tau/4)(1-\tau)}>0,
 \qquad \delta_b=1-\exp(-L_\tau/b).
$$
The exact product in AZ.2 implies there is $1\le j\le b$ for which
$$
                  2g_j-g_{j-1}\ge 2\delta_b g_j .              \tag{232}
$$
Indeed if all losses were smaller, $\log(Qg_b/g_0)<L_\tau$, the reverse of the required comparison. One has $\delta_b\gg_{k,\tau}1/\log\log N$.

Fix this $j$ and put $g=g_j$. For **every** pair $A,C\subseteq[n_j]$ with total score deficit at most $\delta_b g/4$, **every** odd $1\le h\le\delta_b g/2$ and **every** deletion of at most $\delta_b g/2$ sites in the two copies combined,
$$
               M_h(A\setminus U,C\setminus V)
                              \ge w\delta_b g/2.                 \tag{233}
$$
Indeed the rounding loss is at most $\delta_b g/2$ eventually as $\delta_b g\to\infty$ by the digit lower bound. Subtract the three allowances in (230) from (232). This leaves at least $3\delta_b g/4$, more than needed. The same argument counts only mixed edges that fit in $[n_{j-1}]$ by using their actual number in the proof of (230).

Consequently any maximal packing of mixed progressions within that interval with degree cap $\lceil w\rceil$ at each target site has at least $w\delta_b g/(2k)$ edges. Otherwise the saturated sites number less than $\delta_b g/2$, and every edge avoiding them is already packed. This contradicts (233). A maximal disjoint packing has at least $\delta_b g/(2k)$ edges by the same proof. At $w=1$ this applies to any two maximum free sets. For a common set $A=C$ the bound on disjoint target edges yields a source-disjoint subfamily of size at least a $1/(k+1)$ fraction. Indeed each target edge conflicts through a shared source with at most $k$ other edges, since each source has just two copies. This allows repeated entries within a word.

**At the first halving itself.** When $w=1$ the original B1 subdivision inequality gives $2r_k(\lceil N/2\rceil)/r_k(N)\ge2^\sigma$ directly. Thus (232)–(233) also hold with $j=1$, $g=r_k(\lceil N/2\rceil)$ and $\delta_b$ replaced by $1-2^{-\sigma}$, which is again of order $1/\log\log N$. This assertion does not require a change of length by the selection in AR.

#### AZ.4 · Almost the full length scale from boundary occupancy

Put $L=\log\log N$. At the length in (232), set $n=n_j$, $g=C_w(n)$ and take any two exact optimizers $A,C$. For each fixed $\zeta>0$, the conclusion (233) and its packing consequences hold for **every odd height**
$$
                     1\le h\le n/L^{1+\zeta}.                   \tag{234}
$$
This also holds at the first free halving with the indicated replacement for $\delta_b$.

Indeed put $q=\lfloor L^{1+\zeta/2}\rfloor$. There are $q^{1-o(1)}$ residues modulo $q$ with no nonconstant modular midpoint triple. Use the digit lower bound for triples inside the first $\lfloor q/3\rfloor$ residues so that a modular equation lifts to an ordinary one. Copying any score winner of length $\lfloor n/q\rfloor$ into these residues shows $C_w(\lfloor n/q\rfloor)\le g/q^{1-o(1)}$. All clipped sites come from a suffix of the odd source of length at most $\lfloor h/2\rfloor+1\le\lfloor n/q\rfloor$. The induced degree bound gives
$$
 \#\{\text{clipped occupied sites}\}
      \le \frac{k}{k-1} C_w(\lfloor n/q\rfloor)
      \le g/L^{1+\zeta/2-o(1)}
      =o(\delta_b g).
$$
Use this in (230). The estimate need not hold for an arbitrary near optimizer with large degrees, which is why the assertion here uses exact ones.

**Distinct triples at the first halving.** Let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $\delta=1-2^{-\sigma}$, and take $A=C$ any maximum free set. For every odd $h$ in (234) let $P_h$ count pairs of $A$ at distance $h$. There is a disjoint packing of at least $\delta g/6$ mixed target triples. A repeated source in such a triple must occur in adjacent positions because the two endpoints belong to the same copy. Adjacent repetition makes the target difference $h$ and the third source lies at distance $h$ from the repeated one. There are at most two mixed target triples of this kind per pair. Since
$$
     \sum_{h\ge1}P_h=\binom{g}{2},\qquad
     g/n\le\exp(-c_1(\log n)^{1/9}),
$$
at most $O(g/\delta)=o(n/L^{1+\zeta})$ heights have $P_h>\delta g/24$. The density bound is the [Bloom–Sisask theorem](https://arxiv.org/abs/2309.02353) used in AY.4. At each remaining odd height at least $\delta g/12$ packed triples have three distinct sources. Passing to disjoint sources loses a factor at most four. Thus at almost every such odd height there are at least
$$
                \delta g/48
$$
pairwise site-disjoint triples of distinct elements of $A$ with absolute second difference exactly $h$, ordered by the target positions. They need not be increasing in the source. An ordered word determines its absolute difference, so the lists across heights are disjoint as lists of words. Together they contain $\gg_{a,\zeta}ng/L^{2+\zeta}$ words, for every maximum free set on that half interval. No common disjointness of vertices across heights is inferred.

#### AZ.5 · A common set of sums in every odd residue class

Reflection removes the choice of sign in a related test. Continue with $k=3$, $n,g,\delta,L$ at the first free halving. Put $R=\lfloor n/L^{1+\zeta}\rfloor$ and let $A$ be any maximum triple-free set in $[n]$. For **every** subset $A'\subseteq A$ obtained by deleting at most $\delta g/4$ sites one has the simultaneous inclusion
$$
     \{2(n-1)+h: h\text{ odd},\ |h|\le R\}
                     \subseteq A'+2\cdot A'+A',                 \tag{235}
$$
where $2\cdot A'=\{2y:y\in A'\}$. In particular the right side covers **every class modulo every odd integer $q\le R$**. The same deletion works across all moduli and every combined set of congruences whose odd least common multiple is at most $R$.

**Proof.** Use $C=n-1-A$ in the other copy. For $h>0$ take the even targets $2x$ and odd targets $2(n-1-y)+h$. A mixed triple with even endpoints gives $x+2y+z=2(n-1)+h$ with $x,y,z\in A$. Odd endpoints give the identical sum with the roles interchanged. Delete the sites outside $A'$ from both copies, for a total of at most $\delta g/2$. Equation (233) with (234) leaves at least one mixed triple. To obtain the negative sign apply the same proof with the reflected set in the first copy, then reflect the sum back. The odd offsets in the stated range contain at least $R$ consecutive terms with stride two, which is invertible modulo odd $q$. This proves (235). Repeated sources are permitted here.

For example, after any such deletion no dilation of the remaining set by a unit modulo an odd $q\le R$ can lie in an interval of consecutive residues of size $s$ with $4s-3<q$. Otherwise the dilated sumset would lie in at most $4s-3$ consecutive residues. More generally, for **any** set $T$ of residues with $T+2\cdot T+T$ missing a class, more than $\delta g/4$ occupied sites of $A$ must lie outside $T$ modulo $q$. This test uses actual joint incidence of the same set in every congruence class. It rules out concentration of the specified kind, but many residue patterns cover the full group.

#### AZ.6 · Quantitative form of the common residue test

For triples there is a direct strengthening of (235). For a set $E$ and an integer $s$ let
$$
        R(E,s)=\#\{(x,y,z)\in E^3:x+2y+z=s\}.
$$
Let $n=\lceil N/2\rceil$ and let $h>0$ be odd. In
$$
                    2E\ \cup\ (2(n-1-E)+h)
$$
before clipping, the number of mixed triples is **exactly** $R(E,2(n-1)+h)$. Each unordered pair of endpoints and its middle label give one mixed triple with even endpoints and another with odd endpoints. The pair has distinct members by parity. The two orders counted by $R$ account for exactly those two triples. The two unmixed contributions total $2e_3(E)$. At $N=2n$ and $h=1$ this gives the exact maximum free size among sets invariant under reflection $x\mapsto2n-1-x$ as
$$
     2\max\{|E|: E\subseteq[n],\ e_3(E)=0,\ R(E,2n-1)=0\}.
$$
Indeed a reflection-invariant set is uniquely determined by its even sites, and at this height no clipping is needed.

Return to the first free halving under B1. For every $S\subseteq A$ and every odd $|h|\le R$ the preceding identity gives
$$
 \boxed{\displaystyle
    2|S|+R(A\setminus S,2(n-1)+h)
                      \ge (2-o(1))\delta g .}                   \tag{236}
$$
Here $R$ without arguments is the height bound in AZ.5. Apply the construction to $E=A\setminus S$, reflecting it first if $h<0$. The number of clipped sites is bounded by that for the corresponding full source $A$ or its reflection, which is $o(\delta g)$ by AZ.4. Delete at most one site per remaining mixed triple and use $r_3(N)\le2(1-\delta)g$. This proves (236) with a uniform error. Thus for any fixed $0<\xi<1$ the deletion allowance in (235) may be raised to $(1-\xi)\delta g$ eventually.

For each odd $q\le R$ let $m_i$ count the sites of **this same $A$** in residue $i$ modulo $q$. Every set $T$ of residues with $T+2\cdot T+T$ missing a class satisfies
$$
                       \sum_{i\notin T}m_i\ge(1-o(1))\delta g.
$$
More generally, pick any target class $s\bmod q$ and any nonnegative weights $u_i$ with $u_i+u_j+u_l\ge1$ whenever $i+2j+l=s\bmod q$ and all three classes are occupied. Then
$$
                  \sum_i u_i m_i\ge(1-o(1))\delta g/3 .
$$
Indeed deleting all sites of weight at least $1/3$ removes every representation of the target class, including those with repeated entries. Choose a corresponding height in (236). The same deduction works for a combined congruence modulo any odd least common multiple at most $R$. It does not provide an upper estimate for the minimum such weight among the actual occupancies.

#### AZ.7 · A genuine finite loss from insisting on a maximum source

At $N=30$, the free rank and the reflection-invariant free rank are both 12. Yet starting with a maximum free set of length 15 and deleting sites from that set before the symmetric lift at $h=1$ produces at most **ten** sites.

Indeed $E=\{0,1,4,5,11,13\}$ is free with $29\notin E+2\cdot E+E$, so the symmetric lift has 12 sites. The [exhaustive calculation](../erdos142-occupancy-2026-12-26/symmetric.log) gives $r_3(15)=8$ with four maximizing masks. The minimum number of source deletions to avoid the sum 29 on those masks ranges from three to four. Thus their largest acceptable submask has size $8-3=5$.

**Verification argument.** Scan sites in increasing order. The empty set is free. Appending site $z$ to a free set preserves freeness exactly when there is no $d>0$ with $z-d,z-2d$ both present, because $z$ is the largest site. Branch on every allowed addition and on omission. This visits every free subset exactly once at each completed length. Checking reflection directly gives the two ranks at 30. For each maximum at 15 one can check every submask by forming its union with the reflected copy and testing all steps. Independently, if $x+2y+z=29$ occurs, every successful deletion must remove at least one of the distinct sites among $x,y,z$. Branching on each such choice gives the same minimum. The [source](../erdos142-occupancy-2026-12-26/symmetric.cpp) implements both checks. In (230) a smaller source can give a strictly better final result than restricting both copies to the same maximum and its reflection.

#### AZ.8 · Disjoint representations for each prescribed residue

One can make the distinct-site conclusion simultaneous over individual residue targets. Take the hypotheses of AZ.5 and put $M=\lceil\exp(L^{10})\rceil$. For all large $N$, for **every** odd $q\le R/(4M)$ and **every** class $s\bmod q$, there exists a single positive odd $h\le R$ with $2(n-1)+h\equiv s\bmod q$ such that
$$
                  x+2y+z=2(n-1)+h
$$
has at least $\delta g/6$ pairwise disjoint representations by three distinct sites of $A$. The modulus range is $N^{1-o(1)}$. A target modulo any allowed product of distinct odd primes is included. Heights and packings may depend on the target.

**Proof.** The admissible heights contain a progression of $M$ terms of step $2q$, by invertibility of two modulo $q$ and the bound on $q$. A repeated site must give $3x+z=2(n-1)+h$ since the two endpoints have odd sum. For each fixed $x\in A$, at most $r_3(M)$ of these heights have the required $z\in A$ because those candidates for $z$ form a progression. Thus some one height has at most $g r_3(M)/M=o(\delta g)$ such pairs by the density estimate of AY.4. Remove both sites in every pair at that height. Take a maximal collection of disjoint representations in the remainder. If its size were less than $\delta g/6$, deleting all its sites together with the first deletions would cost at most $\delta g/2+o(\delta g)$ and leave no representation. This contradicts (236).

In fact, after choosing this height any additional deletion of $\delta g/4$ sites still leaves a packing of the asserted size, by the same argument with total cost at most $3\delta g/4+o(\delta g)$. This order of quantifiers permits one common deletion across all targets. It does not assert a disjoint union of all the packings.

#### AZ.9 · A joint obstruction modulo $q$ and $2q$

For a concrete exclusion using two partitions of the same sites, take odd $q\le R$ and write $m_{i,0},m_{i,1}$ for the even and odd populations of $A$ in class $i\bmod q$. Thus each is an actual population modulo $2q$ and $m_i=m_{i,0}+m_{i,1}$. Fix any $c\bmod q$ and any set $T$ of classes with
$$
          i+j=2(c-l),\quad i,j,l\in T\quad\Longrightarrow\quad i=j
                    \qquad(\bmod q).
$$
For example this holds if $T\cup(c-T)$ contains no nonconstant modular midpoint triple. Then
$$
 \boxed{\displaystyle
     \sum_{i\notin T}m_i+\sum_{i\in T}\min(m_{i,0},m_{i,1})
                        \ge (1-o(1))\delta g .}                 \tag{237}
$$
Indeed remove all sites outside $T$ and the less frequent parity in each remaining class, breaking ties arbitrarily. Take an odd height in (235) with $2(n-1)+h\equiv2c\bmod q$. In any surviving representation $x+2y+z=2(n-1)+h$ the two endpoints would be congruent modulo $q$ by the hypothesis on $T$. They would then have the same parity by the deletion. The target is odd, a contradiction. Equation (236) now gives (237) uniformly in $q,T,c$.

**Finite version.** Write $D$ for the left side of (237). One may start with any triple-free set $A\subseteq[n]$, use any odd $q$ and choose an odd $h$ of absolute value at most $q$ in the required class. Such a representative exists since adding $q$ reverses parity. The surviving source $E$ has size $|A|-D$. Reflect $E$ inside $[n]$ first if $h<0$. Form the two complementary copies from AZ.6 at positive height $|h|$. They are free on the whole line by the parity obstruction, so with $b$ the actual number of sites clipped at length $N\in\{2n-1,2n\}$ one has
$$
             2D+b\ge 2|A|-r_3(N).
$$
This gives a direct finite calculation with no unknown asymptotic error. For $q\le R$ on the original sequence one has $b=o(\delta g)$ uniformly by AZ.4.

This can apply even if $T+2\cdot T+T$ contains the target class $2c$. For instance, modulo five take $T=\{0,1\}$ and $c=1$. The reflection preserves $T$, its entire weighted sumset is the group, and both representations of the target using these classes have equal endpoint classes. Thus the test tracks information lost by checking support of the sumset modulo $q$ alone. It excludes any proposed B1 sequence with a maximum half-set violating the displayed lower bound by a fixed relative margin. There is no proof that every failure sequence has such a half-set.

#### AZ.10 · A prime-weight inequality directly in the joint occupancies

For triples take $w=1$, $v=t=H$, $F=C_H(N)$, $0<c=\eta\Delta<\Delta$ and $Q=2^b$ as in AZ.2. For each $j=1,\ldots,b$ take one maximum free $A_j\subseteq[n_j]$. Choose any positive odd $h_j$ and any list of odd moduli. Record for each occupied site its parity and its vector of residues in these moduli. A type has the **actual** number of occurrences in $A_j$. Choose a collection of types to discard, of total population $D_j$. Require that for every three remaining occupied types with opposite endpoint parities there is at least one listed modulus $q$ in which the type entries fail
$$
              i+2l+i'=2(n_j-1)+h_j\bmod q .
$$
Here $i,i'$ are endpoint entries and $l$ the middle entry. A type can be used more than once in this test. There is no restriction on the product of the moduli. The height is fixed before applying all the tests. The single-modulus rule of AZ.9 gives one way to choose discarded types. Using several moduli allows different triples to be excluded by different congruences, with each discarded site paid for only once.

Let $B_j$ be the actual number of clipped sites in the reflected lift of the surviving source into $[n_{j-1}]$. Then
$$
 \boxed{\displaystyle
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{F-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\in\mathcal I_Q}\log p .}                   \tag{238}
$$
Indeed an exact representation of the odd target would pass every congruence with opposite endpoint parities. Thus the lifted set is free by AZ.6 and $2r_3(n_j)-r_3(n_{j-1})\le2D_j+B_j$. Multiply by $2^{j-1}$ and telescope. Splitting each prime row into pieces of length at most $n_b$ completes the proof as in (231).

At an original B1 length with $\tau,\epsilon,\eta$ from AY.3 and $Q$ as in AZ.3 at $w=1$, every allowed choice must therefore satisfy
$$
         \sum_{j=1}^b 2^{j-1}(2D_j+B_j)\ge \tau F/2 .
$$
Indeed the weight would otherwise exceed (228) since $(F-c)/(1+\epsilon)-r_3(N)\ge\tau F/2$. This isolates a concrete joint occupancy quantity whose **upper** bound could yield the desired contradiction. Taking a large product of moduli makes the congruence constraints more precise, but supplies no estimate that the required discarded population is small.

**Finite check.** At the actual cap $H(N)$ and reduction $t=H(N)$, the [joint calculation](../erdos142-occupancy-2026-12-26/joint.py) used $6\le N\le32$, $Q=2,4,8,16$ when admissible, $\epsilon=1/50,1/5,1/2$ and $\eta=1/5,1/2,4/5$. It selected the smallest recorded loss at each step independently, which is legitimate because each step bounds the true difference of the two ranks. The full set wins at the cap since every degree is smaller. Of 804 cases, 146 met (238). All 162 prime occurrences that it certified passed the direct test $J_p(1)<C_H(N)-c$. The same prime may occur in several cases.

**Open implication.** The test (231) would be met by sufficiently cheap choices throughout the chain. At the first free halving even one height admitting total cost $o(g/\log\log N)$ in (230) would contradict B1. Neither the absence of ordinary progressions nor the prime incidence bounds above prove that small cost. In particular (233) gives a necessary condition on genuine sets, not an exclusion of every exceptional sequence.
