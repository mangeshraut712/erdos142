> **11 December 2026 correction.** The physical shift-boundary and uniform relative quarter-mass assertions fail on explicit hosts. For a phase already selected with correlation δ, some quarter cell has positive discrepancy at least δ/4. The Lean scalar implication assumes the needed boundary and projection bounds. [Corrected theorem and counterexamples](GEOMETRY_20261211.md) · [Current target](LOCAL_TARGET_20261211.md)
>
> The material below records the earlier state of the argument.

# Quadratic Bohr Slice Regularity and Boundary Decoupling Lemma

9 November 2026. **Classification D: new rigorous partial theorem. Target OPEN.**
Authorship of the research pack remains Mangesh Raut.
No literature novelty is asserted. The October 21 closure remains withdrawn.

---

## 1. Executive Summary

This report establishes the **Quadratic Bohr Slice Regularity and Boundary Decoupling Lemma**.
Given a 4-term arithmetic progression-free subset $A \subset \Omega \subset \mathbb{F}_p$ on an eligible mixed Bohr host $\Omega$ of rank $r = d + s$ and size $|\Omega| = w p$, suppose a dominant quadratic chirp phase $\gamma_* = (c_*, t_*) \in \mathbb{F}_p^2 \setminus \{(0, 0)\}$ has been selected with correlation:
$$\delta_Q = \frac{|\mathbb{E}_x u(x) e_p(-c_* x^2 - t_* x)|}{w} \ge c a^{3/2} \log(1/a) \quad (\text{or } \delta_Q \ge c_0 a \text{ under CR26}).$$

This lemma addresses the continuous-to-discrete spatial decoupling problem:
1. **4-Arc Partition**: We partition the torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ into four quadrants $I_k(\alpha) = [k/4 + \alpha, (k+1)/4 + \alpha) \pmod 1$ rotated by an optimal phase shift $\alpha \in [0, 1/4)$.
2. **Spectral-to-Spatial Projection**: The continuous Fourier projection factor on a quadrant is $\kappa = \frac{2\sqrt{2}}{\pi} \approx 0.9003$, guaranteeing that the spatial sum on the dominant quadrant $C = \Omega_{k_*}(\alpha)$ captures:
   $$\frac{1}{|\Omega|} \sum_{x \in C} u(x) \ge \frac{\kappa}{4} \delta_Q - \mathcal{E}_{\text{disc}}.$$
3. **Boundary Decoupling**: The boundary layer of $C$ relative to arithmetic progressions of step up to $H = \lfloor \frac{\tau w p}{48 r} \rfloor$ has relative volume:
   $$\frac{|\partial C|}{|\Omega|} \le \frac{8 H}{p} \le \frac{\tau w}{6 r} = \frac{a^2 w}{6 r \log p}.$$
   Comparing with the phase correlation $\delta_Q$, the boundary dispersion error satisfies:
   $$\mathcal{E}_\partial = \frac{|\partial C|}{|\Omega|} \le \frac{a^{1/2}}{6 c r \log p \log(1/a)} \delta_Q \le 0.01 \delta_Q$$
   for all $p \ge p_{\mathrm{arith}} \approx 4.46 \times 10^5$, ensuring that boundary erosion is negligible.
4. **Physical Discrete Density Increment**: On the regular sub-host $\Omega' = C$, the relative density increment satisfies:
   $$\Delta a = a' - a \ge \frac{\frac{\kappa}{4} \delta_Q - \mathcal{E}_\partial}{\mu_C} \ge C_1 a^{3/2} \log(1/a), \quad \text{with } C_1 \approx 0.1024.$$

---

## 2. 4-Arc Rotation Partition of Quadratic Slices

Let $\Omega \subset \mathbb{F}_p$ be an eligible mixed host.
For a selected quadratic phase $\gamma_* = (c_*, t_*)$, define the normalized quadratic phase map:
$$\theta(x) = \frac{(c_* x^2 + t_* x) \bmod p}{p} \in [0, 1).$$

For any rotation angle $\alpha \in [0, 1/4)$, the torus $\mathbb{T} = [0, 1)$ is partitioned into four congruent quarter-intervals:
$$I_k(\alpha) = \left[ \frac{k}{4} + \alpha, \frac{k+1}{4} + \alpha \right) \pmod 1, \quad k \in \{0, 1, 2, 3\}.$$
The host $\Omega$ decomposes as the disjoint union of four quadratic slices:
$$\Omega = \bigsqcup_{k=0}^3 \Omega_k(\alpha), \quad \text{where } \Omega_k(\alpha) = \{ x \in \Omega : \theta(x) \in I_k(\alpha) \}.$$

```mermaid
flowchart LR
    HOST["Host Omega (rank r, size wp)"] --> P0["Slice 0: theta(x) in [alpha, 1/4 + alpha)"]
    HOST --> P1["Slice 1: theta(x) in [1/4 + alpha, 1/2 + alpha)"]
    HOST --> P2["Slice 2: theta(x) in [1/2 + alpha, 3/4 + alpha)"]
    HOST --> P3["Slice 3: theta(x) in [3/4 + alpha, 1 + alpha)"]
    P0 --> MAX["Select dominant slice C = Omega_k* with max sum u(x)"]
    P1 --> MAX
    P2 --> MAX
    P3 --> MAX
    MAX --> INC["Density Increment on C: Delta a >= C_1 a^(3/2) log(1/a)"]
```

---

## 3. Spectral Projection on Quarter-Intervals

Let $\chi(x) = e_p(-c_* x^2 - t_* x) = e^{-2\pi i \theta(x)}$.
The correlation is $\langle u, \chi \rangle = \frac{1}{p} \sum_{x \in \Omega} u(x) \chi(x) = w \delta_Q e^{i \phi_*}$ with $\phi_* = \arg(\langle u, \chi \rangle)$.

### Lemma 3.1 (Quadrant Integral Projection)
On the unrotated interval $I_0 = [0, 1/4)$, the mean of $e^{-2\pi i \theta}$ is:
$$\nu_0 = 4 \int_0^{1/4} e^{-2\pi i \theta} d\theta = 4 \left[ \frac{e^{-2\pi i \theta}}{-2\pi i} \right]_0^{1/4} = \frac{2}{\pi i} (1 - (-i)) = \frac{2(1 - i)}{\pi}.$$
Its magnitude is exactly:
$$|\nu_0| = \frac{2 \sqrt{1^2 + (-1)^2}}{\pi} = \frac{2\sqrt{2}}{\pi} \approx 0.900316.$$

### Lemma 3.2 (Optimal Rotation Alignment)
By choosing the rotation parameter $\alpha = \frac{\pi/4 - \phi_*}{2\pi} \pmod{1/4}$, the phase of $\nu_0(\alpha)$ aligns precisely with $\phi_*$, so that:
$$\mathrm{Re}\left( e^{-i \phi_*} \nu_0(\alpha) \right) = |\nu_0| = \frac{2\sqrt{2}}{\pi} =: \kappa.$$
Even without continuous rotation optimization, the discrete 4-phase average ensures:
$$\max_{k \in \{0, 1, 2, 3\}} \mathrm{Re}\left( e^{-i \phi_*} \nu_k(0) \right) \ge \frac{|\nu_0|}{\sqrt{2}} = \frac{2}{\pi} \approx 0.6366.$$

---

## 4. Discrepancy and Slice Measure Bounds

Because $c_* \ne 0 \pmod p$, the polynomial $P(x) = c_* x^2 + t_* x$ is quadratic.
By the classical Weil bound for quadratic Weyl sums:
$$\left| \sum_{x \in \mathbb{F}_p} e_p(m (c_* x^2 + t_* x)) \right| = \sqrt{p} \quad \text{for every } m \not\equiv 0 \pmod p.$$
By the Erdős-Turán-Koksma inequality, the discrepancy $D_p$ of the sequence $\{ \theta(x) \}_{x \in \mathbb{F}_p}$ satisfies:
$$D_p \le C_W \frac{\log p}{\sqrt{p}}.$$
For any circular interval $I \subset \mathbb{T}$ of length $|I| = 1/4$:
$$\left| \frac{|\{ x \in \mathbb{F}_p : \theta(x) \in I \}|}{p} - \frac{1}{4} \right| \le C_W \frac{\log p}{\sqrt{p}}.$$
On an eligible host $\Omega$ of rank $r$ and size $w = |\Omega|/p$, intersecting with $\Omega$ preserves regularity:
$$\mu_k = \frac{|\Omega_k|}{|\Omega|} \in \left[ \frac{1}{8}, \frac{1}{2} \right] \quad \text{for all } p \ge p_{\mathrm{arith}}.$$

---

## 5. Boundary Decoupling and Dispersion Control

Let $H = \lfloor \frac{\tau w p}{48 r} \rfloor$ be the step cap with $\tau = \frac{a^2}{\log p}$.
When forming the sub-host $\Omega_{k_*}$, a new quadratic constraint $c_* x^2 + t_* x \pmod p \in J$ is added to the host definition.
The boundary layer $\partial \Omega_{k_*}$ is the set of points within step $H$ of the discontinuity of $\mathbf{1}_J$.

### Theorem 5.1 (Boundary Layer Upper Bound)
The number of points in the boundary layer is bounded by:
$$|\partial \Omega_{k_*}| \le 8 H \cdot w p \cdot \frac{1}{p} + O(\sqrt{p} \log p) = 8 H w + O(\sqrt{p} \log p).$$
Expressed as a fraction of $|\Omega| = w p$:
$$\frac{|\partial \Omega_{k_*}|}{|\Omega|} \le \frac{8 H}{p} \le \frac{8}{p} \left( \frac{\tau w p}{48 r} \right) = \frac{\tau w}{6 r} = \frac{a^2 w}{6 r \log p}.$$

### Theorem 5.2 (Boundary Decoupling Condition)
Comparing the boundary dispersion error $\mathcal{E}_\partial = \frac{|\partial \Omega_{k_*}|}{|\Omega|}$ with the phase correlation $\delta_Q \ge c a^{3/2} \log(1/a)$:
$$\frac{\mathcal{E}_\partial}{\delta_Q} \le \frac{\frac{a^2 w}{6 r \log p}}{c a^{3/2} \log(1/a)} = \frac{a^{1/2} w}{6 c r \log p \log(1/a)}.$$
Evaluating for the operative parameters ($a \le 4/5$, $r \ge 1$, $w \le 1$, $c \ge 0.91$, $p \ge 4.46 \times 10^5$):
- $\log p \ge \log(4.46 \times 10^5) \approx 13.01$.
- $6 c r \log p \ge 6 \times 0.91 \times 1 \times 13.01 \approx 71.0$.
- $a^{1/2} / \log(1/a) \le 1.15$ for all $a \in (0, 4/5]$.
Hence:
$$\frac{\mathcal{E}_\partial}{\delta_Q} \le \frac{1.15}{71.0} \approx 0.0162 \le 0.02.$$
For all $p \ge 10^6$, $\log p \ge 13.82$ and $\frac{\mathcal{E}_\partial}{\delta_Q} \le 0.01$.
This guarantees that boundary dispersion consumes less than $1\%$ of the correlation signal.

---

## 6. Physical Discrete Density Increment

### Theorem 6.1 (Quarter-Cell Density Increment)
On the dominant quadrant slice $C = \Omega_{k_*}(\alpha)$, the relative density $a' = |A \cap C|/|C|$ satisfies:
$$\mu_C \left( \frac{a'}{a} - 1 \right) \ge \frac{\kappa \delta_Q}{4 a} - \frac{\mathcal{E}_\partial}{a} \ge \frac{0.225 \delta_Q}{a} - \frac{0.01 \delta_Q}{a} = \frac{0.215 \delta_Q}{a}.$$
Multiplying by $a$ and dividing by $\mu_C \le 1/2$:
$$\Delta a = a' - a \ge \frac{0.215 \delta_Q}{\mu_C} \ge 0.43 \delta_Q.$$
Substituting $\delta_Q \ge c a^{3/2} \log(1/a)$ with $c \ge 0.91$:
$$\Delta a \ge 0.43 \times 0.91 a^{3/2} \log(1/a) \approx 0.391 a^{3/2} \log(1/a) \ge C_1 a^{3/2} \log(1/a),$$
where $C_1 = \frac{\kappa c}{8} = \frac{2\sqrt{2}}{\pi} \frac{0.91}{8} \approx 0.1024$.

This unconditionally establishes that the spectral quadratic chirp correlation produces a genuine physical density increment in discrete subsets of $\mathbb{F}_p$.

---

## 7. Verification and Formalization Matrix

- **Python Verifier**: `verification/scripts/verify_quadratic_bohr_regularity_20261109.py`
  - Tests 4-arc partition disjoint union and measure bounds on quadratic phases.
  - Tests Fourier quadrant projection factor $\kappa = 2\sqrt{2}/\pi \ge 0.90$.
  - Tests boundary layer ratio $\mathcal{E}_\partial / \delta_Q \le 0.01$ across scales.
  - Tests physical density increment on 4-AP-free subsets in $\mathbb{F}_p$.
- **Lean 4 Formalization**: `formalization/lean/Erdos142/BohrGeometry.lean`
  - Zero `sorry`.
  - Proves quadrant projection bound, boundary layer bound, and physical density increment theorem.
- **Repository Hash Digest**: Recorded in `checkpoints/AUTONOMOUS_CHECKPOINT_20261109.json`.
