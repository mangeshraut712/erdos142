### Simultaneous prime periods at short heights under a dyadic loss

Suppose $\Delta=2r_k(n)-r_k(2n)\gg g/L$ with $g=r_k(n)$, $L=\log\log(2n)$. Fix a maximum and a BF remainder $Y$ of size $g-o(\Delta)$ injective modulo a prime $q>k$. Use positive multiples $h$ of $q$ with $r_k(h)=o(\Delta)$ uniformly. For instance the BF.3 short range with $\zeta=2$ suffices when its density hypothesis holds. Choose distinct primes in a set $P\subset[2,k-1]$ with $p+p'\le k$ for distinct members. At prime $p$ retain heights coprime to $p$. The height lists may differ and their total length is assumed $o(\Delta)$.

For **each** retained $(p,h)$ there is a family of source words on this same $Y$, disjoint in sites within the family, with no source pair repeated anywhere across the families, of size at least
$$
 \left\lfloor\frac{\Delta}{4k(1+K(K-1))}\right\rfloor,\qquad K=\binom k2 .
$$
Each word has two consecutive gap values differing by $h$. Its gap sequence has least period $p$ when $2p\le k$, and in all cases is a prefix of a nonconstant periodic sequence of prime period $p$. Prime two recovers the alternating words. For $k\ge5$ primes two and three can always be combined on heights coprime to six.

**Physical rows.** Take the $p$ disjoint rows $px+ih$ for $x\in Y$, $0\le i<p$, in an interval of length at most $pn+(p-1)h$. Subadditivity bounds rank there by
$$
 pg-\lfloor p/2\rfloor\Delta+(p-1)r_k(h).
$$
In a physical progression of step $D>0$, the labels increase modulo $p$ by $a=Dh^{-1}\bmod p$. Zero increment would give a progression in one row. With $1\le a<p$ the source gaps are $(D-ah)/p$ plus $h$ times the wrap indicator of successive label additions. In each full period exactly $a$ wraps occur. Since $k-1\ge p$, both values occur. Source residues form an affine sequence modulo $q$, with nonzero step since otherwise one site would supply $k>p$ copies. The source sites are thus distinct. A maximal source matching costs at most $pk$ physical deletions per member to destroy all progressions, giving at least
$$
 \frac{\lfloor p/2\rfloor\Delta-o(\Delta)}{pk}
$$
members. Keep $b=\lfloor 3\Delta/(10k)\rfloor$ at each index.

**Counting jointly.** Orient a source word by putting the smaller member of a fixed pair earlier. Each of the $K$ position choices determines the entire word by modular interpolation. Its gap range determines $h$, even under reversal. If its gaps have periods $p$ and $p'$ with $p+p'\le k$, then assuming $p<p'$ the comparisons at distance $p'$ include at least $p-1$ consecutive starting positions. Modulo $p$ these comparisons contain all but at most one edge of the cycle of addition by $p'$, forcing all entries equal. This contradicts the gap range. The same reasoning excludes every smaller period when $2p\le k$ since $p$ is prime. Thus the pair occurs in at most $K$ retained witnesses across all indices. Joining witnesses sharing pairs gives maximum degree $K(K-1)$. The independent priority and variance argument of the cut list below applies unchanged since there are $o(b)$ indices and the target is strictly below the mean by a fixed fraction for large $n$.

This provides additional necessary families on the same modular windows. Only the period-two family directly tests the doubled lift in (259). No independent bound on the available windows has been proved.
