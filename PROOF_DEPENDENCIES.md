> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The material below preserves the earlier research record. Later estimates and their dependencies are described in the study guide.

> **11 December 2026 correction.** The implication from the September preprint to the local target bypasses the November recurrence. Within the independent argument, the full-frame coefficient estimate fails. A signed residual estimate or a sufficiently strong selected phase is still needed. [Current proof](docs/audits/LOCAL_TARGET_20261211.md) · [Spectral obstruction](docs/audits/CR26_CANONICAL_CEILING_20261211.md) · [Conditional increment](docs/audits/GEOMETRY_20261211.md)
>
> The material below records the earlier state of the argument.

# Proof dependencies

**Status: OPEN; outcome D, partial results only.** Updated 9 November 2026.
The local target `r_4(N)=o(N/log N)`, DIRECT-Q-GAIN, P12 and W8 remain
unproved. The October 21 closure and effective-rate claims are withdrawn
because of missing proof steps, not merely pending external peer review.

Read the [authoritative proof correction](docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md) and
[current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261109.json).

The exact Boolean expansion, weighted pair near-positivity, twelve-slot
7/11 terminal ceiling under M13, completion projection identities, and
quartic covariance identity remain available with their stated hypotheses.
The October 19 positive-density reduction explicitly invokes classical
qualitative four-term Szemerédi and supplies no quantitative rate. The
October 19 covariance obstruction contains a 4-AP and does not refute P12.

The valid tight-frame identity and triangle-inequality certificate do not
prove phase concentration or a small coefficient norm. Completion-mean
positivity on the eligible domain and the small/zero-mean alternative are
unresolved. The new correction proves the universal Boolean chirp fourth
moment identity and records finite counterchecks to auxiliary overclaims.

Dependency chain: exact frame and completion identities -> MISSING residual
and spectral concentration bounds -> MISSING DIRECT-Q-GAIN -> conditional
increment iteration -> local target. The first arrow has not been proved.
The proposed explicit rate and higher-degree selection claims depend on
that missing arrow and are not established. Qualitative Szemerédi is an
external classical input only to the positive-density branch reduction.

## October 23 research continuation

The new note contains a Mermaid dependency graph and all residual/diagonal definitions. Shortest route: prove P12/W8 under failed selection on reachable hosts, contradict the AP counting identity, then use the proved direct-cell iteration and terminal bound. Alternatively prove DIRECT-Q-GAIN. Completion methods must resolve both mean regimes.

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

## Previous record

The [superseded pre-correction version](history/proof_audit_20261021/before_updates/PROOF_DEPENDENCIES.md) is preserved verbatim. Earlier dated sources remain in [docs/audits/](docs/audits/) and [history/](history/).
