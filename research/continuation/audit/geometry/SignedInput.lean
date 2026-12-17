import PlaneInput

/- Signed low-window arithmetic and comparison of real removal charges.
   These lemmas do not formalize the induction or the numerical profiles. -/
namespace SignedInput
open Nested ThirdMixed PlaneInput
set_option maxHeartbeats 2000000

/-- At a low center the real high indices still have correct midpoint. -/
theorem outerCenter (x y z : ℝ)
    (hx : 1 < x ∧ x < 3) (hy : 0 ≤ y ∧ y < 1) (hz : 1 < z ∧ z < 3)
    (h : Midpoint x y z) : (x-2)+(z-2) = 2*y := by
  obtain ⟨j,hj⟩ := h
  have hj0 : 0 < (j:ℝ) := by linarith
  have hj2 : (j:ℝ) < 2 := by linarith
  have h₀ : 0 < j := by exact_mod_cast hj0
  have h₂ : j < 2 := by exact_mod_cast hj2
  have h₁ : j=1 := by omega
  subst j
  norm_num at hj
  linarith

/-- In the signed case one cannot infer that both inputs are high.
    The induction is used on the *entire* P block. -/
theorem signedCenter (a b c t τ u : ℝ)
    (hs : a+c = 2*b) (hx : a ≤ t ∧ t < 3)
    (hy : -2/5 < τ ∧ τ < b) (hz : c ≤ u ∧ u < 3)
    (h : Midpoint t τ u) (ih : t+u ≠ 4+2*τ) : False := by
  obtain ⟨j,hj⟩ := h
  have hj0 : 0 < (j:ℝ) := by linarith
  have hj2 : (j:ℝ) < 2 := by linarith
  have h₀ : 0 < j := by exact_mod_cast hj0
  have h₂ : j < 2 := by exact_mod_cast hj2
  have h₁ : j=1 := by omega
  subst j
  norm_num at hj
  exact ih (by linarith)

theorem signedMidpoint (a b c x y z : ℝ) (i j k : ℤ)
    (hs : a+c = 2*b) (hx : a-1 ≤ x ∧ x < a)
    (hy : b-1 ≤ y ∧ y < b) (hz : c-1 ≤ z ∧ z < c)
    (hi : 0 ≤ i ∧ i ≤ 1) (hk : 0 ≤ k ∧ k ≤ 1)
    (h : Midpoint (x+2*i) (y+2*j) (z+2*k)) :
    x+z=2*y ∧ i=k := by
  obtain ⟨l,hl⟩ := h
  have h1 : -1 < ((i+k-2*j-2*l : ℤ):ℝ) := by push_cast; linarith
  have h2 : ((i+k-2*j-2*l : ℤ):ℝ) < 1 := by push_cast; linarith
  have h₁ : -1 < i+k-2*j-2*l := by exact_mod_cast h1
  have h₂ : i+k-2*j-2*l < 1 := by exact_mod_cast h2
  have h₃ : ((i+k-2*j-2*l : ℤ):ℝ) = 0 := by
    exact_mod_cast (by omega : i+k-2*j-2*l=0)
  push_cast at h₃
  exact ⟨by linarith,by omega⟩

theorem lowProjection (x a : ℝ) (hx : -2/5 < x ∧ x < 0 ∧ a-1 ≤ x) :
    1 < x+2 ∧ a < x+2 := by
  constructor <;> linarith

theorem activeCore (x y : ℝ) (hx : 88/100 < x ∧ x < 1)
    (hy : V x - 1 ≤ y ∧ y < 1) : 1 < cut x y ∧ cut x y < 1912/1000 := by
  unfold V at hy
  unfold cut
  constructor <;> linarith

theorem terminalSeparation (x y b : ℝ) (i : ℤ)
    (hx : 0 ≤ x ∧ x < 1/2) (hy : 0 ≤ y ∧ y < 1)
    (hb : -1 < b ∧ b < 1) (h : Midpoint (2+x) (y+2*i) (2+b)) :
    x+b=2*y ∧ -1/2 < b := by
  obtain ⟨j,hj⟩ := h
  have h1 : 0 < ((i+j:ℤ):ℝ) := by push_cast; linarith
  have h2 : ((i+j:ℤ):ℝ) < 2 := by push_cast; linarith
  have h₁ : 0 < i+j := by exact_mod_cast h1
  have h₂ : i+j < 2 := by exact_mod_cast h2
  have h₃ : ((i+j : ℤ):ℝ) = 1 := by exact_mod_cast (by omega : i+j=1)
  push_cast at h₃
  constructor <;> linarith

theorem terminalRectangle (a b v : ℝ) (hb : b < (a-676/1000)/(1169/1000))
    (hv : a ≤ v ∧ v ≤ 308/1000) : U b < v ∧ V v < 1 := by
  unfold U V
  constructor <;> linarith

/-- Chord of the positive part on [-a,b] exceeds zero by at most width/4. -/
theorem corner (a b : ℝ) (h : 0 < a+b) : a*b/(a+b) ≤ (a+b)/4 := by
  rw [div_le_iff₀ h]
  nlinarith [sq_nonneg (a-b)]

theorem jumps (z s a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 84/1000) (hs : 0 ≤ s ∧ s ≤ 44/1000)
    (ha : 3/10 ≤ a) (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(9612/10000)*z+(95/100)*z^2 + 2*(427985759/2000000000) <
        (4*563/1000)*a ∧
    2*(9612/10000)*s+(95/100)*s^2 + 2*(427985759/2000000000) <
        (4*563/1000)*2*(12/100) ∧ 2*b-M-1252/1000 < 0 := by
  refine ⟨?_,?_,?_⟩
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · nlinarith [hs.1,hs.2,mul_nonneg hs.1 (sub_nonneg.mpr hs.2)]
  · linarith

noncomputable def scalarCost (t : ℝ) :=
    82/100000 + min (860/100000) (41/1000*max 0 (level t+4895/10000)) +
    135/1000*(max 0 (level t-345/1000))^2

noncomputable def density (t : ℝ) :=
    12/10000 + 60/1000*(max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)) +
    192/1000*(max 0 (215*t/100-3497/1000))^2

theorem densityFormula (t : ℝ) :
    density t = 12/10000 + 60/1000*min (204/1000) (max 0 (level t+4895/10000)) +
                 192/1000*(max 0 (level t-345/1000))^2 := by
  have eq : max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)
      = min (204/1000) (max 0 (level t+4895/10000)) := by
    unfold level
    simp only [max_def,min_def]
    split_ifs <;> linarith
  have eh : 215*t/100-3497/1000 = level t-345/1000 := by unfold level; linarith
  unfold density
  rw [eq,eh]

theorem densityBound (t : ℝ) (ht : t ≤ 1912/1000) : density t < 86/1000 := by
  rw [densityFormula]
  have lo := le_max_left (0:ℝ) (level t-345/1000)
  have hi : max 0 (level t-345/1000) ≤ 6138/10000 := by
    rw [max_le_iff]
    unfold level
    constructor <;> linarith
  have q := min_le_left (204/1000:ℝ) (max 0 (level t+4895/10000))
  nlinarith [mul_nonneg lo (sub_nonneg.mpr hi)]

theorem densityPays (t μ : ℝ) (hm : 561/1000 < μ) :
    scalarCost t < 4*μ^3*density t := by
  rw [densityFormula]
  unfold scalarCost
  let x := max 0 (level t+4895/10000)
  let y := (max 0 (level t-345/1000))^2
  have h : 0 ≤ x := le_max_left _ _
  have k : 0 ≤ y := sq_nonneg _
  have base : 0 ≤ 12/10000 + 60/1000*min (204/1000) x + 192/1000*y := by
    have hm' : (0:ℝ) ≤ min (204/1000) x := le_min (by norm_num) h
    linarith
  have rising : (561/1000:ℝ)^3 ≤ μ^3 :=
    pow_le_pow_left₀ (by norm_num) hm.le 3
  apply lt_of_lt_of_le _ (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left rising (by norm_num : (0:ℝ) ≤ 4)) base)
  change 82/100000 + min (860/100000) (41/1000*x) + 135/1000*y <
    4*(561/1000)^3*(12/10000 + 60/1000*min (204/1000) x + 192/1000*y)
  rcases le_total (204/1000:ℝ) x with hl | hr
  · rw [min_eq_left hl]
    linarith [min_le_left (860/100000:ℝ) (41/1000*x)]
  · rw [min_eq_right hr]
    linarith [min_le_right (860/100000:ℝ) (41/1000*x)]

#print axioms outerCenter
#print axioms signedCenter
#print axioms signedMidpoint
#print axioms lowProjection
#print axioms activeCore
#print axioms terminalSeparation
#print axioms terminalRectangle
#print axioms corner
#print axioms jumps
#print axioms densityFormula
#print axioms densityBound
#print axioms densityPays
end SignedInput
