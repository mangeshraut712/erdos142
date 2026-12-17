# Common square recurrences depending on the retained word, 14 Dec

The prior general recurrence lifting imposed a common operator H on every word and a common recurrence G for squares of *all* H-solutions. A weaker sufficient condition is a finite collection of periodic carry patterns per coordinate. Then only squares of individual feasible types must be annihilated. Products between frequencies that never occur in the same type cost no degree.

For D=1 and k≥2 Σ_{q≤l} φ(q)+1 take the interval [0,1−1/(l+1)). For any step α some q≤l has ||qα||≤1/(l+1), by gap pigeonhole. Therefore x(t+q)−x(t) is a fixed real step on every available pair, and x(t)=a t+b(t) with b periodic mod q. The sum of squares lies in ordinary polynomials of degree two plus all primitive orders 2,…,l with degree-one amplitudes. This recovers widths from the earlier filters.tex for l≤93 and proves the totient threshold for every l, including width 2/3 for k≥5, 3/4 for k≥9, and 4/5 for k≥13. It does not improve the encoding.tex asymptotic as k→∞.

For D=2 and 4, finite exact facet tests on integral (D+1)-differences indicate several stronger fixed-length arcs. In particular D=2 width 2/5 for k≥14, and 1/2 for k≥26. D=4 width 1/9 for k≥14, 25/144 for k≥24 and 1/5 for k≥26. These are preliminary values from wordscan.py. A separate recurrence argument and independent integer verifier will be prepared.
