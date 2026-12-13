# The full chirp-frame certificate has a uniform ceiling

11 December 2026. This corrects the spectral step CR7 in the [November 9 low-mean argument](CHIRP_RESIDUAL_LOW_MEAN_20261109.md). The exact cubic pairing AP1 and the triangle inequality CR6 survive. The restriction to logarithmic density actually puts the canonical certificate below the required phase gain. The proposed finite cap $\Xi\le3a^2$ also fails on a cyclically four-term-progression-free set with zero completion mean, the original radius, and the stated T5 and density inequalities.

## 1. The coefficient norm measures counting energy

Let $p>3$ be prime, $n=|\Omega|>0$, $w=n/p$, $a=|A|/n$, and $u=1_A-a1_\Omega$. For a complex vector $g$ on $\mathbb F_p$ put

$$S_g(c,t)=\sum_x g(x)e_p(-cx^2-tx),\qquad
  \Xi(g)=\frac{w}{p^2}\sum_{(c,t)\ne(0,0)}|S_g(c,t)|.$$

Use the counting norm $G=\|g\|_2=(\sum_x|g(x)|^2)^{1/2}$ and let $b_p=1/\sqrt{2}-p^{-3/2}$. Then

$$b_p wG\ \le\ \Xi(g)\ \le\ wG. \tag{1}$$

Indeed, write $\mathbb E$ for the uniform average over all $p^2$ phases. Character orthogonality gives

$$\mathbb E|S_g|^2=G^2,\qquad
  \mathbb E|S_g|^4=2G^4-\sum_x|g(x)|^4.$$

For the fourth moment, the simultaneous equalities $x+y=z+v$ and $x^2+y^2=z^2+v^2$ force $xy=zv$ in odd characteristic. The unordered pairs coincide, and the two possible orders overlap exactly when $x=y$. This also proves the formula for complex $g$. Hölder gives $\mathbb E|S_g|^2\le(\mathbb E|S_g|)^{2/3}(\mathbb E|S_g|^4)^{1/3}$, hence $\mathbb E|S_g|\ge G/\sqrt 2$. Dropping the zero phase removes at most $\sqrt p G/p^2$. Cauchy–Schwarz gives the upper bound in (1).

## 2. Consequence on the AP-free, low-mean domain

Let $g=Lf_{uu}$ as in [AP27](ALL_PAIR_OPERATOR_20261103.md), or take any nonzero $g$. Write $\langle u,g\rangle_p=p^{-1}\sum u\overline g$. The frame identity and triangle inequality give $\delta\ge |\langle u,g\rangle_p|/\Xi(g)$ for $\delta=\max_{(c,t)\ne(0,0)}|S_u(c,t)|/n$. On the other hand, $\|u\|_2^2=na(1-a)$, so (1) gives the uniform upper bound on that particular certificate

$$\frac{|\langle u,g\rangle_p|}{\Xi(g)}
\ \le\ \frac{1}{b_p}\sqrt{\frac{a(1-a)}{n}}. \tag{2}$$

For $a\ge\epsilon/(2\log n)$ the right side divided by $a^{3/2}$ is at most $2\log n/(b_p\epsilon\sqrt n)\to0$ as $n\to\infty$. This includes any AP-free, low-mean instance meeting the same size and density hypotheses. For the zero vector the pairing vanishes. Thus choosing $g$ more carefully cannot make this full-frame triangle certificate prove the required gain. Equation (2) bounds the certificate alone. The true maximum $\delta$ can be much larger, and a sparse synthesis or a signed arithmetic estimate can use other information.

In particular AP1 reads $|\langle u,g\rangle_p|=3|R_3^*|/a$. If $|R_3^*|\ge a^4T$ on the low-mean branch, (2) instead forces

$$\frac{\Xi(g)}{a^2}\ \ge\ 3b_p T\sqrt{\frac{na}{1-a}}. \tag{3}$$

This statement retains the host-dependent $T$. Replacing $3T/C_F$ by an absolute positive constant in CR8 would require a separate uniform comparison. Already with one linear interval and its prescribed tent, $T\le (H+1)/p\to0$ for bounded $a$ and $p\to\infty$.

Taking $g=u$ and using the upper bound in (1) gives a matching lower bound $\sqrt{a(1-a)/n}$ for the best full-frame certificate whenever $0<a<1$. Thus its optimal size over all choices of $g$ is determined to within the factor $1/b_p$.

## 3. Even an adaptively chosen single curvature is insufficient for real witnesses

For one nonzero $c$, the $p$ functions $v_{c,t}(x)=p^{-1/2}e_p(cx^2+tx)$ form a counting-orthonormal basis. Write $b_c(t)=S_g(c,t)/\sqrt p$, $G=\|g\|_2$ and $L_c=\sum_t|b_c(t)|$. If $g$ is real, then

$$ L_c\ \ge\ p^{1/4}G. \tag{5}$$

Indeed, expand $g=\sum_t b_c(t)v_{c,t}$ and compute the **bilinear** sum $\sum_x g(x)^2$. Each $\sum_x v_{c,t}(x)v_{c,s}(x)$ is a normalized Gauss sum of magnitude $p^{-1/2}$ because its quadratic coefficient is $2c\ne0$. Hence $|\sum_x g(x)^2|\le p^{-1/2} L_c^2$. For real $g$ the left side is $G^2$. Equivalently, bases with different curvatures have cross-inner-products of magnitude $p^{-1/2}$, and conjugation takes the $c$-coefficients of a real vector to its $-c$-coefficients with reversed frequencies. This is the usual uncertainty estimate for two orthonormal bases. [Donoho and Huo, *Uncertainty Principles and Ideal Atomic Decomposition*](https://www.mit.edu/~6.454/www_fall_2002/colemant/donoho_huo.pdf)

The corresponding triangle-inequality lower bound for the true maximum correlation $\delta$ is
$$
D_c=\frac{\sqrt p}{n}\frac{|\sum_x u(x)\overline{g(x)}|}{L_c}.
$$
This follows by expanding $g$ in its $c$-basis, since $|S_u(c,t)|\le n\delta$. For every nonzero real $g$, Cauchy–Schwarz and (5) give
$$
 D_c\le p^{-1/4}\sqrt{a(1-a)/w}.
$$
Under T5, $w\ge p^{-1/100}$, and $a\ge\epsilon/(2\log n)$ gives $D_c/a^{3/2}\le (2/\epsilon)\log(p)\,p^{-49/200}\to0$. This is uniform in the chosen nonzero curvature and includes the real witness $Lf_{uu}$. It also applies to convex averages of these complete basis expansions, since every coefficient cost is at least the right-hand side of (5). The linear basis $c=0$ is outside the argument. The bound concerns this particular lower-bound certificate for $\delta$.

The exponent in (5) is optimal up to an absolute factor over real vectors. For $c=1$, put $M=\lfloor\sqrt p\rfloor$, $g(x)=(1-|x|_p/M)_+$ and $h(x)=g(x)e_p(-x^2)$. Then $G^2=(2M^2+1)/(3M)$. At the $O(M)$ edges meeting the support, $|\Delta g|\le1/M$ and the phase changes by $O(M/p)$, using centered representatives. Thus $\|\Delta h\|_2^2=O(1/M)$. The $b_1(t)$ are the unitary Fourier coefficients of $h$. Parseval and $2|\sin(\pi t/p)|\ge4|t|_p/p$ give
$$
 \sum_t (1+(M|t|_p/p)^2)|b_1(t)|^2
 \le G^2+(M^2/16)\|\Delta h\|_2^2=O(G^2).
$$
The sum of the reciprocal weights is $O(p/M)$ by comparison with the integral of $(1+y^2)^{-1}$. Cauchy–Schwarz yields $L_1/G=O(\sqrt{p/M})=O(p^{1/4})$.

A real cosine has an exact two-atom representation at opposite curvatures. Such a representation can have small coefficient cost even though each *complete* single-basis expansion obeys (5). To use this observation for the cubic residual, one would need an actual sparse representation or controlled signed remainder for its witness.

## 4. A counterexample to the all-subsets statement of CR7

Take $n=\lfloor p/4\rfloor$, $\Omega=[0,n)$, and a central interval $A$ of $k$ consecutive integers in $\Omega$. This is a rank-one linear presentation, $w=n/p$, with original radius $H=\lfloor a^2n/(48\log p)\rfloor$, $a=k/n$, and weight $F(x,h)=\max(0,1-|h|_p/(H+1))$. Deep inside $A$, namely at its $k-6H$ points after removing $3H$ from each end, every positive-weight progression through the anchor lies inside $A$. Every pair in AP27's formula therefore contributes $(1-a)^2$. There are four anchor slots and three pairs per slot. The tent mass over nonzero steps is exactly $2\sum_{h=1}^H(1-h/(H+1))=H$. Consequently

$$g(v)=12(1-a)^2H/p,\qquad
  \frac{\Xi(g)}{a^2}\ge 12b_p w(1-a)^2\sqrt{k-6H}\,\frac{H}{p a^2}. \tag{4}$$

For example, choose $k=\lfloor n/\log p\rfloor$. Then $a\sim1/\log p$, $H\sim a^2n/(48\log p)$, and $6H=o(k)$. The right side of (4) grows at least as a positive constant times $\sqrt p/(\log p)^{3/2}$. The rank-one T5 inequality holds for all sufficiently large primes since its left side is $\log(1/w)+\log 48+\log\log p$. The density condition holds with $\epsilon=1$. These intervals contain many nontrivial four-term progressions. They disprove the universal bound over all subsets in CR7. The AP-free conditional phase-selection problem requires different evidence.

A single explicit instance uses the prime $p=2^{2203}-1$, $n=\lfloor p/4\rfloor$, and $k=\lfloor n/1536\rfloor$. Here $1400<\log p<1600$ follows from $2/3<\log2<7/10$. Since $w>1/5$, the left side of T5 is less than $2+4+8=14<\log p/100$. Also $\log n>1398$ and $a\ge1/(2\cdot1398)$. Bounding the true $H$ from below by $\lfloor a^2n/(48\cdot1600)\rfloor$ and above by $\lfloor a^2n/(48\cdot1400)\rfloor$ gives $\Xi(g)/a^2>10^{300}$ via (4), even using $b_p>1/2$. These two floors and the squared inequality are checked using only integers and rationals.

## 5. The finite cap fails even with AP exclusion and zero completion mean

Take the prime $p=2^{3217}-1$, the rank-one linear host $\Omega=[0,n)$, $n=2^{3210}$, and $\epsilon=2^{-280}$. Write $n=B^d$ with base $B=2^{30}$ and $d=107$. Allow each digit $z_i$ to range from zero through $D-1$ with $D=2^{28}$. Among the $D^d$ digit vectors, let $A$ consist of the integers in a largest class of constant squared norm $\sum_i z_i^2$, choosing the least norm in case of a tie. The number of possible norms is at most $d(D-1)^2+1\le dD^2$. Therefore

$$2^{-277}< \frac{D^d}{n[d(D-1)^2+1]}\le a=|A|/n\le (D/B)^d=2^{-214}.$$

Any three occupied slots in a four-term progression would give distinct field elements $X,Y,Z$ with $mY=\ell X+(m-\ell)Z$ for $1\le\ell<m\le3$. Since $3n<p$, the equality holds for the nonnegative integer representatives. Since $3(D-1)<B$, neither side has a base-$B$ carry. The same equality holds for the digit vectors. A strict convex combination of distinct vectors of the same squared norm has smaller squared norm, contradicting the choice of $Y$. Thus every completion field is identically zero off the diagonal, and $A$ excludes every nonconstant cyclic four-term progression. This uses the same strict convexity argument as the [projected-pair construction](PAIR_PROJECTION_SELECTION_20261211.md).

For this host $w=n/p>1/128$ and $2100<\log p<2300$. The rank-one T5 left side is less than $\log(128\cdot48\cdot2300)<17$, whereas $\log(p)/100>21$. The bound on $a$ implies $\epsilon/(2\log n)\le a<4/5$. Set $H=\lfloor a^2 n/(48\log p)\rfloor$ as prescribed. The largest possible member of $A$ is at most $(D-1)(n-1)/(B-1)<n/4$. For every integer anchor $n/4+3H\le v<n-3H$, all slots of all positive-weight progressions through $v$ lie within $\Omega\setminus A$. Their centered values are $-a$, so the exact AP27 row equals $12a^2 H/p$. Applying (1) to these $3n/4-6H$ rows yields

$$\frac{\Xi(Lf_{uu})}{a^2}\ge \frac{w}{2}\sqrt{3n/4-6H}\,\frac{12H}{p}>10^{300}.$$

For a fully rational check put $a_0=D^d/(n[d(D-1)^2+1])$. Bound $H$ below by $\lfloor a_0^2 n/(48\cdot2300)\rfloor\ge1$ and above by $\lfloor n/(48\cdot2100)\rfloor$. The upper bound leaves at least $n/2$ empty interior anchors. Substituting both bounds and squaring proves the displayed strict inequality with integer arithmetic. This disproves the finite constant $3$ on an actual AP-free input meeting the specified inequalities. For the same set, the linear frequency $t$ nearest to $p/B$ has relative correlation at least $a(1/\sqrt{2}-2\pi n/p)>a/2$. Indeed the occupied least digits lie in a quarter arc modulo $B$, the full host contains whole residue periods, and replacing $e(-x/B)$ by $e_p(-tx)$ changes each probability mean by at most $\pi n/p$. The counterexample concerns the coefficient cost. It does not locate this prime relative to the unknown eventual threshold $p_\epsilon$ in uniform phase selection, or assign an asymptotic bound on the AP-free domain.

The [independent verifier](../../verification/scripts/verify_cr26_canonical_ceiling_20261211.py) checks primality of the explicit modulus by Lucas–Lehmer, verifies the rational certificate, evaluates interior rows directly for three small radii, and checks the second and fourth moment identities by exact cyclotomic traces on 20 small integer vectors. The finite checks support the calculations. It also checks the squared cross-basis overlaps for 328 quadratic differences exactly, and tests the real-vector bound numerically on 160 vector–curvature pairs and the reality condition with four complex chirps. The AP-free example is checked by its exact shell-count and radius bounds, primality at exponent 3217, and direct triple exclusion and empty-row calculations on a small shell. The general estimates are proved above.
