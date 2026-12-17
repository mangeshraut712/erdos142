import Inclusion
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1200000

theorem plane_zero (a r : ℝ) : 0 ≤ concrete.E 0 r a := by
  have b := (le_max_left 0 (V a-1)).trans (roof_base table0 r a)
  change 0 ≤ (panel 0).f r a
  norm_num [panel,between,blend]
  exact b

theorem plane_half (a r : ℝ) : 0 ≤ concrete.E (1/2) r a := by
  have b := (le_max_left 0 (V a-1)).trans (roof_base table500000 r a)
  change 0 ≤ (panel (1/2)).f r a
  norm_num [panel,between,blend]
  exact b

/-- For the negative terminal contribution, all bit patterns except
(1,1,1) are admitted, using p=1/2 for the seventh lift. -/
theorem seven {Z : Fam} {F : Set Word} (r a s : ℝ) (p : Word)
    (i j k : ℤ) (hi : 0 ≤ i ∧ i ≤ 1) (hj : 0 ≤ j ∧ j ≤ 1)
    (hk : 0 ≤ k ∧ k ≤ 1) (bits : i = 0 ∨ j = 0 ∨ k = 0)
    (hr : 0 ≤ r ∧ r < 1/2)
    (ha : 0 ≤ a ∧ U r-1 ≤ a ∧ a < U r)
    (hs : -218/1000 ≤ s ∧ V a-1+2/1000000 ≤ s ∧ s ≤ -2/1000000)
    (hp : lpush s k p ∈ Z r a) :
    lpush r i (lpush a j (lpush s k p)) ∈ terminal concrete Z F := by
  obtain ⟨al,_,_,q,_⟩ := support r a s hr.1 ha.1 hs.2
  have a1 : a < 1 := by linarith
  have v : 0 < V a := by unfold V; linarith [ha.1]
  have s0 : s < 0 := by linarith [hs.2.2]
  let x : LowPoint := ⟨r,i,a,j,s,k,p,1/2⟩
  apply includeLow (x := x)
  refine ⟨⟨hr.1,by change r < 1; linarith [hr.2]⟩,hi,ha,hj,hk,
    fun _ => ⟨?_,s0.trans v,hs.1⟩,?_,?_,?_⟩
  · change V a - 1 ≤ s
    linarith [hs.2.1]
  · change lpush s k p ∈ (if a < 1 then Z r a else F)
    rw [ite_eq_left a1]
    exact hp
  · intro b
    exact (not_le_of_gt hr.2 b).elim
  · intro ni
    change i ≠ 0 at ni
    refine ⟨hr.2,a1,?_⟩
    by_cases j0 : j = 0
    · exact Or.inr (Or.inl ⟨j0,by change a < 1/2; linarith,s0.trans_le (plane_zero _ _)⟩)
    · refine Or.inr (Or.inr ⟨by change j = 1; omega,by change a < 1/2; linarith,
        by change k = 0; omega,?_,le_rfl,s0.trans_le (plane_half _ _)⟩)
      change (V a-s)/2 < 1/2
      linarith

/-- Recover a valid pointwise parameter from a lower envelope at a cell's
upper face. The bottom test supplies the cap when the parameter saturates. -/
theorem descend (L : ℝ → ℝ) (r a p v top s : ℝ)
    (upper : V a ≤ v) (rangeP : 0 ≤ p ∧ p ≤ 1/2)
    (test : top ≤ L p ∧ v+2/1000000-top ≤ 2*p)
    (height : s ≤ top) (bottom : v-1+2/1000000 ≤ s)
    (slope : ∀ t, p ≤ t → t ≤ 1/2 → L p - 2*(t-p) ≤ L t)
    (minor : ∀ t, p ≤ t → t ≤ 1/2 → L t+1/1000000 ≤ concrete.E t r a) :
    ∃ t : ℝ, (V a-s)/2+1/1000000 ≤ t ∧ t ≤ 1/2 ∧ s+1/1000000 ≤ concrete.E t r a := by
  let t := min (1/2) (p+(top-s)/2)
  have ge : p ≤ t := le_min rangeP.2 (by linarith)
  have cap : t ≤ 1/2 := min_le_left _ _
  have speed : t ≤ p+(top-s)/2 := min_le_right _ _
  refine ⟨t,le_min (by linarith) (by linarith [test.2]),cap,?_⟩
  linarith only [speed,test.1,slope t ge cap,minor t ge cap]

#print axioms seven
#print axioms descend
end
end Signed
