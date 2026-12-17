import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A finite-difference proof of the sharp weighted polynomial energy
bound used in (dj:energy). There are M+1 sites, indexed from 0. -/
namespace GridJets
open Finset
noncomputable section
set_option maxHeartbeats 800000

abbrev Seq := ℕ → ℝ
def diff (p : Seq) : Seq := fun x => p (x+1) - p x
def deg : ℕ → Seq → Prop
  | 0,p => ∀ x, diff p x = 0
  | r+1,p => deg r (diff p)

def edge (M x : ℕ) : ℝ := (x+1 : ℝ) * ((M:ℝ)-x)
def wt (M : ℕ) : ℕ → ℕ → ℝ
  | 0,_ => 1
  | d+1,x => edge M x * wt M d (x+1)

def B (M d : ℕ) (p q : Seq) : ℝ :=
  ∑ x ∈ range (M+1), wt M d x * p x * q x

def op (M d : ℕ) (p : Seq) : Seq :=
  fun x => (x:ℝ)*((M:ℝ)+1-x)*diff p (x-1) -
    edge M (x+d)*diff p x

theorem wt_step (M d x : ℕ) :
    wt M (d+1) x = wt M d x * edge M (x+d) := by
  induction d generalizing x with
  | zero => simp [wt]
  | succ d ih =>
    rw [wt, ih (x+1), wt, show x+1+d=x+(d+1) by omega]
    ring

theorem wt_over (M d x : ℕ) (h : x ≤ M) (h' : M < x+d) : wt M d x = 0 := by
  induction d with
  | zero => omega
  | succ d ih =>
    rw [wt_step]
    rcases eq_or_lt_of_le (show M ≤ x+d by omega) with h0|h0
    · simp [← h0, edge]
    · rw [ih h0, zero_mul]

theorem wt_nonneg (M d x : ℕ) (h : x ≤ M) : 0 ≤ wt M d x := by
  induction d with
  | zero => simp [wt]
  | succ d ih =>
    rw [wt_step]
    by_cases h' : M < x+d
    · simp [wt_over M d x h h']
    · have hx : ((x+d:ℕ):ℝ) ≤ M := by exact_mod_cast le_of_not_gt h'
      exact mul_nonneg ih (mul_nonneg (by positivity) (sub_nonneg.mpr hx))

theorem posB (M d : ℕ) (p : Seq) : 0 ≤ B M d p p := by
  unfold B
  apply sum_nonneg
  intro x hx
  rw [mul_assoc]
  exact mul_nonneg (wt_nonneg M d x (by have := mem_range.mp hx; omega)) (mul_self_nonneg _)

theorem commutator (M d : ℕ) (p : Seq) (x : ℕ) :
    diff (op M d p) x = op M (d+1) (diff p) x + 2*(d+1:ℝ)*diff p x := by
  by_cases hx : x=0
  · subst x
    simp [op, diff, edge]
    ring
  · obtain ⟨x,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hx
    simp [op, diff, edge]
    ring

theorem adjoint (M d : ℕ) (p q : Seq) :
    B M d (op M d p) q = B M (d+1) (diff p) (diff q) := by
  have hleft :
      (∑ x ∈ range (M+1),
        wt M d x * ((x:ℝ)*((M:ℝ)+1-x)*diff p (x-1)) * q x) =
      ∑ x ∈ range (M+1), wt M (d+1) x * diff p x * q (x+1) := by
    rw [sum_range_succ', sum_range_succ (fun x => wt M (d+1) x * diff p x * q (x+1))]
    have h : wt M (d+1) M = 0 := wt_over M _ M le_rfl (by omega)
    simp only [Nat.cast_zero, zero_mul, mul_zero, h, add_zero]
    apply sum_congr rfl
    intro x _
    simp only [wt, edge, Nat.cast_add, Nat.cast_one, Nat.add_sub_cancel]
    ring
  calc
    _ = (∑ x ∈ range (M+1),
        wt M d x * ((x:ℝ)*((M:ℝ)+1-x)*diff p (x-1)) * q x) -
        (∑ x ∈ range (M+1), wt M (d+1) x * diff p x * q x) := by
          rw [← sum_sub_distrib]
          apply sum_congr rfl
          intro x _
          rw [wt_step]
          unfold op
          ring
    _ = _ := by
      rw [hleft, ← sum_sub_distrib]
      apply sum_congr rfl
      intro x _
      unfold diff
      ring

theorem square_op (M d : ℕ) (p : Seq) :
    B M d (op M d p) (op M d p) =
      B M (d+2) (diff (diff p)) (diff (diff p)) +
        2*(d+1:ℝ)* B M (d+1) (diff p) (diff p) := by
  rw [adjoint, ← adjoint M (d+1)]
  unfold B
  rw [mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  rw [commutator]
  ring

theorem test (M d : ℕ) (p : Seq) (a : ℝ) :
    0 ≤ B M d (op M d p) (op M d p)
       - 2*a*B M (d+1) (diff p) (diff p) + a^2*B M d p p := by
  rw [← adjoint M d p p]
  convert posB M d (fun x => op M d p x - a * p x) using 1
  unfold B
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  ring

theorem main (M d r : ℕ) (p : Seq) (h : deg r p) :
    B M (d+1) (diff p) (diff p) ≤
      (r:ℝ)*(r+2*d+1:ℝ)*B M d p p := by
  induction r generalizing d p with
  | zero =>
    simp only [deg] at h
    simp [B,h]
  | succ r ih =>
    have ih' := ih (d+1) (diff p) h
    let a := ((r:ℝ)+1)*((r:ℝ)+1+2*d+1)
    have ha : 0 < a := by unfold a; positivity
    have hq : B M d (op M d p) (op M d p) ≤ a * B M (d+1) (diff p) (diff p) := by
      rw [square_op]
      push_cast at ih'
      unfold a
      linarith
    have ht := test M d p a
    rw [Nat.cast_succ]
    apply le_of_mul_le_mul_left _ ha
    change a * B _ _ _ _ ≤ a * (a * _)
    linarith

#print axioms adjoint
#print axioms commutator
#print axioms square_op
#print axioms test
#print axioms main
end
end GridJets
