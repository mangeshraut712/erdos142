import AffineReturn
namespace Signed.Flow
open Set
noncomputable section
set_option maxHeartbeats 1400000

def Supports (f d : ℝ → ℝ) (a b : ℝ) : Prop :=
  ∀ x ∈ Icc a b, ∀ y ∈ Icc a b, f y ≤ f x+d x*(y-x)+425000000*(y-x)^2

theorem forwardGlue {x y z a b c p q : ℝ} (xy : x < y) (yz : y ≤ z)
    (e : b ≤ a+p*(y-x)+425000000*(y-x)^2)
    (g : a ≤ b+q*(x-y)+425000000*(x-y)^2)
    (r : c ≤ b+q*(z-y)+425000000*(z-y)^2) :
    c ≤ a+p*(z-x)+425000000*(z-x)^2 := by
  have h : q ≤ p+850000000*(y-x) := by
    apply le_of_mul_le_mul_right _ (sub_pos.mpr xy)
    linarith only [e,g]
  have u := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr yz)
  linarith only [e,r,u]

theorem reverseGlue {x y z a b c p q : ℝ} (xy : y ≤ x) (yz : z ≤ y)
    (e : b ≤ a+p*(y-x)+425000000*(y-x)^2)
    (g : a ≤ b+q*(x-y)+425000000*(x-y)^2)
    (r : c ≤ b+q*(z-y)+425000000*(z-y)^2) (eq : y = x → q = p) :
    c ≤ a+p*(z-x)+425000000*(z-x)^2 := by
  have h : p ≤ q+850000000*(x-y) := by
    rcases xy.eq_or_lt with h|h
    · simp [eq h,h]
    · apply le_of_mul_le_mul_right _ (sub_pos.mpr h)
      linarith only [e,g]
  have u := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr yz)
  linarith only [e,r,u]

def stitch (a : ℝ) (d e : ℝ → ℝ) (x : ℝ) := if x < a then d x else e x

theorem glue {f d e : ℝ → ℝ} {a b c : ℝ} (ab : a ≤ b) (bc : b ≤ c)
    (l : Supports f d a b) (r : Supports f e b c) (m : e b ≤ d b) :
    Supports f (stitch b d e) a c := by
  intro x hx y hy
  rw [stitch]
  split
  · next h =>
    have p : x ∈ Icc a b := ⟨hx.1,h.le⟩
    rcases le_total y b with u|u
    · exact l x p y ⟨hy.1,u⟩
    have t : b ∈ Icc a b := ⟨ab,le_rfl⟩
    apply forwardGlue h u (l x p b t) (l b t x p)
    have q := r b ⟨le_rfl,bc⟩ y ⟨u,hy.2⟩
    linarith only [q,mul_le_mul_of_nonneg_right m (sub_nonneg.mpr u)]
  · next h =>
    have v : b ≤ x := le_of_not_gt h
    have p : x ∈ Icc b c := ⟨v,hx.2⟩
    rcases le_total b y with u|u
    · exact r x p y ⟨u,hy.2⟩
    have t : b ∈ Icc b c := ⟨le_rfl,bc⟩
    apply reverseGlue v u (r x p b t) (r b t x p) _ (fun h => congrArg e h)
    have q := l b ⟨ab,le_rfl⟩ y ⟨hy.1,u⟩
    linarith only [q,mul_le_mul_of_nonneg_right m (sub_nonneg.mpr u)]

#print axioms glue
end
end Signed.Flow
