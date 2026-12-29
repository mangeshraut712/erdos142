### A full phase map for triples and a Fourier test for cheap odd covers

Let $A\subset[0,n)$ be triple-free, $g=|A|$, and let $\tau_h$ be its full source cover number for absolute defect $h$ including repetitions, with $h$ positive and odd. There is a necessary condition for a cheap cover using only the original source and shorter ranks. For every $0<\lambda\le1$, integer $u$ coprime to $h$, and $\theta=(u+\lambda)/h$, put $M=\lceil\lambda(n-1+h)\rceil$. Then
$$
 \tau_h\ \ge\ \lambda g-r_3(M)+
 \frac{|\sin(\pi\lambda)|}{\pi}
 \left|\sum_{x\in A}e^{2\pi i\theta x}\right|.
$$
There is **no residue separation assumption** here. At height one this tests every frequency in the open unit interval. On a common trim it tests the residual cost directly.

**Proof.** Delete a minimum cover, leaving $E$. At any phase $c$ keep $x\in E$ with $r_x=\{\theta x+c\}<\lambda$. Send it to the integer
$$
 f(x)=h\lfloor\theta x+c\rfloor-ux=\lambda x+h(c-r_x).
$$
Equal images force congruence modulo $h$ and distance strictly below $h$, so the map is injective. An image midpoint forces the source defect to be a multiple of $h$ strictly below $2h$ in magnitude. Zero contradicts freeness and the other possibilities contradict the deletion. The image diameter is strictly below $\lambda(n-1+h)$, so the number of original sites in the phase interval is at most $r_3(M)+\tau_h$. This count as a function of $c$ has mean $\lambda g$ and first Fourier coefficient of magnitude equal to the sine term above. Subtract the count from its upper bound and use the triangle inequality for the first coefficient of the nonnegative difference.

In particular if $g=r_3(n)$ on the dyadic first-loss lengths of the notebook, $h=o(n/L)$ and $\tau_h=o(g/L)$, the occupancy rank estimate gives
$$
 |\sin(\pi\lambda)|\,|\widehat{1_A}(\theta)|\ll g/L,\qquad L=\log\log n ,
$$
uniformly with the unnormalized transform. Indeed for $M\le n$ use $(1+O(1/L))(M/n)^{1-O(1/L)}\le M/n+O(1/L)$ uniformly. For larger $M$ the excess interval costs $o(g/L)$ by the same bound and subdivision. The test does not guarantee a frequency with enough bias to force a large bill.

**Upper comparison at full retention.** Now use the common trimmed separated BF source, take $\lambda=1$ and $u=2v$ with $v$ a uniform unit modulo $h$. Keep **all** sites. Every nonconstant image triple pulls back to an actual mixed triple by the midpoint calculation and injectivity modulo $h$. Conversely a physical triple of odd step $d$ with sources in physical order survives with conditional probability
$$
 \frac12-\left\|(v+1/2)d/h\right\|
$$
over uniform $c$. To see this write its physical sites as $2x_i+h e_i$ with alternating bits. The three numbers $r_{x_i}+e_i/2$ must progress as real numbers, and already progress modulo one with the indicated increment. For bits $0,1,0$ the endpoint intervals are $[0,1)$ and the center interval is $[1/2,3/2)$. A real progression must use the nearest increment since the endpoints differ by less than one. The center then ranges from $1/2$ to $1$ minus the absolute increment, up to endpoints. For bits $1,0,1$ the corresponding range is from $1/2$ plus the absolute increment to $1$. This proves the formula.

By the reduced-residue estimate below the unit average is $1/4+o(1)$ uniformly. Thus for the original fractional cost $F$ and the image cost $F'$ with resources inherited by pullback,
$$
 (1/4-o(1))F\le\mathbb E F'\le F .
$$
This improves the factor 18 in the two-band comparison to 4 for triples. The proof averages image payments as below. For example $\mathbb E F'<(1/4-\epsilon)ms$ suffices for the strict fractional test in DZ with its common-deletion allowance. An independent bound on this expectation is missing. Keeping every site matters here because at full slope there are no untested image progressions for triples.

[Finite check](../erdos142-binary-join/full_phase.py) · [Output](../erdos142-binary-join/full_phase.log) tests 384 word averages, 2,076 image occurrences and 6,888 contracted phase maps. These checks concern the finite map identities.
