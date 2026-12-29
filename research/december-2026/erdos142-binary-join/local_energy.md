### Local energy rules out the constant-fraction extrapolation hypothesis

For fixed $k\ge4$ the finite criterion below holds, but its example with constant $a>0$ is **impossible** along the indicated simultaneous scales. Here is the obstruction and a separate improvement to the parity joining estimate.

For any free subset $F$ of an interval of length $w$, put $R=r_k(w)$ and $\rho=R/w$. Then
$$
 E(F)\ll_k R^3\rho^{1/42}.
$$
Indeed the proof under “Energy saving from the rank itself” below works with $R$ as the ambient rank even if $F$ is smaller. For nonempty $F$ take $K=R^3/E(F)$ and pad both vertex classes to $R$ with isolated vertices. Discarding low multiplicities costs at most $R^3/(2K)$. The selected neighborhood contains only real sites since it is nonempty. All subsequent compression and product estimates use the ambient rank $R$ and length $w$.

Partition into consecutive cells of length $w$. For witnesses with $1\le t\le3w$, write $x=u-t$ in cell $i$. Then $y=2x+t$ and $z=3x+2t$ each have only boundedly many possible cells for this $i$. For fixed cells with occupied sets $X,Y,Z$, the count is at most
$$
 \#\{x+z=2y\}\le |Y|^{1/2}(E(X)E(Z))^{1/4}\ll_k R^2\rho^{1/84}.
$$
Indeed apply Cauchy–Schwarz to the representation counts at the distinct sums $2y$, then to the two difference multiplicities. Each triple determines $u,t$. Thus for $M=Dw$, $N\le M$, $R\le1.01g/D$,
$$
 W\ll_k (g^2/D)(g/M)^{1/84}=o(g^2/D)
$$
by Szemerédi's theorem. A decaying fraction remains possible. In the criterion below $a$ may depend on the scale, with the penalty still tending to zero if $aD\to\infty$.

**Application to joining at arbitrary lengths.** Reset notation to $g=r_k(n)$, $D=n/g$, $L=\log\log(2n)$, $w=\lfloor n/L^2\rfloor$. For the same competitors and winning edge counts as in the parity joining integral below,
$$
 \int_0^{p_*} e(Y_p)\,dp=o(g/L),\qquad
 p_*=\frac{nD^{1/42}}{g^2L^{3/2}} \quad(k\ge4).
$$
Take the $w$ odd heights below $2w$. If the first two source sites in physical order are $x,y$, the next two are $x+d,y+d$ with $d=2(y-x)\pm h$ according to initial row. Fix the cells of $x,y$. The possible values of $d$ span an interval of length at most $6w$, so each later site has boundedly many possible cells. In four fixed cells the equal-difference equation has at most the product of the four fourth roots of their energies in solutions by two applications of Cauchy–Schwarz. Each solution determines the height for the chosen row and at most one continuation. Thus the mean edge count is
$$
 \ll_k (n/w)^2 R^3(R/w)^{1/42}/w
 \ll_k (g^3/n)D^{-1/42}L^{o(1)}.
$$
Here $R/g\le L^{-2+o(1)}$ by the separated product and digit bound below. Clipping costs at most $R$, and multiplying the mean by $p_*$ costs $O_k(gL^{-3/2+o(1)})$. This proves the claim. The improved cutoff still tends to zero much faster than any inverse power of $\log n$ and does not settle (259).
