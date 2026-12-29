### A sharp leading constant for deletion from distinct triples

Keep the ordinary lifts, odd index gaps $I$, triple count $V$, and deletion number $\tau$ defined below. For $k\ge4$ and any prime $p\le k$ define
$$
 m_{k,p}=\min_{0\le i<k}\sum_{a\in I,\ p\nmid a}
 \big({\bf1}_{i\ge2a}+{\bf1}_{i+2a<k}\big).
$$
Let $V_p$ count the distinct physical triples sampled with at least one such allowed gap. Then
$$
 \tau\le\frac{2V_p}{p\,m_{k,p}}\le\frac{2V}{p\,m_{k,p}}.
$$
The denominator is positive by gap one. For $k=3$ use $\tau\le V$ directly. This removes the logarithmic loss of the sampling argument below in the large-$k$ leading term. At any fixed $k$ one may take the best of the available bounds.

**Digit proof.** Work at a single height. Group all physical $k$-term progressions by $v=\nu_p(D)$ for their positive stride $D$. Let $X_v$ be the union of their physical sites. The digit $\lfloor x/p^v\rfloor\bmod p$ advances by the nonzero residue $D/p^v$ along each progression. Hence all $p$ digits occur. Delete the least populated digit class of $X_v$, paying at most $|X_v|/p$, then take the union over groups.

Each site of $X_v$ belongs to a witnessing progression. At its position $i$ it is an outer endpoint of at least $m_{k,p}$ distinct allowed triples within that progression. Every such triple has physical step $aD$ of valuation exactly $v$. Thus an endpoint incidence can be counted in just one group, even when the triple has several representations. Counting its two endpoints gives $m_{k,p}\sum_v|X_v|\le2V_p$ with the count restricted to this height. Summation proves the bound. The digit argument itself works for arbitrary finite families of progressions.

**Consequence.** For $p>k/2$ no gap is excluded. The two endpoint counts at $i$ are $\lfloor(i+2)/4\rfloor$ and $\lfloor(k+1-i)/4\rfloor$, so $m_{k,p}=k/4+O(1)$. The [prime number theorem](https://mathworld.wolfram.com/PrimeNumberTheorem.html) gives a prime $p\le k$ with $p/k\to1$ as $k$ grows, by comparing the prime counts at $k$ and $(1-\epsilon)k$ for fixed $\epsilon>0$. Since $S=\sum_{a\in I}(k-2a)\sim k^2/8$, this gives $\tau\le(1+o_k(1))V/S$. At the original B1 gap for fixed $k\ge4$ the explicit necessary condition is
$$
 V_p\ge (1-o_n(1))\,p\,m_{k,p}\,M\delta g .
$$
The two limits are separate. A bound on $V_p$ for genuine optimizers is still needed.

**Sharpness for free sources.** Take one odd height $h>6k$ and $Y$ consisting of the $k$ integers $(h+i-h((h+i)\bmod2))/2$ for $0\le i<k$. The lift consists of the central interval $[h,h+k-1]$ and satellites in $[0,k-1]$ and $[2h,2h+k-1]$, each satellite containing fewer than $k$ sites. A progression meeting two clusters has step at least $h-k+1$ and span at least $(k-1)(h-k+1)>2h+k-1$ for $k\ge4$. Hence the central interval supplies the only progression, and the source is free since a source progression would give an even-step lift. Thus $\tau=1$ and $V=S$. This proves leading-constant sharpness for the unrestricted free-source bound, without any claim of optimizer status.

[Digit checks](../erdos142-binary-join/digit_cover.py) · [Output](../erdos142-binary-join/digit_cover.log) test 352 odd-stride families and 88 single-progression instances. In the latter the literal digit rule pays $\lfloor k/p\rfloor$, while the optimum is one.

