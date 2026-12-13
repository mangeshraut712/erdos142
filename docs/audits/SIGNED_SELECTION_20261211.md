# Signed harmonics of a quadratic coordinate select a phase on a regular subclass

11 December 2026. Let the prime, mixed host, density, weight, and centered indicator be as in [AP27](ALL_PAIR_OPERATOR_20261103.md). All inputs below use its original operator, including the original tent and each host cutoff. The first result gives a finite sufficient condition on the physical values of $g=Lf_{uu}$. The second gives concrete AP-free sets with zero completion mean and an explicitly named quadratic phase.

## A computable condition on the actual cubic witness

Choose $Q(x)=cx^2+tx$ with $c\ne0$. For each level $y\in Q(\Omega)$ let $v_y$ be the mean of $g$ over the host fiber above $y$. Sort the occupied levels cyclically as $y_1,\ldots,y_s$, and let $d_i$ be the forward gap from $y_i$ to $y_{i+1}$, including wraparound. For a single level take $d_1=p$. Define

$$D^2=p\sum_i\frac{(v_{y_{i+1}}-v_{y_i})^2}{d_i},\quad
E=\mathbb E_\Omega |u(x)|\,|g(x)-v_{Q(x)}|,\quad
S=\frac{3|R_3^*|}{aw}=|\mathbb E_\Omega u g|.$$

These are physical quantities computable from the original progression sums without selecting any large chirp coefficient. For $1\le K\le(p-1)/2$ write $\delta_K=\max_{1\le j\le K}|\mathbb E_\Omega u(x)e_p(-jQ(x))|$. For $D>0$,

$$\delta_K\ \ge\ \frac{2(S-E)}{D}-\frac{\sqrt{2}\,a(1-a)}{\sqrt K}. \tag{1}$$

At $K=(p-1)/2$ the second term can be omitted. If $D=0$, then $S\le E$.

**Proof.** Extend the real fiber means to a function $v$ on the cyclic residue line by linear interpolation on each gap. Then $p\sum_y|v(y+1)-v(y)|^2=D^2$. Use $\widehat v(j)=p^{-1}\sum_y v(y)e_p(-jy)$. Parseval gives $\sum_j p^2|e_p(j)-1|^2|\widehat v(j)|^2=D^2$. For a nonzero frequency of centered size $|j|_p$, $|e_p(j)-1|\ge4|j|_p/p$. Cauchy–Schwarz and $\sum_{m\ge1}m^{-2}\le2$ now give $\sum_{j\ne0}|\widehat v(j)|\le D/2$. Restricting the same argument to $|j|_p>K$ gives a tail at most $D/\sqrt{8K}$ since $\sum_{m>K}m^{-2}\le1/K$.

The constant term of $v(Q)$ pairs to zero with $u$. Fourier inversion expands the centered profile into signed harmonics with curvatures $jc$, including conjugate pairs. The zero-extension and normalization of $u$ require no ambient orthogonality on the host. Since $\mathbb E_\Omega|u|=2a(1-a)$, the triangle inequality yields

$$S\le E+(D/2)\delta_K+2a(1-a)D/\sqrt{8K}.$$

For the full range the tail vanishes. This proves (1), including its constant-profile endpoint. The interpolation minimizes squared differences over all extensions of these level values, by Cauchy–Schwarz on each gap.

**Supercritical subclass.** Suppose the exact low-mean balance has supplied $|R_3^*|\ge a^4T$. If some quadratic coordinate satisfies

$$E\le a^3T/w,\qquad D\le M a^2T/w,\qquad M\ge1,$$

choose $K=\min((p-1)/2,\lceil M^2\rceil)$. Then (1) gives $\delta_K\ge2a/M$: the main term is at least $4a/M$, and the subtraction is either zero or at most $\sqrt2 a/M$. Thus $M=o(a^{-1/2})$ suffices for $\delta_K/a^{3/2}\to\infty$. The selected coefficients belong to the explicit list $(jc,jt)$, $1\le j\le K$. No general estimate for $D,E$ on eligible AP-free inputs is established here. In particular an arbitrary permutation of well-separated profile values around the circle can have large $D$ even with zero fiber error.

## An AP-free example with a named nonzero curvature

Use $p=2^{89}-1$, $m=15$, $n=5^m$, $\Omega=[-(n-1)/2,(n-1)/2]$ in centered field representatives, rank one with linear generator $1$. Let $A$ consist of balanced base-five expansions having units digit in $\{-1,1\}$ and every higher digit in $\{-1,0,1\}$. Its size is $k=2\cdot3^{m-1}$ and $a=k/n$. After a common translation the allowed digits are ordinary digits in $\{0,2\}$ at the units place and $\{0,1,2\}$ above it. An integer four-term progression with step indivisible by five requires four distinct residues at the units place; a step divisible by five permits removing that common digit and dividing the step by five. Induction through the digits excludes every nonconstant progression. Since $2n<p$, second differences in $\Omega$ have absolute value less than $p$, and a cyclic progression there is an integer progression.

The prescribed radius is exactly $H=\lfloor k^2/(48n\log p)\rfloor=1$. Hence the nonzero tent weights are $1/2$ at steps $\pm1$. Any four consecutive integers contain at most two residues in $\{-1,1\}\pmod5$, giving $m_{\rm completion}=0$. To compute the cubic directly, put $C_x=|A\cap[x,x+3]|$ over windows inside $\Omega$. Their occupancies have sums

$$\sum_x C_x=4k,\quad \sum_x\binom{C_x}{2}=4k/3,\quad \sum_x\binom{C_x}{3}=0.$$

Indeed the pair counts in $A$ at distances $1,2,3$ are respectively $0,k/2,k/3$. The distance-three pairs come from adjacent higher-digit prefixes, whose units digits form triples of consecutive integers. Each distance-$d$ pair lies in $4-d$ windows; the occupied set is farther than three slots from the host boundary. The cubic expansion on each window is $\binom C3-2a\binom C2+3a^2 C-4a^3$. The two orientations have total weight one, giving

$$T=(2n-3)/p^2,\qquad R_3^*=\frac{a}{p^2}\big[-8ak/3+8a^2k+12a^3\big]<-a^4T.$$

Here a degree-two phase can be exhibited directly. Take $c=(p-1)/5$ and $t=0$. On $A$, $x^2\equiv1\pmod5$. On $\Omega$ exactly $n/5$ points belong to each residue class modulo five, so the complete quadratic phase $e(x^2/5)$ has host mean of magnitude $1/\sqrt5$ by the elementary quadratic Gauss sum. Here $e(s)=\exp(2\pi i s)$. Replacing it by $e_p(cx^2)$ at $|x|\le(n-1)/2$ costs at most $\pi n^2/(10p)$ pointwise. It follows that

$$|\mathbb E_\Omega u(x)e_p(-cx^2)|\ \ge\ a\left(1-1/\sqrt5-\pi n^2/(5p)\right)>a/2. \tag{2}$$

Symmetry also gives $g(-x)=g(x)$, so the exact fiber error vanishes for $Q=x^2$. The explicit phase in (2) comes from the residue restriction; this example does not assert the required bound on $D$. Its host violates T5 and it is not a test of uniform logarithmic-density selection. The same residue argument works at growing $m$ with $a\to0$, exact zero mass, and $H=1$: take a prime between $X$ and $2X$ for $X=\lceil\exp(k^2/(80n))\rceil$, using Bertrand's postulate. Then $H\to1$ as an integer (eventually it equals one), $n^2/p\to0$, and $c=\lfloor p/5\rfloor$ introduces at most four times the error above. It gives a supercritical quadratic phase on this family at polynomially small relative density.

[Exact finite checks for the progression counts, interpolation energy and explicit witness](../../verification/scripts/verify_signed_selection_20261211.py)
