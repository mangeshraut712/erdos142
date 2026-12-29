### BW. Leaving one site of each mixed progression unmatched

The directed paths in BV start at the sites left unmatched by one fixed matching. Allowing the matching to change gives a linear bound for disjoint terminal progressions. We can leave any one eligible site per selected progression unmatched simultaneously. For triples and four terms this also gives the original packing demand on **all** heights of BF.3 with the same avoidance property. Here the BF choice of modulus still uses its density hypothesis.

#### BW.1 · A discounted deletion cost

Use physical target coordinates. Let $A$ be a maximum free subset of the even sites of $[N]$, and $B$ a free subset of the odd sites. Choose any even set $C$ with $C\cup B$ free, and put
$$
 K=A\cap C,\quad X=A\setminus C,\quad W=C\setminus A,\qquad
 \Delta=|A|+|B|-r_k(N).
$$
Project each progression of $A\cup B\cup C$ meeting $W$ to a pair in $X\times W$ on that progression. Such an $X$ site exists by freeness of $C\cup B$. Call the resulting graph $H$. The ordinary even progressions already give a matching saturating $W$ by BV.1. The remaining progressions are exactly the mixed progressions of $A\cup B$, called terminals here. Each has at least one site in $X$.

For $Z\subseteq X$ let $\nu(X\setminus Z,W)$ denote the matching number on the indicated sides of $H$, and define
$$
 \rho(Z)=|Z|+\nu(X\setminus Z,W)-|W|
        =\min_{U\subseteq W}\{|Z\cup N_H(U)|-|U|\}.             \tag{351}
$$
The second formula follows by the bipartite cover theorem in BD.1. If $U$ is the set of uncovered $W$ vertices, the cover must take their remaining neighbors and can do so with no other vertices on the opposite side.

For any $P\subseteq K\cup B$, if $Z\cup P$ hits every terminal, then
$$
                         \Delta\le |P|+\rho(Z).                 \tag{352}
$$
Indeed remove $P$, $Z$ and a minimum vertex cover on the remaining graph. All progressions are broken, and the remaining size is $|A|+|B|-|P|-\rho(Z)$. In particular this test allows a set of removed $X$ sites to cost strictly less than its cardinality. The discount comes from inserting old $W$ sites.

The function $\rho$ is nondecreasing, vanishes at the empty set and increases by at most one per added site. It is submodular. To see this take minimizers $U,V$ for $Z,Z'$ in (351). The union of $Z\cup N_H(U)$ and $Z'\cup N_H(V)$ equals $(Z\cup Z')\cup N_H(U\cup V)$, and their intersection contains $(Z\cap Z')\cup N_H(U\cap V)$. Subtract $|U|+|V|$ and use (351). Hence for
$$
 \operatorname{cl}(Z)=\{x\in X:\rho(Z\cup\{x\})=\rho(Z)\}
$$
we have $\rho(\operatorname{cl}(Z))=\rho(Z)$, by adding its elements successively and using decreasing marginal gains. By (351), $\rho(T)=|T|$ exactly when a matching saturating $W$ can avoid $T$.

#### BW.2 · A greedy packing with arbitrary representatives

Start with no terminals selected and let $Z$ be the union of their $X$ sites. Add any terminal disjoint from the previously selected physical sites whose $X$ sites all lie outside $\operatorname{cl}(Z)$. Update $Z$ and continue to maximality. If $b$ terminals are chosen then
$$
                          kb\ge\Delta .                         \tag{353}
$$
Indeed at termination the selected sites outside $X$ together with $\operatorname{cl}(Z)$ cover all terminals. Equation (352) bounds their cost by at most $kb$. Moreover **every** choice of one $X$ site per selected terminal can be avoided by a matching saturating $W$. In selection order each chosen representative increases $\rho$ on the preceding representatives by one, since it increases $\rho$ even on the entire preceding union. Use (351). The matching may depend on the representatives.

For BV, in target coordinates, $\Delta=d_0-d$. Thus BS near equality forces at least $(1-o(1))G/(2k)$ disjoint terminal progressions with this property. For any specified representatives, choose the new matching and pin the corresponding representative of each selected terminal. These give length-zero witnesses for that matching. This statement does not upgrade (350) for a previously fixed matching. The projection graph here includes mixed pairs meeting $W$, and those can be used in the rematching.

For a version with shared source coordinates, group physical sites into classes of size at most two. Forbid specified classes $S$, and require a newly chosen terminal to use no class used by earlier choices. At termination pay for the forbidden and used classes, using closure on their $X$ sites. The same proof gives
$$
                   2|S|+2kb\ge\Delta .                         \tag{354}
$$
The representative conclusion is unchanged. This includes classes consisting of the two images of one source site. No count of multiplicities within one terminal is needed in (354).

#### BW.3 · Simultaneous demand on a prescribed family

Here is a finite selection lemma. Suppose each of $m$ heights has a list of $b$ site-disjoint supports of size at most $k$. Each pair of sites appears at at most $D$ heights. Put
$$
             d=\binom{k}{2}(D-1),\qquad D\ge1.
$$
Use integer $D$. One can replace $d$ throughout by any nonnegative integer upper bound on the degree in the graph below. For $0<\epsilon<1$, if
$$
          m(d+1)^2\exp\left(-\frac{2\epsilon^2 b}{(d+1)^4}\right)<1,
                                                                    \tag{355}
$$
one can retain at least $(1-\epsilon)b/(d+1)$ members of **every list** without repeating any pair anywhere.

Join members sharing a pair. The maximum degree is at most $d$ by disjointness within a list. Give each member an independent uniform priority in $(0,1)$ and keep local minima in closed neighborhoods. These are independent in the graph and each survives with probability at least $1/(d+1)$. For a fixed list color its members so that intersecting closed neighborhoods have different colors. At most $r=(d+1)^2$ colors suffice by greedy coloring, since all conflicting members are at distance at most two. Within each color the indicators are independent. For a nonempty color of size $l$, the probability its count falls below its expectation by at least $t$ is at most $\exp(-2t^2/l)$. Indeed the centered log moment generating function of a Bernoulli variable has value and derivative zero at zero and second derivative at most $1/4$, so exponential Markov with parameter $4t/l$ proves this bound for the lower tail.

Take $t=\epsilon\sqrt{bl}/((d+1)\sqrt r)$ for each nonempty color. Cauchy–Schwarz bounds the sum of these allowances by $\epsilon b/(d+1)$. The union bound over all lists and colors gives failure probability at most $mr\exp(-2\epsilon^2 b/((d+1)^2 r))$. This proves (355).

#### BW.4 · Application to the original pair demand for triples

In BF.3 let the maximum free source be $A_0$ of size $g$. Use $A=2A_0$ and $B=(2A_0+h)\cap[N]$ separately for each $h\in H_q$. One may choose **any** compatible $C$ and projection graph as above at each height. They can be different across heights. For example one may extend the empty even set greedily while preserving freeness with $B$. All choices are fixed before choosing the lists. With $\delta$ the halving loss lower bound in BF, clipping costs $o(\delta g)$, so $\Delta\ge(2-o(1))\delta g$ uniformly. Group the two images of each source into one class. Exclude the common deletion $S_q$ of (267), which is $o(\delta g)$. By (354) each height has at least $(1-o(1))\delta g/k$ source-disjoint terminals with the representative property. Their source entries are distinct by BF.2. Use equal list lengths by discarding extras.

The multiplicity bound is $D=k$ by (266), and $\log m=o(\delta g)$ by the digit estimate and BF.3. Therefore (355) holds for some $\epsilon=o(1)$ and gives at every height
$$
       (1-o(1))\frac{\delta g}{k(1+\binom{k}{2}(k-1))}           \tag{356}
$$
words per height, site-disjoint within each height and with no pair repeated anywhere. Every retained sublist inherits the representative property. For $k=3$ the denominator is $21$, strictly less than $48$. Thus all $m$ heights support the original demand $s=\lceil\delta g/48\rceil$ simultaneously. Even enlarging the common deletion to $\delta g/8$ before selection leaves $(7/8-o(1))\delta g/21$ words per height, still enough. The first selection is on the remaining terminals, while (352) uses the full graph and charges the excluded sites. This avoids assuming the filtered source is itself maximum.

This proves a necessary packing condition on the full BF family, under its density and gap hypotheses. In particular for triples it suffices to prove that for some choice of compatible sets and projections this strengthened simultaneous packing is impossible. For larger $k$ the constant in (356) need not reach the original demand. Neither a uniform obstruction to these packings nor the combined upper bound (259) is established.

#### BW.5 · Four terms and the parity of an extension

For $k=4$ the graph in BW.3 on the BF lists has maximum degree at most **11**, improving the generic 18. Consequently even with a common deletion of size $\delta g/8$ all the heights in BF.3 admit the original demand $\lceil\delta g/64\rceil$ simultaneously, with the representative property.

**Proof.** Fix one word with sites $a_0,a_1,a_2,a_3$ in order. For every integer index $i$ write $a_i$ for the unique remaining site in the corresponding residue of the extended modular progression, when present. This is well defined by BF injectivity. The height is odd, so positions two apart in any mixed word have opposite source parity. In particular the four sites split two and two by parity.

For each of the six pairs orient any other witnessing word from the first site of the pair to the second. At distance two there is at most one possible height by (275), and it requires opposite parity. This gives at most four incidences over the six pairs, including the original word at its two distance-two pairs. At distance three there is likewise at most one height per pair, giving six incidences including one original. At distance one there are two slots per pair, a preceding or a following extension to a triple. The modular step is determined by the oriented pair, so each slot determines at most one height by the absolute second difference. The original word occupies four slots across its three adjacent pairs, including both slots at its central pair. At another height each occupied slot accounts for at most one neighbor using that pair by disjointness within the height. So far the degree bound is $(4-2)+(6-1)+(12-4)=15$.

We can save four more slots in this count. Consider the following two possible right extensions.

* The pair $a_2,a_3$ occurs at distance one at another height and extends to the right. It cannot extend left as well, because the preceding site would be $a_1$, giving the original height. It therefore starts a word $a_2,a_3,a_4,a_5$. In particular $a_4$ has parity opposite to $a_2$, hence equal to $a_0$.
* The pair $a_0,a_2$ occurs at distance one and extends to the right. Its following site must be $a_4$, since the modular step is twice the original one. This requires $a_4$ opposite in parity to $a_0$.

Count at least two savings on the right. If the outside extension of $a_2,a_3$ occurs, it forbids both right extensions of $a_0,a_2$ and $a_1,a_3$, since also $a_5$ has the parity of $a_1$. If it is absent, that is one saving. For the second, consider the right slot of $a_0,a_2$. If absent it saves one. If used by a word also occupying its left slot, count that neighbor only on the left and save the right slot. Otherwise the word is $a_0,a_2,a_4,a_6$. Then $a_6$ has the parity of $a_0$, forbidding the right extension of $a_0,a_3$.

Reversal gives at least two left savings, counting a double-slot neighbor for $a_1,a_3$ only on the right in that argument. These conventions are compatible since the two distance-two pairs are different. The charged left and right slots are disjoint, so the degree is at most $15-4=11$. The proof only uses uniqueness over the extended residues, even if some farther residues coincide.

By (354) we have $b\ge(7/8-o(1))\delta g/4$ after the stated common deletion. With $d=11$, (355) retains $(1-o(1))b/12$ per height. Since $(7/8)/(4\cdot12)=7/384>1/64$, there is strict slack for rounding. This still requires the BF density and rank gap hypotheses.

#### BW.6 · Consequence for the combined cost

For $k=3,4$ retain exactly $s$ words per height. On any subset $J$ of the heights a global pair can pay for at most one retained word, and a local site can pay for at most one retained word at its height. Hence $B(J)\ge s|J|$. Paying the cap elsewhere gives $U_s=ms$ by (260), using the empty $J$ for the reverse bound. This recovers the conditional equality of BF.4 by exhibiting a packing on the full family. What is new is the simultaneous choice of the words and the freedom to specify representatives after the selection. A proof of (259) still needs an upper bound independent of the assumed gap.
