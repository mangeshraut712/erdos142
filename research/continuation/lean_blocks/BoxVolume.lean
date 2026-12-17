import Sections
import Band
namespace Signed
open MeasureTheory AllLengths Set
noncomputable section
set_option maxHeartbeats 1200000

def lo (n : ℕ) : ℝ := if n = 0 then 2/5 else 11/20
def hi (n : ℕ) : ℝ := if n = 0 then 1/2 else 3/4
def arc (n : ℕ) : Set UnitAddCircle := ((↑) : ℝ → UnitAddCircle) '' Ioo (lo n) (hi n)
def arcs : (d : ℕ) → Fin d → Set UnitAddCircle
  | 0 => Fin.elim0
  | d+1 => Fin.cons (α := fun _ => Set UnitAddCircle) (arc d) (arcs d)
def rectangle (d : ℕ) : Set (Torus d) := univ.pi (arcs d)

theorem arc_open (n : ℕ) : IsOpen (arc n) :=
  QuotientAddGroup.isOpenMap_coe _ isOpen_Ioo

theorem arc_lower (n : ℕ) : hi n - lo n ≤ volume.real (arc n) := by
  have sub : Ioo (lo n) (hi n) ⊆
      (((↑) : ℝ → UnitAddCircle) ⁻¹' arc n) ∩ Ioc (0:ℝ) (0+1) := by
    intro x hx
    refine ⟨⟨x,hx,rfl⟩,?_⟩
    obtain ⟨l,r⟩ := hx
    unfold lo at l
    unfold hi at r
    by_cases e : n=0 <;> simp [e] at l r <;> constructor <;> linarith
  have m := (arc_open n).measurableSet
  have pres := (UnitAddCircle.measurePreserving_mk 0).measure_preimage m.nullMeasurableSet
  rw [Measure.restrict_apply ((UnitAddCircle.measurePreserving_mk 0).measurable m)] at pres
  rw [Measure.real_def,← pres,← Measure.real_def]
  exact (le_max_left _ (0:ℝ)).trans ((Real.volume_real_Ioo.symm.le).trans (measureReal_mono sub (by rw [pres]; exact measure_ne_top _ _)))

theorem arc_mem (n : ℕ) {u : UnitAddCircle} (h : u ∈ arc n) : ∃ a, track n a ∧ u = ang a := by
  obtain ⟨x,⟨l,r⟩,rfl⟩ := h
  refine ⟨4*x,?_,by unfold ang; rw [show 4*x/4=x by ring]⟩
  by_cases e : n = 0 <;> simp [track,lo,hi,e] at * <;> constructor <;> linarith

theorem rect_open (d : ℕ) : IsOpen (rectangle d) := by
  apply isOpen_set_pi (finite_univ)
  intro i _
  induction d with
  | zero => exact Fin.elim0 i
  | succ d ih =>
    cases i using Fin.cases with
    | zero => simpa [arcs] using arc_open d
    | succ i => simpa [arcs] using ih i

theorem rect_in_band (d : ℕ) (x : Torus d) (h : x ∈ rectangle d) : pad x ∈ band d := by
  induction d with
  | zero =>
    change pad x = 0
    funext i
    simp [pad]
  | succ d ih =>
    have hh := mem_univ_pi.mp h
    obtain ⟨a,ha,e⟩ := arc_mem d (show x 0 ∈ arc d by simpa [arcs] using hh 0)
    let y : Torus d := fun i => x i.succ
    have hy : y ∈ rectangle d := mem_univ_pi.mpr (fun i => by simpa [arcs,y] using hh i.succ)
    have he : insert d (ang a,y) = x := by
      rw [← e]
      simp [insert,MeasurableEquiv.piFinSuccAbove_symm_apply,y]
      exact (Fin.cons_self_tail (α := fun _ : Fin (d+1) => UnitAddCircle) x)
    exact ⟨a,pad y,ha,ih y hy,he ▸ pad_insert a y⟩

theorem rect_step (d : ℕ) : volume.real (rectangle (d+1)) =
    volume.real (arc d) * volume.real (rectangle d) := by
  unfold rectangle
  simp only [Measure.real_def,volume_pi,Measure.pi_pi,ENNReal.toReal_prod]
  rw [Fin.prod_univ_succ]
  simp [arcs]

theorem rect_lower (n : ℕ) :
    (1/10:ℝ)*(1/5:ℝ)^n ≤ volume.real (rectangle (n+1)) := by
  induction n with
  | zero =>
    rw [rect_step]
    have emp : volume.real (rectangle 0) = 1 := by
      simp [rectangle,Measure.real_def,volume_pi,Measure.pi_pi]
    rw [emp]
    simpa [hi,lo] using (show (1/10:ℝ) ≤ volume.real (arc 0) by
      have h := arc_lower 0
      norm_num [lo,hi] at h
      exact h)
  | succ n ih =>
    rw [rect_step,pow_succ]
    have h := arc_lower (n+1)
    norm_num [lo,hi] at h
    have g := mul_le_mul h ih (by positivity) (measureReal_nonneg)
    linarith only [g]

theorem uniform_box (C : Chart) (d : ℕ) (big : 5 ≤ d) :
    (1/10:ℝ)*(1/5:ℝ)^(d-1) ≤ volume.real (massRegion C d) := by
  have sub : rectangle d ⊆ region C d :=
    fun x hx => band_mem C d big (rect_in_band _ x hx)
  have m := measureReal_mono (μ := volume) (interior_maximal sub (rect_open d)) (measure_ne_top _ _)
  have e := rect_lower (d-1)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ d)] at e
  exact e.trans m

#print axioms uniform_box
end
end Signed
