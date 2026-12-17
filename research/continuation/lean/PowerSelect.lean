import PowerKernel

/-! Sum over all possible translates with counting measure.
Jensen followed by Cauchy suffices for the fourth moment. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section

variable {G : Type*} [Fintype G]

theorem law_moment_pos {p : G → ℝ} (hp : Law p) : 0 < energy p := by
  apply lt_of_le_of_ne (sum_nonneg fun i _ => sq_nonneg (p i))
  intro he
  have ep : ∀ i, p i = 0 := by
    intro i
    have h : p i ^ 2 ≤ ∑ x, p x ^ 2 := single_le_sum
      (f := fun j => p j ^ 2) (fun _ _ => sq_nonneg _) (mem_univ i)
    rw [← he] at h
    nlinarith
  have h := hp.2
  simp [ep] at h

theorem fourth_holder {p b : G → ℝ} (hp : Law p) :
    (∑ x, p x * b x) ^ 4 ≤ energy p * ∑ x, b x ^ 4 := by
  have h := pow_le_pow_left₀ (sq_nonneg _) (jensen hp b) 2
  have k := sum_mul_sq_le_sq_mul_sq univ p (fun x => b x ^ 2)
  simp only [← pow_mul, Nat.reduceMul] at h k
  exact h.trans k

theorem chooseIndex {p b V : G → ℝ} {z U : ℝ} (hp : Law p)
    (hz : 0 < z) (hu : 0 ≤ U)
    (hv : ∀ c, 0 ≤ V c)
    (total : ∑ c, V c ≤ U)
    (correl : 2*z ≤ ∑ c, p c * b c) :
    ∃ c, z ≤ b c ∧ V c * z^4 ≤ b c ^ 4 * energy p * U := by
  let a c := if z ≤ b c then b c else 0
  have hnear (c : G) : b c ≤ a c + z := by
    dsimp [a]
    split <;> linarith
  have hlarge : z ≤ ∑ c, p c * a c := by
    have h := sum_le_sum (s := univ)
      (fun c _ => mul_le_mul_of_nonneg_left (hnear c) (hp.1 c))
    simp only [mul_add, sum_add_distrib, ← sum_mul, hp.2, one_mul] at h
    linarith
  have hfour := (pow_le_pow_left₀ hz.le hlarge 4).trans
    (fourth_holder (b := a) hp)
  obtain ⟨c,hc⟩ : ∃ c, z ≤ b c := by
    by_contra! he
    have hzero (c : G) : a c = 0 := ite_eq_right (not_le.mpr (he c))
    simp only [hzero, mul_zero, sum_const_zero] at hlarge
    linarith
  by_contra! no
  have less (i : G) (_ : i ∈ (univ : Finset G)) :
      a i ^ 4 * energy p * U ≤ V i * z ^ 4 := by
    by_cases hi : z ≤ b i
    · rw [show a i = b i from ite_eq_left hi]
      exact (no i hi).le
    · rw [show a i = 0 from ite_eq_right hi]
      simp only [zero_pow (by decide : (4:ℕ) ≠ 0), zero_mul]
      exact mul_nonneg (hv i) (by positivity)
  have ss : (∑ i, a i ^ 4 * energy p * U) < ∑ i, V i * z ^ 4 := by
    refine sum_lt_sum less ⟨c,mem_univ _,?_⟩
    rw [show a c = b c from ite_eq_left hc]
    exact no c hc
  rw [← sum_mul, ← sum_mul, ← sum_mul] at ss
  have sl := mul_le_mul_of_nonneg_right hfour hu
  have sr := mul_le_mul_of_nonneg_right total (show 0 ≤ z^4 by positivity)
  nlinarith only [sl,sr,ss]

variable [AddCommGroup G]

theorem entry_total {f g : G → ℝ} {w : G → G → ℝ} (hf : Law f)
    (hw : ∀ c x, 0 ≤ w c x) (cap : ∀ c x, w c x ≤ f x * |g (x+c)|) (x y : G) :
    ∑ c, w c y ^ 2 / f y * (w c x ^ 2 / omega g x y) ≤ f x^2 * f y := by
  by_cases h0 : f y = 0
  · simp [h0]
  have hy := lt_of_le_of_ne (hf.1 y) (Ne.symm h0)
  by_cases h : omega g x y = 0
  · simp [h, mul_nonneg (sq_nonneg (f x)) hy.le]
  have ha := lt_of_le_of_ne (omega_nn g x y) (Ne.symm h)
  simp only [div_mul_div_comm, ← sum_div]
  rw [div_le_iff₀ (mul_pos hy ha)]
  unfold omega
  simp only [mul_sum]
  refine sum_le_sum ?_
  intro c _
  have bound (i : G) : w c i ^ 2 ≤ f i ^ 2 * g (i+c)^2 := by
    simpa only [mul_pow, sq_abs] using pow_le_pow_left₀ (hw c i) (cap c i) 2
  apply (mul_le_mul (bound y) (bound x) (sq_nonneg _) (mul_nonneg (sq_nonneg _) (sq_nonneg _))).trans
  exact le_of_eq (by ring)

theorem total_cost {f g : G → ℝ} {w : G → G → ℝ} (hf : Law f)
    (hw : ∀ c x, 0 ≤ w c x) (cap : ∀ c x, w c x ≤ f x * |g (x+c)|) :
    ∑ c, VCost f g (w c) ≤ energy f := by
  simp only [VCost, row, mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ y, ∑ x, f x ^ 2 * f y := by
      refine sum_le_sum ?_
      intro y _
      rw [sum_comm]
      exact sum_le_sum fun x _ => entry_total hf hw cap x y
    _ = energy f := by simp only [← sum_mul, ← mul_sum, hf.2, mul_one, energy]

theorem translate {p f g : G → ℝ} {w : G → G → ℝ} {z : ℝ} (hf : Law f) (hp : Law p)
    (hz : 0 < z) (hw : ∀ c x, 0 ≤ w c x)
    (cap : ∀ c x, w c x ≤ f x * |g (x+c)|)
    (correl : 2*z ≤ ∑ c, p c * ∑ x, w c x) :
    ∃ c, z ≤ ∑ x, w c x ∧
        VCost f g (w c) * z^4 ≤ (∑ x, w c x)^4 * energy p * energy f :=
  chooseIndex hp hz (law_moment_pos hf).le (fun _ => cost_nn hf.1 _ _)
    (total_cost hf hw cap) correl

#print axioms fourth_holder
#print axioms chooseIndex
#print axioms entry_total
#print axioms total_cost
#print axioms translate
end
end PowerPaths
