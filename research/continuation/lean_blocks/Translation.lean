import HaarOffset
namespace Signed
open MeasureTheory AllLengths Set RimInput
noncomputable section
set_option maxHeartbeats 1400000
variable {n : ℕ}

def drift (n : ℕ) (t : ℝ) : Torus n :=
  fun j => if j.val = 0 then ang (shear t) else 0

theorem drift_cont (n : ℕ) : Continuous (drift n) := by
  apply continuous_pi
  intro j
  by_cases h : j.val = 0
  · simp only [drift,ite_eq_left h]
    exact ang_cont.comp (show Continuous shear by unfold shear; fun_prop)
  · simp only [drift,ite_eq_right h]
    exact continuous_const

theorem pad_shift (hn : 0 < n) (t : ℝ) (p : Torus n) :
    pad (drift n t+p) = pad p + push (shear t) 0 := by
  funext i
  cases i with
  | zero => simp [pad,hn,drift,push,add_comm]
  | succ i =>
    by_cases hi : i+1 < n <;> simp [pad,hi,drift,push]

def limitSet (C : Chart) (n : ℕ) (i : ℤ) :=
  interior {z : ℝ × Torus n | pad z.2 ∈ (tower C n).prev ∧
    (9 ≤ n+2 → i = 0 → LeftPath (tower C n).lag3 z.1 (pad z.2 + push (shear z.1) 0))}

def freeSet (C : Chart) (n : ℕ) (i : ℤ) (t : ℝ) :=
  {p : Torus n | (t,p) ∈ limitSet C n i}

def shifted (C : Chart) (n : ℕ) (i : ℤ) :=
  {z : ℝ × Torus n | (z.1,-drift n z.1+z.2) ∈ limitSet C n i}

theorem shifted_open (C : Chart) (n : ℕ) (i : ℤ) : IsOpen (shifted C n i) :=
  isOpen_interior.preimage
    (show Continuous (fun z : ℝ × Torus n => (z.1,-drift n z.1+z.2)) from
      continuous_fst.prodMk (((drift_cont n).comp continuous_fst).neg.add continuous_snd))

theorem preserve (C : Chart) (n : ℕ) (i : ℤ) (t : ℝ) :
    volume.real {x : Torus n | (t,x) ∈ shifted C n i} = volume.real (freeSet C n i t) := by
  change volume.real ((fun x => -drift n t+x) ⁻¹' freeSet C n i t) = _
  rw [Measure.real_def,measure_preimage_add,Measure.real_def]

theorem uncut (C : Chart) (n : ℕ) (hn : 0 < n) (t : ℝ) :
    freeSet C n 1 t = massRegion C n := by
  have eq : (tower C n).prev = (tower C (n-1)).F := by
    cases n with
    | zero => omega
    | succ m => rfl
  have set_eq : {z : ℝ × Torus n | pad z.2 ∈ (tower C n).prev ∧
      (9 ≤ n+2 → (1:ℤ) = 0 → LeftPath (tower C n).lag3 z.1 (pad z.2+push (shear z.1) 0))} =
      Prod.snd ⁻¹' region C n := by
    ext z
    simp [eq,region,truncSet]
  unfold freeSet limitSet
  rw [set_eq,← isOpenMap_snd.preimage_interior_eq_interior_preimage continuous_snd]
  rfl

theorem shifted_mem {C : Chart} {t v : ℝ} {p : Torus n} {i : ℤ}
    (hn : 0 < n) (ht : 1 < t) (h : (t,p) ∈ shifted C n i) :
    pad p ∈ child (tower C n).input .signed v t ∧
      (9 ≤ n+2 → i = 0 → LeftPath (tower C n).lag3 t (pad p)) := by
  change (t,-drift n t+p) ∈ limitSet C n i at h
  unfold limitSet at h
  have m := interior_subset h
  simp only [mem_ofPred_eq] at m
  have e := pad_shift hn t (-drift n t+p)
  rw [add_neg_cancel_left] at e
  unfold child
  rw [ite_eq_right (show ¬t < 0 by linarith),ite_eq_right ht.not_gt,ite_eq_left rfl]
  refine ⟨⟨_,m.1,e⟩,?_⟩
  rw [e]
  exact m.2

#print axioms uncut
#print axioms preserve
#print axioms shifted_mem
end
end Signed
