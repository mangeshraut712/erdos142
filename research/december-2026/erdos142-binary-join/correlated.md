### A strict gain in the capped packing bound (59) at the same cap

Use the genuine optimizer $B$ selected in N.2 under A1 failure, with price $v$, penalty $d=e_k(B)/v$, exponent parameter $J\to\infty$ and supporting inequality (56). Write $b=(1-1/k)^k$, $q=1/b$, $\kappa=q-1$. There is a constant $\eta_k>0$ such that one can pack its internal progressions with total weight at least
$$
 (\log q+\eta_k)d
$$
under incident weight at most one per site and individual weight at most $\kappa/v$. This improves the asymptotic constant in (59) without raising either cap.

**Correlated rounding.** For any site deletion marginals $y_i\in[0,1]$ draw independent uniform circle phases $\alpha,\beta$. Conditional on them retain sites independently with probabilities
$$
 1-y_i+\epsilon y_i(1-y_i)f(\alpha i+\beta),\qquad
 f(t)=(\cos(2\pi t)-\cos(4\pi t))/2.
$$
These are valid for $0<\epsilon\le1$ and have the required means. On a progression the phases have the form $U+jV$ for independent uniform circle variables $U,V$ since its integer step is nonzero. Single and pair terms in the expanded survival probability vanish after averaging. For three distinct slots the product of the three $f$ values has mean zero unless the slots themselves form an arithmetic progression, in which case the mean is $-1/32$. Indeed the frequencies must sum to zero with zero slot-weighted sum. The only choices in slot order are $\pm(1,-2,1)$ on equally spaced slots, each contributing $-1/64$.

For an edge write $z=\sum y_i$ over its sites. The survival probability is therefore
$$
 S=\prod_i(1-y_i)-\epsilon^3 A(y)+O(2^k\epsilon^4),
\qquad
 A(y)=\frac1{32}\prod_i(1-y_i)\sum_{a+c=2b',\,a<b'<c}y_a y_{b'} y_c ,
$$
where the indices are slots and the error has absolute constant one. In fact the error is at most $2^k\epsilon^4\min(1,z)$ since each higher term contains at least one marginal factor.

There is a fixed $b_*<b$ with $b_*>0$ such that simultaneously for all edges
$$
 S\le b_*+(1-b_*)(1-z)_+ .
$$
To see this, the unperturbed gap $1-(1-b)\min(1,z)-\prod_i(1-y_i)$ is positive for $z>0$ except at $y_i=1/k$ for all slots, by arithmetic-geometric mean and strict convexity of $(1-z/k)^k$ on $[0,1]$, then monotonicity. Dividing by $\min(1,z)$ gives a continuous extension at zero with value $b$. In a closed neighborhood of the exceptional vector in the interior, $A$ has a positive lower bound by the first three slots. Outside its interior the normalized gap has positive minimum by compactness. Choose $\epsilon$ small enough that the fourth-order error costs at most half the cubic gain inside and half the normalized gap outside after normalization. This leaves a uniform positive normalized improvement, proving the claim.

**Keeping the cap.** Set $Q=\kappa/(1-b_*)$, so $1<Q<q$. For the retained set test its expected score at $v/Q$ against (56). With $R=\sum_F(1-\sum_{i\in F}y_i)_+$ over internal edges this gives
$$
 \sum_i y_i+\kappa R/v
 \ge [1-Qb_*+J(1-Q^{-1/J})]d.
$$
The bracket tends to $q-Q+\log Q>\log q$ because $t-\log t$ is strictly increasing above one. Take half this limiting difference for $\eta_k$. The capped packing follows by the same finite linear programming duality as in (59).

This necessary condition concerns ordinary internal edges of the selected optimizer. It supplies no upper bound on combined odd-height covering cost in (259).
