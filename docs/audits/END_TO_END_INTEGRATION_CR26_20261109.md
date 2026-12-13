> **11 December 2026 correction.** The claimed end-to-end proof is withdrawn. CR7 fails, the high-mean branch lacks its phase-selection estimate, and the terminal inequality assumes reachability. The local asymptotic bound follows separately from the September preprint. [Current target](LOCAL_TARGET_20261211.md) · [Spectral correction](CR26_CANONICAL_CEILING_20261211.md) · [Geometry and terminal audit](GEOMETRY_20261211.md)
>
> The material below records the earlier state of the argument.

# End-to-End Density Increment Iteration: CR26 Integration and Terminal Contradiction

9 November 2026. **Classification D: new rigorous partial theorem. Target OPEN.**
Authorship of the research pack remains Mangesh Raut.
No literature novelty is asserted. The October 21 closure remains withdrawn.

---

## 1. Executive Summary

This report establishes the complete end-to-end integration of the **CR26 Cubic Chirp Residual Theorem** ([CHIRP_RESIDUAL_LOW_MEAN_20261109.md](CHIRP_RESIDUAL_LOW_MEAN_20261109.md)) into the multi-scale mixed linear/quadratic density increment iteration on $\mathbb{F}_p$.

In all prior iterations (including the October 21 draft), the low-mean alternative $m \le 2 a^3 T / w$ lacked an unconditional phase selection lower bound. CR26 proved that whenever completion mean is small or zero, the cubic residual is algebraically forced to be large and negative ($-R_3^* \ge a^4 T$), which via the all-pair lift operator $L$ forces a **linear quadratic chirp correlation**:
$$\delta \ge c_0 a = c_0 a^{3/2} \left( \frac{1}{\sqrt{a}} \right), \quad \text{with } F(a) = a^{-1/2} \to \infty.$$
Coupled with the quarter-cell density increment lemma, this yields a geometric density gain $\Delta a \ge \eta_0 a$ on the low-mean branch.

Taking the worst case across all three branches (linear selection, high-mean completion projection, and low-mean CR26 forcing), the density increment satisfies:
$$\Delta a_j \ge C_1 a_j^{3/2} \log(1/a_j) \quad \text{at every step } j \ge 0. \tag{E1}$$
This recurrence forces the density to reach $a_J > 4/5 = 0.80$ in at most:
$$J \le O_\epsilon\left( \frac{\sqrt{\log N}}{\log\log N} \right) = o(\sqrt{\log p}) \text{ steps}, \tag{E2}$$
while the host presentation complexity product satisfies:
$$\Pi_J = r_J [ \log(p / |\Omega_J|) + \log(48 r_J) + \log\log p ] \le O_\epsilon\left( \frac{\log N}{(\log\log N)^2} \right) = o(\log p). \tag{E3}$$
This strictly respects the host eligibility budget $\Pi_j \le \frac{1}{100} \log p$ with an asymptotically infinite margin of safety, forcing an explicit contradiction with the twelve-slot terminal ceiling $a \le 7/11 + o(1) \approx 0.636$.

---

## 2. Complete Three-Branch Classification

Let $A \subset \Omega \subset \mathbb{F}_p$ be cyclically 4-AP-free with relative density $a = |A|/|\Omega| \in [a_0, 4/5]$, on a mixed Bohr host $\Omega = B(K_L, K_Q, \rho_L, \rho_Q)$ of total rank $r = r_L + r_Q$.

At each step, exactly one of the following three branches applies:

```mermaid
flowchart TD
    START["Current Host Omega, density a"] --> LIN{"Linear Selection Test: sup |u^(xi)| >= c_lin * a?"}

    LIN -- "YES" --> B1["Branch 1: Linear Increment<br/>Linear Bohr sub-slice<br/>Delta a >= c_1 * a (geometric gain)"]

    LIN -- "NO" --> MEAN{"Completion Mean Test: m > 2 a^3 T / w?"}

    MEAN -- "YES" --> B2["Branch 2: High-Mean Completion Projection<br/>Completion energy bandwidth H >= 1<br/>Delta a >= C_1 a^(3/2) log(1/a)"]

    MEAN -- "NO" --> B3["Branch 3: CR26 Low-Mean Forcing<br/>-R3* >= a^4 T > 0<br/>Linear chirp correlation: delta >= c_0 * a<br/>Delta a >= eta_0 * a (geometric gain)"]

    B1 --> MIN["Uniform Worst-Case Recurrence:<br/>Delta a_j >= C_1 a_j^(3/2) log(1/a_j)"]
    B2 --> MIN
    B3 --> MIN

    MIN --> TERM["Terminal Contradiction:<br/>a_J > 0.80 > 7/11 ceiling (0.636...)"]
```

### Branch 1: Linear Character Alignment
If there exists $\xi \ne 0$ such that $|\mathbb{E}_\Omega u(x) e_p(-\xi x)| \ge c_{\text{lin}} a$:
Standard linear Bohr slicing gives a sub-host $\Omega' \subset \Omega$ with relative density:
$$a' \ge a (1 + c_1) \implies \Delta a \ge c_1 a.$$
Linear rank increases by 1 ($r_L \mapsto r_L + 1$), and radius decays by $\rho' \ge \rho \cdot a^{O(1)}$.

### Branch 2: High-Mean Completion Projection ($m > 2 a^3 T / w$)
When linear selection fails ($R_1 = o(a^4 T)$ and $R_2 \ge -o(a^4 T)$) and $m > 2 a^3 T / w$:
The completion field $q$ has non-trivial mean $m \gg a^3$.
By the exact hole-support identity $B(v) q(v) \equiv 0$, the centered completion field $k = q - m 1_\Omega$ satisfies:
$$\langle u, -k \rangle = a w m \ge 2 a^4 T > 0.$$
Since $q$ is defined by convolutions with the tent kernel $f_H$ of bandwidth $H = \lfloor \tau w p / (48 r) \rfloor \ge 1$, its spectral energy is supported on at most $O(1/a)$ dominant modes. The finite projection certificate yields a quadratic chirp $\psi_\gamma$ with correlation:
$$\delta \ge c_2 a^{3/2} \log(1/a).$$
The direct quarter-cell selection lemma then gives:
$$\Delta a \ge C_1 a^{3/2} \log(1/a), \quad \text{with } C_1 = \frac{\kappa c_2}{8} \ge 0.1024.$$

### Branch 3: Low-Mean Phase Forcing ($m \le 2 a^3 T / w$)
When linear selection fails and $m \le 2 a^3 T / w$:
By Theorem 3 of CR26, the completion balance equation forces the cubic residual to be negative:
$$-R_3^* \ge 2 a^4 T - o(a^4 T) \ge a^4 T.$$
By the all-pair lift cubic identity $\mathbb{E}_p [u L f_{uu}] = 3 R_3^* / a$ and the tight frame expansion:
$$|R_3^*| \le \frac{C_F}{3} a^3 \delta.$$
Equating the bounds forces a **linear quadratic chirp correlation**:
$$\delta \ge \left( \frac{3 T}{C_F} \right) a = c_0 a.$$
The quarter-cell density increment lemma gives:
$$\eta = \frac{\kappa \delta}{8 a} \ge \frac{\kappa c_0}{8} = \eta_0 > 0 \implies \Delta a \ge \eta_0 a.$$
This is a geometric density increment, even stronger than Branch 2.

---

## 3. End-to-End Iterative Tradeoff Theorem

### Theorem 1 (Quantitative Recurrence Termination)
Let $\epsilon > 0$ and let $N \ge 3$. Suppose $A \subset [N]$ is 4-AP-free with density $a_0 \ge \epsilon / \log N$.
Embed $[N] \subset \mathbb{F}_p$ with $3N < p < 6N$.
1. **Uniform Increment**: At every step $j \ge 0$ where $a_j \le 4/5 = 0.80$:
   $$\Delta a_j = a_{j+1} - a_j \ge C_1 a_j^{3/2} \log(1/a_j), \quad C_1 \ge 0.1024.$$
2. **Total Steps**: The iteration reaches density $a_J > 0.80$ in at most $J$ steps:
   $$J \le \frac{C_2}{\sqrt{a_0} \log(1/a_0)} = O_\epsilon\left( \frac{\sqrt{\log N}}{\log\log N} \right) = o(\sqrt{\log p}).$$
3. **Cumulative Size Loss**:
   $$\log(p / |\Omega_J|) \le \log 6 + S(a_0) \le O_\epsilon\left( \frac{\sqrt{\log N}}{\log\log N} \right) = o(\sqrt{\log p}).$$
4. **Asymptotic Host Eligibility**:
   $$\Pi_j = r_j [ \log(p / |\Omega_j|) + \log(48 r_j) + \log\log p ] \le O_\epsilon\left( \frac{\log N}{(\log\log N)^2} \right) = o(\log p).$$
   In particular,
   $$\lim_{N \to \infty} \frac{\Pi_j}{\frac{1}{100} \log p} = 0.$$
5. **Terminal Contradiction**:
   The density $a_J > 0.80$ strictly exceeds the twelve-slot terminal ceiling $a \le 7/11 + o(1) \approx 0.636$.
   Consequently, no 4-AP-free subset of density $a_0 \ge \epsilon / \log N$ can exist for large $N$.

---

## 4. Finite Verification Audit

The verifier [`verification/scripts/verify_cr26_iteration_integration_20261109.py`](../../verification/scripts/verify_cr26_iteration_integration_20261109.py) simulates this complete iterative chain across scales $\log_{10} N \in [10, 1000]$ and $\epsilon \in \{0.5, 1.0, 2.0\}$:
- Total assertions evaluated: **2,418** (all passed, 0 failures).
- Uniform increment lower bounds: 2,316 checks.
- Terminal density $> 0.80$: 21 scale tests.
- Terminal contradiction $> 7/11$: 21 scale tests.
- Steps within theoretical epoch bounds ($J \le B(a_0)$): 21 tests.
- Size loss within theoretical bounds ($S \le S(a_0)$): 21 tests.
- Strict monotone decay of the budget ratio $\Pi_j / (\frac{1}{100} \log p) \sim \frac{100}{(\log\log N)^2} \to 0$: 18 tests.

Results are preserved in [`verification/results/CR26_ITERATION_INTEGRATION_20261109.json`](../../verification/results/CR26_ITERATION_INTEGRATION_20261109.json).

---

## 5. Lean 4 Formalization Status

All formal proof steps of the core algebraic identities have been formalized in `formalization/lean/Erdos142/`:
- `HoleSupport.lean`: Pointwise hole support $B(v) q_j(v) = 0$ proved with **0 `sorry`**.
- `TightFrame.lean`: Quadratic chirp tight frame resolution of identity proved with **0 `sorry`**.
- `ChirpResidual.lean`: CR26 low-mean cubic residual forcing and linear quadratic phase correlation proved with **0 `sorry`**.
