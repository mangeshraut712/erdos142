### AI. Counting blocks with genuine score excess

**Logical status.** B1 and AH.4 already imply that every sufficiently late B1 selected length, if any such sequence exists, belongs to an exceptional block. Proving that an unbounded B1 sequence cannot stay there therefore requires ruling out the sequence itself. Here we strengthen the count using the score and show exactly why the resulting numerical information is insufficient.

#### AI.1 · An aggregate bound at the original price

Fix $k\ge3$. Define
$$
 X_j=\max_{2^j\le N<2^{j+1}}\log\frac{C_{H(N)}(N)}{r_k(N)}\ge0,
 \qquad d_i=\rho_k(2^i).
$$
For all large $J$ and $1\le M\le J$,
$$
 \boxed{\displaystyle
 \sum_{j=J}^{J+M-1} X_j
 \ll_k (\log J)\sqrt{M+\log J}+M/J^2.}                          \tag{155}
$$
In particular, among $J\le j<2J$ the number of blocks containing even one length of score ratio at least $1+\delta$ is $O_{k,\delta}(\sqrt J\log J)$ for every fixed $\delta>0$. This removes the $\log\log J$ in AH.4 and covers all fixed score excesses, including lengths before selection.

**Proof.** Put $P=J^{4k-2}$, $h=\lceil 2\log_2 J\rceil$ and $w=h+\lceil\log_2 P\rceil$. In (146) take all primes at most $P$. Their number is $\gg P/\log P$ by the elementary argument in AG.2, while a step below $N$ has at most $2J$ distinct prime divisors. Also $H(N)\ll_k J^{4k-4}$ throughout. Thus $s\ge bH(N)$ in the notation of AG.1, so the edge term is nonpositive. For each $p\le P$, partition the shorter interval of length $\lceil N/p\rceil$ into pieces of length at most $A=2^{j-w}$. This gives
$$
 p\,r_k(\lceil N/p\rceil)
 \le (N+p+pA)d_{j-w}\le N(1+2^{1-h})d_{j-w}.
$$
Here $pA\le N2^{-h}$ and $A\ge1$. Conversely partition $[2^{j+h}]$ into lengths at most $N$ to get $d_{j+h}\le(1+2^{1-h})\rho_k(N)$. Combining the two comparisons yields
$$
 0\le X_j\le \log(d_{j-w}/d_{j+h})+2^{2-h}.                     \tag{156}
$$
Each consecutive nonnegative log drop occurs at most $h+w$ times. Their total over the union is at most $C\sqrt{M+h+w}$ by (152). This proves (155). For B1 use any $1+\delta<\sqrt a$.

**A stronger restriction on separated blocks.** Among indices with $X_j\ge\log(1+\delta)$ in that same window, a subfamily with mutual distances at least $w+h$ has size $O_{k,\delta}(\sqrt{M+\log J})$. Indeed the sums of consecutive drops in (156) then have disjoint interiors and each costs at least $\tfrac12\log(1+\delta)$ for large $J$. A maximal separated family therefore covers all the bad indices by intervals of radius $w+h$. Neither restriction prevents isolated clusters.

#### AI.2 · Sharpness for numerical rank and row tests

This is an artificial model for $k=3$, extending the isolated ramps described in B2. It has integer ranks and integer counts indexed by step. **No vertex set realizing those numbers is asserted.** It tests the deductions from subadditivity, the product and scale bounds, aggregate residue-row capacities, (146), and the selection in B1. It does not test full optimizer exchanges or common site assignments.

Use base-two logarithms in the construction. For $i\ge4$ set $w_i=\lceil\log_2(i^2)\rceil$ and define
$$
 g(x)=\frac1{32}\sum_{i\ge4}
       \min\{1,\max\{0,(x-i^2)/w_i\}\},\quad
 D(y)=2^{-g(\log_2(1+y))},\quad R(n)=\lceil nD(n)\rceil .
$$
The ramps are disjoint since $w_i<2i+1$. Their slopes are at most $1/128$ and tend to zero. Consequently $D$ decreases weakly, $yD(y)$ increases (differentiate on each smooth piece), and $R$ is nondecreasing and subadditive, with increments zero or one. Also $g(x)=\sqrt x/32+O(1)$. In particular $R(n)=n^{1-o(1)}$, fixed-ratio density changes tend to zero, and the analogue of (152) holds because $\sqrt{x+m}-\sqrt x\le\sqrt m$ and rounding costs at most a bounded factor.

Even $R(2mn)\ge R(m)R(n)$ holds. Write $x=\log_2(1+n)$ and $y=\log_2(1+m)$. At most one ramp has started but not finished at $x$, and at most $\sqrt{y+1}+1$ new squares occur up to $x+y+1$. Since $32g(y)\ge\sqrt y-5$, this gives $g(x+y+1)\le g(x)+g(y)+1/4$. Use $\log_2(1+2mn)\le x+y+1$. Each input rounding costs at most $2^{1/4}$ since $R(n)=n$ through 16 and $nD(n)\ge16$ thereafter. The factor two absorbs the exponent $1/4+2/4$.

**A single step profile for all moduli.** At large $N$ put
$$
 P=\lceil\log_2(2N)\rceil^4,\quad 
 m=\lfloor ND(\lceil N/P\rceil)\rfloor,\quad
 L=\min\{m,\lfloor N/4\rfloor\},\quad c=\lceil 2Pm/L\rceil,\quad e=cL .
$$
Take $c$ formal triples for each step $1,\dots,L$. Define the score $S_v(N)=\max\{R(N),m-e/v\}$, using just $R(N)$ for the finitely many small lengths with $P>L$. This is a maximum of two lines in reciprocal price, with $S_1=R$ and $H=8P^2$. For each $1\le q\le N$ let $B_q$ be the sum of $R$ applied to the actual lengths of the $q$ residue classes of $[N]$. Then
$$
 m\le B_q+c\lfloor L/q\rfloor .                                  \tag{157}
$$
For $q\le P$, the last term alone is at least $cL/(2q)\ge m$. For $q>P$ every row has length at most $\lceil N/P\rceil$, so its rank is at least its length times $D(\lceil N/P\rceil)$. Summing proves (157). The free branch satisfies $R(N)\le B_q$ by subadditivity. Summing over primes gives exactly the analogue of (146) with the same edge counts, since each step is counted once per prime divisor in the list. Furthermore, if $N/n\ge(21/13)H\log N$ then $S_H(N)\le(1+o(1))(N/n)R(n)$ by monotonicity of $D$ and the negligible rounding of $R(N)$. This supplies B1's first comparison for the model.

#### AI.3 · The minimizer can stay inside every exceptional cluster

Choose any large $i$, $w=w_i$, and every integer
$$
             i^2+\lceil w/2\rceil\le j\le i^2+\lfloor3w/4\rfloor .
$$
Take $M_0=2^j$ and $a=2^{1/128}$. Since $\log_2 P=4\log_2(j+1)=4w+O(1)$, the argument $\log_2(1+\lceil M_0/P\rceil)$ lies before the ramp. The gain in $g$ up to $\log_2(1+M_0)$ is at least $1/64$. Also $e/(Hm)\le 1/(4P)+L/(Hm)=o(1)$ since $L\le m$. Thus $S_H(M_0)/R(M_0)\ge 2^{1/64}-o(1)>a$.

Set $T=(21/13)H(M_0)\log M_0$ and choose $B=a$ for large $i$. This is permitted directly by the density gain just proved for all $n\le M_0/T$, since $T>P$ and $R(n)/n\ge D(n)$. The proof also works for $B=a-o(1)$ from below. Put $\sigma=\log B/(2\log T)$. Every eligible competitor $\ell\ne M_0$ in B1 has $M_0/T<\ell\le M_0/2$, since $M_0$ is even and $K>2$. Write $z=\log_2(M_0/\ell)$, so $1\le z<\log_2 T=9w+O(1)$. Across the current ramp alone,
$$
 \log_2\frac{R(\ell)/\ell}{R(M_0)/M_0}
 \ge \frac1{32}\min\{z/w,1/2\}-o(1/w).
$$
Indeed replacing either log length by $\log_2(1+\text{length})$ costs $O(T/M_0)$, and rounding at $M_0$ costs $O(1/(M_0 D(M_0)))$. These errors are uniform. If $z\le w/2$, the main term $z/(32w)$ dominates $\sigma z\le z/(256\log_2 T)$. Otherwise $1/64$ dominates $\sigma z\le1/256$. Therefore $\ell^\sigma R(\ell)/\ell$ is strictly larger than the objective at $M_0$. The B1 rule selects $N=M_0$ itself, and the final halving lies inside the ramp with log-density gain $(1+o(1))/(32w)$ in base two. This is an exceptional block at the AH.3 cutoff, including the rounding of the rank.

There are $\gg\sqrt J$ whole such ramps with $J\le i^2$ and $i^2+w_i<2J$, each contributing $\gg\log J$ distinct selected blocks. Thus the order $\sqrt J\log J$ in AI.1 is attained by the model. This shows why a sharper conclusion needs information beyond these numerical tests. In particular the model supplies no common subset of the interval whose actual progressions realize (157), no mixed-row structure and no proof of optimality against arbitrary subset exchanges. It is not a counterexample to A1.

