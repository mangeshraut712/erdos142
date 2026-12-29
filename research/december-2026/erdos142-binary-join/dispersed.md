### Dispersion and full saturation can hold simultaneously for triples

The rank test below, even for arbitrary residue sets and all multipliers at one modulus, admits a constant-factor analogue on a source with full flow. In particular its **vanishing-fraction conclusions** do not distinguish genuine maxima from this example.

Use the quadratic construction's parameters $L_0,\gamma,m,n$ below, taking $q$ prime and tending to infinity. Put
$$
 B=\lceil\sqrt{mL_0}\rceil,\quad P=(2B)^4,\quad D=8P,\quad
 w=\lfloor q/(4D)\rfloor .
$$
Take a maximum triple-free $T\subset[0,w)$. For $u\in T$, $i=0,1,2$ and $x\in[0,B)^4$ integral, append the four digits of $x$ in radix $2B$ to $8u+i$ to obtain $r$. Use the sites
$$
 r+q(\|x\|_2^2+{\bf1}_{i=2}).
$$
All residues are distinct and below $q/4$. Primality gives BF.1 separation for every $R<q$. The sites are $O(qmL_0)=o(n)$, so clipping costs nothing.

An ordinary midpoint equation gives an exact midpoint on residues. Reading digits backwards gives midpoint equations on each coordinate and on the tag, then on $u$. The leading values $u$ must therefore coincide. The norm defect is twice the squared length of the coordinate step and the indicator defect is one on nonconstant tag progressions and zero otherwise. This proves freeness.

For $0\le t<m$ choose $v_t$ with four nonnegative integer coordinates and squared norm $t$ by Lagrange's four-square theorem. With $b=\lceil\sqrt m\rceil$ and $x\in[b,B-b)^4$, take tags $0,1,2$ and vectors $x-v_t,x,x+v_t$ at common $u$. The source defect is $q(2t+1)$, giving a physical triple by shifting the doubled middle site. At each height these triples are disjoint and any two sites recover $v_t$ by their tag and vector differences. Thus with $G=3B^4|T|$ there are $(1-o(1))G/3$ words per height with no repeated pair anywhere.

**Uniform dispersion proof.** Let $X$ consist of sites whose residues after multiplication by any fixed unit $a$ belong to any set $S$ modulo $q$. Let $\Lambda$ satisfy the label test below for $E=S+S-2\cdot S$. Then
$$
 |X|\,|\Lambda|\le 10D|T|\le 427G .
$$
Translate the **residue representatives** of $X$ by the representatives of $-a^{-1}l$ in $[0,q)$ for $l\in\Lambda$. The label test makes the translates disjoint and forces every integer midpoint in their union to have a common label. Remove that common translation. The digit argument forces a common $u$, so the three original representatives lie in a single block $[Du,D(u+1))$. Consequently the translated union restricted to any one class modulo $D$ is triple-free, since distinct members of the class are at least $D$ apart. Each class lies in fewer than or equal to $\lceil 2q/D\rceil\le10w$ successive positions for large $q$. Subdivide into ten intervals of length at most $w$ to obtain the bound.

Thus the same greedy and interval labels as below give fractions $O(\sqrt{|E|/q})$ and $O(1/r_3(\lfloor q/(8|S|)\rfloor))$ respectively in their stated ranges. In particular even after discarding the allowed collections of bands independently at each height the disjoint counts remain $(1-o(1))G/3$. The constant 427 does not give the sharp rank-test constant.

**Remaining distinction.** Here $G=n^{1-o(1)}$ but $G/r_3(n)\le m^{-1+o(1)}$. Indeed $n/w=\Theta(m^3 L_0^4)$ and the separated product gives $r_3(n)\ge |T|r_3(\lfloor n/(2w)\rfloor)$, while $B^4=m^{2+o(1)}$. The digit bound proves both size statements. The modulus was chosen before the source. Neither sharp rank nor a simultaneous test over many moduli has been reproduced.

[Finite check](../erdos142-binary-join/dispersed.py) · [Output](../erdos142-binary-join/dispersed.log) checks a small radix example with 972 sites, five heights and 2,421 nonempty band tests of the residue-class argument. The finite example tests the identities independently of the asymptotic choice of parameters.
