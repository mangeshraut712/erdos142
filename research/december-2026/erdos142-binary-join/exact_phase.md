### A phase switch preserving the exact rank under a span and sparsity condition

For triples take $g,L,m,q,T$ as in the common modulus argument below, with $q$ good for a genuine maximum $A\subset[0,n)$. Let $H=jq$ for a positive odd $j<2m$. Suppose
$$
 \max A-\min A+H\le n-1 .
$$
Count source equations $x+z-2y=\pm H$ with $x\le z$, allowing repetitions, but **only** when $x\not\equiv y\bmod q$. If there are at most three such equations, there exists another genuine maximum in the same interval with at least $g/26000$ disjoint witnesses at absolute defect $H$. The switch preserves the residue multiplicities up to permutation. This statement concerns the source defect, before any physical row trimming.

**Proof.** Apply the common map $f_j$ below directly to all of $A$. It permutes residue classes by multiplication by $1-ja$ and acts by translation within each class. It is therefore injective even on the untrimmed maximum. The change of span is at most $H$ because all displacements lie in a common interval of length $H$. Translate the image to fit. A new nonconstant progression requires an original signed defect $\pm H$ with matching carry $\pm1$. If $x\equiv y\bmod q$ then also $z\equiv y$ and the carry vanishes.

For an equation counted above, put $d=\|a(x-y)/q\|$. Conditional on $a$, the center phase is uniform. The positive carry occurs on $[0,d)$ and the negative one on $[1-d,1)$ up to null endpoints. Averaging either probability over all multipliers except $j^{-1}$ gives at most
$$
 \frac1{q-1}\sum_{b=0}^{q-1}\|b/q\|=\frac{q+1}{4q}.
$$
Consequently the probability that the full image fails to be free is at most $3(q+1)/(4q)$.

For counting witnesses only, restrict to a separated subset of size $g-o(g)$ by goodness of $q$. All its nonzero defect equations at $\pm H$ are counted, since congruence would force identical sites. Remove at most three more sites to clear them. As in the two-translate argument below, the resulting subset has a matching of size at least $g/13$ of one sign at absolute defect $2H$. Request the corresponding carry on that matching with $u=1/2000$. Failure has probability at most $1/10$ by the common modulus tail. The sum of both failure bounds is less than one for large $q$. Thus one map on the **full** maximum is free and transfers at least $g/26000$ disjoint witnesses. Translation leaves these equations unchanged.

More generally, for any fixed $0<\eta<1$ the same proof works if the probability of any forbidden carry is at most $1-\eta$ and a separated subset of size $g-o(g)$ can be cleared at defect $H$ by deleting $o(g)$ sites. Taking $u=\eta/400$ gives at least $\eta g/5200$ witnesses.

The span hypothesis implies $r_3(n-H)=g$ and fails at every rank jump. Moreover a small site cover can meet many equations. Finally this is an existence result for a switched optimizer, not a bound for every optimizer. It does not establish (259).
