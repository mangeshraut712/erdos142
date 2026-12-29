### Rounding local sites, caps and global pairs together on the original BF instance

Use the separated system and the fractional cover (579) with caps allowed. Write $F_1$ for its minimum and $U_s$ for the integral minimum on the same instance. For $k=3$,
$$
 U_s\le (119/50)F_1.
$$
For general $k$ put $D=\binom k2$, $d=k/2+\beta$ with $\beta=0,1,1/2$ for $k$ divisible by four, twice an odd number, or odd respectively. For any $a>d$, $0<\lambda<D$, put $p_0=1-d/a$. Then
$$
 U_s\le \max\left\{a,\ \lambda+D\frac ad
 \max_{p_0\le t\le1}(1-p_0/t)(1-\lambda t/D)^D\right\} F_1 .
$$
In particular a valid factor as $k\to\infty$ is
$$
 d+\log D-2\log\log D+1 .
$$
This saves a growing additive term over the worst-case harmonic estimate (581) with the same universal multiplicity bound $D$. The claim concerns the original instance. DZ already gives a stronger strict-savings implication when the common deletion may be enlarged.

**Proof.** Use one row per distinct support at each height. Each global pair appears in at most $D$ rows. Indeed orient a witnessing word so a specified member precedes the other. Their two slots determine the modular step by invertibility and all source sites by injectivity, and the first second difference determines the height. Also either parity accounts for at most $d$ sites per support, since slots two apart differ by an odd physical step in source coordinates. Consecutive blocks of four split evenly and a remainder of three has both parities.

Take feasible cap, local and pair prices $c_h,x_{hu},p_e$. Buy each global pair independently with probability $\min(1,\lambda p_e)$. At height $h$ pay the cap with probability $\min(1,ac_h)$. If it is not paid, put $z=1-ac_h>0$ and take a fresh uniform $u$ on $[0,1]$. Buy even sites with price at least $zu/a$ and odd sites with price at least $z(1-u)/a$. These choices are independent of the pair stage. The expected local and cap costs are bounded by $a$ times their fractional costs.

Fix a row of total pair price $t$ and total local price $l$. Let $M_0,M_1$ be the largest local prices of its two parities. The probability it survives cap and site choices is
$$
 (1-ac_h-a(M_0+M_1))_+
 \le (1-(a/d)(c_h+l))_+
 \le (1-(a/d)(1-t)_+)_+ .
$$
Here $l\le d(M_0+M_1)$, and the exact probability follows from the length of the remaining interval for $u$, including zero survival when the cap is certain. The pair survival probability is at most $(1-\lambda t/D)_+^D$ by arithmetic-geometric mean when no pair is certain and trivially otherwise.

Pay one local site per surviving row. For $t\le p_0$ this never costs anything. For $p_0<t\le1$ the expected extra payment divided by $t$ is bounded by the maximand times $a/d$. Above one the bound on this ratio is nonincreasing. Sum over rows using $\sum_{\rm rows}t\le D\sum_e p_e$, then add the expected initial pair payments. Replacing an excessive local bill by the cap can only help. This proves the formula.

**Constants.** For the maximand the derivative has the sign of
$p_0-\lambda t^2+p_0\lambda t(D-1)/D$ in the interior. There is one positive root. For $k=3$ take $a=119/50$, $\lambda=18/25$. The [rational check](../erdos142-binary-join/combined_round.py) brackets the maximum point by bisection, using the right endpoint for the increasing factor and the left for the decreasing factor. The [output](../erdos142-binary-join/combined_round.log) also certifies factors $3.01,4.14,5.27$ for $k=4,5,6$ respectively.

For large $k$ write $x=\log D-2\log\log D+1$, $a=d+x$, $\lambda=d$. Use $1-p_0/t\le(t-p_0)/p_0$ and $(1-dt/D)^D\le e^{-dt}$. The amount added to $\lambda$ is at most
$$
 D(a/d)\frac{e^{-dp_0}}{e\,dp_0}.
$$
Since $dp_0=x+o(1)$, its ratio to $x$ tends to $e^{-2}<1$. This gives the stated asymptotic bound.

**Direction of the test.** In triples $F_1<50ms/119$ suffices for (259) without further common deletion. Under B1 the missing step is still an independent upper bound on a feasible bill. The rounding argument does not produce such prices.
