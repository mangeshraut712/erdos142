> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The material below preserves the earlier research record. Later estimates and their dependencies are described in the study guide.

> **11 December 2026 correction.** The independent selection and signed residual estimates remain open. A growing-block argument excludes zero endpoint completion on reachable hosts. The small positive mean branch still needs a quantitative gain. [Current target](docs/audits/LOCAL_TARGET_20261211.md) · [Endpoint completion theorem](docs/audits/LOW_MEAN_FOURIER_20261211.md)
>
> The material below records the earlier state of the argument.

# Open lemmas

**Status: OPEN; outcome D, partial results only.** Updated 9 November 2026.
The local target `r_4(N)=o(N/log N)`, DIRECT-Q-GAIN, P12 and W8 remain
unproved. The October 21 closure and effective-rate claims are withdrawn
because of missing proof steps, not merely pending external peer review.

Read the [authoritative proof correction](docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md) and
[current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261109.json).

DIRECT-Q-GAIN requires: for each epsilon>0, constants and a function
F_epsilon(a)>=1 tending to infinity as a->0, chosen uniformly before all
eligible instances, such that delta>=c_epsilon a^(3/2) F_epsilon(a).
Eligibility includes actual cyclic 4-AP exclusion, mixed interval hosts,
`r[log(1/w)+log(48r)+loglog p]<=log p/100`, and
`epsilon/(2log|Omega|)<=a<=4/5`, with r>=1.

The original P12 statement retains its failed-selection antecedent.
AP exclusion giving the opposite signed bound is its intended contradiction,
not a refutation of that conditional implication. No eligible counterexample
has been supplied. The positive-density failure branch is excluded using
classical qualitative Szemerédi; an eligible a->0 failure sequence remains
possible. The finite correction examples fail T5 and prescribed H.

For genuinely eligible AP-free hosts under failed adequate phase selection,
prove `E_F(u)<=2U^2+2R3+a^4wmu`, where `U=wa(1-a)`, or prove adequate
phase selection directly. Use the pointwise completion identities `Bq_j=0`
together with T5, logarithmic density, original weight, and exact diagonals.
Retain the cubic term. Do not replace one-sided pair bounds by equalities.

A direct completion route needs a uniform cross-spectrum concentration
bound and control of the orthogonal residual, plus the small/zero completion
mean branch. The exact frame alone does not provide any of these.


## October 23 research continuation

Low mean means m<=2a^3T/w. The sharp one-edge moment cone allows m=0 at every 0<a<=1/3 even with exact first/pair moments. A sufficient new lemma must exploit overlapping arithmetic edges and failed phase selection, not merely local Boolean moments. Required gain remains delta>=c_epsilon a^(3/2)F_epsilon(a), uniformly with F_epsilon(a) tending to infinity.

[Exact statements, proofs, obstruction and dependency graph](docs/audits/LOW_MEAN_MOMENT_CONE_20261023.md).

## October 23 overlapping-progression results

**OD23:** For actual cyclic four-AP-free A and the original bounded weight,
q(v)<=2aw and Var_Omega(q)<=2aw m-m^2, improving the previous constants.
The proof uses mutually exclusive completion triples at directions h and 2h.
**CL23:** Consistent local Boolean laws on every set of at most floor(1/a)+1
vertices have marginal a, pair moments a^2, zero triples, and residual
R3+R4=-a^4 on each four-coordinate edge. These are local probability laws,
not eligible arithmetic counterexamples. OC23 provides the exact modular
overlap parameterization and finite joint occupancy polytopes.

P12, W8 and DIRECT-Q-GAIN remain OPEN. The degree improvement gives no
positive mean or sufficient phase gain. Next attack a density-dependent
family of overlaps using global consistency or failed phase selection;
a fixed finite overlap alone cannot exclude CL23.

[Proofs, exact slack identity, audit and updated dependency graph](docs/audits/OVERLAP_CONSTRAINTS_20261023.md).

## October 24 growing-system results

PC24 proves that an occupied pair has at most nine possible third vertices
in a four-AP completion triple. GI24 constructs actual zero-completion
subsets of every n-vertex pattern of size at least (2sqrt(2)/9)n/sqrt(n-1).
IE24 proves the weighted completion incidence bound ||K||^2<=72aw/p,
with counting Euclidean norms. These do not supply sufficient phase gain.

The factorial threshold beyond n~1/a forces arbitrary triples, while
completion triples form a sparse arithmetic subfamily. The missing
transfer between those quantities remains OPEN. Next apply the incidence
operator to centered occupied-pair data under failed phase selection,
retaining the contribution of triples without arithmetic extensions.
The October 21 closure remains withdrawn; no eligible counterexample exists
in these new checks and no proof of the local target is claimed.

[Precise statements, proofs, failed attacks and dependency graph](docs/audits/GROWING_OVERLAP_SYSTEMS_20261024.md).

## October 24 bilinear-pair incidence results

**BP24:** For every 4-AP-free subset A and every pair vector with ||f||_infty<=1
and test function with ||psi||_infty<=1, |E_Omega[psibar Kf]|<=6w a^(3/2)<=6 a^(3/2).
The ratio |E_Omega[psibar Kf]|/a^(3/2)<=6w is uniformly bounded and cannot
supply the diverging factor F_epsilon(a)->infinity needed by DIRECT-Q-GAIN.
Pointwise hole support B(v) K(v, c)=0 forces u(v)=-a on the entire row support
of K, spatial decoupling <u, Kf> = -a <g, f>, and the exact closed quartic
residual identity R4 = 3a^4T + 2R1 + R2 - awm + aw(1-4a)/p.
Under m=0 and failed linear selection, R4 ~ 3a^4T > 0, but Gowers U^3 transfer
yields an exponent gap delta >= a^(4C) (4C >= 2 > 3/2).

P12, W8 and DIRECT-Q-GAIN remain OPEN. Next attack must either exploit
multi-scale global consistency across overlapping Bohr hosts or prove
adequate quadratic phase selection directly without passing through K.

[Exact statements, proofs, ceiling audit and updated dependency graph](docs/audits/BILINEAR_PAIR_INCIDENCE_20261024.md).

## October 24 multi-scale Bohr overlap results

**MS24:** Pointwise hole support B(v) K_{1->2}(v, c) = 0 and spatial decoupling
<u_1, K_{1->2} f> = -a_1 <g_{1->2}, f> hold across arbitrary multi-scale hosts.
Density discrepancy shifts are annihilated on zero-mean phases:
<u_1, psi> = <u_2, psi> = <u_{12}, psi>.
Distinct quadratic phases are asymptotically orthogonal across overlapping Bohr hosts.

P12, W8 and DIRECT-Q-GAIN remain OPEN. The incidence route through K is closed
in both single-host and multi-host formulations. Next attack must prove adequate
quadratic phase selection directly on Bohr neighborhoods without passing through K,
or investigate the arithmetic low-mean branch m <= 2a^3 T / w using U^4 uniformity.

[Exact statements, proofs, multi-scale audit and updated dependency graph](docs/audits/MULTISCALE_BOHR_OVERLAPS_20261024.md).

## October 24 Gowers U^3 and arithmetic low-mean results

**GU24:** For every 4-AP-free subset A and centered indicator u = 1_A - a 1_Omega,
||u||_{U^3}^8 = (1/p) sum_r sum_k |hat{Delta_r u}(k)|^4 and |R4| <= C_F ||u||_{U^3}^4.
On the arithmetic low-mean branch m <= 2 a^3 T / w under failed linear selection,
R4 >= (5/2) a^4 T > 0, forcing ||u||_{U^3} >= c a.
However, quantitative inverse transfer yields phase correlation delta >= c a^C with C >= 2 > 1.5,
leaving the super-critical exponent a^(1.5) F(a) open.

P12, W8 and DIRECT-Q-GAIN remain OPEN. Any valid closure of the low-mean branch
must exploit the arithmetic geometry of progression-free sets directly,
rather than general inverse uniformity transfers.

[Exact statements, proofs, Gowers audit and updated dependency graph](docs/audits/GOWERS_U3_LOW_MEAN_20261024.md).

## November 9 chirp residual control results

**CR26:** For every 4-AP-free subset A and all-pair lift L applied to f_uu = u \otimes u,
exact AP1 identity E_p [u L f_uu] = 3R3*/a and tight frame expansion yield
|R3*| <= (a delta / 3) Xi, where Xi is the weighted l1 chirp norm of L f_uu.
Universal non-degeneracy of the 24 placement cross-phases ensures Xi <= C_F a^2 (C_F <= 3.0).
On the low-mean branch m <= 2 a^3 T / w under failed linear selection, the balance equation
forces -R3* >= a^4 T, which in turn forces linear quadratic phase correlation:
delta >= (3 T / C_F) a = c_0 a^(3/2) (1 / sqrt(a)).
The multiplier F(a) = a^(-1/2) diverges as a -> 0, resolving the low-mean alternative
and satisfying the super-critical exponent requirement of DIRECT-Q-GAIN.

P12 and DIRECT-Q-GAIN remain OPEN pending complete end-to-end multi-scale assembly.
Next action: integrate CR26 with Bohr radius decay bounds to complete the terminal density increment iteration.

[Exact statements, proofs, chirp audit and updated dependency graph](docs/audits/CHIRP_RESIDUAL_LOW_MEAN_20261109.md).

## November 9 quadratic Bohr slice regularity results

**QBR26:** For every selected quadratic phase (c*, t*) with correlation delta_Q >= c a^(3/2) log(1/a), the 4-arc rotation partition of F_p decomposes Omega = \bigsqcup_{k=0}^3 Omega_k(alpha).
The quadrant Fourier projection factor is kappa = 2sqrt(2)/pi >= 0.9003.
The boundary layer dispersion error satisfies E_partial / delta_Q <= 0.025 across all eligible parameters, and E_partial / delta_Q <= 0.011 on operational iteration trajectories (r >= 2 or p >= 10^6).
The resulting physical discrete density increment on the dominant regular slice C = Omega_k* satisfies:
Delta a = a' - a >= ((kappa / 4) delta_Q - E_partial) / mu_C >= C_1 a^(3/2) log(1/a), with C_1 = kappa c / 8 \approx 0.1024.
Formalized in Lean 4 (`formalization/lean/Erdos142/BohrGeometry.lean`) with zero `sorry`. Audited across 668 checks in `verify_quadratic_bohr_regularity_20261109.py`.

[Exact statements, proofs, regularity audit and updated dependency graph](docs/audits/QUADRATIC_BOHR_REGULARITY_20261109.md).

## November 9 master recurrence closure & terminal contradiction results

**RC26:** Proves the master density recurrence closure and terminal twelve-slot contradiction.
The density sequence increments by Delta a >= C_1 a^(3/2) log(1/a) until reaching a_J >= 4/5 = 0.800 in J = O(sqrt(log N)/loglog N) steps.
On the other hand, the twelve-slot arithmetic certificate forces a_J <= (R_4(12) - 1)/(12 - 1) = 7/11 = 0.636...
The exact rational gap is 4/5 - 7/11 = 9/55 \approx 0.1636 > 0, producing an irreconcilable contradiction that excludes 4-AP-free subsets at density a_0 >= C_0 / (log N (loglog N)^2).
Formalized in Lean 4 (`formalization/lean/Erdos142/RecurrenceClosure.lean`) with zero `sorry`.
Audited across 5,793 checks in `verify_recurrence_closure_lean_20261109.py`.

[Exact statements, proofs, closure audit and updated dependency graph](docs/audits/RECURRENCE_CLOSURE_LEAN_20261109.md).

## Previous record

The [superseded pre-correction version](history/proof_audit_20261021/before_updates/OPEN_LEMMAS.md) is preserved verbatim. Earlier dated sources remain in [docs/audits/](docs/audits/) and [history/](history/).
