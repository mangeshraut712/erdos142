### Alternating and nonalternating phase costs for long words

In the CM lift put $m=k-1$. For a nonconstant bit string of length $m$ giving the larger gaps, let $w_i$ count ones before position $i$, $0\le i\le m$. Define
$$
 F(x)=\big[1-\operatorname{range}_{0\le i\le m}(ix-w_i)\big]_+,
 \qquad A(w)=2\int_0^1 F(x)\,dx .
$$
Here range means maximum minus minimum. The alternating strings have
$$
 A_{\rm alt}=\begin{cases}
 1/(2(m-1))&m\text{ even},\\
 (1/m+1/(m-2))/4&m\text{ odd}.
 \end{cases}
$$
Every nonalternating string for $m>8$ satisfies
$$
 A(w)\le 1/(4(m-8)).
$$
Thus the uniform nonalternating bound is asymptotically half the alternating value as the word length grows. For even $m$ and odd $m$ alike it is strictly smaller for $m\ge16$.

**Proof.** For an alternating string starting with zero, at $x=1/2$ the even-index values are zero and odd-index values are $1/2$. On increasing $x$ by $z\ge0$ the range is $1/2$ plus $z$ times the largest odd index. On decreasing by $z$ it is $1/2$ plus $z$ times the largest even index minus one (that is, the coefficient is $2\lfloor m/2\rfloor-1$). Integrating the two triangles gives the formula. Complementing bits replaces $x$ by $1-x$.

Otherwise let $a$ maximize $F$ with $u=F(a)>0$, complementing if needed to have $a\le1/2$. The string contains a one, so $u\le a$. There is a repeated adjacent bit. Two ones would give range at least $2(1-a)\ge1$, so there must be two zeros and $u\le1-2a$.

In each of the first and last four gaps the range at $a$ is at least $r=\min(4a,1-a)$, by either four zeros or one occurrence of a one. Write $M=1-r$. Compare a maximum in the last block with a minimum in the first, and conversely a maximum in the first with a minimum in the last. At $a$ the two signed differences sum to at least $2r$. Their slopes have opposite signs and magnitude at least $m-8$. For $0<t<u$, each difference must be below $1-t$ wherever $F>t$. Since $a$ belongs to this interval, these two lines bound its length by $2(M-t)/(m-8)$. Integration gives
$$
 A(w)\le\frac{2(2Mu-u^2)}{m-8}.
$$
For $a\le1/5$, $M=1-4a\ge a$, so the numerator is at most $4a-18a^2\le2/9$. For $1/5\le a\le1/3$, $M=a$ gives at most $2a^2\le2/9$. For $a\ge1/3$ use $M=a$ and $u\le1-2a$ to obtain $2(a^2-(3a-1)^2)\le1/4$, as required.

**Relation to the original odd defect.** Use the BF.1 remainder with cutoff tending to infinity, and trim to fit every copy in CM. At a fixed odd multiple $h$ of its separating modulus, count source words up to reversal with gaps $d,d+h$, both occurring. Write $T_0,T_1$ for alternating and other counts respectively. The alternating words are precisely the source words lifting in the ordinary pair $2Y,2Y+h$: alternating choices of zero and $h$ as offsets give signed step $2d+h\ne0$, and conversely odd step forces alternating labels. A constant-gap progression cannot occur on the free source.

For uniform unit and phase the expected number of lifted progressions from a given source word, oriented once and allowing either sign of physical step, is $A(w)+o(1)$ uniformly for fixed $k$. Indeed (437)–(438) give starting interval length $2h F(t/(2h))$ with $0<t<2h$ and $t\equiv(u_{\rm unit}-2)d\pmod h$. Divide by $h$ for phase averaging. Here $d$ is an actual adjacent gap and nonzero since the BF source projection is injective and a nonconstant modular word has distinct consecutive residues. Constant modular words would have all sites equal. The order $h/\gcd(h,d)$ tends uniformly to infinity by BF.1. Multiplication by a random unit gives a uniform reduced residue at that order, then a fixed translation. Its interval discrepancy is $O(2^{\omega}/\varphi)=o(1)$ at that order by inclusion-exclusion as in EK. Summing the two half-interval contributions gives the stated integral, since $F$ has bounded variation for fixed $k$ and vanishes at zero and one. A zero physical step is impossible by injectivity of the lift. Reversal does not double the count because only one orientation was used.

Consequently at a B1 gap, if the total trim is $o(\delta g)$ and $m\ge16$,
$$
 (2-o(1))\delta g\le (A_{\rm alt}+o(1))T_0+
 \left(\frac1{4(m-8)}+o(1)\right)T_1.
$$
Each lift needs at least the left side in deletions, and deleting one point per progression suffices. This is a weighted necessary count. It does not bound the nonalternating contribution in terms of the original packing.

[Exact calculation](../erdos142-binary-join/area.py) · [Output](../erdos142-binary-join/area.log) checks the formulas through 40 gaps. Between successive reduced fractions of denominator at most $m$ the intercept ordering is fixed and each interval length is affine, so midpoint integration there is exact.
