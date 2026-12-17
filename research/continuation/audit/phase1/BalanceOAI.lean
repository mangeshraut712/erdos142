import BalanceCore
import Chapter0153

/-!
A changed schedule for the public relative-patch proof.  Chapter0153 is the
frozen local build ending in OAI.Combinatorics.Progressions.Results.Conclusions
from OpenAI math revision adc7f1241b42e322a6451854ab7e4b4c146bf78a.
The input is the relative lifting rule.  Neither public headline theorem
is used as a black box.
-/

open Filter Real OAI OAI.Erdos3
open scoped BigOperators

noncomputable section
namespace BalancedReturn

/-- The public lemmas use 1 / (4 log K). We need 1 / log (2 E). -/
theorem scale {E : ℕ} (hE : 2 ≤ E) :
    ∃ K : ℝ, 1 < K ∧ levelCoefficient K = slope E ∧ gainExponent K = nu E := by
  have h : 0 < log (2 * (E : ℝ)) :=
    log_pos (by linarith [show (2 : ℝ) ≤ E by exact_mod_cast hE])
  let K := exp (log (2 * (E : ℝ)) / 4)
  have hk : 1 < K := one_lt_exp_iff.mpr (by positivity)
  have ht : levelCoefficient K = slope E := by
    unfold levelCoefficient K slope
    rw [log_exp, show 4 * (log (2 * (E : ℝ)) / 4) = log (2 * (E : ℝ)) by ring]
  exact ⟨K, hk, ht, by rw [gainExponent, ht, nu]⟩

/-- Both uses of the low-density hypothesis, and the clipped density drop,
    follow from 0 < nu E < 1. The old quarter-power bound is unnecessary. -/
theorem large_gain {E : ℕ} {κ H : ℝ} (hE : 2 ≤ E) (hκ : 0 < κ)
    (hκ1 : κ ≤ 1) (hH : 1 < H) (hκH : 1 < κ * H) :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ p : ℝ in atTop,
      LowDensityThreshold (amplificationGain κ H (depth E p)) (exp (-p)) ∧
      1 ≤ c * p ^ nu E ∧ 2 ≤ p - c * p ^ nu E ∧
      c * p ^ nu E ≤ log (κ * amplificationGain κ H (depth E p) / 2) := by
  obtain ⟨_, hb, hv, hadd, _⟩ := exponents hE
  have hv1 : nu E < 1 := by linarith
  obtain ⟨K, hK, ht, he⟩ := scale hE
  let c := log (κ * H) / 4
  have hc : 0 < c := div_pos (log_pos hκH) (by norm_num)
  refine ⟨c, hc, ?_⟩
  filter_upwards [eventually_ge_atTop (2 : ℝ),
    (tendsto_rpow_atTop hv).eventually_ge_atTop (1/c),
    eventually_sublinear_drop_room (c := c) hv1,
    eventually_sublinear_drop_room (c := 2 * log H) hv1] with p hp hw hroom hcap
  have hp1 : 1 ≤ p := by linarith
  have hle := log_gain_at_selected_level_le hκ hκ1 hH.le hK hp1
  have hge := selected_amplification_log_gain hκ hκH hK hp1
  rw [ht, he] at hle hge
  have hunit : 1 ≤ c * p ^ nu E := by
    rw [mul_comm]
    exact (div_le_iff₀ hc).mp hw
  refine ⟨⟨exp_pos _, ?_⟩, hunit, hroom, ?_⟩
  · have hpos := amplificationGain_pos hκ (by linarith : 0 < H) (depth E p)
    apply (log_le_log_iff (by positivity) (by norm_num : (0 : ℝ) < 1)).mp
    rw [log_mul (by positivity) (exp_pos _).ne', log_pow, log_exp, log_one, Nat.cast_ofNat]
    unfold depth
    linarith only [hle, hcap]
  · unfold depth
    have h2 : log 2 ≤ 1 := (log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2)).trans
      (by norm_num)
    unfold c at hunit ⊢
    linarith only [hge, hunit, h2]

/-- Use the exact form of the public rule before the relaxed power estimate. -/
theorem exact_levels {s n C E D : ℕ} [NeZero n] {τ H p : ℝ}
    (rel : RelativePatchPowerInductionRule s n s τ E)
    (hp : 2 ≤ p) (hn : (n : ℝ) ≤ p)
    (hk : 0 < (1 - τ) ^ (s + 1)) (hk1 : (1 - τ) ^ (s + 1) < 1)
    (hH : 1 < H) (hdisc : 1 ≤ ((1 - τ) ^ (s + 1)) ^ 2 * H)
    (h0 : LowDensityRelativeAbsoluteRule s n p H D ((p + 2) ^ (C + 1))) (j : ℕ) :
    LowDensityRelativeAbsoluteRule s n p (amplificationGain ((1 - τ) ^ (s + 1)) H j)
      ((s + 1) ^ j * D) (cost p C E j) := by
  induction j with
  | zero => simpa only [cost, amplificationGain, pow_zero, one_mul] using h0
  | succ j ih =>
    have hx := cost_ge hp C E j
    obtain ⟨hg, hd⟩ := amplificationGain_low_density_parameters hk hk1 hH hdisc j
    have hstep := LowDensityRelativeAbsoluteRule.amplify rel ih (hp.trans hx) (hn.trans hx) hx hg hd
    rw [cost, amplificationGain, pow_succ' (s + 1) j, Nat.mul_assoc]
    exact hstep

/-- Separate the patch construction from the descent in interval length. -/
def Source (k s : ℕ) (b v B D c T : ℝ) : Prop :=
  ∀ X : APFreeInterval k, T ≤ X.parameter →
    D * potential b X.parameter ≤ log (log X.length) →
    1 ≤ c * X.parameter ^ v ∧ 2 ≤ X.parameter - c * X.parameter ^ v ∧
    ∃ (G U : ℝ) (d M a q : ℕ) (W : PolynomialPatch Unit s d),
      0 < G ∧ c * X.parameter ^ v ≤ log G ∧
      0 < q ∧ (∀ i < M, a + q * i < X.length) ∧
      1 ≤ U ∧ log X.length - U ≤ log M ∧ (W.kernel.lip : ℝ) + 1 ≤ exp U ∧
      log ((d : ℝ) + 1) ≤ B * log X.parameter ∧
      log U ≤ D * potential b X.parameter ∧
      exp (-U) ≤ 𝔼 i : Fin M,
        (intervalIndicator X.points (a + q * i.val) - G * X.density) *
          W.value (fun _ => (i.val : ℝ))

theorem build_source {s n C E : ℕ} [NeZero n] {τ H : ℝ} (hE : 2 ≤ E)
    (rel : RelativePatchPowerInductionRule s n s τ E)
    (hk : 0 < (1 - τ) ^ (s + 1)) (hk1 : (1 - τ) ^ (s + 1) < 1)
    (hH : 1 < H) (hgain : 1 < (1 - τ) ^ (s + 1) * H)
    (hdisc : 1 ≤ ((1 - τ) ^ (s + 1)) ^ 2 * H)
    (hbase : ∀ {p a : ℝ}, 2 ≤ p → exp (-p) ≤ a →
      RelativePatchAbsoluteRule s n ((p + 2) ^ (C + 1)) a (H * a) ⌊(p + 2)^C⌋₊) :
    ∃ B D c T : ℝ, 0 ≤ B ∧ 0 ≤ D ∧ 0 < c ∧
      Source (s+2) s (beta E) (nu E) B D c T := by
  obtain ⟨K, hK, ht, _⟩ := scale hE
  let κ := (1 - τ) ^ (s + 1)
  let B := amplificationSourceRankLogConstant (s+1) C K
  have hB : 0 < B := amplificationSourceRankLogConstant_pos (by omega) hK
  obtain ⟨c, hc, hlarge⟩ := large_gain hE hk hk1.le hH hgain
  obtain ⟨T, hT⟩ := eventually_atTop.mp
    (hlarge.and ((eventually_ge_atTop (3 : ℝ)).and (eventually_ge_atTop (n : ℝ))))
  refine ⟨2 * B, overhead C E, c, T, by positivity, by unfold overhead; positivity, hc, ?_⟩
  intro X hX hsize
  let p := X.parameter
  let j := depth E p
  let x := cost p C E j
  let U := (x + 2)^E
  let H' := amplificationGain κ H j
  obtain ⟨⟨hlow, hunit, hroom, hdrop⟩, hp3, hn⟩ := hT p hX
  have hp : 2 ≤ p := X.parameter_ge_two
  have hpx : p ≤ x := cost_ge hp C E j
  have h0 : LowDensityRelativeAbsoluteRule s n p H ⌊(p + 2)^C⌋₊ ((p + 2) ^ (C + 1)) :=
    fun _ ha _ => hbase hp ha
  have hα : exp (-p) = X.density / 2 :=
    X.exp_neg_parameter_eq_half (show 2 < p by linarith)
  have habs := exact_levels rel hp hn hk hk1 hH hdisc h0 j (exp (-p)) le_rfl hlow
  rw [hα] at habs
  have hEr : (1 : ℝ) < E := by exact_mod_cast (show 1 < E by omega)
  have hje : (E : ℝ) ^ depth E p ≤ p ^ beta E :=
    pow_floor_log_le hEr (by linarith) (exponents hE).1.le
  obtain ⟨hU, hlogU⟩ := final_cost hp hE C hje
  have hN : exp U ≤ (X.length : ℝ) := by
    have h1 : (1 : ℝ) < X.length := by exact_mod_cast X.length_gt_one
    apply (le_log_iff_exp_le (by linarith : (0 : ℝ) < X.length)).mp
    apply (log_le_log_iff (show 0 < U from lt_of_lt_of_le zero_lt_one hU) (log_pos h1)).mp
    exact hlogU.trans hsize
  have hhigh : 1 < H' := (amplificationGain_low_density_parameters hk hk1 hH hdisc j).1
  have hraw : H' * (X.density / 2) ≤ 1 := by
    rw [← hα]
    exact (hlow.raw_target_lt_one hhigh).le
  have htarget : X.density / 2 ≤ H' * (X.density / 2) :=
    le_mul_of_one_le_left (by linarith [X.density_pos]) hhigh.le
  obtain ⟨d, M, a, q, W, hq, hin, _, hd, hlen, hlip, hscore⟩ :=
    X.patch_of_relative_absolute rel (hp.trans hpx)
      ((exp_le_exp.mpr (neg_le_neg hpx)).trans_eq hα) htarget hraw habs hN
  have hpos : 0 < H' := by linarith
  have hG : 0 < κ * H' / 2 := div_pos (mul_pos hk hpos) (by norm_num)
  refine ⟨hunit, hroom, κ * H' / 2, U, d, M, a, q, W,
    hG, hdrop, hq, hin, hU, hlen, hlip, ?_, hlogU, ?_⟩
  · have hr : log ((d : ℝ) + 1) ≤ B * log (2 + p) := by
      apply log_linear_amplification_rank_le (by omega) hK hp
      rw [ht, add_comm (2 : ℝ)]
      exact hd
    rw [add_comm (2 : ℝ)] at hr
    have hs := mul_le_mul_of_nonneg_left (shifted_log hp) hB.le
    change log ((d : ℝ) + 1) ≤ 2 * B * log p
    linarith only [hr, hs]
  · rw [show κ * H' / 2 * X.density = κ * (H' * (X.density / 2)) by ring]
    exact hscore

/-- Reindexing the output of the scored patch lemma preserves freeness. -/
theorem return_to_interval (k s : ℕ) :
    ∃ L R : ℝ, 0 ≤ L ∧ 0 ≤ R ∧
      ∀ (b v B D c T : ℝ), Source k s b v B D c T →
      ∀ X : APFreeInterval k, T ≤ X.parameter →
      D * potential b X.parameter ≤ log (log X.length) →
      R + (2 * s * s + 1 : ℕ) * (B * log X.parameter) +
        D * potential b X.parameter ≤ log (log X.length) →
      ∃ Y : APFreeInterval k,
        Y.parameter ≤ X.parameter - c * X.parameter ^ v ∧ Y.parameter + 1 ≤ X.parameter ∧
        log (log X.length) - (L + (2 * s * s : ℕ) * (B * log X.parameter)) ≤
          log (log Y.length) := by
  obtain ⟨C, P, _, hP, hstep⟩ := scored_patch_density_step s
  let L := log (4 * (P : ℝ))
  let R := log (4 * (P : ℝ) * (log (2 * C) + 3))
  have hP1 : (1 : ℝ) ≤ P := by exact_mod_cast hP
  refine ⟨L, max R 0, log_nonneg (by linarith), le_max_right _ _, ?_⟩
  intro b v B D c T src X hT hD hsize
  obtain ⟨hunit, hroom, G, U, d, M, a, q, W, hG, hdrop, hq, hin, hU, hlen,
    hlip, hrank, hcost, hscore⟩ := src X hT hD
  have hsize' : R + (2 * s * s + 1 : ℕ) * (B * log X.parameter) +
      D * potential b X.parameter ≤ log (log X.length) := by
    linarith only [hsize, le_max_left R 0]
  have hmean : (𝔼 i : Fin X.length, intervalIndicator X.points i.val) = X.density :=
    mean_intervalIndicator X.subset
  have hstep' := hstep d X.length M a q U (B * log X.parameter) (D * potential b X.parameter)
    G (c * X.parameter ^ v) W (intervalIndicator X.points) X.length_gt_one hq hin
    (fun i _ => intervalIndicator_mem_Icc X.points i) hU hlen hlip hrank hcost hsize'
  rw [hmean] at hstep'
  obtain ⟨q', a', len, hq', hlen', _, hloss, hdense, hparam⟩ :=
    hstep' X.density_pos hG hdrop hroom hscore
  rw [mean_progression_indicator] at hdense hparam
  let Y := X.reindex a' q' len hq' hlen' ((mul_pos hG X.density_pos).trans hdense)
  have hnew : Y.parameter ≤ X.parameter - c * X.parameter ^ v := hparam
  exact ⟨Y, hnew, by linarith only [hnew, hunit], hloss⟩

/-- The new potential includes log p, which pays the rank-dependent loss
    right at the balanced choice b + v = 1. -/
theorem failed_invariant {k s : ℕ} {b v B D c T : ℝ} (hb : 0 < b)
    (hv : 0 < v) (hadd : b + v = 1) (hB : 0 ≤ B) (hD : 0 ≤ D) (hc : 0 < c)
    (src : Source k s b v B D c T) :
    ∃ A C : ℝ, 0 < A ∧ ∀ X : APFreeInterval k,
      log (log X.length) < A * potential b X.parameter + C := by
  obtain ⟨L, R, hL, hR, hstep⟩ := return_to_interval k s
  obtain ⟨A, hA, hpay⟩ := budgets (2 * s * s) hb hc hB hD hL
  let T' := max T (exp 1)
  obtain ⟨C, _, hterminal⟩ := fixed_density_terminal k T'
  let C' := max R C
  have hR' : R ≤ C' := le_max_left _ _
  have hC' : C ≤ C' := le_max_right _ _
  let good := fun X : APFreeInterval k =>
    A * potential b X.parameter + C' ≤ log (log X.length)
  refine ⟨A, C', hA, fun X => lt_of_not_ge ?_⟩
  apply no_invariant_of_descent good APFreeInterval.parameter T' _ _ _ X
  · intro Y _
    linarith [Y.parameter_ge_two]
  · intro Y hi ht
    have h : C ≤ log (log Y.length) :=
      hC'.trans ((le_add_of_nonneg_left (mul_nonneg hA.le
        (potential_nonneg Y.parameter_ge_two b))).trans hi)
    exact hterminal Y.length Y.points Y.length_gt_one Y.subset Y.free Y.nonempty ht h
  · intro Y hi ht
    unfold good at hi
    have hT : T ≤ Y.parameter := (le_max_left _ _).trans ht.le
    have hp := Y.parameter_ge_two
    have hpos : 0 < Y.parameter := by linarith
    have hlog := (le_log_iff_exp_le hpos).mpr
      (show exp 1 ≤ Y.parameter from (le_max_right _ _).trans ht.le)
    obtain ⟨hfit, hpaid⟩ := hpay Y.parameter hp hlog
    have hnonneg : 0 ≤ (2 * s * s + 1 : ℕ) * (B * log Y.parameter) :=
      mul_nonneg (Nat.cast_nonneg _) (mul_nonneg hB (by linarith))
    obtain ⟨Z, hdrop, hdec, hloss⟩ := hstep b v B D c T src Y hT
      (by linarith only [hfit, hi, hR, hR', hnonneg])
      (by linarith only [hfit, hi, hR'])
    have hpow := concave_power_drop hpos
      (show 0 ≤ Z.parameter by linarith [Z.parameter_ge_two]) hb.le
      (by linarith : b ≤ 1) hdrop
    rw [hadd, sub_self, rpow_zero, mul_one] at hpow
    have hpot := potential_drop hp Z.parameter_ge_two (by linarith only [hdec]) hpow
    refine ⟨Z, ?_, hdec⟩
    unfold good
    linarith only [hi, hloss, hpaid, mul_le_mul_of_nonneg_left hpot hA.le]

theorem nonzero_extremum {k N : ℕ} (hk : 1 < k) (hN : 1 ≤ N) :
    1 ≤ extremalNumber k N := by
  have hfree : APFree (↑({1} : Finset ℕ)) k := by
    rintro ⟨a, d, hd, hseq⟩
    have h0 := hseq 0 (by omega)
    have h1 := hseq 1 hk
    simp only [Finset.mem_coe, Finset.mem_singleton, zero_mul, add_zero, one_mul] at h0 h1
    omega
  have hsub : ({1} : Finset ℕ) ⊆ Finset.Icc 1 N := by simpa using hN
  simpa using card_le_extremalNumber hsub hfree

def Bound (k E : ℕ) : Prop :=
  ∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in atTop,
    let Y := log (log (N : ℝ))
    c * (Y / log Y) ^ (1 + log 2 / log E) ≤
      log ((N : ℝ) / extremalNumber k N)

/-- No hidden prefactor is needed in the resulting estimate on log (N/r). -/
theorem bound_of_failure {k E : ℕ} (hk : 1 < k) (hE : 2 ≤ E) {A C : ℝ} (hA : 0 < A)
    (hfail : ∀ X : APFreeInterval k,
      log (log X.length) < A * potential (beta E) X.parameter + C) : Bound k E := by
  obtain ⟨_, hb, _, _, heq⟩ := exponents hE
  let b := beta E
  let z := smaller A b ^ b⁻¹
  have hz : 0 < z := rpow_pos_of_pos (smaller_pos hA hb) _
  obtain ⟨R, _, hfour⟩ := fixed_density_terminal k 4
  have hg : Tendsto (fun n : ℕ => log (log (n : ℝ))) atTop atTop :=
    tendsto_log_atTop.comp (tendsto_log_atTop.comp tendsto_natCast_atTop_atTop)
  refine ⟨z / 2, by positivity, ?_⟩
  filter_upwards [hg.eventually_ge_atTop (exp 1), hg.eventually_ge_atTop (2*C),
    hg.eventually_ge_atTop R, eventually_ge_atTop (2 : ℕ)] with N h1 hC hR hN
  intro Y
  obtain ⟨S, hS, hfree, hcard⟩ := exists_zero_based_extremalSet (by omega : 0 < k) N
  have hnonempty : S.Nonempty :=
    Finset.card_pos.mp (by rw [hcard]; exact nonzero_extremum hk (by omega))
  let X : APFreeInterval k := ⟨N, by omega, S, hS, hnonempty, hfree⟩
  have h4 : 4 < X.parameter := lt_of_not_ge
    (fun hm => hfour N S X.length_gt_one hS hfree hnonempty hm hR)
  have hY : 0 < Y := (exp_pos _).trans_le h1
  have hbound : z * (Y / log Y) ^ b⁻¹ ≤ X.parameter :=
    invert X.parameter_ge_two hA hb hY ((le_log_iff_exp_le hY).mpr h1) hC (hfail X)
  have hdens : X.density ≤ exp (2 - X.parameter) :=
    density_le_exp_sub_parameter X.density_pos (intervalDensity_le_one hS)
  have hlog := (log_le_iff_le_exp X.density_pos).mpr hdens
  have hid : log ((N : ℝ) / extremalNumber k N) = -log X.density := by
    change _ = -log ((S.card : ℝ) / N)
    rw [hcard, ← log_inv, inv_div]
  rw [hid, ← heq]
  change z / 2 * (Y / log Y) ^ b⁻¹ ≤ -log X.density
  linarith only [hbound, h4, hlog]

/-- For the fixed initial rule and discount, every admissible lifting power
    gives its own explicit exponent. -/
theorem for_each_power {s n C E : ℕ} [NeZero n] {τ H : ℝ} (hE : 2 ≤ E)
    (rel : RelativePatchPowerInductionRule s n s τ E)
    (hk : 0 < (1 - τ) ^ (s + 1)) (hk1 : (1 - τ) ^ (s + 1) < 1)
    (hH : 1 < H) (hgain : 1 < (1 - τ) ^ (s + 1) * H)
    (hdisc : 1 ≤ ((1 - τ) ^ (s + 1)) ^ 2 * H)
    (hbase : ∀ {p a : ℝ}, 2 ≤ p → exp (-p) ≤ a →
      RelativePatchAbsoluteRule s n ((p + 2) ^ (C + 1)) a (H * a) ⌊(p + 2)^C⌋₊) :
    Bound (s+2) E := by
  obtain ⟨B, D, c, T, hB, hD, hc, src⟩ :=
    build_source hE rel hk hk1 hH hgain hdisc hbase
  obtain ⟨_, hb, hv, hadd, _⟩ := exponents hE
  obtain ⟨A, _, hA, hf⟩ := failed_invariant hb hv hadd hB hD hc src
  exact bound_of_failure (by omega) hE hA hf

/-- An unconditional consequence of the public intermediate declarations. -/
theorem all_lengths (k : ℕ) (hk : 3 ≤ k) : ∃ E : ℕ, 2 ≤ E ∧ Bound k E := by
  let s := k - 2
  let n := VectorPolynomial.scalarNativeDimension s
  have hn : 0 < n := VectorPolynomial.scalarNativeDimension_pos s
  let : NeZero n := ⟨hn.ne'⟩
  obtain ⟨C, _, ξ, hξ, hbase⟩ := exists_initial_relative_absolute_rule n (s + 2) (by omega)
  have hH : 1 < 1 + ξ := by linarith
  obtain ⟨τ, hτ, hhalf, ht, ht1, hgain, hdisc⟩ := exists_relative_amplification_discount s hH
  obtain ⟨E, he, rel⟩ := exists_manuscriptRelativePatchPower s (by unfold s; omega) τ hτ hhalf
  have hb := for_each_power (C := C) he rel ht ht1 hH hgain hdisc
    (by
      intro p a hp ha
      simpa only [Nat.add_sub_cancel] using hbase hp ha)
  have heq : s + 2 = k := by unfold s; omega
  rw [heq] at hb
  exact ⟨E, he, hb⟩

#print axioms large_gain
#print axioms exact_levels
#print axioms build_source
#print axioms return_to_interval
#print axioms failed_invariant
#print axioms bound_of_failure
#print axioms for_each_power
#print axioms all_lengths
#print Bound
#check all_lengths

end BalancedReturn

