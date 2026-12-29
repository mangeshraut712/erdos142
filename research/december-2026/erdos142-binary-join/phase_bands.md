### Exact one-copy phase maps for all lengths and both step ranges

On the separated BF source, trim once so both physical copies fit at all listed heights. Write $A$ for the remaining $k$-free set. At each height $h$ take a uniform unit $v$ modulo $h$ and a uniform real $c\in[0,1)$. For fixed $0<\lambda\le4/3$ set
$$
 \theta=(2v+\lambda)/h,\quad r_x=\{\theta x+c\},\quad
 f(x)=\lambda x+h(c-r_x)=h\lfloor\theta x+c\rfloor-2vx.
$$
Put $b=\lambda/4$. Keep only sites with $r_x\in[0,b)\cup[2b,3b)$. This gives at most one integer image per source in an interval of diameter at most $\lambda(n-1)+h$. In particular $\lambda<1$ permits contraction. The largest choice $\lambda=4/3$ gives the best capture probability here.

**No spurious progressions.** The map is injective since modulo $h$ it is multiplication by a unit on distinct residues. Write $r_x=2bB_x+t_x$ with $B_x\in\{0,1\}$ and $0\le t_x<b$. Along an image progression the sources progress modulo $h$, so every second difference $\Delta^2 x$ is divisible by $h$. Also
$$
 \lambda\,\Delta^2 x/h=(\lambda/2)\Delta^2 B+\Delta^2 t .
$$
Since $|\Delta^2 t|<\lambda/2$, the bit difference is even and the residual difference zero. Thus the bits have period two. Constant bits would give an ordinary source progression. Otherwise the sites $2x+h(1-B_x)$ form a physical progression, in one order or its reverse. The step cannot vanish because the sites are distinct. This uses all $k$ positions.

**Exact detection.** Fix a physical word $2x_i+h e_i$ of odd step $d>0$, with alternating bits $e_i$. Its sources in that order give an image progression in either direction with conditional probability
$$
 \left(b-(k-1)\left\|(v+\lambda/2)d/h\right\|\right)_+
$$
over $c$, where the norm denotes distance to the nearest integer. Indeed the preceding second-difference identity forces $B_i=1-e_i$, since the opposite alternating choice gives the wrong sign. Modulo one, the required residuals $r_{x_i}-2b(1-e_i)$ have common increment $(v+\lambda/2)d/h$ by the physical word equation. To stay in $[0,b)$ their actual increments must be the same nearest representative since $b<1/2$. Conversely such a run gives an image progression by the identity. The initial residual modulo one is uniform, and the admissible starting interval has the displayed length. No comparison between $d$ and $h$ is needed.

The order $h/\gcd(h,d)$ exceeds the BF.1 separation parameter $R$ since $x_2-x_0=d$ and $q\mid h$. Thus the unit average equals
$$
 p+o(1),\qquad p=\frac{b^2}{k-1},
$$
uniformly for fixed $k,\lambda$ as $R\to\infty$. Indeed the random part is uniform on reduced residues at this order, and inclusion-exclusion bounds the interval discrepancy by $O(2^{\omega}/\varphi)=o(1)$ as in EK. Integrating the triangular function gives the formula.

**Combined upper test.** On the same source and with the same caps and global pair identities let $F$ denote the minimum fractional bill (579), and $F'$ the bill on the pulled-back image progressions only. Use any joint law of the maps with the specified per-height distributions. Then
$$
 (p-o(1))F\le\mathbb E F'\le F.
$$
The upper bound follows by restriction. Average optimal image payments, extended by zero, on the original resource list. Each original row receives expected coverage at least its capture probability by choosing one physical witness. Dividing by the minimum capture probability gives a feasible original bill. These expectations are over finitely many possible row families.

In particular for $\lambda=4/3$ the comparison costs $9(k-1)+o(1)$, polynomial in $k$ in its leading constant, compared with the independent-bit loss in the periodic test. An expected image bill below $(p-\epsilon)ms$ for fixed $\epsilon>0$ implies (259) after the common enlargement in DZ, provided its hypotheses hold. On the unchanged instance use the additional rounding factor from the joint rounding section. A common trim must be charged against the available deletion budget in either case. The unknown is an upper bound on the image bills for genuine maximizers. The absence of spurious progressions alone does not imply this.

[Finite check](../erdos142-binary-join/phase_bands.py) · [Output](../erdos142-binary-join/phase_bands.log) uses $\lambda=4/3$ and $3\le k\le6$. It verifies 548 conditional counts, including 111 positive short-step cases, and pulls back 662 image progressions. The phase grid is exact since all endpoints are multiples of $1/(3h)$.
