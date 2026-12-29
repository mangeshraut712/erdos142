### Moving past the near-equality case in BS

Use the modified selection of BS.2 with the same $a,\alpha,\gamma,c,B,M,T,h,\omega$ as in BQ.1. Write
$$
 d_q=\omega\log q,\qquad \lambda=\frac{\alpha\gamma}{2(1+\alpha)},\qquad
 \theta=\frac{\lambda}{1-\lambda},\qquad e=\theta d_2/2 .
$$
There is a choice $Y\in\{N,\lceil N/2\rceil\}$ retaining the full score excess $\log(C_{H(Y)}(Y)/r_k(Y))\ge B-o(1)$ and the outside density bound (310) relative to $Y$. For each **fixed** integer $q\ge2$,
$$
 \log\frac{\rho(\lceil Y/q\rceil)}{\rho(Y)}
 \ \ge\ d_q+\theta\min\{d_q-d_2/2,\ \max(d_q-d_2,d_2/2)\}-o(1/\log T).
$$
In particular the halving gain is at least $(1+\theta/2)d_2$ to first order. The statement uses a new choice of length. It does not exclude near equality at the original maximizer or assert that the child maximizes the BQ functional.

**Proof.** Use $z=(k-1)(2^\omega-1)$ from BS.2. At each length $y$, $E_y=\log(F_y(z)/r_k(y))$ lies in $[0,d_2]$ by the disjoint-edge slope cap (322). For every eligible subdivision $j$ with $n_j=\lceil N/j\rceil>M/T$, discard the other nonnegative terms in (324) and (311). This gives
$$
 R_j\ge\lambda D_j(x_*)=\lambda(d_j+R_j+E_{n_j}-E_N),
 \qquad R_j\ge\theta(d_j-d_2).
$$
Here $R_j=\log(jr_k(n_j)/r_k(N))-d_j$. The same single price is used for all $j$.

Stay at $N$ if $n_2\le M/T$ or $R_2\ge e$. In the first case all subdivisions are outside. In the second case the excess at each inside subdivision is at least $\theta(d_q-d_2)$ and at halving at least $e$. For $q\ge3$, $d_q-d_2\ge d_2/2$ since $3^2>2^3$.

Otherwise choose $Y=n_2$. For $n_{2q}>M/T$ the ceiling identity gives
$$
 \log\frac{q r_k(\lceil Y/q\rceil)}{r_k(Y)}-d_q
 =R_{2q}-R_2\ge\theta d_q-e .
$$
The child retains the score because $2C_h(Y)\ge C_h(N)$ by restriction, $H(Y)/h=1+o(1)$ by the BQ displacement bound, and $\log(2r_k(Y)/r_k(N))<d_2+e=o(1)$. For price transfer use $C_{v'}\ge(v'/v)^{1/(k-1)} C_v$ for $v'\le v$ by independent thinning. The log density at the child differs from the parent's by at most $d_2+e+O(1/N)$, so (310) still gives $B-o(1)$ for every outside scale. This fixed positive margin suffices for any fixed $q$. Finally rounding the inside rank ratios to density ratios costs $O(q/Y)$. Taking the weaker of the two inside bounds gives the claim.

**Scope.** This removes the need to analyze the saturated induced matching in (326) when seeking just a strict improvement at the selected halving. The improvement remains of order $1/\log T$. Indeed even $(1+\theta)c<\log a$ by the parameter restrictions, so this does not beat every choice of the original slope. Its use is with the fixed BS parameters and score margin. It supplies neither the vanishing loss in B2 nor the upper inequality (259).

