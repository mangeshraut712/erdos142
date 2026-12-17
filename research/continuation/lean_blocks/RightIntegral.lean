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

def amount : ℕ := 334519679745950606175218061321351525708

set_option maxHeartbeats 18000 in
theorem recorded : (((List.range 39).map panel).map Prod.snd).sum = amount :=
  Eq.trans grid_eq (congrArg Prod.snd totals)

theorem approved : amount * 10^15 ≤ 103317*(360*10^39)*16*562123 := by decide +kernel

theorem apply_cost (s : List ℕ) (f : ℕ → ℝ) (g : ℕ → Bool × ℕ)
    (h : ∀ i, f i * (360*10^39) ≤ (g i).2)
    (k : ((s.map g).map Prod.snd).sum = amount) :
    (s.map f).sum * 10^9 * (116/100) / (16*mu) ≤ 119848 := by
  have b := accumulate s f g h
  rw [k] at b
  exact normalized _ amount b approved

set_option maxHeartbeats 18000
theorem right : integralCost ≤ 119848 :=
  apply_cost (List.range 39) areaSum panel panel_cost recorded
#print axioms right
end
end Signed.RightCost
