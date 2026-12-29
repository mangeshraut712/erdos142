### BH. The exact saving from sharing deletions

For an arbitrary modulus in BE.2 the two separate optima can be misleading. A common local deletion can be worth making even when **neither** separate optimum can contain it.

#### BH.1 · Accounting for the choice of shared resources

Fix $J$ in (260). Let $I$ be the internal supports over all columns and $X$ the crossing supports, each indexed by its height. A resource is a site at a specified height or a global pair. It hits a row if the site occurs at that height in the row or the row contains the pair. Write $\mathcal D$ for the resources hitting rows on both sides. When $q$ is coprime to $(k-1)!$, every crossing word has distinct residues, so $\mathcal D$ consists only of height-specific sites. Even for other moduli use the following identity, allowing shared pairs.

Let $b_I,b_X$ be the independent minima. Thus $b_I=\sum_i B_i(J)$ and $b_X=B_*(J)$. For $T\subseteq\mathcal D$ let $b_F(T)$ be the minimum cost of covering side $F$ while including every resource in $T$, counted at full cost. Compute it by adding $|T|$ to the optimum on rows left after $T$ acts. Put $e_F(T)=b_F(T)-b_F\ge0$. Then
$$
 \boxed{\displaystyle
 B(J)= b_I+b_X-\max_{T\subseteq\mathcal D}
        \big\{|T|-e_I(T)-e_X(T)\big\}.}                         \tag{272}
$$
Indeed the union of the two constrained solutions costs at most $b_I(T)+b_X(T)-|T|$. Conversely take a minimum combined cover, remove any redundant resources and restrict to the resources touching each side. The intersection of the two restrictions is some $T\subseteq\mathcal D$. Their union is the original cover, proving the reverse inequality. The same proof shows that imposing $e_I(T)=0$ in this maximum gives the best union obtainable with a separately optimal internal cover. For that assertion take the intersection of the chosen two covers, not the restrictions of their union. The analogous statement holds on the crossing side.

In particular (259) is equivalent to finding $J,T$ with
$$
 |T|-e_I(T)-e_X(T)>
 b_I+b_X-s\big(|J|-(1-\theta)m\big),\qquad
 \theta=\min(1,(12k-\epsilon)/D).                               \tag{273}
$$
This criterion tests the actual saving after both excess costs. It is not enough to count the sites touching both kinds of words. The saving is bounded by $\min(b_I,b_X,|\mathcal D|)$ by (261) and the analogous crossing lower bound.

#### BH.2 · A genuine optimum requiring changes on both sides

Take $k=3$, $n=19$, $N=38$, $q=3$, heights $3,9,15$, and
$$
                  A=\{0,1,4,5,11,12,15,16\}.
$$
There are five internal and 22 crossing supports with their height labels. The unrestricted separate minima are $4$ and $5$, while the combined minimum is $8$. If either side must use a minimum cover, the best union costs $9$.

For a cover of size eight pay for sites $1,12$ at height 3, site $1$ at height 9, sites $0,1$ at height 15, and global pairs $\{4,5\},\{4,11\},\{11,16\}$. These choices use actual clipped mixed words, including repetitions. There are ten shared resources, all local. The minimum of $b_I(T)+b_X(T)-|T|$ for each cardinality is as follows.

| Cardinality | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 9 | 9 | 9 | 9 | 8 | 8 | 9 | 9 | 10 | 10 | 11 |

The [integer verification](../erdos142-combined-259/witness.py) checks all $\binom{19}{9}$ larger candidates of size nine for an ordinary progression and checks $A$ directly. It generates the mixed words by enumerating target endpoints, then checks all 1,024 subsets of the shared resources. For a residual collection of rows, pick one row and minimize one plus the cost after any one of its resources is selected. The empty collection costs zero. This recurrence is exact by the necessity of covering the chosen row and terminates since the row disappears. A separate run on the full collection confirms eight. The [output](../erdos142-combined-259/witness.log) uses height indices $t=h/3$. Exactly 36 choices of $T$ have $e_I(T)=0$, and only the empty choice has $e_X(T)=0$. Neither restriction yields a saving. This is a finite obstruction to solving the two sides independently. It does not establish a large saving at B1 scale.

**All three heights matter.** At test demand $s=3$ and $\epsilon=1$ we have $\theta=1$ since $D\le3$. The individual costs at heights $3,9,15$ are $4,3,3$. The costs at pairs $(3,9),(3,15),(9,15)$ are $6,7,6$. Thus every proper $J$ has $B(J)\ge 3|J|$. By (260) only the full set of heights can achieve the strict inequality $U_3=8<9$. It needs both kinds of resources and flexibility on both sides. This tests the capped expression at a chosen demand. The value three is not the B1 demand for this small set. At $s=1$ the same instance has $U_1=3$.

#### BH.3 · How many shared choices are needed for the first saving?

Write $w(T)=|T|-e_I(T)-e_X(T)$. Adding one resource increases each $e_F$ by zero or one. Indeed retaining the old solution and adding that resource costs at most one more. Hence $w$ changes by at most one. For an inclusion-minimal $T$ with $w(T)\ge d$ where $d\ge1$ is integral, one has
$$
 w(T)=d,\qquad e_F(T\setminus\{v\})=e_F(T)
 \quad(F=I,X,\ v\in T).                                      \tag{274}
$$
Removing any member must reduce $w$ below $d$, so it reduces $w$ by one, forcing both excesses unchanged. This condition concerns the last step. It does not allow each preceding step to improve the saving.

For $n=35$, $N=70$, $q=3$ and heights $3,9,15$, take
$$
 A=\{0,4,6,10,11,13,21,24,25,28,30,33,34\}.
$$
This set is maximum triple-free. There are 25 internal and 25 crossing rows. The separate costs are 11 and 3, and the combined cost is 13. The least cardinality of a $T$ with $w(T)>0$ is **eight**.

**Verification of the minimum.** Give each resource up to three modes. It may cover only its internal rows, only its crossing rows, or both. The respective prices, ordered lexicographically, are $(1,0),(1,0),(1,1)$. Skip empty modes. The first coordinate minimizes union cost. An optimal solution never takes two modes of a resource, since replacing them by their union saves one in this coordinate. The second coordinate therefore minimizes how many resources must serve both sides among minimum-cost solutions. This equals the minimum $|T|$ attaining (272). Any pair of covers can be encoded by the corresponding modes, and each assignment of modes supplies two covers whose intersection is exactly the set of resources used on both sides. Since the optimum saves only one, the minimum for attaining it is also the minimum for any positive saving.

The [exact recurrence](../erdos142-combined-259/exact.py) branches on a remaining row, trying each mode hitting it and recursing on the rows left. A mode dominated by another with a superset of rows and no larger price may be discarded. A separate prefix recursion checks the maximum size at every length up to 35. At the next length the rank can grow by at most one, and a remaining interval contributes at most its already computed rank. The [output](../erdos142-combined-259/exact.log) gives $(13,8)$ here and $(8,4)$ in BH.2. The larger example concerns the first saving in (272), independent of any chosen height cap.
