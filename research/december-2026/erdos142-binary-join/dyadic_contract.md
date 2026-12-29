### Two contractions per dyadic scale detect every odd triple defect

Fix a triple-free $A\subset[0,n)$ and any positive odd $h$. For the full two-row lift, first cover the pairs at distance $h$ and let $E$ be the remaining source. Such pairs are mandatory because a repeated center and endpoint realize the odd defect. For clipped rows this preliminary payment is sufficient but need not be necessary. For each $q=2^j$ with $4\le q\le2(n-1)$ use phases $s=0,q/2$ and define
$$
 r_s(x)=(h^{-1}x+s)\bmod q,\qquad
 f_s(x)=\frac{(q-1)x+h(r_s(x)-s)}q,\qquad
 T_s(x)=(f_s(x),x\bmod h).
$$
The inverse is modulo $q$ and the first coordinate is integral. Test midpoint equations on $T_s(E)$ in $\mathbb Z\times\mathbb Z/h\mathbb Z$, ignoring triples whose three residues $r_s$ all belong to $\{0,q-1\}$.

**Exact test.** The union of the pulled-back nonconstant triples from these tests is precisely the distinct-site defect family $|x+z-2y|=h$ on $E$. Thus one can pay a common source cover across the tests. Summing separate cover costs is sufficient. The result includes physical steps below $h$.

Indeed equality of two images implies the source difference is divisible by $h$ and has magnitude at most $h$, hence injectivity on $E$. For any tested midpoint the source defect is a multiple of $h$, and
$$
 (q-1)(x+z-2y)=-h(r_s(x)+r_s(z)-2r_s(y)).
$$
The defect cannot be zero by freeness, and magnitude $2h$ would force only the two extreme residues. This proves one direction.

Conversely, first take positive defect $h$. The two endpoint differences from $y$ sum to $h$, so exactly one is even. Write its nonzero absolute value as $2^v u$ with $u$ odd and take $q=2^{v+1}$. The normalized endpoint offsets modulo $q$ are $q/2$ and $q/2+1$. Exactly one phase has $r_s(y)\ge q/2$. Both offsets then wrap, giving residue defect $1-q$ and consecutive endpoint residues, which cannot both be extreme. For negative defect the offsets are $q/2,q/2-1$ and the phase with $r_s(y)<q/2$ gives residue defect $q-1$. This proves the assertion. In particular the same scale and phase lists suffice for all heights in BF, with the maps depending on the height.

**When the integer coordinate suffices.** If $\gcd(h,q-1)=1$, equality or a midpoint on the first coordinate forces the corresponding source difference or defect divisible by $h$. For prime $h$ only $O((\log n)^2)$ primes need to be excluded for all scales at once, by summing $\log_2(q-1)$ over the list. For composite heights the second coordinate matters. The [finite check](../erdos142-binary-join/dyadic_contract.py) on the ambient interval of length 25 verified 5,512 forward cases including 3,432 short ones and 13,202 reverse incidences excluding ordinary midpoint equations. It filtered 22,682 extra incidences lacking divisibility ([output](../erdos142-binary-join/dyadic_contract.log)).

**Rank test at prime heights.** For any integer $q\ge2$ coprime to $h$ with $\gcd(q-1,h)=1$, take all $q$ phases. Suppose $E$ has no odd defect $h$ and $|E|=g-u$, $g=r_3(n)$. For each phase the two extreme classes map to the same residue modulo $q-1$, and no other class maps there, since $f_s(x)\equiv h(r_s(x)-s)\pmod{q-1}$. Let their sizes be $a_s,b_s$ and let $z_s$ be the maximum triple-free size in their combined integer image. Then
$$
 \sum_{s=0}^{q-1}\left(z_s-\frac{a_s+b_s}{2}\right)
 \le q\,r_3\!\left(\left\lceil(1-1/q)(n-1+h)\right\rceil+1\right)
 -(q-1)(g-u).
$$
Each summand is nonnegative since a single class maps affinely. The midpoint calculation leaves only triples inside the extreme classes. Replace their union by a largest free subset, use the displayed diameter bound from the formula for $f_s$, and sum, noting each source occurs in the extreme classes twice. This extends the earlier adjacent-class inequality to separated classes differing by $h$ modulo $q$.

The image tests give an upper bound on the cost at one height if their union can be covered cheaply. The rank inequality instead gives a necessary condition for that saving. Neither supplies a uniform saving at the B1 demand.
