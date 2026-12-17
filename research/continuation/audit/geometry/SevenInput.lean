import SignedInput

/- Local implications for the added low terminal interval. The projection
   on σ here can be signed. The table certificates remain separate. -/
namespace SevenInput
open Nested ThirdMixed PlaneInput
set_option maxHeartbeats 2000000

theorem support (r a s : ℝ) (hr : 0 ≤ r) (ha : 0 ≤ a)
    (hs : V a-1+2/1000000 ≤ s ∧ s ≤ -2/1000000) :
    a<309/1000 ∧ V a<1 ∧ 0<V a-s ∧ V a-s≤1-2/1000000 ∧
    (165660+249985*r-81744*a)/1000000 > 14/100 := by
  unfold V at hs ⊢
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem witnesses (a s E : ℝ) (ha : 0 ≤ a) (he : 0 ≤ E)
    (hs : V a-1+2/1000000 ≤ s ∧ s ≤ -2/1000000 ∧ -218/1000≤s) :
    E≥s+1/1000000 ∧ 1/2≥(V a-s)/2+1/1000000 ∧
    s<V a ∧ s+4>3 ∧ s+2<2 := by
  unfold V at hs ⊢
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

/-- All projected centers, including negative ones, lie in this interval.
    No case split by sign is required in the first-lift congruence. -/
theorem widthOne (a b c x y z : ℝ) (j : ℤ)
    (hv : a+c=2*b) (hx : V a - 1 ≤ x ∧ x < V a)
    (hy : V b - 1 ≤ y ∧ y < V b) (hz : V c - 1 ≤ z ∧ z < V c)
    (he : x+z=2*y + 2*j) : x+z=2*y := by
  unfold V at *
  have j0 : -1 < (j:ℝ) := by linarith
  have j1 : (j:ℝ) < 1 := by linarith
  have h0 : -1 < j := by exact_mod_cast j0
  have h1 : j < 1 := by exact_mod_cast j1
  have h : j=0 := by omega
  subst j
  simpa using he

/-- At the second lift the real identity uses both lower endpoints. -/
theorem secondLift (a b x y z : ℝ)
    (hx : -218/1000 ≤ x ∧ x ≤ 563999/1000000 ∧ V a-1 ≤ x)
    (hy : -218/1000 ≤ y ∧ y < V b) (hb : 0 ≤ b ∧ b < 3/4)
    (hz : -2/5 < z ∧ z < 3 ∧ V (2*b-a) ≤ z)
    (he : Midpoint x y z) :
    x+z=2*y ∧ 2*(V b-y) ≤ V a-x ∧ 0 < y := by
  obtain ⟨j,hj⟩ := he
  unfold V at *
  have j0 : -1 < (j:ℝ) := by linarith
  have j1 : (j:ℝ) < 1 := by linarith
  have h0 : -1 < j := by exact_mod_cast j0
  have h1 : j < 1 := by exact_mod_cast j1
  have h : j=0 := by omega
  subst j
  norm_num at hj
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem scalarDomain (r a : ℝ) (hr : 0 ≤ r)
    (ha : 0 ≤ a ∧ a ≤ 308/1000) (hu : 1169*r ≤ 324 + 1000*a) :
    U r-1 ≤ a ∧ a < U r ∧ V a < 1 := by
  unfold U V
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem signedLength (a b z : ℝ) (h : a ≤ b) (hz : z≥V b-1+2/1000000) :
    z≥V a-1+2/1000000 := by
  unfold V at *
  linarith

theorem jumps (z s a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 84/1000) (hs : 0 ≤ s ∧ s ≤ 44/1000)
    (ha : 3/10 ≤ a) (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(9632/10000)*z+(95/100)*z^2 + 2*(427985759/2000000000) <
        (4*563/1000)*a ∧
    2*(9632/10000)*s+(95/100)*s^2 + 2*(427985759/2000000000) <
        (4*563/1000)*2*(12/100) ∧ 2*b-M-1253/1000 < 0 := by
  refine ⟨?_,?_,?_⟩
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · nlinarith [hs.1,hs.2,mul_nonneg hs.1 (sub_nonneg.mpr hs.2)]
  · linarith

noncomputable def scalarCost (t : ℝ) :=
    102/100000 + min (860/100000) (41/1000*max 0 (level t+4895/10000)) +
    135/1000*(max 0 (level t-345/1000))^2

noncomputable def density (t : ℝ) :=
    15/10000 + 60/1000*(max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)) +
    192/1000*(max 0 (215*t/100-3497/1000))^2

theorem densityFormula (t : ℝ) :
    density t = 15/10000 + 60/1000*min (204/1000) (max 0 (level t+4895/10000)) +
                 192/1000*(max 0 (level t-345/1000))^2 := by
  have eq : max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)
      = min (204/1000) (max 0 (level t+4895/10000)) := by
    unfold level
    simp only [max_def,min_def]
    split_ifs <;> linarith
  have eh : 215*t/100-3497/1000 = level t-345/1000 := by unfold level; linarith
  unfold density
  rw [eq,eh]

theorem densityBound (t : ℝ) (ht : t ≤ 1912/1000) : density t < 87/1000 := by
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
  have base : 0 ≤ 15/10000 + 60/1000*min (204/1000) x + 192/1000*y := by
    have hm' : (0:ℝ) ≤ min (204/1000) x := le_min (by norm_num) h
    linarith
  have rising : (561/1000:ℝ)^3 ≤ μ^3 :=
    pow_le_pow_left₀ (by norm_num) hm.le 3
  apply lt_of_lt_of_le _ (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left rising (by norm_num : (0:ℝ) ≤ 4)) base)
  change 102/100000 + min (860/100000) (41/1000*x) + 135/1000*y <
    4*(561/1000)^3*(15/10000 + 60/1000*min (204/1000) x + 192/1000*y)
  rcases le_total (204/1000:ℝ) x with hl | hr
  · rw [min_eq_left hl]
    linarith [min_le_left (860/100000:ℝ) (41/1000*x)]
  · rw [min_eq_right hr]
    linarith [min_le_right (860/100000:ℝ) (41/1000*x)]

#print axioms support
#print axioms witnesses
#print axioms widthOne
#print axioms secondLift
#print axioms scalarDomain
#print axioms signedLength
#print axioms jumps
#print axioms densityFormula
#print axioms densityBound
#print axioms densityPays
end SevenInput
