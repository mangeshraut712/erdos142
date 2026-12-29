### A third of the full odd list at the original near-maximum loss

For triples use BF.3 with $\zeta=2$ and a good odd prime $q$ as in the common carry construction. Write $L=\log\log(2n)$, $g=r_3(n)$ and take any positive integer $s=o(g)$. For every sufficiently large $n$ there is a triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-9s-o(g/L)
$$
for which **at least $(1/3-o(1))m$ heights** on the same list $q,3q,\ldots,(2m-1)q$ simultaneously have full combined cost on that sublist, both fractional and integral. For the integral assertion alone replace $9s$ by $3s$. This improves the earlier $\sqrt m/500$ conclusion. It does not specify the sublist.

**Preparation.** Put $T=2mq$ and trim a maximum to $[2T,n-2T)$ after residue cleanup as in the earlier saturation argument, losing $o(g/L)$ sites. Denote the result by $A$. Write $I=\{1,3,\ldots,2m-1\}$. Call $l\in I$ expensive if the minimum site cover of all source triples of absolute defect $lq$ on $A$ is at least $9s$ (respectively $3s$). Write $e$ for their number. The set $A$ works on these $e$ heights. Indeed every support is realized in the doubled lift by alternating labels, and a paid pair can occur at at most three heights by residue injectivity and the three choices of role. Replacing a pair by one endpoint at each such height costs at most three times its price. A fractional site cover rounds at threshold one third, losing at most another factor three. Thus after normalizing by the unpaid cap fraction at each height the site-cover bounds force total cost at least the sum of the caps, attained by buying the caps. The argument also applies to the image below.

**One pivot.** If $e<m/3$, choose any nonexpensive $j$ and delete its cover, leaving $E$. For every nonexpensive $l$ the site cover number of absolute defect $2lq$ on $E$ is at least
$$
 |E|-9s-r_3(n+lq)/2\ge (1/2-o(1))g.
$$
Indeed remove also the $lq$ and $2lq$ covers. The remainder and its translate by $lq$ are disjoint by residue injectivity, and their union is free since every mixed triple requires one of those defects. Subdivision bounds $r_3(n+lq)$ by $g+r_3(T)=g+o(g)$. Thus a maximal disjoint matching at $2lq$ has at least $(1/6-o(1))g$ triples. Retain a common sign on at least $g/13$ of them.

**Counting outputs.** Each target $a\in I$ has a unique positive odd input $l\in I$ with
$$
 a\in\{|2l-j|,2l+j\}.
$$
Indeed exactly one of $(a+j)/2,|a-j|/2$ is odd, and it lies in $I$. Each input serves at most two targets. Consequently at least $m-2e$ targets have nonexpensive input.

**Simultaneous transfer.** Take the common modulus map
$$
 r_x=\{vx/q+c\},\qquad f(x)=x+jq(c-r_x)
$$
with $v$ uniform modulo $q$ except $j^{-1}$ and $c$ uniform on the circle. The image is integral, stays in the trimmed allowance, and has distinct residues since $1-jv$ is a unit. An exact image triple would require original defect divisible by $q$ and hence carry in $\{-1,0,1\}$, impossible by freeness and deletion at $jq$. For each target counted above one prescribed sign of carry turns the retained matching's signed defect into absolute defect $aq$. The common carry bound below applies because the phase denominator is $q$, even if $j$ does not divide $2l$.

Take $u=\max(L^{-2},200s/g)=o(1)$. The probability that fewer than $u$ times the matching size transfer is at most $200u$. Each success gives more than $9s$ disjoint witnesses. By expectation a single map loses at most $200um=o(m)$ targets. Taking the better of the original and transformed sources gives at least $\max(e,m-2e-o(m))\ge m/3-o(m)$ heights, as claimed.

**Limit.** The result concerns the capped cost on a sublist. The pivot cover may cost order $s$, and the image need not be a genuine optimizer. The assertion therefore cannot be substituted for an upper bound in (259).

The [finite check](../erdos142-binary-join/whole_list.py) verifies the inverse index formula and counting bound for 98,305 pivot and subset cases through $m=13$. It does not test the asymptotic transfer estimate. See [output](../erdos142-binary-join/whole_list.log).
