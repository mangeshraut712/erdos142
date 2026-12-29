### Contracting adjacent residue classes at a selected maximum

Use the two-sided rank bound below. Let $A\subset[0,n)$ be any maximum and let $E\subseteq A$ have size $g-u$ and no $x,y,z\in E$ with $|x+z-2y|=1$, allowing repetitions. For triples this deletion is precisely a source cover for the two rows $2A,2A+1$. For larger $k$ it is a stronger condition on the surviving source.

Fix an integer $q\ge2$. For each $0\le s<q$ write
$$
 f_s(x)=x+s-\lfloor(x+s)/q\rfloor.
$$
The two residues $q-1,0$ of $x+s$ merge into multiples of $q-1$. Let $U_s,V_s$ be the images of those two classes in $E$, respectively, divided by $q-1$. Put $a_s=|U_s|$, $b_s=|V_s|$, and let $z_s$ be the largest size of a $k$-free subset of $U_s\cup V_s$. Then
$$
 \sum_{s=0}^{q-1}\left(z_s-\max(a_s,b_s)+\tfrac12|a_s-b_s|\right)
 \le (q-1)u+qg\left[(1-1/q+2/n)^p-(1-1/q)\right].
$$
Every summand is nonnegative. For fixed $q$ the bracket times $q$ is $O(\sigma+q/n)$ uniformly, since $-x\log x\le1-x$ and $x\ge1/2$. Thus a small odd cover forces both small adjacent occupancy variation and little total improvement from mixing adjacent classes, for every modulus at once.

**Proof.** Consecutive source sites cannot both survive, so the nondecreasing map is injective on $E$. Write $r_i$ for the residues of $x_i+s$ modulo $q$ on a progression in the image. Since $q f_s(x_i)=(q-1)(x_i+s)+r_i$, second differences satisfy $(q-1)\Delta^2 x_i=-\Delta^2 r_i$. Thus $|\Delta^2 x_i|\le2$. A nonzero difference is necessary by freeness of $A$, and absolute value one is excluded. Equality at two forces the three residues to alternate between zero and $q-1$. Hence three consecutive image sites are multiples of $q-1$, so the entire image progression lies in the merged class. This argument includes $q=2$. Within either original residue class the map is affine, proving $z_s\ge\max(a_s,b_s)$.

Replace the merged class by its largest free subset. The result is free, has size $g-u-a_s-b_s+z_s$, and lies in an interval of length at most $n(1-1/q)+2$ by the floor formula. Apply the two-sided rank bound at the actual integer length, sum over shifts, and use $\sum_s(a_s+b_s)=2(g-u)$. Rearranging gives the inequality.

The inequality is necessary for a successful deletion. It does not give an upper estimate for its cost, since an odd defect need not survive a particular contraction.

[Finite check](../erdos142-binary-join/merge.py) · [Output](../erdos142-binary-join/merge.log) verifies injectivity and equivalence of freeness in the image and merged class on 7,280 eligible cases for lengths ten, $3\le k\le6$, $2\le q\le6$ and all shifts.
