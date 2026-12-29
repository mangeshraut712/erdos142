### Simultaneous rigid matchings at small coefficient range

Suppose A1 fails with a fixed margin along lengths of density at most $(\log N)^{-c}$ for fixed $c>0$. This density qualification holds for triples by the estimate used in BF.3. For any fixed $\alpha>0$ the block drop can be selected with $D$ a positive power of $\log n$ up to constant factors, $B=D^{k+6}\le(\log n)^\alpha$ and $r_k(Dn)\le(1-\eta)Dg$ for fixed $\eta>0$, where $g=r_k(n)$. On **each** maximum at such a length one can select
$$
 \gg_{k,\eta} \frac{n}{g B^2 D^3}
$$
different moduli $q\in[Q,2Q]$, $Q=\lfloor n/B^2\rfloor$. This number diverges. Each modulus supports $\gg_{k,\eta} D$ matchings of $\gg_{k,\eta}g$ source tuples each. Within a matching all sites are distinct. No unordered source pair repeats anywhere, including between moduli. Every tuple has consecutive second differences $qt_i$ with $1\le |t_i|\le2B$. The magnitudes used at each modulus have no ratio of distinct values with numerator and denominator at most $D$. Every tuple avoids all nonzero translation-invariant integer relations of coefficient size at most $\lfloor D/k^2\rfloor$.

**Parameters and representatives.** Use the mesh subdivision and bounded row-count adjustment of the vector drop proof, taking the fixed subdivision count sufficiently large that $D\le(\log n)^\beta$ with
$$
 \beta<\min(\alpha/(k+6),c/(10k+100)).
$$
Equal subdivision also gives $D\asymp(\log n)^{K/J}$ for the fixed mesh constant $K$ and subdivision count $J$. We have $\gcd(D,k!)=1$ and $g/n\le(\log n)^{-c+o(1)}$ by the density transfer below. Choose one set of representatives $b_i=i+Dz_i$ as in the random row proof, with $0\le z_i<B$. Require simultaneously that each nonconstant modular length-$k$ sequence has admissible signed vector, and distinct modular triples up to endpoint reversal have nonzero magnitudes with no equality or ratio of the indicated sizes. The failure probability is at most
$$
 [D^2(2D+1)^{k-2}+D^2+2D^6]/B=o(1)
$$
by the vector and ratio arguments below. There are no repeated-endpoint modular triples since $D$ is odd. Fix successful representatives for the whole construction.

**Choosing moduli.** Try the $\gg Q/D$ integers $q\equiv1\bmod D$ in the indicated interval. For each remove sites from the maximum so distinct remaining sites $x,y$ never satisfy $q\mid b(x-y)$ for $1\le b\le D$. One deletion per offending pair suffices. For fixed $x,y,b$, the positive quotient $b|x-y|/q$ has at most $bn/Q$ choices and determines $q$. Thus mean deletions are
$$
 O(g^2D^3 n/Q^2)=o(g)
$$
by the parameter choice. At least half the moduli permit $o(g)$ deletions by taking twice the mean. Also trim the last $qB$ positions at cost $o(g)$ by the separated product bound. Call the remainder $Y_q$.

**Rigidity.** Use rows $Dx+qb_i$ as below. In a physical progression the source tuple is affine modulo $q$ since $D$ is invertible there. It is not constant as an integer tuple since all second differences are nonzero. The first two sites must differ by separation, since a zero modular step forces all sites equal. The same separation excludes repetitions at any slot distance below $k$. For a translation-invariant relation $\sum a_i x_i=0$ of the stated size, reduction modulo $q$ gives
$$
 q\mid (x_1-x_0)\sum i a_i .
$$
The absolute index sum is at most $D$, so it vanishes. The affine part now cancels in the second difference expansion below. The resulting coefficients $\sum_{i>s+1}(i-1-s)a_i$ have magnitude at most $D$ and cannot all vanish for a nonzero relation, by backwards substitution and the two vanishing moments. This contradicts admissibility.

**Pair multiplicity and extraction.** A maximal disjoint physical matching has size at least $(\eta-o(1))Dg/k$. For a prescribed source pair in prescribed ordered slots $i<j$, every slot $l$ satisfies
$$
 (j-i)x_l\equiv(j-l)x_i+(l-i)x_j\pmod q,
$$
so separation gives at most one source value at every slot, without dividing by $j-i$ modulo a composite. The first signed defect then gives the first modular label triple up to endpoint order, hence at most two label sequences. Thus a source pair belongs to at most $2k(k-1)$ physical words. Greedily keeping a word and discarding all sharing a pair leaves $\gg_{k,\eta}Dg$ words. A source site occurs at most $D$ times by physical disjointness. Greedy coloring by shared sites uses at most $kD$ colors. Each color contains at most $g$ words, so $\gg_{k,\eta}D$ colors each have $\gg_{k,\eta}g$ words, by discarding classes smaller than half the average over $kD$ colors.

**Avoiding earlier pairs.** Before extracting at a new modulus, discard physical matching entries containing previously used pairs. A fixed pair in slots $i<j$ and a fixed modular label sequence determine at most $g$ possible moduli: choose a third slot $l$ where the label offsets $b_{u_l}$ are not on the affine line through the two fixed slots. Such a slot exists by nonzero second differences. The physical affine equation at these three slots determines $q$ from $x_l$. Thus each pair spoils $O_k(D^2g)$ entries over all good moduli by the multiplicity bound. After $s$ selections at most $O_k(sDg)$ pairs have been used. Averaging over the good unused moduli bounds the mean spoilage by $O_k(sD^4g^2/Q)$. For $s\le c_{k,\eta} Q/(D^3g)$ with sufficiently small constant, at least half the original good moduli remain available and some matching loses at most $\eta Dg/(4k)$ entries. Extraction still gives the claimed orders. This proves the simultaneous version.

The small bound is on the normalized coefficients. Actual defects can be of order $n/B$. This argument gives necessary packings and does not bound their size from above on genuine optimizers.
