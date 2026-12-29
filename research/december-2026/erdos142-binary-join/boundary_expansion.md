### A large dyadic loss persists at a rank jump with dense ends

For every fixed $k\ge3$ write $r=r_k$, $r(0)=0$, $g=r(n)$ and $\Delta(n)=2g-r(2n)$. For $0<\epsilon<1$ put $\lambda=\epsilon g/n$. Choose $t$ maximizing $r(u)-\lambda u$ over integers $0\le u\le n$. Then
$$
 r(t)\ge (1-\epsilon)g,\qquad
 \Delta(t)\ge\Delta(n)-2\epsilon g,\qquad
 r(t)-r(t-h)\ge\lambda h\quad(1\le h\le t).
$$
Indeed compare with $n$ and $t-h$, and use monotonicity at $2t$. Thus $t$ is a rank jump. For **every** maximum $A\subset[0,t)$ each of its two end intervals of length $h$ contains at least $\lambda h$ sites, by deleting that interval. Taking $\epsilon=L^{-2}$ with $L=\log\log(2n)$ loses only $o(g/L)$ in the dyadic gap. Here $t\ge(1-\epsilon)g=n^{1-o(1)}$ by the usual progression-free lower bound, so $\log\log(2t)=L+o(1)$. This transfers a gap of order at least $g/L$ up to a vanishing relative loss, without asserting preservation of an exact threshold equality.

**Uniform expansion before testing any equations.** Let $q\ge 32$ be prime and $H=jq<t/2$ with $q\nmid j$. Put $h=\lfloor q/16\rfloor$ and $M=\lambda h$. For each such $A$, outside at most $1024q/M$ multipliers $a\bmod q$, for **every** phase $c$ the map
$$
 f(x)=x+H(c-\{ax/q+c\})
$$
gives image span at least $t-1+3H/8$, even after deleting fewer than $M/16$ arbitrary sites. The exceptional multipliers can be chosen independently of $j$. As usual exclude $j^{-1}$ separately if injectivity is needed.

To see this, partition the circle into eight half-open equal arcs. On either end interval the $N\ge M$ sites have distinct residues. For uniform $a$ and independent uniform phase $c_0$, let $Z$ count their phases in one fixed arc. Its mean is $N/8$ and its variance is at most $N/8+N^2/(8q)$: conditional on one site's phase the other is a uniform grid translate, since the difference of residues is nonzero. Hence
$$
 \Pr(Z<N/16)\le 32/N+32/q\le64/M .
$$
If for some $c$ a specified quarter-circle contains fewer than $M/16$ sites of one end, then for the same multiplier a random rotation $c_0$ puts the tested eighth-circle inside that sparse quarter in the original coordinates with probability $1/8$. Thus the fraction of multipliers admitting any sparse quarter at this end is at most $512/M$. Sum over both ends. For every remaining multiplier and every phase, even after the allowed deletions, there is a left site with phase in $[3/4,1)$ and a right site with phase in $[0,1/4)$. Their image difference is at least
$$
 t-1-2(h-1)+H/2\ge t-1+3H/8.
$$

For $q=n^{1-o(1)}$ and $\epsilon=L^{-2}$ the exception count is $O(nL^2/g)=n^{o(1)}$ per prime and optimizer. This identifies an obstruction to inferring many defect equations from failed compression. At these selected lengths only a vanishing fraction of multipliers could compress even if all forbidden carries were absent. The exceptional set includes the identity multiplier $a=0$ in the phase parametrization. The deletion allowance here can be far smaller than $g/L$. Neither (259) nor the dyadic joining bound follows.
