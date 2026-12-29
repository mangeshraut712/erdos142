### BJ. A direct upper bound by removing low-degree sites

The sharing calculation (272) is exact but can require many simultaneous choices. The following sufficient criterion for (259) uses only incidence counts, parity and a set of pairs. It also gives a restriction on the system of linear equations that a counterexample to the criterion must retain.

#### BJ.1 · Charge each discarded word once

Use the source $Y=Y_q$ and heights of BF.3, with $\epsilon=1$ and $D=k$ so that the strict target is $ms$. Fix any set $P$ of global pairs. Remove all supports it covers. On the remaining rows $(h,W)$ repeatedly remove a site belonging to fewer than $d$ current rows, together with those rows. Here $d$ is any positive integer. Write $V$ for the sites left when no such site remains. Each height label counts separately. Let $a_h$ count the rows at height $h$ lost in these successive removals, excluding rows already covered by $P$. Let $b_{h,i}$ count sites of parity $i$ in the surviving rows at $h$. Then
$$
 \boxed{\displaystyle
 U_s\le |P|+\sum_h\min\{s,\ a_h+\min(b_{h,0},b_{h,1})\}
 \le |P|+(|Y|-|V|)(d-1)+m\min(|V_0|,|V_1|).
 }                                                            \tag{279}
$$
Here $V_i$ denotes the sites of parity $i$ in $V$. The removal process only orders the rows for counting. It spends none of the common deletion allowance. Each discarded row can be paid for by the site at whose removal it disappeared, at its own height. Multiple payments at the same site and height can only reduce the true cost. Every surviving row contains both parities by BD.1, so paying for the less frequent parity among the active sites at that height suffices. Finally each removed site was charged fewer than $d$ rows. This proves both inequalities. The first bound can be improved by replacing $a_h$ by the number of distinct sites charged there.

In particular, for any $0<\alpha<1$ and
$$
 d=\left\lceil\frac{(1-\alpha)ms}{2g}\right\rceil,\qquad
 |P|\le\alpha ms,
$$
a strict upper bound in (259) follows if the surviving sites of either parity number at most $(1-\alpha)s/2$. Indeed $g(d-1)<(1-\alpha)ms/2$. Conversely, if $U_s=ms$, every such $P$ leaves more than $(1-\alpha)s/2$ sites of each parity.

There is also a stronger test with the budget of (243). Let $b=\lfloor\delta g/8\rfloor-|S_q|$. If the smaller parity in $V$ has at most $b$ sites, include all of them in the common deletion. The residual cost is then at most $|P|+g(d-1)<ms$. This is a test on a modified instance, as in (269). Under the B1 gap even this enlargement must fail, since the two-row cover lower bound remains at least $(7/8-o(1))\delta g$ and (268) still applies.

#### BJ.2 · A restriction on the surviving linear equations

The lower bound on the size of $V$ alone does not force many independent equations. We use the **total occurrence** bound of BI.3 to prove that almost all site variables must be determined by the others and the height parameters.

Choose one ordered mixed word for each surviving labelled support. For each consecutive triple in it take the row with coefficients $(1,-2,1)$ in the corresponding site columns. Let $M$ be the matrix of these rows over the reals. Every site has diagonal entry at least $d$ in $G=M^\top M$, since it occurs in at least $d$ words and in at least one triple per such word. With $K=\binom{k}{2}$,
$$
             \dim\ker M\le 12K|V|/d.                            \tag{280}
$$
For the proof assume $V$ is nonempty. Within one word a given pair contributes at most four in absolute value to an off-diagonal entry, since adjacent positions can occur together twice and positions at distance two only once. By BI.3 we have $|G_{xz}|\le4K$ for $x\ne z$. Also $\sum_{z\ne x}|G_{xz}|\le3G_{xx}$ by the triangle inequality applied to each row of $M$. Normalize by $D_0=\operatorname{diag}(G)$ and set $B=D_0^{-1/2}GD_0^{-1/2}$. This preserves nullity and gives unit diagonal. Every zero eigenvalue contributes one to $\operatorname{tr}((I-B)^2)$. Therefore
$$
 \dim\ker M\le\sum_{x\ne z}\frac{G_{xz}^2}{G_{xx}G_{zz}}
 \le\frac{4K}{d}\sum_x\frac{\sum_{z\ne x}|G_{xz}|}{G_{xx}}
 \le\frac{12K|V|}{d}.
$$
This proves (280) without a bound on maximum site degree.

Allow each height its own real parameter $t_h$. Consider all assignments of real values $f(x)$ on $V$ whose second differences in the chosen words equal $\pm t_h$, using the original signs. Their vector space has dimension at most
$$
                        m+12K|V|/d.                            \tag{281}
$$
Indeed the image under $M$ lies in the span of at most $m$ signed height columns. For $U_s=ms$ with the parameters of BJ.1 and fixed $\alpha$, (281) divided by $|V|$ is $o((\log N)^{-J})$ for every fixed $J>0$. We have $d\gg_k(1-\alpha)m\delta$, $|V|>(1-\alpha)s$, $g=n^{1-o(1)}$ by AH.3's digit construction and $m=\lceil\exp(L^\gamma)\rceil$ with $\gamma>1$.

**Limit of this test.** The true site coordinates with $t_h=h$ always solve these equations. A small dimension is compatible with such a solution. To prove (259) by (279) we still need a choice of $P$ or a modulus for which the surviving incidence system is sufficiently small. The rank estimate supplies a necessary restriction on a large surviving system, not a proof that it cannot exist.
