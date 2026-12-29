### Independent translations evade the residue test but force a quotient constraint

**Translation test.** Let $G\subset[0,W)$ be the pruned three-box example below. For $Y$ maximum triple-free in $[0,\lfloor N/(4W)\rfloor)$ take
$$
 Z=\bigcup_{y\in Y}(4Wy+u_y+G),\qquad 0\le u_y<W.
$$
Every choice of integer shifts is triple-free since the low discrepancy has magnitude strictly below $4W$. All the designated defect incidences persist and subdivision gives $|Z|\ge r_3(N)|G|/(8W)$, still within the same subpower of log factor.

There are choices satisfying simultaneously for every $1\le q\le W$ and residue $b$
$$
 |Z\cap(b+q\mathbb Z)|\le 3|Z|/q.
$$
Indeed take independent uniform shifts. The fraction in each copy has expectation at most $2/q$ and variance at most one. By Chebyshev and a union bound the failure probability is at most $W^4/|Y|=o(1)$ since $W$ is polylogarithmic and one may use all ternary numbers with digits zero and one, triple-free by digit separation, of size at least $\lfloor N/(4W)\rfloor^{\log_3 2}/2$. Thus the fixed residue exclusion below holds even more strongly for some examples. It cannot alone exclude the defect pattern.

**Weighted quotient bound.** Now take any exact rank or score winner $A$ for fixed $k\ge3$ in $[0,N)$, and partition into consecutive blocks of length $b\le N$ starting at zero with a possible short last block. Select any $U\subset A$ and put $m_i=|U\cap[ib,(i+1)b)|$, $M=|U|>0$, $g=\max_i m_i$, $R=r_3(\lfloor b/2\rfloor)$ for $b\ge2$. Write $V$ for the winning value at length $N$ and $v$ for the price, taking $v=1$ for rank (one deletion per progression proves $C_1=r_k$). If $MR\ge4gV$, then
$$
 \sum_{i_1<\cdots<i_k\ \mathrm{in\ AP}}\prod_{j=1}^k m_{i_j}
 \ge \frac{vM}{2}\left(\frac{MR}{4V}\right)^{k-1}.
$$
The left counts choices in different blocks, without requiring a progression of the sites themselves.

Indeed $C_v(\lceil N/b\rceil)\le 2V/R$ by the residue product and subdivision used below. Sample block indices independently with probabilities $p m_i/g$, where $p=4gV/(MR)\le1$. Expected size equals $4V/R$, so expected progression count is at least $2vV/R$. Dividing by $(p/g)^k$ gives the claim.

**Robust consequence.** With $b=4W$ and $g\le 3M_0^d$ where $M_0$ denotes the digit side length called $M$ in the construction, the estimate below gives $R/g\ge\exp((\gamma-o(1))l)$, even discarding the factor $F$. If $|U|\ge\alpha V$ for fixed $\alpha>0$, iteratively discard any occupied index incident to fewer than
$$
 \frac{v}{4}\left(\frac{\alpha R}{8g}\right)^{k-1}
$$
progressions of currently occupied indices. At least half the initial mass must remain. If a low-degree deletion order removes mass exceeding half, reverse its viewpoint by restricting to the removed indices alone. Their mass $M'$ exceeds $\alpha V/2$, and their induced progression sum is at most $M'g^{k-1}$ times the degree threshold by charging to the first removed index. This contradicts the bound applied to that restricted subset (using $g$ as an upper bound). Thus a positive fraction of a winner in such blocks forces high minimum degree in the quotient, even at the original price. The translated example has no quotient progression at all.

**Remaining issue.** On these quotient progressions the low digits can prevent a physical progression. The bound does not show that enough low discrepancies vanish. It therefore supplies a necessary condition for a large family of translated examples inside a winner, without proving A1 or (259).
