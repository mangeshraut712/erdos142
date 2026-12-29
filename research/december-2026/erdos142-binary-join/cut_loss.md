### A dyadic loss forces many odd defects by duplicating a block

Write $r=r_k$, $g=r(n)$, $\Delta=2g-r(2n)$, $L=\log\log(2n)$. Suppose $\Delta\gg g/L$. Put $a=\lfloor n/2\rfloor$, $w=\lfloor n/L^2\rfloor$. There is a **single** $t\in\{2a,3a\}$ such that for every maximum $A\subset[0,t)$ and every integer $a\le h\le a+w$ the following construction forces a loss of at least $(3/7-o(1))\Delta$.

Indeed set $R_i=r(ia)$ and $D_i=R_i/i-(R_{i+1}-R_i)$. Telescoping gives
$$
 D_2/3+D_3/4=R_2/2-R_4/4\ge\Delta/4-1/2.
$$
Choose $i=2$ or $3$ with $D_i\ge3(\Delta-2)/7$ and take $t=ia$. Partition into $i$ blocks of length $a$ and choose a heaviest block starting at $s$. Cut at $c=s+h$. Use the physical set
$$
 X=(A\cap[0,c))\ \cup\ ((A\cap[s,t))+h).
$$
The two pieces lie on opposite sides of $c$. Hence
$$
 |X|-r(t+h)\ge R_i+R_i/i-R_{i+1}-r(w)\ge (3/7-o(1))\Delta,
$$
using the separated product estimate $r(w)\le gL^{-2+o(1)}$ below. Every physical progression crosses the cut. Pulling it back to $A$ gives consecutive steps all equal to the physical step except at one transition where the step is smaller by $h$. A maximal disjoint physical matching therefore has at least $(3/7-o(1))\Delta/k$ members, since its sites cover every progression.

**Triples and actual odd defects.** For $k=3$ and odd $h$ the pulled-back triples have absolute defect exactly $h$. Nonadjacent source repetitions would require twice the physical step to equal $h$. Adjacent repetitions require a physical step of $h$, hence a source pair at distance $h$. Put $P_h=|A\cap(A+h)|$. Removing the duplicated physical copies of all sites belonging to these pairs costs at most $4P_h$ and leaves no repetition within a triple. For each fixed optimizer all but $o(w)$ heights have $P_h=o(\Delta)$: indeed $\sum_h P_h\le |A|^2$ over positive heights, $|A|\le2g$, and $g^2/(w\Delta)=O(L^3g/n)=o(1)$ by the quantitative triple density bound used in BF.3. Markov at the square root of this last ratio suffices.

On the remaining physical set take a maximal collection of triples disjoint **in their source sites**. Removing both copies of every used source site costs at most six per triple and leaves a free physical set. Thus for all but $o(w)$ odd heights in the interval there are at least
$$
 (1/14-o(1))\Delta
$$
source-disjoint witnesses on the same genuine maximum. 
**Simultaneous pair capacity on a sublist.** Fix one such matching at each good odd height. Greedily select heights and retain $b=\lfloor\Delta/30\rfloor$ triples per selected height, never reusing an unordered source pair. After $l$ stages at most $3bl$ pairs have been used. Each pair occurs in the fixed matchings at at most $3|A|$ heights, since the third site and choice of center determine the absolute defect and each matching uses the pair at most once. Thus at most $9bl|A|$ entries are spoiled over all matchings. For $l<w/(100|A|)$ there are at least $w/3$ unselected good odd heights, so some height loses at most $27bl|A|/w\le0.27b$ entries. Its original size exceeds $2b$ eventually. This gives at least $\lfloor w/(100|A|)\rfloor$ heights, tending to infinity. Unit weights on the retained witnesses respect every local site and global pair capacity, hence certify full combined costs on this sublist at cap $b$.

The result is a necessary lower bound at macroscopic heights under a dyadic loss. The selected optimizer may be at $3a$ rather than $n$, and the heights are outside the short BF list. This does not prove (259).
