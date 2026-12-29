### CN. Counting the compulsory centers in the phase construction

We optimize the payments in (440) separately at each phase. The exceptional words have an ordinary progression of length $k-1$ as a prefix or suffix. This section assumes $k\ge4$.

#### CN.1 · An exact matching test

For a lifted progression write a bit 0 for gap $d$ and 1 for gap $d+h$ in (437). At every change, the center copy is the **new** bit, since a rise has second difference $h$ and a fall has second difference $-h$. Changes alternate in direction. Let $P$ contain the signed sites (site and copy number) forced by words with only one change. Drop every word with a change in $P$. For each remaining word choose one rising center and one falling center, joining their signed sites in a bipartite graph $G_\pi$. The least number of copies to delete if we pay only at changes is
$$
              C(u,c)=|P|+\min_\pi\nu(G_\pi).                  \tag{441}
$$
Every graph cover suffices. Conversely a minimum payment includes all of $P$ and hits a change on each remaining word. Choose that change and any opposite change on the word. The payment outside $P$ covers the graph, proving equality by BD.1. This may overestimate unrestricted deletion. Before clipping, $2|A|-r_k(N)\le b(c)+C(u,c)$ with the clipping convention in CM.

#### CN.2 · The exceptional words and their exact area

Write $l=k-2$. A bit string with one change must have its shorter run of length one. Otherwise it contains both 00 and 11, contradicting the block count of CM.1 for length two. Thus there are four possibilities, each with one exceptional end gap. The longer run gives a genuine $(k-1)$-term progression in the source if its step is nonzero. In a lift this step cannot be zero since at least three occurrences of the same site would be required.

For the pattern of $l$ zeros followed by 1, the initial offset must satisfy
$$
          \max(0,2h-(l+1)t)\le s_0<2h-lt .
$$
Thus the number of choices for the integer $s_0$ is $f_l(t)=\max(0,\min(t,2h-lt))$. For 1 followed by $l$ zeros the initial offset lies between $2h-t$ inclusive and $\min(2h,4h-(l+1)t)$ exclusive, giving the same count. Complementing the bits replaces $t$ by $2h-t$ and every offset $s_j$ by $2h-1-s_j$. In particular all four patterns have the same total count
$$
 M_l(h)=\sum_{t=1}^{2h-1} f_l(t)
 =\frac{2h^2}{l(l+1)}
  +\frac{r_l(l-r_l)}{2l}
  -\frac{r_{l+1}(l+1-r_{l+1})}{2(l+1)},                       \tag{442}
$$
where $r_j$ is the remainder of $2h$ modulo $j$. Indeed $f_l(t)=(2h-lt)_+-(2h-(l+1)t)_+$ for positive $t$. Summing each arithmetic series gives $(2h)^2/(2j)-h+r_j(j-r_j)/(2j)$. In particular the correction to the leading term can be positive, and is at most $l/8$.

#### CN.3 · A bound over all units without a primality requirement on the source length

Take $h$ an odd prime. Let $B_h$ count ordered source words with the four patterns above, gaps $d,d+h$ and $h\nmid d$. The count may include words failing the positive-step test. For each such word and each fixed $t$, the congruence in (437) determines at most one unit $u$, and each offset then determines one phase. Words with $h\mid d$ require $t=h$, for which the bits alternate and there are at least two changes. Consequently under uniform units and phases,
$$
 \mathbb E |P|\le \frac{M_l(h)B_h}{h(h-1)}
 \le \left(\frac{2h}{l(l+1)(h-1)}+\frac{l}{8h(h-1)}\right)B_h. \tag{443}
$$
One can bound $B_h$ directly from the ordinary progressions of $A$. For each ordered $(k-1)$-term progression of nonzero step $a$, test extending at either end with step $a+h$ or $a-h$ instead of $a$. Count only occupied extensions. This enumerates the four patterns, with the divisibility restriction imposed separately. The unperturbed extension is necessarily absent by freeness.

There is also a bound independent of $B_h$. Put $w=\lfloor(2h-1)/l\rfloor$. For a long zero run we need $t\le w$. The center at a rise has offset at least $2h-t$, and at a fall it has offset below $t$. The complementary patterns obey the same extreme-offset restriction by reflection. Therefore for every fixed unit,
$$
              \mathbb E_c |P|\le 2w|A|/h.                     \tag{444}
$$
Indeed each copy visits its half of the offset interval exactly once as the phase varies. This bound is generally too large at fixed $k$ and vanishing halving loss.

For a trimmed B1 maximum as in CM at an odd prime height in (234), write $G=2|A|-r_k(N)$. Equations (441)–(444) force
$$
 \mathbb E_{u,c}\min_\pi\nu(G_\pi)\ge
 G-\min\left(\frac{M_l(h)B_h}{h(h-1)},\frac{2w|A|}{h}\right).  \tag{445}
$$
In particular if the occupied exceptional extensions number $o(\delta g)$, the matching term must have mean at least $(2-o(1))\delta g$. This is a conditional obstruction. Neither a sufficiently small extension count nor the matching upper bound needed together with it has been proved uniformly. These payments concern the changed lift of CM, not the original words in (259).

The finite check enumerates offsets and increments for odd $h$ through 31 and lengths four through fifteen. It verifies the change signs, the extreme bands and all four pattern counts. It counts abstract offset sequences, with no assumption that they come from genuine maxima.

### DJ. Two directions of insertion

Use DB.2–3 with $4\le r\le k$, allowing four now. Let $T$ consist of positive multiples of $q$ below $n$. For $0<t\le1$ set
$$
 L=\sum_{h\in T}(l_h+r_h-2b/t),\quad C=1+t^{r-2},
 \quad F=4t\,1_{r=4}.
$$
If $C>F$, then without prepayments
$$
 U_s\le s(m-|J|)+
 \left\lfloor\frac{C B_r-L}{(C-F)(k-r+1)}\right\rfloor. \tag{529}
$$

At each $h$ start with the full lower row and insert each fitting upper site independently with probability $t$ into $[0,n)$. Reverse roles in $[h,h+n)$. Delete one site per present mixed physical $r$-window of a full ordinary $k$-word. Every completed word contains one by extending a change. The remaining size is at most $g$ in either test. Summing expectations and dividing by $t$ shows that $L$ is at most the sum over mixed windows of
$t^{j-1}+t^{r-j-1}\le C$, where $j$ counts upper letters. Clipping can only reduce the probabilities.

Select the chain witnesses in DB.2 for doubled words on $J$. Each payment uses $k-r+1$ distinct modular windows, all distinct across payments by that chain argument and uniqueness of alternating displacement (absolute second difference fixes height). For $r\ge5$ these windows contribute zero to the ordinary sum by (505), and each other modular window contributes at most $C$.

For $r=4$ orient each source window once. Two different representations in (505) require nonzero slope, hence four distinct binary pairs. Both strings are balanced. There are at most two ordinary representations since the magnitude of the first source second difference must be the displacement or twice it (a balanced string has no constant initial triple). At fixed displacement the string is unique by (505). Thus repeated windows contribute at most $4t$, as do windows shared with the doubled witnesses. Subtracting $C-F$ per witness window proves (529).

For $r\ge5$ this strengthens (507) to $W_r\ge L/C$. If $b=o(g)$ and $n/q\to\infty$, take $t\to0$ with $b/t=o(g)$. The floor sum in DB.3 gives $L\ge(1-o(1))gn/q$, doubling the leading lower bound. Even for four sites almost this many modular windows are required before charging doubled witnesses. An upper bound on $B_r$ close enough for (259) remains missing.

[Check](check.py) · [Output](checks.log). Binary directions through ten and the $b=0$ limiting count on small injective maxima.

In particular at $b=0$ let $t\downarrow0$. Only singleton changes contribute, each with weight one. Thus at least $\sum_h(l_h+r_h)$ distinct modular windows are unavailable to the doubled lift. If $n>q$ and a translate fits at even one site, the DI family consisting solely of alternating arms cannot be a maximum for $k\ge4$. This conclusion uses the absence of all other modular words, not merely their absence at selected heights.
