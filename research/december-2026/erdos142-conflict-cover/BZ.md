### BZ. Paying for conflicts between two rows in (259)

Here the rows are mixed words on the source interval, as in BM. The two tests of BY suggest asking which omissions are incompatible. For the directed switches of BM, **pairs suffice** once we specify a site whose omission would dispose of each row. We can leave the choice between local sites, shared pairs and entire heights until after forming the conflicts. This section uses the original combined cost on genuine maxima.

#### BZ.1 · A weighted cover on the actual resources

Take two maximum free sets $A,B$ of $[n]$. Use $C,L,R$, an ordinary projection and matched pairs $(l_i,r_i)$ from BM.1. The implication digraph has $j\to i$ for each projected edge $l_i r_j$. Write $j\leadsto i$ for reachability, including a path of length zero. Keeping $r_j$ forces keeping $r_i$ along this relation. The feasible selections keep $C$ and either $l_i$ or $r_i$ at each index.

Use fixed heights, clipping and preliminary deletions so the rows of any selection are exactly those potential rows of $A\cup B$ all of whose sites it keeps. Preliminary deletions filter words and do not change the underlying maximum. For a row $e=(h,T)$ with source support $T$, put
$$
 \mathcal P_e=\{\mathrm{cap}(h)\}\cup\{\mathrm{site}(h,x):x\in T\}
       \cup\{\mathrm{pair}(x,y):\{x,y\}\subseteq T,\ x\ne y\}.
$$
Pairs are unordered. The cap costs $s$ and the other resources cost one. Paying a resource once covers every row it serves. This is exactly (260) on the selected rows.

For each potential row choose one witness $w_e\in T\setminus C$ if possible, otherwise write $w_e=*$, independently of any payment choice. Require a payment from each of the following sets, allowing one payment to meet several conditions.
$$
 \begin{array}{ll}
   \mathcal P_e & (w_e=*),\\
   \mathcal P_e\cup\mathcal P_f &
       (w_e=l_j,\ w_f=r_i,\ j\leadsto i).
 \end{array}                                                     \tag{370}
$$
Let $Q$ be the minimum total weight hitting these sets. Then
$$
 \min_{Y\ {\rm maximum},\ C\subseteq Y\subseteq A\cup B} U_s(Y)
                =\min_{\pi,M,w} Q(\pi,M,w),                      \tag{371}
$$
where the right side varies the ordinary projection, perfect matching and witnesses. For fixed data $Q$ is an upper bound on the left side.

**Proof.** A row is unpaid if none of its resources was chosen. To kill an unpaid row witnessed by $l_j$ we must select $r_j$ to omit that witness. A witness $r_i$ instead asks us to keep $l_i$. Take the forward closure of all indices requested on the right by unpaid left witnesses. Choose the right member exactly on this closure. No unpaid right witness has its index in the closure by (370), and no starred row is unpaid. This selection respects every implication and is therefore maximum by BM.1. All unpaid rows disappear. Conversely, any switch omitting the specified witnesses on all unpaid rows must respect (370) by reachability. This proves exactness for the specified witness requirements.

For unrestricted equality take a minimizing $Y$ on the left. Project each ordinary progression to an opposing pair including an omitted site as in BM.1. A perfect matching exists and $Y$ picks exactly one endpoint per matched edge. Take optimal payments on $Y$. In every unpaid potential row choose an omitted witness, possible because that row is absent. Arbitrary choices suffice in the paid rows. The resulting payments meet (370), proving (371). An incompatible pair is a constraint on the chosen witnesses. It need not force one of the actual words to survive under every switch.

As a result one can test (259) by exhibiting payments meeting (370) of total weight below $ms\theta$ with $\theta$ as in BE.1, using a valid multiplicity estimate for the resulting source. There is no requirement to assign each row a paying group first. Conversely a fractional packing of conditions, with each resource loaded by at most its weight, lower bounds $Q$ by summing the cover constraints. A lower bound for one witness choice alone does not lower bound (371).

#### BZ.2 · Disjoint conflicts at one height for every choice

At height $h$ retain just the conditions involving rows of that height alone. Represent each by the union of its one or two source supports, of size at most $2k$. Suppose every feasible switch needs at least $b_h$ local sites to hit all its actual surviving rows there. Then **every** choice of witnesses gives a family of at least
$$
                             b_h/(2k)                            \tag{372}
$$
site-disjoint conditions at $h$. Indeed a site cover of these unions pays (370) for the single height without using caps or pairs. The forward closure proof supplies a genuine switch with local cost at most the cover size. Now take the union of a maximal disjoint family. This reasoning does not require that the separately constructed switches agree across heights.

If $a_h$ of the selected conditions are stars and $c_h$ are pairs, the same argument gives $k a_h+2k c_h\ge b_h$. In particular, if the rows entirely in $C$ admit a cover of size $z_h$, first pay that cover and discard the rows it hits. The remaining incompatible pairs alone have a disjoint subfamily of size at least $(b_h-z_h)/(2k)$. A conflict can use a long chain of ordinary implications. Disjointness in (372) applies to the mixed supports, not to those chains.

Assume each source pair occurs in actual potential words at at most $D$ heights. In the lists of (372) a global pair resource can occur in at most one condition per height. It occurs only when both its sites belong to **the same constituent word**. A pair straddling the two words is not a payment option merely because it lies in their union. With $t_h$ selected conditions at height $h$, put weight $\min(1/D,s/t_h)$ on each, skipping empty lists. All local, pair and cap capacities hold. Thus for every fixed choice,
$$
                  Q\ge\sum_h\min(s,t_h/D)
                     \ge\sum_h\min(s,b_h/(2kD)).                 \tag{373}
$$
This is an explicit fractional certificate using only same-height conflicts. Its numerical lower bound can be weaker than (268). Its purpose is to locate necessary incompatibilities among proposed optimizer switches.

#### BZ.3 · Original demand on a common modulus

In BF.3 fix any two genuine maxima **before** choosing $q$. Apply the separation count (265) to their union, of size at most $2g$. The count sums over pairs, so at most a constant factor is lost in (267). With its density hypothesis choose $q$ and a common deletion of $o(\delta g)$ making the whole remaining union injective modulo $q$. All words of all switches inherit (266) and (276), giving $D=D_k$. With the B1 gap, clipping and deletion cost $o(\delta g)$ uniformly by the same two-copy comparison as in BF.4, since every switch is maximum. Thus $b_h=(1-o(1))\delta g$ is available at every height.

For $D_k<8$, (373) gives
$$
                Q=ms,\qquad s=\lceil\delta g/(16k)\rceil          \tag{374}
$$
for every projection, matching and witness assignment, witnessed by the fractional packing above. Indeed $t_h/D_k\ge(1-o(1))\delta g/(2kD_k)>s$ eventually, and buying all caps gives the reverse bound. This includes $3\le k\le13$ and $15\le k\le17$ by (276). The strict slack matters at the ceiling. The statement concerns this particular packing construction. The conditional integral equality for all fixed $k$ already follows from BF.4 on the common modulus. No claim is made about one modulus working simultaneously for every choice of the two initial parents.

#### BZ.4 · Checking a strict switch

For BM.3 match $4$ with $5$ and $16$ with $8$. Omitting $4$ forces $5$ only, whereas omitting $16$ forces both $8$ and $5$. Pay the cap of two at height 3. On heights 9 and 15 choose a witness outside $Y=C\cup\{5,16\}$ whenever possible, otherwise any available witness. The 65 conditions counted with repetitions are met by site 5 at height 9, site 1 at height 15 and global pair $\{6,13\}$. In fact any row missing all three payments is absent on $Y$, so the omitted witnesses are consistent. The exact check gives cost three on those two heights, hence five overall against six on both parents. This is the finite demand of BM.3.

To apply the upper test asymptotically one needs a low-cost cover of the unions in (370) for **some** data, independently of the B1 lower bounds. The reduction and the example do not prove such a cover or exclude all exceptional lengths.

#### BZ.5 · A test with no fixed projection

There is a matching-independent interpretation of (370) for a fixed ordinary graph. A left witness $l$ and a right witness $r$ conflict precisely when deleting the two vertices leaves a perfect matching on the remaining graph. Indeed if the remaining graph has such a matching it has no independent set of the required size $|L|$. Otherwise its maximum matching has size at most $|L|-2$. By the bipartite cover theorem its $2|L|-2$ vertices contain an independent set of size at least $|L|$. Adjoining $C$ gives a genuine maximum omitting both witnesses and respecting the projection. By the closure proof this is equivalent to absence of the reachability conflict. The empty graph has a perfect matching of size zero.

Now dispense with the projection entirely. Let $\mathcal Y$ be the maxima in (371) and let $\mathcal T$ consist of the inclusion-minimal subsets of $L\cup R$ meeting every $Y\in\mathcal Y$. Fix witnesses as before. Retain the starred conditions, but replace the pair conditions by
$$
              \bigcup_{x\in T}\mathcal P_{e_x}
          \qquad(T\in\mathcal T,\quad w_{e_x}=x\text{ for each }x\in T).
                                                                    \tag{375}
$$
Use every such choice of rows. If any $x$ has no such row, this $T$ contributes no condition. The minimum cost over witnesses and payments is again the left side of (371). Indeed the witnesses of unpaid rows must be simultaneously omissible. Their set fails this precisely when it contains a member of $\mathcal T$, which is exactly what an unpaid condition in (375) detects. For the reverse direction choose omitted witnesses on all unpaid rows of an optimal outcome as before. If $\mathcal Y$ has just one member there are only starred conditions. More generally each $T$ has size at most $|L|+1$, since every maximum in this family omits exactly $|L|$ sites of the union.

**Why genuine pairwise tests alone fail.** For triples in zero-based coordinates at $n=7$, take
$$
 A=\{0,1,3,4\},\qquad B=\{0,1,5,6\}.
$$
The rank is four. Indeed five sites would require three even and two odd sites, since the odd row is a triple. The only free even triples are $\{0,2,6\}$ and $\{0,4,6\}$. Their odd midpoints exclude respectively $\{1,3\}$ and $\{3,5\}$, leaving at most one odd choice. Among the six choices of two extra sites with $C=\{0,1\}$, the feasible pairs are exactly
$$
                   \{3,4\},\ \{4,5\},\ \{4,6\},\ \{5,6\}.
$$
The other pairs contain 3 with 5 or 6, completing $(1,3,5)$ or $(0,3,6)$. Thus $\{3,5,6\}$ is a minimal obstruction. Each two of these sites can be omitted, yet all three cannot. These demands occur even on the sublist of mixed rows with $(h,T)$ equal to $(1,\{0,1,3\})$, $(3,\{0,1,5\})$, $(7,\{0,1,6\})$. Target triples in $[0,13]$ are respectively $(0,3,6)$, $(0,5,10)$ and $(2,7,12)$. Each row has only one possible witness outside $C$. The sublist requires one payment where a test using only genuine pairwise obstructions would charge zero. This example concerns the sublist, not the full cost of these heights. Equation (370) avoids the problem by requiring one common ordinary projection before testing pairs.
