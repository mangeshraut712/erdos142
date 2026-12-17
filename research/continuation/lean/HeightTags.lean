import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Local arithmetic of the coarse-increment construction.
All real potentials and squared distances are expressed in units
of one rounding bin. This file treats one pair of translated triples.
It does not assume existence or a quantitative rate for a torus block. -/
namespace HeightTags

def Round (x : ℝ) (a : ℤ) : Prop := (a : ℝ) ≤ x ∧ x < (a : ℝ) + 1

def Close (x : ℝ) (a : ℤ) : Prop :=
  x - 2 < (a : ℝ) ∧ (a : ℝ) < x + 2

theorem round_defect {x y z : ℝ} {a b c : ℤ}
    (hx : Round x a) (hy : Round y b) (hz : Round z c) :
    Close (x+z-2*y) (a+c-2*b) := by
  unfold Round at hx hy hz
  unfold Close
  push_cast
  constructor <;> linarith

theorem force_near {s r K : ℝ} {d : ℤ}
    (h : Close s d) (lower : r ≤ 2*s) (large : 16 ≤ K)
    (coarse : 8*(d : ℝ) ≤ K) : r < K := by
  unfold Close at h
  linarith

/-- If each ordered defect rounds within two units of the same real
    number then a common residue modulo eight identifies the integers. -/
theorem residue_eq {a b : ℤ} {r : ℝ} (ha : Close r a) (hb : Close r b)
    (res : 8 ∣ a - b) : a = b := by
  unfold Close at ha hb
  have lo : (-4 : ℝ) < (a : ℝ) - b := by linarith
  have hi : (a : ℝ) - b < 4 := by linarith
  have lo' : (-4 : ℤ) < a - b := by exact_mod_cast lo
  have hi' : a - b < (4 : ℤ) := by exact_mod_cast hi
  omega

/-- Absence of a mixed height collision for distinct endpoints.
    The color condition excludes nonconstant progression triples among
    the three height increments. The distance hypothesis applies after
    the common coarse bin has forced a short triple. -/
theorem no_collision
    {a b c A B C : ℤ} {s t r K : ℝ}
    (hs : Close s (a+c-2*b)) (ht : Close t (A+C-2*B))
    (lower : r ≤ 2*s) (sep : 4 ≤ r)
    (curvature : r < K → s = t) (large : 16 ≤ K)
    (coarse : 8*(((B-b : ℤ) : ℝ) - ((C-c : ℤ) : ℝ)) ≤ K)
    (res : 8 ∣ (A-a)+(C-c)-2*(B-b))
    (color : (A-a)+(C-c) = 2*(B-b) → B-b = C-c) :
    a+C ≠ b+B := by
  intro collision
  have eq : a+c-2*b = (B-b)-(C-c) := by omega
  have near : r < K := force_near hs lower large (by rw [eq, Int.cast_sub]; exact coarse)
  have same := residue_eq (curvature near ▸ hs) ht (by omega)
  have forced := color (by omega)
  have zero : a+c-2*b = 0 := by omega
  rw [zero] at hs
  unfold Close at hs
  rw [Int.cast_zero] at hs
  linarith

#print axioms round_defect
#print axioms force_near
#print axioms residue_eq
#print axioms no_collision
end HeightTags
