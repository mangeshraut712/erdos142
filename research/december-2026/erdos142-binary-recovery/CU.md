### CU. Binary recovery on a large set of endpoints

#### CU.1 · Scale of the saving

Use the BF.3 filtered source under the B1 gap with its density hypothesis, $m$ heights and $s=\lceil\delta g/(16k)\rceil$. On nonempty $J$, (472) gives $B_2\ge n_0/2$ and there are at least $\tau_h\ge(1-o(1))\delta g$ labelled supports per height by BF.4. At $\theta=1$ the required saving (475) therefore satisfies
$$
 b\ge(1/2-1/(16k)-o(1))\delta g|J|.                             \tag{476}
$$
Small improvements over matching alone cannot suffice.

#### CU.2 · Surviving endpoint graph

Prepay any set $P$ of at most $ms$ global pairs. At each height take a maximal source-disjoint list of words avoiding these payments. Its sites cover the residual words. One endpoint per active paid pair covers the others, and each pair is active at at most $k$ heights by (266). Thus the total list size $W$ satisfies
$$
 kW\ge\sum_h\tau_h-k|P|\ge(15/16-o(1))m\delta g.                \tag{477}
$$
Set $d=\lfloor m\delta/(4k)\rfloor$. Mark the endpoints of every consecutive triple in each word. This marks $\ell=k$ sites per word for $k\ge4$ and $\ell=2$ for triples. Repeatedly remove a site from endpoint consideration if it is marked in fewer than $d$ remaining words. Discard only the words marking it. A removed site can still serve as a middle for triples. At most $g(d-1)$ words disappear. The surviving word count $W'$ and remaining endpoint set $V$ satisfy
$$
 W'\ge(11/16-o(1))m\delta g/k,\qquad |V|\ge\ell W'/m,           \tag{478}
$$
by disjointness at each height.

Join endpoints of each surviving consecutive triple. The graph is bipartite by source parity. For each vertex choose one neighbor per incident marked word. Within a height disjointness prevents duplication. Across heights a pair determines the midpoint residue modulo the odd BF modulus, hence the actual middle by injectivity, hence the height by absolute second difference. Thus minimum degree is at least $d$. Every component has at least $d$ vertices of each parity, so the component count satisfies
$$
                              c\le |V|/(2d).                    \tag{479}
$$

#### CU.3 · Recovering the coordinates

Fix the ordered equations $f(x)+f(z)-2f(y)=t_{xyz}$ with their signed right sides $t_{xyz}=\pm h$. Supply one root coordinate per component and all middle coordinates outside $V$. These data determine all endpoints modulo every power of two. Start modulo one. Given every value modulo $2^i$, traverse each rooted spanning tree from parent $x$ to child $z$, using its middle $y$. Compute
$$
                  f(z)\equiv t_{xyz}+2f(y)-f(x)\pmod{2^{i+1}}.   \tag{480}
$$
The parent is known to the new precision and the middle needs only the old precision, even in another component. Induction proves uniqueness for consistent inputs. Check all equations afterward for arbitrary inputs. Taking $2^j\ge n$ recovers the actual integers in $[0,n)$. The tree equations on nonroot columns have odd determinant since modulo two they are triangular in tree order with diagonal one.

Even without fixing roots, two different integer solutions on $V$ with identical signed right sides and outside middles differ on at least $2d$ sites. Divide their difference by its largest common power of two. Modulo two it is nonzero somewhere and constant along every edge, so a whole component differs.

For $k\ge4$ no outside middles are needed. For fixed signed equations the number of assignments in $[0,n)$ is at most $n^{|V|/(2d)}$. For triples this bound conditions on outside middles. This complements BJ on a system selected from disjoint lists. It gives no count of the possible ordered equations and signs. The actual optimizer supplies a consistent assignment, so no contradiction follows yet.

[Check](../erdos142-binary-recovery/check.py) · [Counts](../erdos142-binary-recovery/checks.log). For lengths three through seven the finite tests verify the component bound and recover 2,821 nonroot coordinates counted across instances. Two special examples reach minimum degree two. The random nonempty examples only test degree one. These checks concern reconstruction, not the B1 scale.

### CV. Unsigned recovery

See [the plan](../erdos142-offline/RESEARCH_PLAN.md#cv-unsigned-recovery) for the proof. With $v$ surviving sites and $l=\lceil d/5\rceil$ the number of supplied coordinates is at most
$$
 v\sqrt{3/(l+1)}+3m. \tag{484}
$$
Two tests can fail. Modulo 11 the pairs $(15,16),(23,44)$ at heights 11 and 55 allow either 6 or 10. Both resulting sources are triple-free.

### CW. Recovery from unordered supports

Use CV's peeled lists and restrict BF.3 to $q$ coprime to $(2(k-1)^2)!$, possible by restricting to one congruence class as in BI. For $k\ge4$ retain only the abstract unordered supports, without height classes. For triples keep the height partition and apply (484).

Put $K=\binom k2$. Let $D$ consist of the rational numbers $(i-j)/(l-j)$ for distinct indices in $[k]$. These are units modulo $q$, as are differences of distinct members, since clearing denominators gives nonzero integers of absolute value at most $2(k-1)^2$.

For any site residue $X$ with any two partners $Y,Z$ in one support, BF.2 gives
$$
 X=Y+a(Z-Y)\pmod q,\qquad a\in D. \tag{485}
$$
Two distinct candidates $X,U$ force $Z-Y=(X-U)/(a-b)$ for distinct $a,b\in D$, then $Y=X-a(Z-Y)$. Thus $t=|D|(|D|-1)+1$ disjoint partner pairs determine $X$ by injectivity.

Pick two partners per incident word at each site. By BI.3 a partner occurs at most $K$ times. Indeed the two index slots after orientation determine all residues, hence the sites and height, and lists are disjoint within heights. Greedily retain $L_0=\lceil d/(2K-1)\rceil$ disjoint pairs. For $L_0\ge t$ the random order proof of CV using the $t$th smallest pair maximum gives a determining set of at most
$$
 v\sqrt{t/(L_0+1)} \tag{486}
$$
residues. The choices depend only on the abstract supports.

The residues determine each order up to reversal. A second progression order permutes the first indices. Its consecutive index second differences times the first modular step vanish modulo $q$. Any nonzero such difference would be a unit, impossible for a nonzero step. Thus the permutation is affine over the integers, hence identity or reversal.

For $k\ge4$ every consecutive four sites satisfy by alternation of copies
$$
 f_0-f_1-f_2+f_3=0. \tag{487}
$$
This is unchanged by reversal. For the matrix of all such rows the column Gram matrix has diagonal at least $d$, off-diagonal magnitudes at most $4K$ by BI.3 and at most four windows per pair per word, and off-diagonal absolute row sum at most three times its diagonal. Thus (280)'s normalization gives nullity at most $12Kv/d$. Once residues fix the orders, Gaussian elimination leaves at most that many free coordinates. The log count of assignments is at most
$$
 v\sqrt{t/(L_0+1)}\log q+(12Kv/d)\log n=o(v). \tag{488}
$$
Indeed $d\gg_k m\delta$ grows faster than every fixed power of $\log n$ on BF.3. This does not bound the number of possible support systems or contradict existence of a genuine optimizer.
