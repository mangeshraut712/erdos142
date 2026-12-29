### A sharp factor three for the fractional cap test on triples

Consider the labelled supports of (579), merging duplicate rows. Write $\tau_h$ for the local site cover number, $k$ for an upper bound on support size and $B$ for the largest number of labelled supports containing any given pair. For nonempty supports and $D=\max(k,B)$ the fractional combined cost satisfies
$$
 U_s^{\rm frac}\ge\sum_h\min(s,\tau_h/D).
$$
The same holds for integral cost. At odd heights on the injective BF triple list, $D=3$ suffices. Thus **$3s$ local cover suffices even for fractional saturation**, replacing the earlier sufficient $9s$.

**Constructive proof.** At each height take a maximal family of distinct supports with every site used at most $k$ times. Let $S$ be the sites used exactly $k$ times. All unselected supports meet $S$. At least $|S|$ selected supports meet $S$, by counting the $k|S|$ incidences there. Hence $S$ plus one point of each selected support missing $S$ is a cover of size at most the number selected. There are at least $\tau_h$ selections. Give each weight $1/D$, reducing weights if necessary to cap the total at $s$ per height. Each local site has load at most $k/D$ and each global pair at most $B/D$. Multiplying (579) by these weights and summing proves the claim. For triples a pair has three choices of role, each fixing the remaining residue and therefore the site and height by odd-modulus injectivity.

**Direct rounding check.** At a height with $c_h<1$, divide the site and pair prices by $1-c_h$ and call them $x'_u,p'_e$. Select sites with $x'_u$ at least a common uniform threshold in $[0,1/k]$. A row $W$ remains uncovered with probability
$$
 (1-k\max_{u\in W}x'_u)_+\le\sum_{e\subset W,\ |e|=2}p'_e.
$$
Adding one site for every uncovered row and taking expectations gives $(1-c_h)\tau_h\le k\sum_u x_{hu}+\sum_W\sum_{e\subset W}p_e$, where the inner sum is over pairs. Divide by $D$, add $sc_h$, and sum over heights. Heights with $c_h\ge1$ already pay at least $s$.

**Sharpness for arbitrary sources.** Take $A=\{0,1,13,42,59\}$, $q=11$ and heights $11,33,55$. This triple-free set is injective modulo $q$. At these heights the respective unique supports are $\{0,1,13\},\{0,13,59\},\{0,13,42\}$. All contain $\{0,13\}$. With $s=1$ the combined cost is exactly one while the sum of local cover numbers is three. This shows sharpness of the displayed lower bound, without asserting optimality of the source. [Check](../erdos142-binary-join/cap_degree.py) and [output](../erdos142-binary-join/cap_degree.log) also test the greedy bound on all 1,024 triple families on five sites.

**Implications.** Use $c=3$ for both costs in the fixed-pivot argument below. At $s=\lceil\delta g/48\rceil$ the resulting half-list fractional saturation loses at most $(1/16+o(1))\delta g$ sites. The fixed-coverage iteration pays less than $3s$ per move for both costs. For general $k$ on the separated list where CG.1 applies, $D=\binom{k}{2}$ suffices. In the notation of (258), local covers at least $(3/4-o(1))\delta g$ therefore force fractional saturation whenever $\binom{k}{2}<12k$, i.e. $3\le k\le24$, assuming the stated residual cover bounds at all heights being used. This is a lower bound under B1 failure. It supplies no contrary upper bound in (259).
