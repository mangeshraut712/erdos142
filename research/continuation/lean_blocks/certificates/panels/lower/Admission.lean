import Pixel
namespace Signed.Lower
open Set OrdinaryCells RimInput
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 8000

def ordinary (y x : ℝ) : Prop := ∀ z ∈ knots,
  1+x-U y < (z.1/1000-y+2*y*(z.2/1000))/(z.1/1000+y)

theorem widthMatch {p q : ℕ} (h : (p,q) ∈ widths) :
    ((p:ℝ),(q:ℝ)) ∈ knots ∧ 500 ≤ p ∧ q ≤ 500 := by
  simp only [widths,List.mem_cons,List.not_mem_nil,or_false,Prod.mk.injEq] at h
  rcases h with h|h|h|h|h|h|h|h|h|h|h|h <;>
    obtain ⟨rfl,rfl⟩ := h <;> norm_num [knots]

variable {a r i : ℕ} {y x : ℝ} {k : Bit}

theorem gapBound (hr : y ∈ tile r) (ha : x ∈ tile a)
    (base : 1169*(r+1) ≤ 1000*a+3240000) :
    (gap a r:ℝ) ≤ 10000000*(1+x-U y) := by
  unfold gap U
  rw [Nat.cast_sub base]
  push_cast
  linarith [(edges hr).2,(edges ha).1]

theorem excluded (hr : y ∈ tile r) (ha : x ∈ tile a)
    (base : 1169*(r+1) ≤ 1000*a+3240000) (col : r < 5000)
    (ad : admits (gap a r) r = true) : ¬ ordinary y x := by
  intro h
  obtain ⟨⟨p,q⟩,hp,m⟩ := List.any_eq_true.mp ad
  obtain ⟨mem,l,u⟩ := widthMatch hp
  change decide (gap a r*(10000*p+1000*r) ≥ 10000000*(10000*p-1000*r+2*r*q)) = true at m
  have z := of_decide_eq_true m
  have num : 1000*r ≤ 10000*p := by omega
  have cast := Nat.cast_le (α:=ℝ) |>.mpr (show
      10000000*(10000*p-1000*r+2*r*q) ≤ gap a r*(10000*p+1000*r) from z)
  push_cast [Nat.cast_sub num] at cast
  have low : (500:ℝ) ≤ p := by exact_mod_cast l
  have high : (q:ℝ) ≤ 500 := by exact_mod_cast u
  have step := (edges hr).1
  have right := mul_le_mul (gapBound hr ha base)
    (show 10000*(p:ℝ)+1000*r ≤ 10000*(p:ℝ)+10000000*y by linarith)
    (by positivity) ((Nat.cast_nonneg _).trans (gapBound hr ha base))
  have left := mul_nonneg (sub_nonneg.mpr step.le) (sub_nonneg.mpr high)
  have contra := (lt_div_iff₀ (by linarith [tilePos hr] : 0 < (p:ℝ)/1000+y)).mp (h _ mem)
  linarith only [left,right,cast,contra]

theorem validSeparate (v : Valid a r i k) (hr : y ∈ tile r) (ha : x ∈ tile a) :
    k = (1,1,0) ∨ (k.1 = 1 ∧ k.2.1 = 0 ∧ ¬ ordinary y x) := by
  have p := v.below
  unfold cap at p
  split at p
  · exact Or.inl ‹_›
  · split at p
    · rename_i e
      exact Or.inr ⟨e.1,e.2.1,excluded hr ha v.base v.col e.2.2⟩
    · omega

#print axioms validSeparate
end
end Signed.Lower
