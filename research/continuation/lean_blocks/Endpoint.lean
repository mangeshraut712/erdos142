import CellCheck
import Continuum
namespace Signed.OrdinaryCells
open Error Set
noncomputable section
set_option maxHeartbeats 1200000

/-- At a positive proposed height, the segment calculation supplies a feasible
real interpolation parameter even when the threshold lies between knots. -/
theorem feasible (v l r p q : ℕ) (pos : 0 < endpoint v l r p q) :
    ∃ t ∈ Icc (0:ℝ) 1, (endpoint v l r p q : ℝ) ≤ line l r t ∧
      (v:ℝ) ≤ line l r t + 2*line p q t := by
  by_cases a : v ≤ l+2*p
  · refine ⟨0,by simp,?_,?_⟩
    · simp [endpoint,a,line]
    · simpa [line] using (Nat.cast_le (α := ℝ)).mpr a
  let n := v-l-2*p
  let d := 2*q+r-(2*p+l)
  let w := r+2*q-v
  have cond : v ≤ r+2*q ∧ r < l ∧ 0 < d := by
    by_contra no
    unfold d at no
    simp only [endpoint,ite_eq_right a,ite_eq_right no] at pos
    exact (Nat.lt_irrefl 0) pos
  have e : endpoint v l r p q = (l*w+r*n)/d := by
    unfold endpoint
    rw [ite_eq_right a,ite_eq_left cond]
  have dd : 0 < (d:ℝ) := by exact_mod_cast cond.2.2
  have eq : (n:ℝ)+w=d := by
    have k : n+w=d := by unfold n w d; omega
    exact_mod_cast k
  have ne : (n:ℝ)+l+2*p=v := by
    have k : n+l+2*p=v := by unfold n; omega
    exact_mod_cast k
  have we : (w:ℝ)+v=r+2*q := by
    have k : w+v=r+2*q := by unfold w; omega
    exact_mod_cast k
  have ce : (1-(n:ℝ)/d)=(w:ℝ)/d := by
    field_simp
    linarith only [eq]
  refine ⟨(n:ℝ)/d,⟨by positivity,(div_le_one dd).mpr (by linarith [Nat.cast_nonneg (α := ℝ) w])⟩,
    ?_,?_⟩
  · rw [e]
    have h := (Nat.cast_le (α := ℝ)).mpr (Nat.div_mul_le_self (l*w+r*n) d)
    push_cast at h
    unfold line
    rw [ce]
    apply (mul_le_mul_iff_left₀ dd).mp
    refine h.trans (le_of_eq ?_)
    field_simp
  · unfold line
    rw [ce]
    field_simp
    rw [← eq]
    nlinarith only [congrArg (fun z : ℝ => z*(w:ℝ)) ne,congrArg (fun z : ℝ => z*(n:ℝ)) we]

theorem midpoint (a b c d t u : ℝ) :
    line (line a b (u/20)) (line c d (u/20)) (t/200) =
    ((200-t)*((20-u)*a+u*b)+t*((20-u)*c+u*d))/4000 := by
  unfold line
  ring

#print axioms feasible
#print axioms midpoint
end
end Signed.OrdinaryCells
