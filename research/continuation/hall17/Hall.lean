import Mathlib.Tactic.Linarith

namespace Hall
theorem pair (u v r nu : ℤ) (hu : nu ≤ u) (hv : nu ≤ v)
    (cover : u + v - nu ≤ r) :
    |u-v| ≤ u+v-2*nu ∧ u+v-2*nu ≤ (r-u)+(r-v) := by
  rcases le_total u v with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    omega
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    omega

theorem expansion (s v r neighbors labels : ℤ)
    (cover : s + (v-(neighbors-labels)) ≤ r) :
    s-(r-v) ≤ neighbors-labels := by omega

theorem separation (s q b w : ℤ) (hb : 0 < b)
    (hl : 1 ≤ s) (hq : -2*w ≤ q) (hw : 1 ≤ w) :
    8*b ≤ (16*b*w+1)*s + 4*b*q := by
  have bw := mul_le_mul_of_nonneg_left hw (show 0 ≤ b by omega)
  have h1 := mul_le_mul_of_nonneg_left hl (show 0 ≤ 16*b*w+1 by nlinarith)
  have h2 := mul_le_mul_of_nonneg_left hq (show 0 ≤ 4*b by omega)
  linarith
theorem transfer (s g nu r : ℤ) (sum : 2*s+g-nu ≤ 2*r) :
    2*s ≤ 2*r+nu-g := by omega
end Hall
#print axioms Hall.pair
#print axioms Hall.expansion
#print axioms Hall.separation
#print axioms Hall.transfer
