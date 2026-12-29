### Collective savings at the triple cap-to-size ratio

The number of sites alone does not eliminate the collective-saving obstruction. Let $q$ tend to infinity through primes, $L_0=\log\log q$, $\gamma>1$ fixed, $m=\lceil\exp(L_0^\gamma)\rceil$, $n=\lceil4qmL_0^3\rceil$, $L=\log\log(2n)$. There are triple-free sources of size $G$ injective modulo $q$ in $[0,n)$ with
$$
 s=\lceil G/(48L)\rceil,\qquad U_s=ms-m
$$
on the full list of odd multiples through $(2m-1)q$. Any strict saving below $ms$ requires uncapping all $m$ heights and buying at least $m^2-m+1$ global pairs. This matches the cap formula for $\delta=1/L$ with source size substituted for rank. It does **not** match the rank or the B1 local cover lower bound.

**A common baseline.** Put $a=\lceil\sqrt m\rceil$, $b=a^4$. Use one block with tags $i=0,1,2$ and four integer coordinates $x$. For tags zero and two use $[0,3a)^4$, and for tag one use $[a,2a)^4$. The lift coefficient of a site is $\|x\|^2+{\bf1}_{i=2}$. Residue digits will enforce coordinatewise midpoint equations. Constant-tag triples then have even defect coefficient and a zero coefficient only for identical sites. Nonconstant tag triples have coefficient $1+2\|v\|^2$ for coordinate step $v$, so all odd supports meet the $b$ middle tags.

For each $0\le t<m$ choose a four-square representation $\|v_t\|^2=t$ with nonnegative coordinates. Each middle vector $x$ gives the support with tags $0,1,2$ at $x-v_t,x,x+v_t$. These are disjoint at a fixed height, and any pair determines $v_t$ by dividing the vector difference by the tag difference. Thus for any uncapped set of heights $S$ the exact cost on this block is $b|S|$, even allowing global pairs.

**A cycle of shared payments.** Make the $m$ heights the vertices of a cycle, with $m$ parallel copies per edge. Each edge copy has its own four-site block as in the graph construction below: for odd indices $u<v$ use tags $0,1,2,3$, all coordinates zero, and coefficients $0,0,u,2u+v$. Its only odd supports are the consecutive tag triples at its two heights. Each incident block costs one if at least one of those heights is uncapped.

Set $s=b+m+1$ and $G=\lfloor48Ls\rfloor$. The baseline uses $163b$ sites and the edge blocks $4m^2$, together less than $G$ eventually. Add singleton blocks up to $G$. The ceiling identity follows since $48L>1$.

**Arithmetic realization.** Assign distinct nonnegative block labels from a triple-free set of size $G$ in an interval of polynomial length in $G$, using base-three digits zero and one. In each block append to its label a tag in radix eight and then four digits in radix $6a$ to obtain a residue $r$. For singletons use zero tag, digits and coefficient. Use $r+qc$ with the specified coefficient $c$. Residues are distinct and below $q/4$ eventually since $G=m^{O(1)}=q^{o(1)}$. Every equation of defect divisible by $q$ forces exact equality of the residue midpoint. Reading digits backwards forces coordinatewise equality of second differences to zero and hence a common block. The coefficient tests prove freeness and the asserted odd supports. All sites are $O(qm)$ so both lifted rows fit without clipping.

**Bill.** For nonempty proper $S$ there are at least $|S|+1$ incident cycle edges before multiplicity. Thus any such solution costs at least
$$
 s(m-|S|)+b|S|+m(|S|+1)=ms+m-|S|>ms.
$$
With every height uncapped the exact bill is $mb+m^2=ms-m$. The edge blocks have $2m^2$ supports and only a shared pair can pay for two. Since the baseline costs at least $mb$, strict saving needs more than $m^2-m$ shared pairs.

**Why this stops short.** Here $G=n^{o(1)}$, whereas the genuine rank is $n^{1-o(1)}$. More importantly each individual height costs $b+2m$ before capping, just above $s$. Under the triple B1 lower bound in BD.4 it would cost at least $(36-o(1))s$. Under prime separation each global pair meets at most three heights. Replacing it at each affected height by a local endpoint then shows that any uncapped set with individual costs at least $3s$ cannot save. Thus a bounded search for collective savings at this cap cannot bypass the need for an independent contradiction to the large local costs.
