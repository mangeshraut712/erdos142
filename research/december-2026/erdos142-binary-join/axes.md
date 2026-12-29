### Prescribed odd lists and both pure directions in the same lift

Assume A1 failure and use the two-sided rank maximum with $b=1$. Write $L=\log\log n$, $g=r_k(n)$, $\delta=1-2^{-\sigma}\asymp1/L$. As in the composite expansion below take $g/n\ll\exp(-L^c)$ and $0<\beta<\min(c,1)$. Take any prime $r\asymp\exp(L^\beta)$, $P=2r$ and $T=P^{22}$. There is one source $Y$ missing $o(g/L)$ sites of the maximum and a family of $\gg T/\log T$ base heights $h$ with the following simultaneous selections.

* For every base height the entire list $h,3h,\ldots,(2r-1)h$ supports source-disjoint rounds within each listed height, each of size at least
$$
 (1-o(1))\frac{\delta g}{k(1+\binom{k}{2}(k-1))}.
$$
In particular for triples this exceeds $\lceil\delta g/48\rceil$. Here $\delta$ denotes the guaranteed gap of this rank selection.
* In the same lift, each of the two parity rows also supports $\gg rg\sigma\log r$ progressions. All chosen progressions at a base height are physically disjoint, including between the two kinds of selections. No unordered source pair repeats anywhere across all lists and both kinds of selections.

**Offsets.** Use the common deletion in the composite proof below with this $P,T$, so $h=q_0t$ for primes $T/16<t\le T$. For $0\le i<r$ put
$$
 B=4r^4,\quad F_i=\sum_{j=1}^4 i^j B^{j-1},\quad
 b_i=i+16rP F_i,\quad b_{i+r}=b_i+r(2i+1).
$$
These offsets are congruent to their indices modulo $P$ and are below $P^{21}$ for large $r$. In $\{Px+h b_i\}$, labels $i,i+r$ form one residue group modulo $r$. Subtracting $hb_i$ and dividing by $r$ gives exactly $2Y,2Y+(2i+1)h$. Both fit in $[0,2n)$ by the common trim. All listed heights are distinct even across lists by uniqueness of the prime factor above $2r$ after division by $q_0$.

For three consecutive nonconstant progression labels $x,y,z$ modulo $P$, set $l=(b_x-2b_y+b_z)/P$. If the labels are constant modulo $r$ they alternate, yielding $|l|=2(x\bmod r)+1$. Otherwise $l$ is $16r$ times the second difference of the $F$ values plus an integer of absolute value below $8r$: the offsets left after subtracting the $F$ term lie in $[0,2r^2)$. Nearest-integer division recovers the $F$ difference. By the four-power proof below it is nonzero and determines the reduced middle label and unordered reduced endpoints. In this case $|l|>P$. Thus $0<|l|<P^{20}$ for large $r$ and at most 16 ordered label triples give a specified $l$, allowing both directions and either lift of each reduced label. The first two labels determine the rest. As in the composite proof, interpolation modulo $q_0$ and recovery of $t$ now bound physical progression multiplicity of a source pair by $16k(k-1)$ across all lifts. All source words have distinct sites.

**First reserve the odd lists.** At a listed height deleting a source cover from both rows gives a free subset of length $2n$, so the cover costs at least $|Y|-r_k(2n)/2\ge(1-o(1))\delta g$. Take a local disjoint matching truncated to $(1-o(1))\delta g/k$ words by maximality. Across these lists a pair occurs at at most $k$ heights by BF.2: orient it in increasing slot order with a fixed first site, use its index distance to recover the modular step, and read the height from an adjacent triple within the segment if the distance is at least two. At distance one use either one-step extension. Thus the conflict graph has degree at most $\binom{k}{2}(k-1)$. Independent local priority minima give the first displayed counts simultaneously by the bounded variance argument below (use relative error $1/L$). Distinct groups at a base height are physically disjoint.

**Then reserve parity rows.** Within each base lift remove the physical sites just used, at most $O(r\delta g)$ sites. Also forbid every progression using any source pair already reserved anywhere. Across all base lifts this forbids at most $O_k(r\delta g)$ progressions per base height **on average**, by the bounded multiplicity above. Discard base heights with more than $r\delta g\sqrt{\log r}$ forbidden progressions, an $o(1)$ fraction. In each retained parity row delete a site per forbidden progression. Before deletions each row has $r|Y|$ sites in an ambient progression of length $rn$. Its rank deficit is at least
$$
 r|Y|-g r^{1-\sigma}\ge(1-o(1))rg\sigma\log r.
$$
The two removals cost $o(rg\sigma\log r)$ even if all are charged to one row. Maximal physical matchings and then independent local priority minima for shared pairs give the claimed parity counts. Such a progression has step even and not divisible by $r$, whereas the first selections have step divisible by $r$ and odd. Thus both directions are pure.

[Offset check](../erdos142-binary-join/twoaxes.py) · [Output](../erdos142-binary-join/twoaxes.log) enumerates all nonconstant modular triples for ten primes. This imposes a simultaneous constraint on a rank obstruction. It does not retain the original score hypothesis at the selected length or rule out the two selections.
