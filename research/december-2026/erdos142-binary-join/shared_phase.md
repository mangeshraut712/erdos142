### A simultaneous rounding bound for (259) with shared source pairs

In the separated system BF.1–4 take $R\ge4k$, $J\subseteq H_q$, and any deletion probabilities $y_{hx}\in[0,1]$ on the source sites at each active height $h\in J$. Use one ordered witness for each distinct support at that height. Partition these labelled supports into lists, each with a designated source pair common to the list. Singletons are allowed. This is always possible, and the choice may use overlap across heights.

For a word $F$ put $z_F=\sum_{x\in F}y_{hx}$ and use the constant $b_*$ from the correlated proof immediately below. Define
$$
 u_F=1-(1-b_*)\min(1,z_F).
$$
For triples one may instead use the exact expression with $\epsilon=1$,
$$
 u_F=\prod_{x\in F}(1-y_{hx})\left(1-\frac{\prod_{x\in F}y_{hx}}{32}\right).
$$
Use the same choice throughout. For a nonempty sublist $I$ let
$$
 l_I=\prod_{x\in\cup_{F\in I} F}
 \min_{F\in I:\ x\in F}(1-y_{h(F)x})(1-\epsilon y_{h(F)x}),
$$
where the minimum acts on the whole product of two factors, and $\epsilon$ is the perturbation used for $u$. Order each list arbitrarily. For its $j$th word let $I_j$ consist of it and one earlier word chosen to maximize $l_{I_j}$ when $j>1$. Then
$$
 U_s\le (m-|J|)s+\sum_{h\in J,x} y_{hx}
 +\sum_{\rm lists}\left[\sum_{F}u_F-\sum_{j>1} l_{I_j}\right].
$$
In particular a right side below $ms$ suffices in BF.4. The subtraction uses one shared random number per source, even when its deletion probabilities differ across heights.

**Proof.** Draw $a$ uniformly modulo $q$ and $\beta$ uniformly on the circle independently. Use the retention probabilities below with phase $ax/q+\beta$ and one independent uniform threshold per source reused at all heights. The source residues on each word are $x_0+jD\bmod q$. By BF.1 the difference $D$ of the first two distinct sites obeys $bD\ne0\bmod q$ for $1\le b\le4k$. In any term through order three the $\beta$ average forces zero frequency sum. For three slots the remaining slot-weighted sum has magnitude at most $4(k-1)$ since the positive frequencies sum to at most two and likewise for negative magnitudes. The pair case has the same bound. Thus averaging over $a$ forces the exact integer relation used below. Higher terms need only the same absolute bound. Distinct sites have independent thresholds within each word. This proves the claimed marginal survival bounds and the exact triple formula.

Pay for deleted sites locally. Buy the designated pair once for each list with any survivor. The probability of a first survivor at position $j>1$ is at most its marginal survival probability minus the probability it survives together with the chosen earlier word. Conditional on the phases every retention probability is at least $(1-y)(1-\epsilon y)$. The common thresholds therefore give joint survival at least $l_{I_j}$, proving the estimate by expectation.

**An exact alternative for short lists.** For each nonempty sublist $I$ set $p_x=\max_{F\in I:x\in F} y_{h(F)x}$. The conditional retention function $(1-y)(1+\epsilon y f)$ is nonincreasing in $y$ since $|\epsilon f|\le1$. Thus the joint survival probability is exactly
$$
 \frac1q\sum_{a=0}^{q-1}\int_0^1
 \prod_{x\in\cup I}(1-p_x)(1+\epsilon p_x f(ax/q+\beta))\,d\beta.
$$
Inclusion-exclusion gives the exact probability of buying that list's pair. Equivalently expand the product retaining only frequency vectors $n_x\in\{0,\pm1,\pm2\}$ with $\sum n_x=0$ and $\sum x n_x=0\bmod q$, using coefficients $1,\epsilon p_x/4,-\epsilon p_x/4$ for magnitudes $0,1,2$ inside the parentheses. This avoids summing over the large modulus. Lists formed by assigning each support to one of its pairs have bounded size by the ordered-slot argument of CG.1 after merging lists with the same designated pair.

The bound controls the actual combined cost. It still needs a choice of probabilities and lists giving a strict saving at the original demand. In particular uniform probabilities of constant order on all sites would already cost too much.
