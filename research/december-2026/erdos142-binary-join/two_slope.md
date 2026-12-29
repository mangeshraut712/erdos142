### A rank jump with simultaneous lower and upper growth bounds

Use $r=r_k$, $g=r(n)$ and $\Delta(n)=2g-r(2n)$ for any fixed $k\ge3$. Fix an integer $1\le w<n/2$ and $0<\epsilon<1$ with $\epsilon g+r(w)<g$. Put
$$
 \lambda=\epsilon g/n,\quad \mu=\lambda+2r(w)/w,\qquad
 P(u)=\lambda u+(\mu-\lambda)(u-n+w)_+ .
$$
Maximize $r(u)-P(u)$ on the integers $0\le u\le n$, obtaining $t$. Then
$$
 0<t\le n-w/2,\qquad g-r(t)\le r(w)+\epsilon g,\qquad
 \Delta(t)\ge\Delta(n)-2(r(w)+\epsilon g).
$$
Indeed the comparison with $n-w$ gives the rank bound by subadditivity. For $u>n-w/2$ the extra penalty relative to $n-w$ exceeds $r(w)$, the largest possible gain. Monotonicity gives the gap claim. Comparing with every other length yields simultaneously
$$
 r(t)-r(t-h)\ge\lambda h\quad(0\le h\le t),\qquad
 r(t+h)-r(t)\le\lfloor\mu h\rfloor\quad(0\le h\le n-t).
$$
Thus the dense ends argument below still applies, while the right bound is independent of the smaller scale $h$ after division by $h$.

For $L=\log\log(2n)$ take $\epsilon=L^{-2}$ and $w=\lfloor n/L^2\rfloor$. Then $r(w)/g\le L^{-2+o(1)}$. Indeed use copies of a free subset of $[0,w)$ at offsets $2wi$ with $i$ in a triple-free set on $\lfloor n/(2w)\rfloor$ indices. Consecutive second differences force the indices to form a progression since the low digits have second differences strictly below $2w$ in magnitude. The standard digit lower bound for triples gives $L^{2-o(1)}$ copies. Consequently $\mu\le L^{o(1)}g/n$ and the loss in the gap is $o(g/L)$. In particular the right estimate applies throughout $h=O(t/L^3)$, including very small heights where the separate estimate $r(h)$ can be much larger.

**A uniform constraint on extensions.** Let $A$ be any maximum in $[0,t)$ and delete arbitrary $D\subset A$. Put $E=A\setminus D$. Let $B$ be any free set disjoint from $E$ in $[0,t+h)$, for $0\le h\le n-t$. For example take $B=(A+h)\setminus E$. Remove from $B$ each site forming a progression with $k-1$ sites of $E$, leaving $U$. Let $e_i$ count progressions in $E\cup U$ with exactly $i$ sites in $U$. For every $0\le p\le1$,
$$
 p|U|-\sum_{i=2}^{k-1}p^i e_i\le C,\qquad C=|D|+\lfloor\mu h\rfloor .
$$
Indeed retain sites of $U$ independently with probability $p$ and remove one retained site per surviving progression. The expected gain over $E$ is at least the left side and every gain is at most $C$. If $C=0$ then $U$ is empty. For $C>0$ and $|U|\ge2C$, taking $p=2C/|U|$ forces
$$
 \sum_{i=2}^{k-1}(2C/|U|)^{i-2}e_i\ge |U|^2/(4C).
$$
For triples the graph on $U$ joining two sites that complete a triple with $E$ has independence number at most $C$. The same sampling proof counts distinct edges in place of $e_2$. These bounds hold for every deletion and every translated candidate set at the same rank jump. They give lower bounds on conflicts. A conversion to the required upper bound at odd defects is missing.
