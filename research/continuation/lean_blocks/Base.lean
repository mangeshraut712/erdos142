import BoxVolume
namespace Signed
open MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 600000
def mu : ℝ := 562123001/10^9
def scale : ℝ := 802533767/10^28
def rate : ℝ := 562123/1000000

theorem band_mass (C : Chart) (d : ℕ) (low : 5 ≤ d) (high : d ≤ 41) :
    scale * mu^d ≤ volume.real (massRegion C d) := by
  have hr : 1 ≤ 5*mu := by norm_num [mu]
  have e : scale * (5*mu)^41 ≤ 1/2 := by norm_num [scale,mu]
  have ha := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hr high)
    (by norm_num [scale] : 0 ≤ scale)).trans e
  rw [mul_pow] at ha
  apply le_trans _ (uniform_box C d low)
  apply le_of_mul_le_mul_right _ (by positivity : (0:ℝ) < 5^d)
  have id : (1/10:ℝ)*(1/5:ℝ)^(d-1)*5^d=1/2 := by
    have hp : (5:ℝ)^d=5^(d-1)*5 := by
      rw [← pow_succ,Nat.sub_add_cancel (by omega : 1 ≤ d)]
    rw [hp,div_pow,one_pow]
    field_simp
    ring
  rw [id]
  linarith only [ha]

theorem range_limit : (1/10:ℝ)*(1/5:ℝ)^41 < scale * mu^42 := by norm_num [scale,mu]

theorem tail_target (tail : ∀ d : ℕ, 42 ≤ d →
    scale * mu^d ≤ volume.real (massRegion concrete d)) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      (rate * m)^n ≤ A.card := by
  unfold rate
  refine conditionalTarget ?_ m hm
  intro d hd
  rcases le_or_gt 42 d with ge|lt
  · exact tail d ge
  · exact band_mass concrete d (by omega) (by omega)

#print axioms band_mass
#print axioms range_limit
#print axioms tail_target
end
end Signed
