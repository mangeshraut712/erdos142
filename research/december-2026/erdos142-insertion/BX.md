### BX. Insertion obstructions for a genuine price optimizer

#### BX.1 · Two budgets for the same omissions

Use an optimizer $Y$ of $F_N(z)$ in BS.1 with $0<z<1/2$. Label its $p$ disjoint progressions by their site sets $E$. Write $d=r_k(N)-(|Y|-p)$. Fix any external sites $T\subseteq[N]\setminus Y$. Call every progression of $Y\cup T$ meeting $T$ a blocker. An omission chooses at most one site from each label, and none of the unlabelled sites. Say a blocker is hit if it contains an omitted site.

If $t$ omissions hit all blockers, then
$$
                        |T|\le\min(zt,d).                       \tag{357}
$$
Indeed deleting these sites and inserting $T$ leaves exactly $p-t$ progressions. At price $1-z$ per progression the score gain is $|T|-zt$, hence nonpositive. Completing the omissions to one per label leaves a free set of size $|Y|-p+|T|$, giving the second bound. More generally, if all remaining blockers can be hit by $a$ additional sites anywhere, including in $T$, the same proof gives $|T|\le a+\min(zt,d)$. Extra deletions cost at most one each in score and can only help freeness. For a single new site with fewer than $1/z$ blockers the omissions cannot succeed, since a minimal successful choice uses at most one omission per blocker.

#### BX.2 · A necessary incidence pattern

A **core** here means an inclusion-minimal family of blockers impossible to hit by omissions. The choice of one site per label is shared across the whole family. For each core $\mathcal F$ let $\mathcal L$ consist of the labels it touches. Every active label meets the blockers of the core in at least two distinct sites. More precisely no site of the label belongs to every blocker incident with that label. Otherwise satisfy the proper subfamily avoiding the label, then use that site on the label.

For every nonempty $\mathcal D\subseteq\mathcal L$ we have
$$
   |\{F\in\mathcal F:\exists E\in\mathcal D,\ F\cap E\ne\varnothing\}|
                 \ge |\mathcal D|+1.                            \tag{358}
$$
Suppose otherwise and take a minimal violating nonempty $\mathcal D$. Write $M$ for its neighboring blockers, so $|M|\le|\mathcal D|$. They can be matched into $\mathcal D$. Indeed if a nonempty $J\subseteq M$ has fewer than $|J|$ neighbors there, removing those neighbors leaves a nonempty proper subset of $\mathcal D$ touching at most $|M|-|J|$ blockers, contradicting minimality. Satisfy the proper subfamily outside $M$ first. It uses no label in $\mathcal D$. For each blocker of $M$ omit a site in its matched intersection. This contradicts impossibility. In particular $|\mathcal F|>|\mathcal L|$, also true for the singleton core touching no label. The incidence condition alone need not imply impossibility.

#### BX.3 · Counting the distinct external supports

For a fixed candidate pool $X\subseteq[N]\setminus Y$ form all cores using $T=X$. For each take its external support $X\cap\bigcup_{F\in\mathcal F}F$. Retain only distinct inclusion-minimal supports, forming a family $\mathcal H$. A subset of $X$ avoids containing any member of $\mathcal H$ exactly when omissions can hit all its blockers. Indeed its blocker list consists precisely of blockers whose external parts it contains, and any infeasible finite list has a minimal infeasible sublist. Thus the independence number is at most $d$. Even a hitting set for all cores on the full physical sites, allowing old sites, costs at least $|X|-d$ sites. After discarding blockers hit by such a set the remaining list is feasible, so use the extra-deletion form of (357).

Write $X'$ for the sites of $X$ outside all singleton supports and let $u=|X'|$. For $0\le\theta\le1$,
$$
 \sum_{H\in\mathcal H,\ |H|\ge2}\theta^{|H|}
                       \ge \theta u-d .                         \tag{359}
$$
Choose each site of $X'$ independently with probability $\theta$. Delete one site per contained support, allowing repeated payments. The remainder is independent. Taking expectations gives (359), since all nonsingleton minimal supports lie in $X'$. If $u>0$ and $d=0$, the independence bound already gives a contradiction. For $u\ge2d>0$ take $\theta=2d/u$. There must then be at least $u^2/(4d)$ distinct nonsingleton supports. If all have size at least $j\ge2$, the bound improves to $d(u/(2d))^j$.

#### BX.4 · Which obstructions must use a mixed progression?

In BU.3 take $X$ in physical coordinates to be the new even sites of the proposed maximum. It is free. The old labels here include the crossing edges before any payments. Under BS near equality, $|X|=s+d_0\ge(1/2-o(1))G$ and $d=o(G)$. Thus either $u=o(G)$ or along a subsequence with $u\gg G$ the number of distinct nonsingleton supports divided by $u$ tends to infinity. Recounting many cores on one external pair cannot supply that growth.

If $s=0$, every core uses a mixed blocker. In fact $K=A\cap Y_0$ in source coordinates has size $|Y_0|-p_0$ and is free, so its complement in $Y_0$ consists of exactly one omission per internal even label. These omissions hit all ordinary even blockers simultaneously since the new row is $A$. No ordinary odd blocker meets $X$.

For general $s$ complete $K$ to $C$ as in BV.1. The $s$ sites of $W=C\setminus K$ hit every core consisting only of ordinary blockers, in the sense of meeting its union. Otherwise the omissions defining $C$ would hit all its blockers because $K\cup X$ in common coordinates is free. Consequently **any physical hitting set for the unions of cores containing a mixed blocker has size at least**
$$
                          |X|-d-s=d_0-d.                        \tag{360}
$$
This follows by adjoining $W$ and applying BX.3. It requires no small-overlap assumption. The cores here use the original label incidences and do not require choosing a matching or projection. Hitting all mixed blockers is sufficient but may overpay. A cheap hitting set for these mixed cores would rule out this branch. No such uniform upper bound is proved, and the larger-loss branch of BS and (259) remain unresolved.
