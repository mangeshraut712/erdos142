import SignedCredit
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set
noncomputable section
set_option maxHeartbeats 1500000

def seedArc : Set UnitAddCircle := ((↑) : ℝ → UnitAddCircle) '' Ioo (0:ℝ) (1/4)
def seedRect (n : ℕ) : Set (Torus n) := univ.pi fun _ => seedArc

theorem seedOpen : IsOpen seedArc := QuotientAddGroup.isOpenMap_coe _ isOpen_Ioo

theorem seedLength : 1/4 ≤ volume.real seedArc := by
  have sub : Ioo (0:ℝ) (1/4) ⊆
      (((↑) : ℝ → UnitAddCircle) ⁻¹' seedArc) ∩ Ioc (0:ℝ) (0+1) := by
    intro t ht
    exact ⟨⟨t,ht,rfl⟩,ht.1,by linarith [ht.2]⟩
  have m := seedOpen.measurableSet
  have pres := (UnitAddCircle.measurePreserving_mk 0).measure_preimage m.nullMeasurableSet
  rw [Measure.restrict_apply ((UnitAddCircle.measurePreserving_mk 0).measurable m)] at pres
  rw [Measure.real_def,← pres,← Measure.real_def]
  refine le_trans ?_ (measureReal_mono sub (by rw [pres]; exact measure_ne_top _ _))
  rw [Real.volume_real_Ioo]
  simp

theorem seedIn (n : ℕ) : seedRect n ⊆ truncSet n (box n) := by
  induction n with
  | zero =>
    intro x _
    change pad x = 0
    funext i
    simp [pad]
  | succ n ih =>
    intro x hx
    have f := mem_univ_pi.mp hx
    obtain ⟨t,ht,e⟩ := f 0
    let y : Torus n := fun i => x i.succ
    have hy : y ∈ seedRect n := mem_univ_pi.mpr (fun i => f i.succ)
    have he : insert n (ang (4*t),y) = x := by
      have h : ang (4*t) = x 0 := by unfold ang; rw [show 4*t/4=t by ring]; exact e
      rw [h]
      simp [insert,MeasurableEquiv.piFinSuccAbove_symm_apply,y]
      exact (Fin.cons_self_tail (α := fun _ : Fin (n+1) => UnitAddCircle) x)
    exact ⟨4*t,pad y,⟨⟨by linarith [ht.1],by linarith [ht.2]⟩,ih hy⟩,he ▸ pad_insert _ _⟩

def seedBound (n : ℕ) := 1/2 * (1/5:ℝ)^n

theorem seedStep (n : ℕ) : seedBound (n+1) = seedBound n / 5 := by
  unfold seedBound
  rw [pow_succ]
  ring

theorem seedMeasure (n : ℕ) : seedBound n ≤ volume.real (seedRect n) := by
  have f : (1/5:ℝ) ≤ volume.real seedArc := le_trans (by norm_num) seedLength
  have p : volume.real (seedRect n) = volume.real seedArc ^ n := by
    simp [seedRect,Measure.real_def,volume_pi,Measure.pi_pi]
  rw [p]
  exact (mul_le_of_le_one_left (by positivity) (by norm_num : (1/2:ℝ) ≤ 1)).trans
    (pow_le_pow_left₀ (by norm_num) f n)

theorem seedRectOpen (n : ℕ) : IsOpen (seedRect n) :=
  isOpen_set_pi finite_univ (fun _ _ => seedOpen)

theorem smallBox (C : Chart) (n : ℕ) (h : 1 ≤ n) (k : n ≤ 4) : (tower C (n-1)).F = box n := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
  cases m with
  | zero => rfl
  | succ m =>
    change (advance C (m+2) (tower C m)).F = box (m+2)
    simp only [advance,ite_eq_left (by omega : m+2 ≤ 4)]

theorem massSeed (C : Chart) (n : ℕ) (hn : 0 < n) :
    seedBound n ≤ volume.real (massRegion C n) := by
  by_cases h : 5 ≤ n
  · obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
    refine le_trans (le_of_eq ?_) (uniform_box C (m+1) h)
    rw [seedStep]
    simp only [Nat.add_sub_cancel,seedBound]
    ring
  · unfold massRegion region
    rw [smallBox C n hn (by omega)]
    exact (seedMeasure n).trans (measureReal_mono (interior_maximal (seedIn n)
      (seedRectOpen n)) (measure_ne_top _ _))

#print axioms massSeed
end
end Signed.Step
