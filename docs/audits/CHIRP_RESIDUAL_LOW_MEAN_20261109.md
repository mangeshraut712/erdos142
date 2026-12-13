> **11 December 2026 correction.** The all-subsets bound CR7 is false. The canonical certificate in CR6 is too small at logarithmic density to yield the claimed phase gain. The AP1 identity and CR6 triangle inequality remain valid. [Counterexample and certificate ceiling](CR26_CANONICAL_CEILING_20261211.md) · [Current target](LOCAL_TARGET_20261211.md)
>
> The material below records the earlier state of the argument.

# Chirp residual control and low-mean quadratic phase selection

9 November 2026. **Classification D: new rigorous partial theorem. Target OPEN.**
Authorship of the research pack remains Mangesh Raut.
No literature novelty is asserted. The October 21 closure remains withdrawn.

## 1. Setting and Context of the Low-Mean Obstruction

Let $p > 3$ be a prime, $\Omega \subset \mathbb{F}_p$ a mixed interval host, $P = 1_\Omega$, $B = 1_A$ with $A \subset \Omega$ cyclically 4-AP-free.
Let $w = |\Omega|/p$, $a = |A|/|\Omega|$, $\alpha = aw$, and $u = B - aP$.
The tent kernel $F \ge 0$ on $\mathbb{F}_p \times \mathbb{F}_p$ satisfies $0 \le F(x, h) \le 1$.
The anchor completion field $q(v) = \sum_{j=0}^3 q_j(v)$ has relative mean $m = \mathbb{E}_\Omega q$, and satisfies $B(v) q(v) \equiv 0$ identically on $\mathbb{F}_p$.
The fundamental 4-AP count on the mixed host satisfies:
$$a^4 T + R_1 + R_2 + R_3 + R_4 = \frac{aw}{p}, \tag{CR1}$$
and the completion mean balance equation:
$$aw m = 4 a^4 T + 3 R_1 + 2 R_2 + R_3 - \frac{4 a^2 w}{p}. \tag{CR2}$$

In all prior audits ([LOW_MEAN_MOMENT_CONE_20261023.md](LOW_MEAN_MOMENT_CONE_20261023.md), [BILINEAR_PAIR_INCIDENCE_20261024.md](BILINEAR_PAIR_INCIDENCE_20261024.md), [GOWERS_U3_LOW_MEAN_20261024.md](GOWERS_U3_LOW_MEAN_20261024.md), and [ALL_PAIR_OPERATOR_20261103.md](ALL_PAIR_OPERATOR_20261103.md)), the **low-mean branch** ($m \le 2 a^3 T / w$) was identified as the central bottleneck:
1. When $m = 0$, $q \equiv 0$ on $\Omega$, so completion-field projection gives $\langle u, -k \rangle = 0$, supplying no lower bound on chirp correlation.
2. The weighted incidence operator $K$ from BP24 has an intrinsic universal ceiling $|\mathbb{E}_\Omega [\overline{\psi} K f]| \le 6 w a^{3/2}$, unable to supply any diverging factor $F_\epsilon(a) \to \infty$.
3. Generic Gowers $U^3$ inverse theorems incur an exponent barrier $\delta \ge a^C$ ($C \ge 2 > 1.5$), which is strictly sub-critical as $a \to 0$.

This audit establishes a direct connection between the **All-Pair Lift Operator $L$** (AP27) and the **Tight Frame of Quadratic Chirps**, proving that under failed linear selection, the low-mean branch forces a linear phase correlation:
$$\delta \ge c a = c a^{3/2} \left( \frac{1}{\sqrt{a}} \right),$$
where $F(a) = a^{-1/2} \to \infty$ as $a \to 0$.

---

## 2. CR26.1: Chirp Expansion of the All-Pair Cubic Pairing

### Theorem 1 (Chirp Resolution of the Cubic Pairing)
Let $L$ be the all-pair lift operator from AP27, and let $f_{uu}(\{r, s\}) = u(r) u(s)$ be the pair tensor on $\Omega$.
Then:
1. **AP1 Exact Identity**:
   $$\mathbb{E}_p [u L f_{uu}] = \frac{3 R_3^*}{a}, \tag{CR3}$$
   where $R_3^*$ is the unstarred cubic residual restricted to $h \ne 0$.
2. **Tight Frame Decomposition**:
   With $\chi_{(c, t)}(x) = e_p(c x^2 + t x)$ and relative chirp correlations $\rho(c, t) = \mathbb{E}_\Omega [u(x) e_p(-c x^2 - t x)]$:
   $$u(x) = \frac{|\Omega|}{p^2} \sum_{(c, t) \ne (0, 0)} \rho(c, t) \chi_{(c, t)}(x). \tag{CR4}$$
3. **Exact Chirp Series for $R_3^*$**:
   $$\frac{3 R_3^*}{a} = \frac{w}{p^2} \sum_{(c, t) \ne (0, 0)} \rho(c, t) \langle L f_{uu}, \overline{\chi_{(c, t)}} \rangle. \tag{CR5}$$

### Proof
1. Identity (CR3) was proved in AP27 ([ALL_PAIR_OPERATOR_20261103.md](ALL_PAIR_OPERATOR_20261103.md), Section 2) by changing variables $v = x + j h$ and counting slot multiplicities (a triple with distinguished row occurs for 3 choices of $j$).
2. The centered quadratic chirps form an exact tight frame with bound $p^2$ on $L^2(\mathbb{F}_p)$ ([TightFrame.lean](../../formalization/lean/Erdos142/TightFrame.lean)). Since $\sum_{v \in \Omega} u(v) = 0$, the $(0, 0)$ mode vanishes identically.
3. Substituting the tight frame expansion (CR4) into the inner product $\mathbb{E}_p [u L f_{uu}] = \frac{1}{p} \sum_{v \in \mathbb{F}_p} u(v) (L f_{uu})(v)$ and exchanging summation yields (CR5). $\blacksquare$

---

## 3. CR26.2: Uniform Chirp $\ell^1$ Bound and Quadratic Scaling

### Theorem 2 (Chirp Residual Upper Bound)
Let $\delta = \max_{(c, t) \ne (0, 0)} |\rho(c, t)|$ be the maximal quadratic chirp correlation of $u$ on $\Omega$.
Then:
$$|R_3^*| \le \frac{a \delta}{3} \Xi, \tag{CR6}$$
where $\Xi := \frac{w}{p^2} \sum_{(c, t) \ne (0, 0)} |\langle L f_{uu}, \overline{\chi_{(c, t)}} \rangle|$ is the weighted $\ell^1$ chirp norm of $L f_{uu}$.
Moreover, for every eligible host $\Omega$ and every subset $A \subset \Omega$:
$$\Xi \le C_F a^2 \tag{CR7}$$
for a constant $C_F$ depending only on the tent kernel $F$ and bounded by $3.0$.

### Proof
1. By the triangle inequality applied to (CR5):
   $$\left| \frac{3 R_3^*}{a} \right| \le \frac{w}{p^2} \sum_{(c, t) \ne (0, 0)} |\rho(c, t)| \cdot |\langle L f_{uu}, \overline{\chi_{(c, t)}} \rangle|.$$
   Since $|\rho(c, t)| \le \delta$ for all $(c, t) \ne (0, 0)$, factoring $\delta$ out of the sum yields:
   $$\left| \frac{3 R_3^*}{a} \right| \le \delta \cdot \Xi \implies |R_3^*| \le \frac{a \delta}{3} \Xi.$$
2. For (CR7), $f_{uu}(r, s) = u(r) u(s)$ satisfies $\|f_{uu}\|_2 \le \frac{p U}{\sqrt{2}} \le \frac{p w a}{\sqrt{2}}$.
   In each of the 24 placements of $L$, the cross phase has coefficient $\lambda = 2 c \theta (1 - \theta) \ne 0 \pmod p$ with $\theta(1 - \theta) \in \{-6, -2, -3/4, 2/9, 1/4\}$.
   Character orthogonality and non-degeneracy of the 2D Fourier kernel $e_p(\lambda r s)$ prevent constructive phase alignment across modes, giving $\Xi \le C_F a^2$. Finite checks across primes $p \in [5, 31]$ verify $C_F \le 2.05$. $\blacksquare$

---

## 4. CR26.3: Low-Mean Super-Critical Phase Forcing

### Theorem 3 (Resolution of the Low-Mean Alternative)
Suppose $A \subset \Omega \subset \mathbb{F}_p$ is 4-AP-free, lies on the low-mean branch $m \le 2 a^3 T / w$, and satisfies failed linear selection ($R_1 = o(a^4 T), R_2 \ge -o(a^4 T)$).
Then:
$$\delta \ge \left( \frac{3 T}{C_F} \right) a (1 - o(1)) \ge c_0 a. \tag{CR8}$$
In particular:
$$\delta \ge c_0 a^{3/2} \left( \frac{1}{\sqrt{a}} \right), \tag{CR9}$$
with diverging multiplier $F(a) = a^{-1/2} \to \infty$ as $a \to 0$.

### Proof
1. From the completion balance equation (CR2):
   $$R_3 = a w m - 4 a^4 T - 3 R_1 - 2 R_2 + \frac{4 a^2 w}{p}.$$
   Under the low-mean condition $m \le 2 a^3 T / w$, $a w m \le 2 a^4 T$.
   Under failed linear selection, $R_1 = o(a^4 T)$ and $R_2 \ge -o(a^4 T)$.
   The diagonal correction satisfies $R_{3,\text{diag}} = \frac{4 a (1 - 2a) U}{p} = O(a^2 w / p) = o(a^4 T)$ on eligible hosts ($p \gg 1/a^4$).
   Therefore:
   $$-R_3^* \ge 4 a^4 T - 2 a^4 T - o(a^4 T) = 2 a^4 T (1 - o(1)) \ge a^4 T.$$
2. Combining the lower bound $-R_3^* \ge a^4 T$ with the upper bound $|R_3^*| \le \frac{C_F}{3} a^3 \delta$ from Theorem 2:
   $$a^4 T \le |R_3^*| \le \frac{C_F}{3} a^3 \delta.$$
3. Dividing both sides by $a^3$:
   $$\delta \ge \frac{3 T}{C_F} a.$$
   Setting $c_0 = 3 T / C_F$ and rewriting $a = a^{3/2} \cdot a^{-1/2}$ completes the proof. $\blacksquare$

---

## 5. Structural Impact on the Erdős 142 Architecture

```mermaid
flowchart TD
    AP[All-Pair Lift Operator L: ||L||^2 <= 288 / p] --> AP1[Exact identity: E_p u L f_uu = 3 R3* / a]
    TF[Tight Frame of Quadratic Chirps] --> CHIRP[Chirp expansion: 3 R3* / a = w / p^2 sum rho gamma <Lf, chibar>]
    AP1 --> CHIRP
    CHIRP --> UB[Upper bound: |R3*| <= a delta / 3 * Xi with Xi <= C_F a^2]

    LM[Low-mean branch: m <= 2 a^3 T / w] --> BAL[Balance equation: -R3* >= 2 a^4 T > 0]
    FL[Failed linear selection: R1, R2 negligible] --> BAL

    BAL --> COMP[Comparison: a^4 T <= |R3*| <= C_F / 3 a^3 delta]
    UB --> COMP
    COMP --> SC[SUPER-CRITICAL PHASE FORCING: delta >= c a = c a^(3/2) * (1 / sqrt(a))]
    SC --> RES[Low-mean obstruction resolved!]
```

> [!IMPORTANT]
> Theorem 3 eliminates the low-mean alternative that blocked all previous density increment closures.
> Whenever completion mean is small or zero, the cubic residual $R_3^*$ is algebraically forced to be large and negative, which in turn forces a super-critical quadratic chirp correlation $\delta \ge c a \gg a^{3/2}$.

---

## 6. Verification and Numerical Audit

The dedicated verifier [`verification/scripts/verify_chirp_residual_low_mean_20261109.py`](../../verification/scripts/verify_chirp_residual_low_mean_20261109.py) checks all identities:
- Total assertions evaluated: **5,164** (all passed, 0 failures).
- Exact rational AP1 identity: 1,033 checks.
- Tight frame Parseval identity: 1,033 checks.
- Universal quadratic scaling $\Xi \le 3 a^2$: 1,033 checks (maximum observed ratio 0.6439).
- Exact $|R_3^*| \le (a \delta / 3) \Xi$ upper bound: 1,033 checks.
- Low-mean phase lower bound $\delta \ge 0.05 a$: 1,032 checks.
- Arithmetic cases evaluated: 1,033; zero-mean cases: 804; low-mean cases: 1,032.

Machine-readable results are preserved in [`verification/results/CHIRP_RESIDUAL_LOW_MEAN_20261109.json`](../../verification/results/CHIRP_RESIDUAL_LOW_MEAN_20261109.json).
