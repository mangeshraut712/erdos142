### CQ. Counting parallel extensions over a long interval

For $k\ge5$ the first free halving admits a necessary count independent of AG.2. We use consecutive odd shifts instead of the multiples in CP. The price is that a single source progression may now pay for many tests.

#### CQ.1 · The physical cover

Take the CP source $A$, $Q=\{1,3,\ldots,2M-1\}$ and $2x+3\max Q<N$ throughout $A$. Delete both copies of any $P\subseteq A$ and write $B=A\setminus P$, $G=2|A|-r_k(N)$. All membership tests below use $B$. Put $R_d=|\{z:z,z+d\in B\}|$ for $d>0$.

For each increasing progression $(x+iD)_{0\le i<\lceil k/2\rceil}$ in $B$ with $D\equiv2\bmod4$, count
$$
 e(x,D)=\#\{s\in Q\cup(-Q): x+D/2+s+iD\in B
                 \text{ for every }0\le i<\lfloor k/2\rfloor\}.
 \tag{459}
$$
For each such $s$ pay the site $2x+|s|((x\bmod2)+2{\bf1}_{s>0})$ at shift $|s|$. Indeed the offset indices $j$ in $Y=2x+qj$ satisfy $Y\equiv-qj\bmod4$. Hence they alternate between the two indices of a given parity for physical step $D$. The larger comes first exactly for $s=q$ in (453). The odd positions give the entire second progression in (459). A physical step divisible by four would give a forbidden source progression at constant index. Since the possible second starts lie on a progression of length $2M$ and step two, and each passing start gives a distinct pair,
$$
                 e(x,D)\le\min\{r_k(2M),R_D\}.                  \tag{460}
$$

For $k\ge7$ orient each odd-step four-term source progression from its unique even endpoint $x$, with signed step $a$. Count a shift once if either pair is present,
$$
 o(x,a)=\#\{q\in Q:
 \{x-a-2q,x-2a-2q\}\subseteq B
 \ \text{or}\ \{x+4a+2q,x+5a+2q\}\subseteq B\}
 \le 2\min\{r_k(M),R_{|a|}\}.                                   \tag{461}
$$
Pay $2x$ at each passing shift. To verify coverage, orient an odd physical step $D$ so $D\equiv-q\bmod4$. The indices advance by one cyclically, giving odd source gap $a=(D-q)/2$ except for $a+2q$ at the wrap. The first index zero occurs by position three, leaving room for the full block of indices $0,1,2,3$. Of the at least three positions outside it, two lie on the same side. The nearest two there give exactly the indicated pair. On each side one member varies along a progression of length $M$ with absolute step four, and the unordered pairs are distinct on that side. This proves both bounds.

For $k=5,6$ use instead each unordered odd-step triple and let $o$ count passing orientation and shift pairs in (454). Pay $2x+q(x\bmod2)$ for each signed start $x$. CP.1 gives coverage, with $o\le2r_k(M)$.

Let $E,O$ count the respective source progressions with positive counts. Each lift has $2|B|$ sites by the index congruence and injectivity at fixed index. Removing the paid sites leaves at most $r_k(N)$ sites. Summing, with repeated payments allowed, gives
$$
 M(G-2|P|)\le\sum e+\sum o
 \le r_k(2M)E+2r_k(M)O\le2r_k(M)(E+O).                          \tag{462}
$$
The last step splits an interval in half. For $k\ge7$ write $E_d,O_d$ for counts by absolute step and $c_d=E_d+2O_d$. Then the middle sum is at most $\sum_d c_d\min(2r_k(M),R_d)$ by (460)–(461). In particular for every $T\ge0$,
$$
 2r_k(M)\sum_{R_d>T} c_d
 \ge \big[M(G-2|P|)-T(E+2O)\big]_+ .
$$
This tests whether the actual steps supporting the blocks have enough parallel pairs.

#### CQ.2 · Scale under B1 failure

At the exceptional first halving take $n=\lceil N/2\rceil$, $g=r_k(n)$, $r_k(N)\le2(1-\delta)g$, $\delta\gg1/L$, $L=\log\log N$. Fix $\zeta>0$ and take $M=\lfloor n/(20L^{1+\zeta})\rfloor$. Trim a maximum source in $[0,n)$ to the required boundary. The removed suffix has length at most $3M+1$.

For $b=\lfloor n/M\rfloor$, AZ.4 supplies $b^{1-o(1)}$ residues in the first third modulo $b$ with no nonconstant modular midpoint triple. Copy a maximum free set of length $M$ by $u\mapsto bu+r$ for each such residue $r$. All images lie in $[0,n)$, and consecutive triples force any progression to stay in one residue. Thus $r_k(M)\le g/b^{1-o(1)}=o(\delta g)$. Four intervals of length $M$ cover the suffix, so $G\ge(2-o(1))\delta g$. Uniformly for every $|P|\le\delta g/4$, (462) forces
$$
 E+O\ge(3/4-o(1))\delta g\,M/r_k(M)
       \ge \delta n/L^\varepsilon
 \quad\text{eventually for every fixed }\varepsilon>0.           \tag{463}
$$
Indeed $Mb\sim n$ and $b^{o(1)}=L^{o(1)}$. This conclusion concerns blocks with surviving extensions in the long interval. It does not require modular injectivity or assert that the same blocks pass the BF tests.

The open step is an upper bound for the sum in (462) after a common deletion. The pair bound alone allows many blocks at popular steps. This leaves (259), the cases $k=3,4$ of this approach, and the general asymptotic problem unresolved.

[Seeded check](../erdos142-parallel-extensions/check.py) · [Counts](../erdos142-parallel-extensions/checks.log). For 840 free sources with preliminary deletions and six shifts each, the check enumerates actual target progressions before payment and verifies that none survive. It tests the cover for $5\le k\le10$ independently of the asymptotic argument.

### DH. One site order across heights

Use BF for triples with $R\ge10$. Fix $J$ and initial pairs $P_0$ as in DG. On the residual labelled rows $V_h$ take **all** unordered pairs of rows sharing two sites, including within one height. Write such an overlap as $abx,aby$. The sites are distinct. Indeed any two sites $a,b$ have only three possible completions by BF.2. In coordinates $2(z-a)/(b-a)$ these have formal labels $-2,1,4$ with $a,b$ labelled $0,2$. This notation only means $2(z-a)\equiv i(b-a)\pmod q$, with no division required. The labels are distinct modulo this relation by BF.1, so a support fixes the midpoint and hence its height. Also no other triple on the four sites is possible. For $i,j$ distinct in $\{-2,1,4\}$ and $l=0,2$, every choice of midpoint in $(i,j,l)$ gives a nonzero second difference of magnitude at most ten, again excluded by BF.1.

List every other row through $x$ at the first height and every other row through $y$ at the second. Let $b'$ count entries meeting the four sites twice and $c$ those meeting them once. We have $b'\le14$ since for each tip the pairs with $a,b$ have at most two remaining completions each and the pair with the other tip at most three. Put
$$
 L_e=\frac23\int_0^1 t^3(1-t)^{b'}(1-t^2)^c\,dt.
$$
Then
$$
 B(J)\le\left\lfloor |P_0|+\sum_{h\in J}E(V_h)-\frac23\sum_e L_e\right\rfloor. \tag{525}
$$

Use one uniform order for every height. Require both tips before both shared sites (probability $1/6$). Independently the earliest of the four uniform priorities is $1-t$ with density $4t^3$. Require each listed competitor to have an outside site earlier than this. Conditional on the four priorities the events are increasing in independent early indicators, so (519)'s product argument gives success probability at least $L_e$. Both tips now win singleton groups. Each such group designates its losing pair uniquely. For each pair with $r$ designations pay it instead if $r\ge2$. Since $r\le3$, this saves at least $2\binom r2/3$ even with overlapping successes. Taking expectations proves (525). Restriction to $t\le1/(2\sqrt{1+c})$ gives $L_e\gg(1+c)^{-2}$.

[Check](check.py) · [Counts](checks.log). The check tests modular exclusions and the integral by exact permutation counts on small modular families. The total discount needed in (259) remains open.

An incidence version needs no overlap enumeration. Keep rows whose three local degrees are at most $d$ in the original residual family. Let $w$ be their number and $p_i$ the number of distinct pairs of parity difference $i$ they use. Each row uses one equal and two opposite pairs. Summing $\binom j2\ge j-1$ over used pairs of multiplicity $j$ gives at least $3w-p_0-p_1$ overlaps. Thus the discount in (525) is
$$
 \gg (3w-p_0-p_1)/(1+d)^2. \tag{526}
$$
This requires a bound on the union of actually used pairs. The ambient pair count can swamp $w$.
