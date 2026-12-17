import PInduction
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Major Error Filter
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 6500

/-- Column 1000 is the limit from below. The right-hand part begins at 1001. -/
def tableHigh (v a : ℝ) :=
  let i := ⌊100*(v+1)⌋₊
  let k := ⌊1000*a⌋₊
  10^9*Major.blend tab i (k+1) (100*(v+1)-i) (1000*a-k)

theorem tabCap {i k : ℕ} (hi : i ≤ 200) (hk : k ≤ 3001) : tab i k ≤ 2 := by
  have h := Profiles.allRows i (Nat.zero_le _) (by omega)
  simp only [Profiles.pass,Bool.and_eq_true] at h
  have m := List.all_eq_true.mp h.2 k (List.mem_range.mpr (by omega))
  simp only [Profiles.accepts,ite_eq_right (by omega : i ≠ 201),Profiles.valid,
    Bool.and_eq_true,decide_eq_true_eq] at m
  have q : (Profiles.data i k:ℝ) ≤ 2000000000 := by
    exact_mod_cast (show Profiles.data i k ≤ 2000000000 from m.2.1.1.2)
  unfold tab
  linarith only [q]

theorem tableStart (v a : ℝ) (hv : -1 < v ∧ v < 1) (ha : 1 < a ∧ a < 3) :
    tableHigh v a ≤ 2000000000 := by
  let i := ⌊100*(v+1)⌋₊
  let k := ⌊1000*a⌋₊
  have il : (i:ℝ) ≤ 100*(v+1) := Nat.floor_le (by linarith [hv.1])
  have kl : (k:ℝ) ≤ 1000*a := Nat.floor_le (by linarith [ha.1])
  have hi : i < 200 := by exact_mod_cast (by linarith [hv.2] : (i:ℝ) < 200)
  have hk : k < 3000 := by exact_mod_cast (by linarith [ha.2] : (k:ℝ) < 3000)
  have ir : 100*(v+1) < (i:ℝ)+1 := Nat.lt_floor_add_one _
  have kr : 1000*a < (k:ℝ)+1 := Nat.lt_floor_add_one _
  have ix : 100*(v+1)-(i:ℝ) ∈ Icc (0:ℝ) 1 := ⟨by linarith,by linarith⟩
  have kx : 1000*a-(k:ℝ) ∈ Icc (0:ℝ) 1 := ⟨by linarith,by linarith⟩
  have e := inherit_bound (f:=tab) (g:=fun _ _ => 2) (i:=i) (k:=k+1)
    ix kx (by intros; apply tabCap <;> omega)
  have c (s t : ℝ) : Major.blend (fun _ _ => 2) i (k+1) s t = 2 := by
    unfold Major.blend line
    ring
  rw [c] at e
  change 10^9*Major.blend tab i (k+1) (100*(v+1)-i) (1000*a-k) ≤ _
  linarith only [e]

def HighTarget : Prop := ∀ v a : ℝ, -1 < v ∧ v < 1 → 1 < a ∧ a < 3 →
  4*mu*tableHigh v a ≤ ∫ t in max (-1) (cut v (a-2))..3, response tableHigh (a-2) t

theorem concreteRate (panel : PanelTarget) (cash : CellTarget) (ret : Retained)
    (high : HighTarget) (terminal : ZEnvelope tableHigh) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  rateFromBounds (H:=tableHigh) panel cash ret ⟨tableStart,high,terminal⟩ m hm

#print axioms tableStart
#check concreteRate
#print axioms concreteRate
end
end Signed.Lower
