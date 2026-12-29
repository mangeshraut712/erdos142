### AR. A lower bound from a joint choice of length and price

**What changes.** B1 failure alone gives, after a further selection, an explicit family of primes that must qualify. Membership uses shorter **free ranks** even when the reduced price is well above one. The same argument forces a negative moment bound on these ranks using the actual steps in one optimizer. The number of primes in the family remains uncontrolled from below.

#### AR.1 · The selection

Suppose $C_{H(M)}(M)\ge a r_k(M)$ along unbounded $M$, for some fixed $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. In this section $\rho(l)=r_k(l)/l$. One can choose unbounded starting lengths $M$, with
$$
 T=(21/13)H(M)\log M,\quad K=\lceil\log\log M\rceil,\quad
 s=\frac{\nu\log b}{\log H(M)},\qquad
 \sigma=\frac{\log b}{2\log T},
$$
an eligible length $M/T<N\le M$, and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. Here eligibility means $l\le M/K$ or $l=\lceil M/i\rceil$ for some positive integer $i$. For every eligible $M/T<l\le M$ and $1\le w\le v$,
$$
 \boxed{\displaystyle
   \frac{C_w(l)}F\le
   \left(\frac{l}{N}\right)^{1+\sigma}
   \left(\frac{\rho(l)}{\rho(N)}\right)^2
   \left(\frac wv\right)^s.}                                    \tag{194}
$$
For $l\le M/T$, $\rho(l)>\sqrt b\,\rho(N)$. The length is chosen by a new objective, not presumed to be the minimizer of B1 or the contact in B3.

**Proof.** Put
$$
 P(l)=\max_{1\le w\le H(l)}
       \frac{C_w(l)}{r_k(l)w^{s_l}},
 \qquad s_l=\nu\log b/\log H(l).
$$
The limsup of $P$ is at least $a/b^\nu>b$. Choose $b'$ strictly between $b$ and that lower bound. Along a sequence of $M$ one has $P(M)>b'$ and
$$
         \sup_{M/T<l\le M}P(l)\le(1+o(1))P(M).
$$
For a finite limsup take a sequence approaching it, since $M/T\to\infty$. For an infinite limsup take successive records. Throughout the range $H(l)/H(M)=1+o(1)$ uniformly. Freeze $h=H(\lfloor M/T\rfloor)$ and set
$$
       A(l)=\max_{1\le w\le h} C_w(l)/(r_k(l)w^s).
$$
Then $A(l)\le(1+o(1))P(l)$, since $0\le (s_l-s)\log w=o(1)$. Also $A(M)\ge(1-o(1))P(M)$. Indeed if the winning price exceeds $h$, sampling at retention probability $(h/w)^{1/(k-1)}$ gives $C_h(M)\ge(h/w)^{1/(k-1)}C_w(M)$. The frozen cap ensures the selected price is allowed at $N$.

Maximize
$$
                   \frac{A(l)}{\rho(l)}(M/l)^\sigma
$$
over the eligible lengths in $(M/T,M]$. Take $N$ attaining the maximum and $v$ attaining $A(N)$. By partition into consecutive pieces, $\rho(l)\ge(1-o(1))\rho(M)$ uniformly for eligible lengths in this range. For $l\le M/K$ the factor is at least $1/(1+1/K)$. For $l=\lceil M/i\rceil$ use $i$ pieces and $il/M\le1+i/M$ with $i=O(T)$. Comparing to $M$ now gives
$$
 \frac{\rho(N)}{\rho(M)}
 \le\frac{A(N)}{A(M)}(M/N)^\sigma\le(1+o(1))\sqrt b,\qquad
 A(N)\ge(1-o(1))b'/\sqrt b>\sqrt b.
$$
In particular $v>1$. B1's mixed-prime estimate gives $\rho(l)\ge(1-o(1))b'\rho(M)$ for $l\le M/T$ since $C_{H(M)}(M)\ge P(M)r_k(M)$. This proves the claim outside the selection range. Comparing the objective at $l$ with the one at $N$ and expanding the definition of $A$ gives (194) with no error term.

#### AR.2 · A family of qualifying primes computable from ranks

Fix this $N,v$ and **one** optimizer $B$ at $v$ of size $m$ and edge count $e$. Put $d=e/v=m-F>0$ and $\Delta=C_{H(N)}(N)-r_k(N)$. For $2\le q\le N$ write
$$
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)},\qquad
 L_q(t)=\min\{\sqrt b,\ Q_q^{\sigma/2}t^{s/2}\}.
$$
Take any $t\ge1$, $0<\xi<1-1/\sqrt b$, and $\eta=\xi F/\Delta\in(0,1)$. Then
$$
 \begin{split}
 \mathcal P(t,\xi)&=\{p\le N:\ p\text{ prime},\
                           u_p<(1-\xi)L_p(t)\},\\
 \boxed{\displaystyle
 W(t,\eta)&\ge\sum_{p\in\mathcal P(t,\xi)}\log p .}               \tag{195}
 \end{split}
$$
Every member qualifies at the **same price** $v$.

**Proof.** The rounded lengths $n_q$ are eligible since $\lceil\lceil M/i\rceil/q\rceil=\lceil M/(iq)\rceil$ and taking a row cannot increase length. If $n_q\le M/T$, then $u_q\ge\rho(n_q)/\rho(N)>\sqrt b$ and the test is empty. Otherwise for $1\le t\le v$, monotonicity in length and (194) imply
$$
 \frac{J_q(v/t)}F\le \frac{q C_{v/t}(n_q)}F
 \le \frac{Q_q}{q}\,\frac{u_q^2}{Q_q^\sigma t^s}
 \le \frac{u_q^2}{Q_q^\sigma t^s}.                              \tag{196}
$$
The rank test makes this strictly smaller than $(1-\xi)^2$. If $t>v$, then $J_q(v/t)=R_q\le u_q r_k(N)<(1-\xi)F$. This proves (195). In particular $t$ need not be as large as the original $H(N)$.

**A sufficient contradiction threshold with the actual divisor cost.** Write $a_j$ for the number of step-$j$ progressions of $B$ and $e_q=\sum_{q\mid j}a_j$. Restricting $B$ to the same rows gives $J_p(v/t)\ge m-t e_p/v$. Consequently a nonempty certified family must satisfy
$$
 \sum_{p\in\mathcal P(t,\xi)}\log p
 < \frac{t d}{d+\xi F}
      \sum_j\frac{a_j}{e}
            \sum_{\substack{p\mid j\\p\in\mathcal P(t,\xi)}}\log p
 \le\frac{t\log N}{1+(k-1)\xi}.                                  \tag{197}
$$
Every prime on the left requires $t e_p/e>1+\xi F/d$ and $d\le F/(k-1)$ by the degree bound. If $v<h$ then $d/F=s$ since the smooth branch $(m-e/w)w^{-s}$ has an interior maximum at $v$. In that case the first multiplier is just $ts/(s+\xi)$. No derivative equality is assumed at the cap. Because all the primes use the same price, (197) can require far less weight than the general all-price estimate.

#### AR.3 · A joint constraint on the same occupied progressions

Whenever $u_q<\sqrt b$, necessarily $e_q>0$ and
$$
 \boxed{\displaystyle
       \frac{e_q}{e}\ge Q_q^{\sigma/s} u_q^{-2/s}.}               \tag{198}
$$
Indeed if $e_q=0$ the rows are free and $u_q r_k(N)\ge m>F$, impossible. Otherwise put $t=e/e_q$. Restriction gives $J_q(v/t)\ge F$. If $t>v$ this again contradicts the rank cap. Thus (196) applies and gives (198). This argument has no tolerance or exception set. With $\operatorname{rad}(j)$ the product of distinct prime divisors of $j$, it implies
$$
 \sum_{\substack{p\le N\\ u_p<\sqrt b}}
        (\log p) Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j\frac{a_j}{e}\log\operatorname{rad}(j)
 \le\log\left\lfloor\frac{N-1}{k-1}\right\rfloor.                 \tag{199}
$$
Here and in the sum on the left $p$ denotes a prime, with $\operatorname{rad}(1)=1$. One can instead sum over all prime powers $q=p^a$ with weight $\log p$ and replace $\log\operatorname{rad}(j)$ by $\log j$. For each fixed $q$, (198) and $e_q\le e$ already force
$$
 \liminf(\log\log N)\log\frac{\rho(\lceil N/q\rceil)}{\rho(N)}
       \ge \frac{\log b\,\log q}{4(4k-3)} .
$$
Indeed $Q_q=q+O_q(1/N)$ and $u_q=(q/Q_q)\rho(n_q)/\rho(N)$, with the alternative $u_q\ge\sqrt b$ stronger. If step-one runs cover the entire cost, then $e_q/e\le 1/q$ by decreasing counts and the same argument gains another $\nu\log b\,\log q/(8(k-1))$ up to the cap. Even without such a cover, (182) and (198) require actual mass in runs whose generating steps carry the prime whenever the right side of (198) exceeds $1/p$.

#### AR.4 · A bound on all shorter lengths at the same selection

Fix $y>1$ and take **any** integers $n\le N/(\log N)^y$. Uniformly along the selected lengths,
$$
 \frac{\rho(n)}{\rho(N)}
 \ge b^{\min\{1/2,\ y/(4(4k-3))+\nu(y-1)/(8(k-1))\}}-o(1).     \tag{200}
$$
For $n\le M/T$ this follows from AR.1. Otherwise $n$ is eligible eventually, $Q=N/n\ge(\log N)^y$, and $Q\le T$. Let $P=Q/(\log\log N)^2$. Since $\sum_{p\le P}e_p\log p\le e\log N$, some prime $p\le P$ has $e_p/e\le\log N/\vartheta(P)$. Set $t=\vartheta(P)/\log N>1$ eventually. As in AN.1,
$$
 F\le J_p(v/t)\le p\lceil Q/p\rceil C_{v/t}(n)
      \le (1+(\log\log N)^{-2})Q C_{v/t}(n).
$$
If $t>v$, this gives $\rho(n)/\rho(N)\ge\sqrt b-o(1)$. Otherwise (194) gives at least $(1-o(1))Q^{\sigma/2}t^{s/2}$. Now $\log T=(4k-3+o(1))\log\log N$ and $\log t\ge(y-1-o(1))\log\log N$ by the prime number theorem. Substitution proves (200). In contrast to using separate selections, the fixed subdivisions, (195), (198) and (200) all concern one length and one price.

#### AR.5 · Local changes at every residue, with the same occupied sites

The scalar estimate (198) loses information on where the sites actually are. Here is a refinement. It allows the row price, the set of deletions and the set of additions to depend on **both** the modulus and the residue. At a tight bound the rows must pass full optimality tests even on the unoccupied sites.

Keep $u_q<\sqrt b$ and abbreviate
$$
 \Lambda_q=(Q_q/q)u_q^2Q_q^{-\sigma},\qquad
 \beta=d/F,\qquad z_{qi}=q m_{qi}/m,\qquad f_{qi}=q e_{qi}/e,
$$
where $m_{qi},e_{qi}$ count the occupied sites and edges in row $i$ of $B$ modulo $q$. Then $\sum_i z_{qi}=q$ and $\sum_i f_{qi}=q e_q/e$. Put
$$
 D_q(t)=\min\{\Lambda_q t^{-s},u_q r_k(N)/F+(1-t/v)_+\,q n_q/F\}
 \qquad(1\le t\le v).
$$
In fact $qC_{v/t}(n_q)/F\le D_q(t)$. The first bound is (196). For the second, $e(Y)\ge |Y|-r_k(n_q)$ by deletion, so the sharper expression $[t u_q r_k(N)/v+(1-t/v)q n_q]/F$ also works.

For any row let $D_x$ count the progressions in that row involving $x$ for which all other sites are occupied. This counts both the degree of a selected site and the cost of adding a vacancy. At price $w$ define
$$
 L_{qi}(w)=\max_S \sum_{x\in S}
 \begin{cases}
 D_x-w & x\in B,\\
 w-D_x & x\notin B ,
 \end{cases}
$$
where $S$ ranges over sets of sites in the row with no two in a common potential progression in the row. The empty set is allowed. Toggling membership on $S$ changes the profit $w|Y|-e(Y)$ by exactly this sum, since no edge can be affected twice. In particular $L$ dominates every positive single-site gain. One may also allow any simultaneous change and use its actual profit gain, including interactions, in place of this lower bound.

Define
$$
 \begin{split}
 g_q(z)&=\max_{1\le t\le v}
       \frac{((1+\beta)z-D_q(t))_+}{\beta t},\\
 G_{qi}&=\max_{1\le t\le v}
 \left(\frac{(1+\beta)z_{qi}-D_q(t)}{\beta t}
                      +\frac q e L_{qi}(v/t)\right)_+ .
 \end{split}
$$
Then for **every** array of nonnegative weights $\lambda_{qi}$ supported on the indicated moduli,
$$
 \boxed{\displaystyle
  \sum_{q,i}\frac{\lambda_{qi}}q G_{qi}
   \le\frac1e\sum_{(x,j)}\sum_{q\mid j}\lambda_{q,x\bmod q}.}     \tag{AR5}
$$
The outer sum at right runs over actual progressions of $B$ by start and step. In particular one can put extra weight on a residue only at the expense of charging edges **starting there**. Indeed
$$
    w m_{qi}-e_{qi}+L_{qi}(w)
        \le w C_w(n_q)\le w F D_q(t)/q,\qquad w=v/t.
$$
Rearrange to obtain $f_{qi}\ge G_{qi}\ge g_q(z_{qi})$. Each edge divisible in step by $q$ lies in exactly the row of its start, proving (AR5). The change used at one row is a comparison with its optimum. Such changes never have to coexist in a single new subset of $[N]$.

For example, taking $\lambda_{pi}=\log p$ gives the left side of (199) with each inverse power replaced by $q^{-1}\sum_i G_{qi}$ at $q=p$. The improvement follows from
$$
 \frac1q\sum_i G_{qi}\ge\frac1q\sum_i g_q(z_{qi})
      \ge g_q(1)\ge\Lambda_q^{-1/s}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
The second inequality is convexity. For the third, $\Lambda_q\ge1$ by testing $t=1$ on the full restriction. If $t_0=\Lambda_q^{1/s}\le v$ use $t=t_0$. Otherwise use $t=v$ and $D_q(v)<1$. In particular when $t_0\le v$ we have the direct estimate
$$
 \frac{e_q}e-\Lambda_q^{-1/s}
       \ge \frac1e\sum_i L_{qi}(v/t_0).
$$
Equality $e_q/e=\Lambda_q^{-1/s}$ requires every actual row to attain $C_{v/t_0}(n_q)$, even a row shorter than $n_q$. Indeed the row scores sum to $F$ and each is bounded above by $F/q$. This forces all occupied degrees to be at most $v/t_0$ and all vacant degrees at least $v/t_0$. If $1<t_0<v$, every row also satisfies $m_{qi}=m/q$ and $e_{qi}=e_q/q$. To see this, the affine function $q(m_{qi}-t e_{qi}/v)/F$ touches $\Lambda_q t^{-s}$ from below at $t_0$. Their derivatives agree, giving $q t_0 e_{qi}/(vF)=s$. Summing gives $\beta=s$, and substitution gives both equalities. Thus a nonintegral mean row size already precludes exact equality at an interior contact.

#### AR.6 · Stability when the divisor bound is nearly attained

This also gives a quantitative test on *nonuniform* rows. Let $t_0=\Lambda_q^{1/s}\in(1,v)$, $s\le1$, and set
$$
 X_i=(1+\beta)z_{qi},\qquad Y_i=\beta t_0 f_{qi},\qquad
 \epsilon=\beta(t_0 e_q/e-1),\qquad
 A=\frac1q\sum_i |X_i-(1+s)|.
$$
For $0<h\le\min(1/2,t_0-1,1-t_0/v)$ define $\delta_i=h$ if $X_i\ge1+s$ and $\delta_i=-h$ otherwise. Then
$$
 \boxed{\displaystyle
 \epsilon\ge h A-2s h^2+
          \frac{t_0}{vF}\sum_i L_{qi}\big((1+\delta_i)v/t_0\big).}
                                                                  \tag{AR6}
$$
Indeed apply the changed row bound at $t=t_0/(1+\delta_i)$. After multiplication by $1+\delta_i$ it gives
$$
 Y_i\ge (1+\delta_i)X_i-(1+\delta_i)^{1+s}
                 +\frac{q t_0}{vF}L_{qi}\big((1+\delta_i)v/t_0\big).
$$
The second derivative of $u^{1+s}$ on $[1/2,3/2]$ is at most $4s$. Use the upper Taylor bound at one and average, noting that the mean of $Y_i-X_i+1$ is $\epsilon$. This proves (AR6). In particular $|\beta-s|\le A$ and
$$
 \frac1q\sum_i |X_i-(1+\beta)|\le 2A,\qquad
 \frac1q\sum_i |Y_i-s|\le A+\epsilon .
$$
For the latter use $Y_i-(X_i-1)\ge0$ at $t=t_0$ and its mean $\epsilon$.

As an example, along any sequence with $t_0-1$ and $1-t_0/v$ bounded below by positive constants, $t_0 e_q/e=1+o(1)$ forces $\beta/s\to1$, $A=o(s)$ and mean absolute deviation of $z_{qi}$ from one equal to $o(s)$. In fact for any sufficiently small fixed $h>0$ we have $h|\beta-s|\le o(\beta)+2s h^2$, first giving $\beta=O(s)$ and then $\limsup A/s\le 2h$. Let $h$ decrease to zero. This conclusion applies even if the parent price was selected at the cap. The hypothesis of near equality has not been deduced from failure.

**Unresolved.** Equation (195) is a lower bound with a possibly empty right side. The failure hypothesis supplies a simultaneous comparison of shorter score curves with shorter ranks, but no proof yet makes enough of those ranks fall below the threshold. A violation of (197) or (199) for every such selected sequence would give a contradiction. The stronger rank gains in (200) do not themselves imply such a violation.
