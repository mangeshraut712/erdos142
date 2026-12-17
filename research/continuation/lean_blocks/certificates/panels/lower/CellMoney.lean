import CellColumn
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
open scoped Classical
noncomputable section
set_option maxHeartbeats 1900000
set_option maxRecDepth 7000

def book (k : Bit) (r a : ℕ) := ∑ i ∈ Finset.range 5640, credit k r a i
def ledger (k : Bit) (r : ℕ) := ∑ a ∈ Finset.range 5000, book k r a
def total (k : Bit) := ∑ r ∈ Finset.range 5000, ledger k r
def bonus (k : Bit) (y x : ℝ) := tiled 5000 (fun r _ => tiled 5000 (cells k r) x) y

theorem cellCash (k : Bit) (r a : ℕ) :
    IntervalIntegrable (cells k r a) volume (lo a) (lo (a+1)) ∧
    (∫ x in lo a..lo (a+1), cells k r a x) = (book k r a:ℝ)/(4000*10^8) := by
  have ints : ∀ i ∈ Finset.range 5640, IntervalIntegrable (entry k r a i)
      volume (lo a) (lo (a+1)) := by
    intro i _
    by_cases v : Valid a r i k
    · rw [show entry k r a i = fun x => value x (mid i)/10000 by funext; simp [entry,v]]
      exact (valueIntA a (mid i)).div_const _
    · rw [show entry k r a i = fun _ => 0 by funext; simp [entry,v]]
      exact intervalIntegrable_const
  constructor
  · rw [show cells k r a = ∑ i ∈ Finset.range 5640, entry k r a i by
      funext; simp only [cells,Finset.sum_apply]]
    exact IntervalIntegrable.sum _ ints
  · unfold cells book
    rw [intervalIntegral.integral_finsetSum ints,Nat.cast_sum,Finset.sum_div]
    refine Finset.sum_congr rfl ?_
    intro i hi
    by_cases v : Valid a r i k
    · simp only [entry,credit,ite_eq_left v]
      rw [intervalIntegral.integral_div,meanA,valueCenter _ _ (Finset.mem_range.mp hi)]
      ring
    · simp [entry,credit,v]

theorem rowCash (k : Bit) (r : ℕ) :
    IntervalIntegrable (tiled 5000 (cells k r)) volume 0 2 ∧
    (∫ x in (0:ℝ)..2, tiled 5000 (cells k r) x) = (ledger k r:ℝ)/(4000*10^8) := by
  have h := tiledInt (f:=cells k r) (by norm_num [lo] : lo 5000 ≤ 2)
    (fun a _ => (cellCash k r a).1)
  refine ⟨h.1,h.2.trans ?_⟩
  unfold ledger
  rw [Nat.cast_sum,Finset.sum_div]
  exact Finset.sum_congr rfl fun a _ => (cellCash k r a).2

theorem bonusAt (k : Bit) {r : ℕ} {y : ℝ} (hr : r < 5000) (h : y ∈ tile r) :
    bonus k y = tiled 5000 (cells k r) := by
  funext x
  exact tiledAt hr h (fun j _ => tiled 5000 (cells k j) x)

theorem bonusElse (k : Bit) {y : ℝ} (h : ¬ ∃ r < 5000, y ∈ tile r) :
    bonus k y = fun _ => 0 := by
  funext x
  exact tiledElse (fun j _ => tiled 5000 (cells k j) x) h

theorem bonusInt (k : Bit) (y : ℝ) : IntervalIntegrable (bonus k y) volume 0 2 := by
  by_cases h : ∃ r < 5000, y ∈ tile r
  · obtain ⟨r,hr,v⟩ := h
    rw [bonusAt k hr v]
    exact (rowCash k r).1
  · rw [bonusElse k h]
    exact intervalIntegrable_const

theorem bonusCash (k : Bit) :
    IntervalIntegrable (fun y => ∫ x in (0:ℝ)..2, bonus k y x) volume 0 1 ∧
    projected (bonus k) = (total k:ℝ)/(4000*10^12) := by
  let f (r : ℕ) (_ : ℝ) := (ledger k r:ℝ)/(4000*10^8)
  have eq : (fun y => ∫ x in (0:ℝ)..2, bonus k y x) = tiled 5000 f := by
    funext y
    by_cases h : ∃ r < 5000, y ∈ tile r
    · obtain ⟨r,hr,v⟩ := h
      rw [bonusAt k hr v,tiledAt hr v]
      exact (rowCash k r).2
    · rw [bonusElse k h,tiledElse _ h,intervalIntegral.integral_zero]
  unfold projected
  rw [eq]
  have e := tiledInt (f:=f) (by norm_num [lo] : lo 5000 ≤ 1)
    (fun _ _ => intervalIntegrable_const)
  refine ⟨e.1,e.2.trans ?_⟩
  unfold total
  rw [Nat.cast_sum,Finset.sum_div]
  refine Finset.sum_congr rfl ?_
  intro r _
  unfold f
  rw [intervalIntegral.integral_const,smul_eq_mul]
  unfold lo
  push_cast
  ring

#print axioms cellCash
#print axioms bonusCash
end
end Signed.Lower
