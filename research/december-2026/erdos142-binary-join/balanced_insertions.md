### Balanced insertion witnesses after simultaneous deletions

Use the selected triple prices $v,w$, winner $A$, $g=|A|$, good modulus $q$, cleaned set $Y$, and $m,J,R,B$ of the insertion gap argument below. There is a finite collection of records
$$
 (x,z,\{a,b\}),\qquad x,a,b\in Y\text{ distinct},\quad z=x+tq\notin A,
 \quad 0<|t|\le 5m/L,
$$
where $a,b,z$ form an exact triple in the interval. Put $K=\lfloor w/2\rfloor$. For some $D=m^{1-o(1)}K$, the collection has these properties.

* Each root $x$ has at most $D$ records and their total number is $(1-o(1))gD$.
* Each old site occurs in at most $2D$ completing pairs, counting repetitions. Each unordered completing pair occurs at most three times.
* No pair among the three old sites of a record belongs to any ordinary triple in $A$.
* Each retained hole has at least $v\exp(c\sqrt L)$ records for some absolute $c>0$. Each has a unique root.

**Selection.** Use the prime divisors $p\in[B,2B]$ as the cell moduli $b$ below. There are $M\gg B/\log B$ such primes by the prime number theorem. Put $D=MK$. For each prime independently use the cells defined by the short height interval and the class modulo $2p$. Forbid all pairs in ordinary triples of $A$, at most $vg$ pairs by degree control. In each cell take a maximal family of residue triples avoiding these pairs with site degree at most $K$.

For one prime let $U$ be all sites of $Y$ below degree $K$ in this selection. Inside $U$ all cell triples are selected or contain a forbidden pair, by maximality. There are at most $K|U|/3$ of the former and $3vg$ of the latter because two given residues have at most three completions and the source is injective. Evaluate the price-$w$ score on the residues of $U$ separately in each cell. The product bound below gives
$$
 (1-K/(3w))|U|\le 2pJ C_w(q)+3vg/w
 \le 4pJg/R+3vg/w=o(g)
$$
uniformly. Hence almost every site reaches the degree cap for each prime, with the exceptional sites allowed to vary. This uses maximal selection with a degree ceiling, in contrast to stripping to a minimum degree.

From each selected triple create three records by translating each of its sites in turn as in the insertion proof. Zero displacement is excluded by the forbidden pairs. The total is $(1-o(1))gD$. A residue triple cannot recur at another prime since its nonzero height discrepancy is below $4m/J$ in magnitude and $B^2>4m/J$. This gives the pair multiplicity bound. Each occurrence in a selected triple creates one rooted record and two appearances as a partner. All counts therefore obey the stated ceilings.

For a fixed root and prime there are at most $8m/B$ possible holes. No hole can have two roots by injectivity. Discard holes with fewer than $v\exp(c_0\sqrt L/2)$ records, where $c_0$ is the log price increment constant below. This loses at most
$$
 gM(8m/B)v\exp(c_0\sqrt L/2)=o(gD)
$$
by $\log(m/B)\le c_0\sqrt L/3$. All other bounds persist.

**A simultaneous exchange inequality.** Write $N_z$ for the retained count at $z$. Take any $X\subset A$, any subset $S$ of the retained holes and any collection $P$ of unordered old pairs. Count only progressions in $(A\setminus X)\cup S$ with one new site and two old sites whose pair is outside $P$. Their number is at least
$$
 \sum_{z\in S}N_z-2D|X|-3|P|.
$$
Indeed an old deletion erases at most $2D$ records as a partner. Deleting the root itself does not erase the associated triple. Paying a pair erases at most three. No two surviving records give the same triple since the hole fixes its root and the two partners then determine the residue triple and its unique prime.

Consequently if the new set has maximum internal triple degree at most $v$ and $P$ is empty, then
$$
 \sum_{z\in S}N_z\le (2+o(1))D|X|.
$$
This follows by absorbing $v|S|$ using the minimum retained count. For example a deletion of $o(g)$ sites permits reinsertion of only a vanishing fraction of total record weight, even if the deletion targets the most frequently used partners.

**Many choices remain after deletions.** Fix $0<\lambda<1$. After arbitrary deletion of $X$ and ignoring pairs in $P$, at least
$$
 (1-o(1))g-\frac{2|X|+3|P|/D}{1-\lambda}
$$
roots retain at least $\lambda D$ records. Indeed every root has initial capacity $D$ and the total deficit after charging is at most $o(gD)+2D|X|+3|P|$. At each such root discard holes with fewer than $v\exp(c_0\sqrt L/2)$ surviving records. The same per-root estimate as before loses $o(D)$ records. Each hole accounts for at most $K$ records, since its nonzero translation index has magnitude below $4m/J$ and is divisible by its generating prime, which is therefore unique. Thus every such root still has at least $(\lambda-o(1))M$ heavily blocked choices. Roots can themselves belong to $X$. To count only undeleted roots subtract another $|X|$. In particular a fixed deletion fraction below one third leaves a positive fraction of undeleted roots with this property for sufficiently small fixed $\lambda$ and $|P|=o(gD)$.

**Limit.** This controls weighted insertions among these holes only. A repair can avoid them or select one low-weight option per root. The estimate alone gives no lower bound on the size of a progression-free subset of $A$ and does not prove A1.

The [finite test](../erdos142-binary-join/balanced_insertions.py) checks the record accounting on a two-prime example with 12 records over all deletion subsets and zero or one pair payment. The [output](../erdos142-binary-join/balanced_insertions.log) includes repeated payment choices. This tests the charging rules only.
