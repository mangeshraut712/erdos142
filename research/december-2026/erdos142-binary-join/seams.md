### Odd lengths forbid double use, and even lengths force height changes

Use the column notation below. At each odd stride $D$ write $C_D$ for the physical run count across heights, $B_j(D)$ for the source run count, and $P_D$ for the number of distinct maximal source runs used by columns.

**Odd $k=2l+1\ge5$.** In fact
$$
 2C_D=P_D\le B_l(D),\qquad kC_D\le |Y|.
$$
Thus at the B1 gap $B_l\ge(4-o(1))M\delta g$. The preliminary capacity estimate below leaves one apparent double use. It is impossible.

Indeed two short columns would fill a run of length $2l$, ending the first at $x$ and beginning the second at $x+D$. The physical successor of $x$ and predecessor of $x+D$ both have source residue $x+D/2$ modulo $q_0$. By injectivity they are the same source $y$. The first longer column ends at $y$ and the second begins there. Their union contains $y-lD,\ldots,y,\ldots,y+lD$ at spacing $D$, contradicting freeness. Consequently every column lies in a separate maximal source run. Such runs at fixed stride partition their occupied sites, proving the site bound too.

**Even $k=2l\ge4$.** Join physical runs at stride $D$ by a directed edge whenever the final source of one is the initial source of the other. Let $S_D$ count edges changing height. Then
$$
 P_D=2C_D-\#\{\text{edges}\},\qquad
 P_D+S_D\ge C_D+\lceil C_D/(k-2)\rceil .
$$
In particular the extra term is available without a switch penalty for a single height.

To see this, the only double use allowed below consists of two length-$l$ columns touching at a physical endpoint. Conversely a shared endpoint forces double use, since the columns there are parts of the same maximal source run. Each vertex has at most one incoming and one outgoing edge by uniqueness of predecessor and successor. Every incident physical run has exactly $k$ sites, since a run of at least $k+1$ sites has at least $l+1$ sites in the column containing either specified endpoint.

Along a same-height edge the two copies of the shared source must differ, or the runs would merge. Since $k$ is even, the initial copy label stays constant along a chain of such edges. Therefore the initial sources and the final source of the last run form an ordinary progression with fixed signed step $((k-1)D\pm h)/2$. This step is nonzero by distinctness of sources within a run. A cycle is impossible, and a chain of $k-1$ runs would violate freeness. Removing the height-changing edges thus leaves paths of at most $k-2$ vertices, including isolated vertices. Counting their components gives the inequality.

The [subset check](../erdos142-binary-join/column_capacity.py) now asserts the odd-length bounds. The four observed double uses all occur at length four. These results control overlap at a fixed stride. They leave the number of participating strides and the even-length switch count uncontrolled.

