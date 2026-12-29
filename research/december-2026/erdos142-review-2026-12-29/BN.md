### BN. Restarting B1 at a short row

Fix $k\ge3$. Write $C(x)=C_{H(x)}(x)$, $F(x)=C(x)/x$, $d(x)=r_k(x)/x$ and $A(x)=F(x)/d(x)$. Use the original B1 price and cutoff $T(x)=(21/13)H(x)\log x$. The following selection uses B1 and the digit construction in AH.3. It does not require AG.2.

#### BN.1 · Simultaneous comparison with the score

Suppose $A(M)\ge a>1$ at arbitrarily large starting lengths. Fix **any** $0<b<1/a$. From each sufficiently large such $M$ one can obtain a B1 minimizer $N$ with starting point $x$ satisfying
$$
 M\ge x\ge N\ge M\exp(-O_{k,a,b}((\log\log M)^2)),\qquad
 A(N)\ge\sqrt a-o(1).                                           \tag{289}
$$
At this same $N$, with $K=\lceil\log\log x\rceil$, one has
$$
 d(l)\ge bF(N)\quad
 \text{for all }1\le l\le N/K\ \text{and all }l=\lceil N/j\rceil,\ j\ge2 .
                                                                    \tag{290}
$$
All lengths and subdivision indices in (290) are integers. The B1 lower bounds relative to $d(N)$ still hold. In particular, if A1 fails, one may first prescribe any $b<1$ positive and then choose $a$ sufficiently close to one. The resulting excess and sequence can depend on $b$.

**One step.** Start at $x=M$, or any later start with $A(x)\ge a$. Use B1 at $x$. In detail choose $B=a-o(1)>1$ so $d(l)\ge B d(x)$ for $l\le x/T(x)$ by (219) with $w=1$ (deleting one point per progression gives $C_1=r_k$). Minimize $d(u)u^\sigma$ on the B1 list with $\sigma=\log B/(2\log T(x))$. Then $d(N)\le\sqrt B d(x)$. For each test length above $x/T(x)$ the comparison follows by minimization, using $\lceil\lceil x/i\rceil/j\rceil=\lceil x/(ij)\rceil$. Below or at the cutoff the ratio to $d(N)$ is at least $\sqrt B$. Thus the full B1 estimate holds.

For $y\le u$ partition $[u]$ into $\lceil u/y\rceil$ pieces of size at most $y$. Dropping crossing edges only increases score. If $E$ counts edges of an optimizer at $H(u)$, deletion gives $kE\le H(u)|B_u|$ for that optimizer $B_u$, hence $E/H(u)\le C(u)/(k-1)$. Evaluating the same set at $H(y)$ gives
$$
 F(y)\ge F(u)\,
 \frac{1-(H(u)/H(y)-1)/(k-1)}{\lceil u/y\rceil y/u}.             \tag{291}
$$
For $y>x/T(x)$ and $u\le x$ with $y\le u$, the numerator is $1-o(1)$ uniformly. For $y\le u/K$ the denominator is at most $1+1/K$. For $y=\lceil u/i\rceil$ it is at most $iy/u\le1+i/u$ with $i/u<1/(y-1)$ for $y>1$. Applying this at $(u,y)=(x,N)$ proves the score part of (289).

If (290) fails, take any violating $l$. By (219) at $N$, $l>N/T(N)$ for large $N$. Applying (291) at $(N,l)$ gives
$$
 A(l)>(1-o(1))/b>a,\qquad x/T(x)^2<l\le\lceil x/2\rceil .        \tag{292}
$$
Restart at $x'=l$. The price estimate here is local to one step. Multiplying its errors along an unbounded chain would need separate justification.

#### BN.2 · Why the restarts stop

Put $L=\log T(M)$. Work provisionally while the starts are at least $\sqrt M$. From a block start $u$ take the first subsequent start $v\le u/T(u)$, unless the process has already succeeded. Such a crossing must occur if restarts continue by (292). The last step overshoots by at most a factor $T(M)^2$, so $\log(u/v)\le3L$. The key is to apply (219) **directly from $u$ to $v$**. If $N'$ was the minimizer immediately preceding $v$, then
$$
 d(v)\ge(1-o(1))F(u),\qquad d(v)< bF(N'),\qquad
 F(v)\ge(1-o(1))F(N').
$$
Consequently $F(v)\ge cF(u)$ with fixed $1<c<1/b$, uniformly for large $M$. Only one local transfer loss enters this block estimate.

For $h$ completed blocks ending at $v_h$, we have $M/v_h\le\exp(3hL)$. For any $y\le M$ the digit argument of AH.3 gives
$$
 d(y)/d(M)\le 2\exp(C_k\sqrt{\log(M/y)}).
$$
Indeed take the largest power of two $Q\le M/y$ and copy a maximum free set of length $y$ into the modular midpoint-free residues modulo $Q$, padding to $M$. The case $Q=1$ uses a single copy. Also $F(v_h)\le(1+o(1))d(\lfloor v_h/T(v_h)\rfloor)$ by (219). Thus
$$
 c^h\le F(v_h)/F(M)
 \le(2+o(1))\exp(C_k\sqrt{(3h+1)L+\log 2}).                     \tag{293}
$$
Taking $h=\lceil D L\rceil$ with $D$ a sufficiently large fixed constant contradicts (293). Through that many blocks even the worst total log shrinkage $3hL+L$ is $o(\log M)$, so the provisional lower bound holds throughout, including a final minimization. This proves (289)–(290).

#### BN.3 · Prime ranks and the cover target

For every integer $2\le q\le N$ let $R(q)$ sum the ranks in the $q$ residue classes. Uniformly,
$$
 R(q)\ge(b-o(1))C(N).                                            \tag{294}
$$
For $q\ge2K$ both lengths lie below or at $N/K$ eventually. For $2\le q<2K$ use the ceiling test and $r_k(l-1)\ge r_k(l)-1$ to get $R(q)\ge bC(N)-q$. Here $K=o(C(N))$ by AH.3. This argument includes composite moduli. At primes any nonempty weighted mean with nonnegative weights of positive total mass inherits (294).

In particular for any **predetermined** $\rho<1$, choose $b>\max(0,\rho)$ and then $a$ as in BN.1 under failure. The low mean $\overline R\le(\rho+o(1))C(N)$ in the [archived joint17 hypothesis](../erdos142-review-2026-12-29/joint17.tex) is impossible on this selection, regardless of the weight. This uses only the statement of that hypothesis. It does not preclude other selections or thresholds tending to one. In (166), $F(v_p)\le C(N)$ and the row scores dominate $R(p)$, so qualification requires $\eta\Delta<(1-b+o(1))C(N)$. The permitted gap can be smaller than this bound.

For the first halving in BD.4 put $n=\lceil N/2\rceil$, $g=r_k(n)$ and $\delta=1-2^{-\sigma}$. The relative loss satisfies
$$
 1-\frac{r_k(N)}{2g}\ \ge\
 \max\left\{\delta,\ 1-\frac1{b A(N)}\right\}=:\delta_* .        \tag{295}
$$
Indeed $2g\ge b C(N)$ by (290), and $2g/r_k(N)\ge (2n/N)(N/n)^\sigma\ge2^\sigma$ by B1 for large lengths. Hence every height in BD.4 costs at least $\delta_*g-b_h/2-|S|-|Z_h|$ before shared pair payments. For example if $A(N)\ge(1+\xi)/b$ with fixed $\xi>0$, this is at least $(\xi/(1+\xi)-o(1))g$ at the original deletion budgets. Conversely if the full halving loss tends to zero then $\limsup A(N)\le1/b$ on that subsequence. Since $\sqrt a<1/b$, (289) permits this latter case. Neither conclusion gives the **upper** bound (259). The new restriction is on which sequences need to be contradicted to prove A1.

#### BN.4 · A two-case reduction for (259)

Let $U_s$ be (260), and let $D$ bound the number of heights using any one pair, with $D\ge1$. On a family satisfying the uniform clipping and deletion bounds of BD.4, put
$$
 L_*= \delta_* g-\max_h(b_h/2+|S|+|Z_h|).
$$
Here $b_h$ is the clipping count, distinct from the constant $b$. Since $L_*\ge(3/4-o(1))\delta g\ge s$, (256) yields
$$
 U_s\ge m\min(s,L_*/D),\qquad
 L_*\ge g\left(1-\frac1{bA(N)}-(1/4+o(1))\delta\right).          \tag{296}
$$
This is a lower bound for the combined cost even after optimizing the shared pairs.

In particular fix any $\epsilon>0$ and under failure choose $1/(1+\epsilon)<b<1$ before picking $a$. Either infinitely many selected lengths have $\sqrt a-o(1)\le A(N)\le1+\epsilon$, or eventually $L_*\ge c_\epsilon g$ with $c_\epsilon=(1-1/(b(1+\epsilon)))/2>0$. In the second case even the larger demand $s'=\lfloor c_\epsilon g/D\rfloor$ has $U_{s'}=ms'$ when $s'\ge1$, by (256) and the empty retained family in (260). For $D=o(\log\log N)$ this demand is asymptotically larger than $s$ because $\delta\asymp1/\log\log N$. This conclusion concerns the cover functional. Equality of that functional alone does not produce packings at the enlarged demand. A proof via this dichotomy must still handle both the small score excess and the large halving loss.
