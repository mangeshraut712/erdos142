### BF. Eliminating internal words with one common deletion

The upper bound sought in (259) allows a common source deletion before the heights are packed. We can choose the heights so that this deletion removes **every** internal word of BE.2. At the same time the saving possible from a shared pair becomes bounded independently of the number of heights. The argument is uniform in the choice of maximum free source, but the successful moduli can depend on that source.

#### BF.1 · A finite separation lemma

Let $A\subseteq[n]$ have $g$ sites. Let $Q\ge1$ be an integer and take the odd moduli $q\in[Q,2Q)$ coprime to $(k-1)!$. There are $\gg_k Q$ of them for large $Q$ by taking $q\equiv1\bmod (k-1)!$. Fix an integer $R\ge1$. For a given $q$ delete all sites participating in a pair $x\ne z$ with $q\mid b(x-z)$ for some $1\le b\le R$. Write $S_q$ for this deletion and $Y_q=A\setminus S_q$. Then
$$
  \operatorname{avg}_q |S_q|\ll_k g^2 R^2 n/Q^2 .                 \tag{265}
$$
Indeed for a fixed ordered pair and $b$, the positive quotient $b|x-z|/q$ is at most $bn/Q$ and determines $q$. Sum over the pairs and $b$, counting the first member of each ordered pair, then divide by the number of moduli.

The projection of $Y_q$ modulo $q$ is injective. At every positive odd height $h=qt$ the same deletion already kills every pair in (239) with denominator at most $R$, regardless of the numerator. Thus BA.2 applies with its stated coefficient bounds if $R$ is sufficiently large. In particular no height-dependent deletion is needed.

#### BF.2 · A fixed pair can occur at at most $k$ heights

Consider all clipped mixed $k$-term progressions on $Y_q$ for any set of positive odd multiples of $q$. Assume just injectivity and $\gcd(q,(k-1)!)=1$. The source coordinates form a modular progression. If its step is zero, injectivity forces all coordinates equal, contradicting the nonzero first second difference. Otherwise its first $k$ residues are distinct, since the differences of their indices are units modulo $q$. Thus every word is crossing and all its sites are distinct.

Fix a pair $x,z$. Orient each word using it so that $x$ comes before $z$, reversing if necessary. This preserves the absolute second differences. If their index distance is $d$, the modular step must be $(z-x)d^{-1}$ modulo $q$. The source site at any given offset from $x$ is now unique, if present, by injectivity.
For $2\le d\le k-1$ the segment from $x$ to $z$ contains three consecutive sites. They determine $h$ by their absolute second difference. For $d=1$ there is a preceding site or a following site extending the pair to three consecutive sites. Each of the two extensions determines at most one height. Therefore
$$
                  D_{\{x,z\}}\le(k-2)+2=k .                    \tag{266}
$$
The count is of heights, not of ordered occurrences. It holds for the original clipped words with either sign and survives all further deletions.

#### BF.3 · A progression of admissible heights

Here use AG.2 for general $k$, or the triple estimate in AY.4 for $k=3$. Write $L=\log\log N$. Fix $\zeta>0$ and choose fixed $\gamma>\max(1,1/\varepsilon_k)$ with the exponent of the applicable density estimate. Set
$$
 m=\lceil\exp(L^\gamma)\rceil,\qquad
 Q=\left\lfloor\frac{n}{4mL^{1+\zeta}}\right\rfloor,
 \qquad H_q=\{q,3q,\ldots,(2m-1)q\}.
$$
All heights satisfy (234). For $R$ any fixed power of $\log N$ rounded up, (265) gives
$$
 \operatorname{avg}_q |S_q|/g
 \ll_k (g/n)R^2 m^2 L^{2+2\zeta}
 =o((\log N)^{-J})                                             \tag{267}
$$
for every fixed $J>0$. Indeed $(\log n)^{\varepsilon_k}$ dominates $L^\gamma$. In particular for each genuine maximum $A$, all but a vanishing fraction of the indicated $q$ have $|S_q|\le g/L^2=o(\delta g)$ at the B1 scale. Choose such a $q$ and take $R$ large enough for (240) with the desired fixed polylogarithmic coefficient bound. This uses less than the common deletion allowance $\delta g/8$ eventually. The finite conclusions (265) and (266) have no density assumption.

#### BF.4 · How much of the combined cost remains

Let $\tau_h$ be the least number of sites hitting the mixed supports on $Y_q$ at $h$. For any $J\subseteq H_q$, $B(J)$ in BE.1 now equals $B_*(J)$ because there are no internal words. Every global pair in a cover can be replaced by one endpoint at each active height, costing at most $k$ in total by (266). Hence
$$
 \frac1k\sum_{h\in J}\tau_h\le B(J)\le\sum_{h\in J}\tau_h,
 \qquad
 \sum_{h\in H_q}\min(s,\tau_h/k)\le U_s
 \le\sum_{h\in H_q}\min(s,\tau_h).                             \tag{268}
$$
The second pair of inequalities follows by minimizing (260) height by height after inserting the two bounds. Choose $\epsilon=1$ in (259) and use $D=k$. The right side is now $ms$. Consequently
$$
 \min_h\tau_h<s\quad\Longrightarrow\quad U_s<ms
 \quad\Longrightarrow\quad \min_h\tau_h<ks .                  \tag{269}
$$
This is an upper test on the **combined** cost, with a necessary test within a fixed factor on the same family. Neither implication asserts the converse at unchanged demand.

In fact if a height on $Y_q$ has $\tau_h<ks$, add its entire cover to the common deletion. This is permitted since $k(s-1)<\delta g/16$ and $ks\le\delta g/16+k$ for the demand in (243), while $\delta g\to\infty$. With the enlarged common deletion that height is empty. Paying the cap on all others costs at most $(m-1)s$, proving (259) for that modified instance. The enlargement is made before choosing any rounds. The threshold in this argument applies to the original $Y_q$ of (267), not after an arbitrary deletion that might have used up the budget.

**Logical direction.** If B1 failure is assumed, the two-row comparison gives $\tau_h\ge\delta g-b_h/2-|S_q|=(1-o(1))\delta g$ uniformly. Then (268) gives the exact value $U_s=ms$. This consequence of the gap is what an independent arithmetic upper bound must contradict. Eliminating internal words does not make the crossing cost small. The argument does not exhibit an exceptional sequence.
