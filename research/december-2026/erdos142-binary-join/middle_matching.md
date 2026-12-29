### Exact optimization over middle sites for the two-copy triple lift

Let $Y\subset[0,H)$ be triple-free and $X=Y\cup(Y+H)$. Partition $X$ into $B,M,C$ using the half-open intervals cut at $H/2$ and $3H/2$ in increasing order. Each source has exactly one representative in $M$ and one outside. Every triple crosses $H$, hence its midpoint lies in $M$. For each triple-free $S\subseteq M$ put
$$
 F(S)=(B\cup C)\cap\{2v-u:u,v\in S,\ u\ne v\}.
$$
Let $G_S$ join $b\in B\setminus F(S)$ and $c\in C\setminus F(S)$ when $b+c\in 2\cdot S$, where $2\cdot S=\{2s:s\in S\}$. Then the minimum physical deletion cost is
$$
 \tau=\min_{S\subseteq M\ {\rm triple\text{-}free}}
 \left[|M|-|S|+|F(S)|+\nu(G_S)\right].
$$
Indeed a triple with two retained middle sites forces its outer endpoint to be deleted, and all these constraints are exactly $F(S)$. A triple with just one middle site has that midpoint and one endpoint in each outer part. The remaining constraints therefore have minimum cost given by bipartite matching duality. This argument needs no parity condition. The matching graph further splits by physical endpoint parity.

**The doubled lift has no residual matching term at these heights.** For odd $H$ use $X'=2Y\cup(2Y+H)$, with $2Y$ denoting dilation. Mark the copy $2x+H$ for $x<H/2$ and $2x$ for $x>H/2$. Write $M'$ for these marked sites. Then
$$
 \tau'=\min_{S\subseteq M'\ {\rm triple\text{-}free}}
 \left[|M'|-|S|+|(X'\setminus M')\cap(2\cdot S-S)|\right].
$$
Indeed a mixed triple has both endpoints in one row by parity and its midpoint in the other. If its midpoint is $2y$ then its endpoint sources satisfy $x+z=2y-H<H$, so $y>H/2$ and at least one endpoint source is low. Both the midpoint and that endpoint are marked. If the midpoint is $2y+H$ then $x+z=2y+H\ge H$, so $y<H/2$ and at least one endpoint source is high. Again at least two sites are marked. This proves the formula by forcing all remaining outer endpoints. Equivalently deleting the unmarked site of a triple can be relevant only when its two marked sites survive.

For $Y$ and $H$ in the one-wrap lemma the first minimum is at least $\Delta-2(g-|Y|)$. The second lift can extend past $2n$, so that lower bound cannot simply be carried over. The exact first minimum still requires optimizing the free middle subset.

**Extension to short odd heights.** On $Y\subset[0,n)$ and $0<h\le n$ odd, including any clipping of the two physical rows, leave unmarked only row-zero sites with source $x<h/2$ and row-one sites with source $x\ge n-h/2$. Every midpoint is marked by $x+z=2y\pm h$. Two unmarked row-zero endpoints would give $x+z<h$, impossible for a row-one center. Two unmarked row-one endpoints would give $x+z\ge2n-h$, impossible for a row-zero center. Thus the same forced-endpoint formula holds with this enlarged marked set. In the short range it may leave nearly all physical sites marked, so this alone does not settle (259).

[Direct enumeration](../erdos142-binary-join/middle_matching.py) · [Results](../erdos142-binary-join/middle_matching.log) compare 2,564 physical minima with the two formulas for $Y\subset[0,H)$ through $H=12$.
