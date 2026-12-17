import PowerPath

/-! Two Cauchy inequalities replace Fourier analysis, and are valid
for signed functions. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]
set_option maxHeartbeats 1100000

def corr (f : G → ℝ) (t : G) : ℝ := ∑ x, f x * f (x+t)

theorem mixed (f g : G → ℝ) :
    energy (sm f g) = ∑ t, corr f t * corr g t := by
  have e (s : G) : sm f g s ^ 2 = ∑ x, ∑ t,
      f x * f (x+t) * (g (s-(x+t)) * g (s-x)) := by
    rw [pow_two, sm, sum_mul]
    refine sum_congr rfl ?_
    intro x _
    rw [mul_sum]
    symm
    apply Fintype.sum_equiv (Equiv.addLeft x)
    intro t
    change _ = f x * g (s-x) * (f (x+t) * g (s-(x+t)))
    ring
  simp only [energy,e]
  conv_rhs =>
    arg 2
    ext t
    rw [corr, sum_mul]
  rw [sum_comm, sum_comm (f := fun t x => f x * f (x+t) * corr g t)]
  apply sum_congr rfl
  intro x _
  rw [sum_comm]
  apply sum_congr rfl
  intro t _
  rw [← mul_sum]
  apply congrArg (fun z => f x * f (x+t) * z)
  apply Fintype.sum_equiv (Equiv.subRight (x+t))
  intro s
  change _ = g (s-(x+t)) * g (s-(x+t)+t)
  rw [show s-(x+t)+t=s-x by abel]

theorem corr_energy (f : G → ℝ) : energy (corr f) = fourth f := by
  rw [fourth,mixed]
  simp only [energy,pow_two]

theorem mixed_cs (f g : G → ℝ) :
    energy (sm f g) ^ 2 ≤ fourth f * fourth g := by
  rw [mixed, ←corr_energy, ←corr_energy]
  exact sum_mul_sq_le_sq_mul_sq univ _ _

theorem score_bound (f h : G → ℝ) :
    (∑ x, h x * score f x) ^ 4 ≤ fourth h * fourth f ^ 3 := by
  have cs : (∑ x, h x * score f x) ^ 2 ≤ energy (sm h f) * fourth f := by
    rw [← gradient]
    exact sum_mul_sq_le_sq_mul_sq univ _ _
  have a := pow_le_pow_left₀ (sq_nonneg _) cs 2
  rw [← pow_mul, mul_pow] at a
  apply a.trans
  apply (mul_le_mul_of_nonneg_right (mixed_cs h f) (sq_nonneg _)).trans
  exact le_of_eq (by ring)

theorem fourth_lower {f h : G → ℝ} {B : ℝ}
    (hQ : 0 < fourth f) (hb : 0 ≤ B)
    (hh : ∀ x, 0 ≤ h x) (hm : ∑ x, h x = B)
    (site : ∀ x, 0 < h x → fourth f / 2 ≤ score f x) :
    (B/2)^4 * fourth f ≤ fourth h := by
  have low : B * (fourth f / 2) ≤ ∑ x, h x * score f x := by
    rw [← hm,sum_mul]
    apply sum_le_sum
    intro x _
    rcases (hh x).eq_or_lt with hz|hz
    · simp [←hz]
    · exact mul_le_mul_of_nonneg_left (site x hz) hz.le
  apply (mul_le_mul_iff_left₀ (pow_pos hQ 3)).mp
  rw [show (B/2)^4 * fourth f * fourth f ^ 3 = (B * (fourth f / 2)) ^ 4 by ring]
  exact (pow_le_pow_left₀ (by positivity) low 4).trans (score_bound f h)

theorem sm_law {f g : G → ℝ} (hf : Law f) (hg : Law g) : Law (sm f g) :=
  ⟨fun _ => sum_nonneg fun _ _ => mul_nonneg (hf.1 _) (hg.1 _),
    (sum_average hf _).trans hg.2⟩

theorem sm_cap (f : G → ℝ) (s : G) : sm f f s ≤ energy f := by
  have h := sum_mul_sq_le_sq_mul_sq univ f (fun x => f (s-x))
  change sm f f s ^ 2 ≤ energy f * (∑ x, f (s-x)^2) at h
  have hh : (∑ x, f (s-x)^2) = energy f :=
    (Equiv.subLeft s).sum_comp (fun x => f x ^ 2)
  rw [hh] at h
  have en : 0 ≤ energy f := sum_nonneg (fun _ _ => sq_nonneg _)
  nlinarith

#print axioms mixed
#print axioms corr_energy
#print axioms mixed_cs
#print axioms score_bound
#print axioms fourth_lower
#print axioms sm_law
#print axioms sm_cap
end
end PowerPaths
