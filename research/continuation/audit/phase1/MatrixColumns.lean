import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NoncommRing

/-! Algebra of the two-block construction and scalar consequences in MATRIX_COLUMNS.tex. -/
namespace MatrixColumns
variable {R ι : Type*}

theorem inverse_of_shift [Ring R] (T : R) (n : ℕ) (h : T^n = 0) :
    (1-T)*(∑ i ∈ Finset.range n, T^i) = 1 ∧
    (∑ i ∈ Finset.range n, T^i)*(1-T) = 1 := by
  rw [mul_neg_geom_sum,geom_sum_mul_neg,h,sub_zero]
  exact ⟨rfl,rfl⟩

theorem solve_blocks [Ring R] (H A P f g : R) (h : (1-A*H)*P = 1) :
    let y := P*(g-A*f)
    let x := f-H*y
    x + H*y = f ∧ A*x+y = g := by
  dsimp
  constructor
  · exact sub_add_cancel _ _
  · calc
      _ = A*f+((1-A*H)*P)*(g-A*f) := by noncomm_ring
      _ = g := by rw [h,one_mul,add_sub_cancel]

theorem recover_blocks [Ring R] (H A P x y : R) (h : P*(1-A*H) = 1) :
    let f := x+H*y
    let g := A*x+y
    P*(g-A*f) = y ∧ f-H*(P*(g-A*f)) = x := by
  dsimp
  have s : P * (A*x+y-A*(x+H*y)) = y := by
    calc
      _ = (P*(1-A*H))*y := by noncomm_ring
      _ = y := by rw [h,one_mul]
  exact ⟨s,by rw [s,add_sub_cancel_right]⟩

theorem signed_average (I : Finset ι) (z M R : ι → ℝ) (a d : ℝ)
    (hs : ∀ i ∈ I, |z i| * R i = z i * M i)
    (h : (∑ i ∈ I, z i * M i) = a) :
    (∑ i ∈ I, (d * |z i|) * R i) = d*a := by
  rw [←h,Finset.mul_sum]
  exact Finset.sum_congr rfl fun i hi => by rw [mul_assoc,hs i hi]

theorem duplicate (I : Finset ι) (w c u v : ι → ℤ)
    (h : (∑ i ∈ I, c i * w i) = 1)
    (hu : ∀ i ∈ I, u i + v i = w i) :
    (∑ i ∈ I, c i * (u i + v i)) = 1 := by
  rw [← h]
  exact Finset.sum_congr rfl fun i hi => by rw [hu i hi]

theorem leaf (p P Q : ℝ) (hs : P+Q ≤ 1/2) (hb : 0 ≤ P-Q)
    (hd : P-Q ≤ 1/16) (hlo : 15/32 ≤ p) (hhi : p ≤ 17/32) :
    let a := (p-Q)/(1-P-Q)
    0 ≤ a ∧ a ≤ 1 ∧ Q+(1-P-Q)*a = p ∧ P+(1-P-Q)*a = p+(P-Q) := by
  dsimp
  have ht : 0 < 1-P-Q := by linarith only [hs]
  rw [mul_div_cancel₀ _ ht.ne']
  refine ⟨div_nonneg ?_ ht.le, (div_le_iff₀ ht).mpr ?_, ?_, ?_⟩ <;>
    linarith only [hs,hb,hd,hlo,hhi]

theorem weighted_contrasts (I : Finset ι) (w V : ι → ℝ) (h B A : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (ha : 0 ≤ A) (hb : 0 < B)
    (hs : (∑ i ∈ I, w i) = h*B)
    (hc : ∀ i ∈ I, 1 ≤ A * V i)
    (ht : (∑ i ∈ I, w i * V i) ≤ B) :
    h ≤ A := by
  apply le_of_mul_le_mul_right _ hb
  calc
    _ = ∑ i ∈ I, w i := hs.symm
    _ ≤ ∑ i ∈ I, A * (w i * V i) :=
      Finset.sum_le_sum fun i hi => by
        have z := mul_le_mul_of_nonneg_left (hc i hi) (hw i hi)
        linarith only [z]
    _ ≤ A*B := by rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left ht ha

end MatrixColumns

#print axioms MatrixColumns.inverse_of_shift
#print axioms MatrixColumns.solve_blocks
#print axioms MatrixColumns.recover_blocks
#print axioms MatrixColumns.signed_average
#print axioms MatrixColumns.duplicate
#print axioms MatrixColumns.leaf
#print axioms MatrixColumns.weighted_contrasts
