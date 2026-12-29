### Two columns per lifted run and the only possible double uses

In the ordinary lift setting below take $k\ge4$, $l=\lfloor k/2\rfloor$. Write $B_j$ for the number of maximal source runs of length at least $j$ at **positive odd** strides. Let $C$ count maximal physical runs of at least $k$ sites over all listed heights. Then
$$
 (2-o(1))M\delta g\le C\le (B_l+B_{k-1})/2,
 \qquad
 C\le\min(B_{l+1},2B_l/3)\quad\text{if }k\text{ is odd}.
$$
Only the lower bound assumes the B1 gap and small trim. The upper bounds hold separately at each odd stride with the corresponding restricted counts.

**Proof.** Fix positive odd physical stride $D$. Each physical run projects to two columns of source stride $D$, each using at least $l$ consecutive sites in a maximal source run. A source site $x$ in this projection has at most one possible successor $y$ across all heights and both copies, since $2(y-x)\equiv D\bmod q_0$ and the projection is injective modulo the odd modulus. Moreover $D-2(y-x)=\pm h$ determines the height and both copy labels. The same holds backwards. Thus a shared directed adjacency forces the same maximal physical run. This argument concerns adjacencies only and permits two different runs to touch at a single source site.

A source edge $(x,x+D)$ in a column determines its intervening physical neighbor by the successor rule. It therefore cannot recur in another column, even in the other column of the same run, since the copy at $x$ is fixed. Hence column intervals in any one maximal source run can intersect only at endpoints. A shared site must be the final physical site of one run and the initial physical site of the other, since otherwise a predecessor or successor is shared. Within one physical run repeated source sites are impossible here by the BF order bound and the length limit $2(k-1)$ below.

For $k=2l$, two columns require at least $2l-1=k-1$ sites, and three require at least $3l-2>k-1$. For $k=2l+1$, a column of exactly $l$ sites is the shorter column of a physical run of length exactly $k$. Every one of its sites has both physical neighbors, so this column is disjoint from every other column in the same source run. Two longer columns need at least $2l+1$ sites even allowing contact. A longer and a shorter need at least $2l+1$ as well. Thus the only possible double use for odd $k$ consists of two disjoint short columns filling a run of length $2l=k-1$.

Every physical run uses two columns. Only source runs of length $k-1$ can supply a second use, proving the first upper bound. For odd $k$ each physical run uses at least one longer column in a singly used source run, giving $C\le B_{l+1}$. There are at most $C$ short columns, hence at most $C/2$ double uses. Now $2C\le B_l+C/2$ gives the claim. The lower bound follows from the single deletion per physical run below.

[Exhaustive subset check](../erdos142-binary-join/column_capacity.py) · [Output](../erdos142-binary-join/column_capacity.log) tests three systems of representatives modulo eleven for $4\le k\le9$, including examples of double use. The check tests the counting bounds directly, without imposing the asymptotic BF cutoff. The remaining gap is to bound how many source runs actually participate on genuine optimizers. These estimates alone do not prove (259).

