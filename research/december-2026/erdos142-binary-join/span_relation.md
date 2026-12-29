### A necessary modular relation at every rank jump, for all k

Let $k\ge3$, $r_k(n)>r_k(n-1)$, and let $A\subset[0,n)$ be any maximum. Write $b=n-1$. Both $0,b$ belong to $A$ since otherwise a shorter interval suffices. Take a prime $q$, $H=jq$ with $1\le H<b/2$ and $q\nmid j$.

Build a list of residues modulo $q$ as follows.

* Include $x$ for $x\in A$ with $x<H$, and $x-b$ for $x>b-H$.
* Consider every ordered tuple of $k$ distinct sites whose consecutive second differences belong to $\{0,H,-H\}$. For each choose one consecutive triple $(x,y,z)$ with nonzero second difference, which exists by freeness. If $x\equiv y\bmod q$ discard the tuple. Otherwise record the label $(y\bmod q,\pm(x-y)\bmod q)$, identifying opposite increments. For each distinct label include its increment once in the list.

Omit zeros. Write the resulting list as $t_1,\ldots,t_d$, retaining multiplicities from different labels. Set $M=1024\max(1,d)$. Then
$$
 q>32 M^d \quad\Longrightarrow\quad
 b\equiv\sum_{i=1}^d h_i t_i\pmod q,\qquad |h_i|<M
$$
for some integers $h_i$. No goodness hypothesis on the prime or slack in the interval is needed. The choice of triples can be made to minimize the number of labels.

**Proof.** Suppose there is no such relation. Put $v_s=\sin(\pi(s+1)/(M+1))$ for $0\le s<M$, extended by zero elsewhere. On the unit circle define
$$
 W(u)=\frac{|\sum_s v_s e^{2\pi i s u}|^2}{\sum_s v_s^2}.
$$
Its Fourier coefficients $w_h$ are nonnegative normalized autocorrelations, supported on $|h|<M$, with $w_0=1$. Also $0\le W\le M$. Writing $\lambda=\cos(\pi/(M+1))$, one has
$$
 (w_{h-1}+w_{h+1})/2\ge\lambda w_h
$$
by multiplying $(v_{s-1}+v_{s+1})/2\ge\lambda v_s$ by $v_{s-h}$ and summing, including the two exterior boundary terms.

Weight multipliers $a\bmod q$ proportionally to $\prod_i W(at_i/q)$. The uniform average of this product is at least one by Fourier expansion and orthogonality. Under the weighted law, $\mathbb E\cos(2\pi ab/q)=0$ by absence of the relation. Also $\mathbb E\cos(2\pi at_i/q)\ge\lambda$ for each coordinate by the coefficient inequality applied to that factor, as all other coefficients are nonnegative. Thus for $S=\sum_i\|at_i/q\|$, using $1-\cos(2\pi u)\ge8\|u\|^2$,
$$
 \mathbb E S\le d\pi/(4(M+1)),\qquad \Pr(S\ge1/64)<1/16.
$$
By symmetry and the zero cosine expectation, $\{ab/q\}\in[1/8,1/2]$ has probability at least $1/(2(1+\sqrt2))$ (outside the symmetric region the cosine exceeds $1/\sqrt2$). The forbidden multiplier $j^{-1}$ has mass at most $M^d/q<1/32$. Hence choose an allowed $a$ with this endpoint phase and $S<1/64$.

Use $r_x=\{ax/q+c\}$ and $f(x)=x+H(c-r_x)$. For $1/8<c<3/8$, the left boundary phases are within $1/64$ of $c$ and the right ones within $1/64$ of $c+\{ab/q\}$, without wrapping. Thus every right phase exceeds every left phase. Displacements differ by less than $H$, so image extrema arise in those two boundary regions. The integer span strictly decreases.

The map is injective since it permutes residues and translates within each residue. Any image progression pulls back to one of the tuples above: each second difference is divisible by $q$ by invertibility, and equals $H$ times a phase second difference, an integer in $(-2,2)$ because the source second difference is divisible by $q$. For the selected triple, equal residues give zero carry and cannot yield the required nonzero carry. Otherwise either nonzero carry requires $r_y$ within circular distance $\|a(x-y)/q\|$ of zero, allowing equality. The union of forbidden phases $c$ over the labels has length at most $2S<1/32$. Some $c$ in the stated interval avoids them all. This gives a free image of the same size in a shorter interval, a contradiction.

This constrains genuine optimizers. It is vacuous for a long list and can hold from boundary offsets alone. It does not prove the combined covering estimate (259).
