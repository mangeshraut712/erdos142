import PanelCost
namespace Signed.RightCost
noncomputable section
set_option maxHeartbeats 300000
set_option maxRecDepth 1500
theorem grid_eq : (((List.range 39).map panel).map Prod.snd).sum = result.2 := by
  unfold result
  dsimp only
  have literal : List.range 39 = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] := by decide
  rw [literal]
  simp only [List.map_cons,List.map_nil]

theorem combine (s : List ℕ) (g : ℕ → Bool × ℕ) (f : ℕ → ℝ) (r : Bool × ℕ)
    (h : ∀ i, f i * (360*10^39) ≤ (g i).2)
    (eq : ((s.map g).map Prod.snd).sum = r.2)
    (c : r.1 = true ∧ r.2 * 10^15 ≤ 103317*(360*10^39)*16*562123 ∧
      103317*116 ≤ 119848*100) :
    (s.map f).sum * 10^9 * (116/100) / (16*mu) ≤ 119848 := by
  have b := accumulate s f g h
  rw [eq] at b
  exact normalized _ r.2 b c.2.1

attribute [local irreducible] panel result tile
theorem right : integralCost ≤ 119848 := by
  unfold integralCost
  exact combine (List.range 39) panel areaSum result panel_cost grid_eq bound
#print axioms right
end
end Signed.RightCost
