### AJ. Shared sites in sliding residue windows

**Result.** The same occupied site tested against many residue partitions forces a deficit that AI's aggregate row counts miss. This excludes the exact AI rank profile on arbitrarily large intervals. A perturbation of at most two in each numerical rank shows why the inequality alone cannot eliminate all exceptional blocks.

#### AJ.1 · A finite inequality for a single set

Fix $k\ge3$, $B\subseteq[N]$, $m=|B|$, $\delta=m/N$, and integers $Q,\ell\ge1$ with $4Q\ell<N$. Write
$$
 I=B\cap[2Q\ell,N-2Q\ell),\quad
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Let $e_\ell$ count progressions of $B$ whose positive step is divisible by $\ell$. For $1\le q\le Q$ let $s_q$ be the minimum number of sites to delete from $B$ to hit all progressions with step $d$ satisfying
$$
          q\mid d,\qquad (k-1)d\le(2\ell-2)q .
$$
The number $t_q$ of these progressions is an upper bound on $s_q$. Then
$$
 \boxed{\displaystyle
 |I|(Q-r_k(Q))\le Q e_\ell+NQD+\ell Q(Q+1)E+
                         (\ell+1)\sum_{q=1}^Q s_q .}             \tag{158}
$$
When $B$ is free both edge terms vanish. In particular, taking a maximum free set gives
$$
 \boxed{\displaystyle
 (r_k(N)-4Q\ell)_+\big(1-r_k(Q)/Q\big)
                 \le ND+\ell(Q+1)E ,}                          \tag{159}
$$
where $\delta=r_k(N)/N$.

**First count, with a common site.** Count pairs $(x,q)\in I\times\{1,\ldots,Q\}$ for which $x+q\ell\notin B$. For each fixed $x$ the complementary indices form a set $H_x\subseteq\{1,\ldots,Q\}$. Deleting one site per progression gives $|H_x|\le r_k(Q)+e_k(H_x)$. Every progression in $H_x$ maps to one in $B$ with step divisible by $\ell$. A fixed image has at most $Q$ preimages across all $x$, since specifying the first index determines $x$ and all other indices. Thus there are at least $|I|(Q-r_k(Q))-Qe_\ell$ missing pairs. This uses the original $B$ at every stride.

**Second count, with a moving window.** Fix $q$ and remove a minimum cover of size $s_q$, leaving $U_q$. Every segment of at most $2\ell-1$ consecutive positions along any row modulo $q$ is free in $U_q$ after rescaling. At most $s_q$ missing pairs for this stride have a deleted starting site. For every other missing pair compare the two windows of length $\ell$ starting at $x$ and $x+q$ in the row. The latter loses $x$ and gains no site at $x+q\ell$. It therefore has at most $r_k(\ell)-1$ sites. Distinct $x$ charge distinct windows at this stride.

For each $a=0,\dots,\ell-1$, partition every row into a prefix of length $\ell+a$, as many full middle windows of length $\ell$ as possible while reserving at least $\ell$ positions, and a suffix of length between $\ell$ and $2\ell-1$. Each row has at least $4\ell$ positions. Every charged window occurs as a middle window in exactly one partition. Indeed its row start $y$ is at least $2\ell$ and satisfies $y+2\ell\le n_q$, where $n_q$ is that row's length. Its unique phase is $a=(y-\ell)\bmod\ell$.

In one partition with $z$ middle windows and total end length $t$, the ends contain at most $\delta t+2qE$ sites. Since $z\ell+t=N$, the sum of the nonnegative middle deficits is at most
$$
 z r_k(\ell)-(m-s_q)+\delta t+2qE
 \le zD+s_q+2qE .
$$
Sum over the $\ell$ phases, using $z\le N/\ell$ in each. Restore the cost of missing pairs with deleted starting sites. This bounds missing pairs at stride $q$ by $ND+(\ell+1)s_q+2q\ell E$. Summing and comparing with the first count proves (158). In particular the deletions need not agree across strides. Counting complementary indices in the varying $U_q$ instead of $B$ would require a different proof.

#### AJ.2 · Exclusion of the exact AI profile

For triples use the function $R$ in AI.2. Suppose it agrees with the true ranks throughout a sufficiently large plateau preceding the ramp at $i^2$. Write $\alpha=2^{-(i-4)/32}$. Throughout
$$
       (i-1)^2+w_{i-1}\le\log_2(1+t)\le i^2
$$
the prescribed rank is $\lceil\alpha t\rceil$. Set $N=2^{i^2-1}$, $A=2^{i^2-i}$. For large $i$ both $N$ and the entire interval $[A,4A]$ are in the plateau. We show that even this subset of the prescriptions is impossible.

Choose an integer $\ell\in[A,2A]$ with
$$
                    \lceil\alpha\ell\rceil-\alpha\ell\le\alpha/4.
$$
Here are the rounding details. Set $H=\lceil 8/\alpha\rceil$. Among $H+1$ fractional parts of $j\alpha$, $0\le j\le H$, two lie in the same one of $H$ equal subintervals. Thus for some $1\le h\le H$ and integer $p$ we have $\beta=|h\alpha-p|\le1/H$. If $\beta=0$ take a multiple of $h$ in the required interval. Otherwise
$$
 \beta\ge\frac{2^{-(i-4)}}{32\cdot 10^{31}},
$$
since $(h\alpha)^{32}-p^{32}$ is a nonzero integer multiple of $2^{-(i-4)}$ and $0\le h\alpha,p\le10$. The fractional parts of $\alpha(A+jh)$ for $0\le j\le\lceil1/\beta\rceil$ move by signed steps of size $\beta$ through at least one turn. One lies at zero or within $\beta$ below one, for either direction. Their indices are at most $A+2^{O(i)}\le2A$ for large $i$. This proves the choice.

Apply (159) with **fixed** $Q=9$. The genuine rank $r_3(9)\le6$ by three disjoint triples, independent of the large-length prescriptions. We have $\delta\ge\alpha$, $D\le\alpha/4$ and $E\le1$. Hence
$$
          (\alpha N-36\ell)/3\le N\alpha/4+10\ell,
          \qquad\text{so}\qquad \alpha N\le264\ell .
$$
But $\alpha N/\ell\ge 2^{i-2-(i-4)/32}\to\infty$. This contradiction uses only the large prescribed ranks and an actual small rank bound. It applies before every sufficiently late AI.3 ramp. It excludes that particular pattern of ranks, not the B1 hypotheses in general.

#### AJ.3 · Sensitivity to additive errors

Here is a precise negative test. Replace the numerical profile by $R^+(n)=\min\{n,R(n)+2\}$, leaving the large-length integer step profile unchanged. The new sequence is nondecreasing with increments at most one. For subadditivity, if either input is capped at its length use this increment bound, and otherwise use subadditivity of $R$. The product comparison still holds, since for $n\ge16$ the input factor is at most $1+3/16<2^{1/4}$ relative to $nD_{\rm AI}(n)$, where $D_{\rm AI}$ denotes the decreasing function in AI.2. For $n<16$ the factor is one. AI.2's product proof therefore applies. All lower row-capacity tests in (157) persist. The B1 objective gaps in AI.3 dominate the new rounding error, at most $O(1/R(\ell))$ in the log density on its range. Thus the selected blocks and fixed excess persist with the free branch changed to $R^+$.

For a numerical free branch of mass $m=R^+(N)$ and $\ell<N/(4Q)$, the middle deficit allowance in (159) is already at least $m/N$ for all large $N$. Indeed, if the length cap at $\ell$ is inactive,
$$
 R^+(\ell)-\ell m/N\ge2-3\ell/N>1 .
$$
If it is active, $\ell(1-m/N)\ge1$ for $\ell\ge2$ eventually. At $\ell=1$ it is $1-m/N$, which still exceeds $m/N$ eventually. Thus the precise statement is $ND\ge m$ in all cases, and (159) gives no exclusion, even with the true small $r_3(Q)$ in the left factor.

The numerical score branch also passes the **weaker version of (158) with $s_q$ replaced by $t_q$**. For $\ell\le\lceil N/P\rceil$, $m/N\le D_{\rm AI}(\lceil N/P\rceil)$ gives $ND\ge m$ as above. For larger $\ell$, $Q<P/4$ and $t_q=c\min(\lfloor L/q\rfloor,\ell-1)$ for the prescribed triple steps. Both factors after multiplication by $c$ are at least $m$, by (157)'s small-modulus argument and $c\ge2P$, $\ell-1\ge N/P$. Thus the right side is sufficient. There is no assigned common site set in this test, so it does not address the minimum covers $s_q$ or assert the modified ranks are realizable.

**Remaining implication.** The shared-site loss in (159) is at most $r_k(N)$, and one unit of allowed rank error at the window length already contributes $N$ on the right. To rule out exceptional blocks by these counts would require accumulating losses beyond that precision or using additional information about common placements. Neither AI nor B1 forces the exact ceilings used in AJ.2.
