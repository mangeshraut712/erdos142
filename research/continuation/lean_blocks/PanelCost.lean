import ScaleMoments
namespace Signed.RightCost
open Signed.Simplex
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 4000

def surface (i j : ℕ) :=
  let l := edge i j
  let u := edge i (j+1)
  let m := edge (i+1) j
  let v := edge (i+1) (j+1)
  ((m.r-l.r:ℕ):ℝ)*(cost l u m+cost m u v)/10^6

def areaSum (i : ℕ) := ((List.range 56).map (surface i)).sum
def integralCost :=
  ((List.range 39).map areaSum).sum * 10^9 * (116/100) / (16*mu)

theorem combine_cost (a b : ℝ) (x y m : ℕ)
    (l : a ≤ (x:ℝ)/(360*10^33)) (r : b ≤ (y:ℝ)/(360*10^33)) :
    ((m:ℝ)*(a+b)/10^6) * (360*10^39) ≤ ((m*(x+y):ℕ):ℝ) := by
  have d := mul_le_mul_of_nonneg_left (add_le_add l r) (Nat.cast_nonneg (α := ℝ) m)
  push_cast
  linarith only [d]

theorem boundTile (i j : ℕ) : surface i j * (360*10^39) ≤ (tile i j).2 := by
  let l := edge i j
  let u := edge i (j+1)
  let m := edge (i+1) j
  let v := edge (i+1) (j+1)
  exact combine_cost _ _ _ _ (m.r-l.r) (integrated_triangle l u m) (integrated_triangle m u v)

theorem accumulate (s : List ℕ) (f : ℕ → ℝ) (g : ℕ → Bool × ℕ)
    (h : ∀ i, f i * (360*10^39) ≤ (g i).2) :
    (s.map f).sum * (360*10^39) ≤ ((s.map g).map Prod.snd).sum := by
  induction s with
  | nil => simp
  | cons i l ih =>
    simp only [List.map_cons,List.sum_cons,Nat.cast_add,add_mul]
    exact add_le_add (h i) ih

theorem panel_cost (i : ℕ) : areaSum i * (360*10^39) ≤ (panel i).2 :=
  accumulate (List.range 56) (surface i) (tile i) (boundTile i)

theorem normalized (A : ℝ) (N : ℕ) (h : A*(360*10^39) ≤ N)
    (m : N*10^15 ≤ 103317*(360*10^39)*16*562123) :
    A*10^9*(116/100)/(16*mu) ≤ 119848 := by
  have n := (Nat.cast_le (α := ℝ)).mpr m
  push_cast at n
  unfold mu
  field_simp
  linarith only [h,n]

#print axioms panel_cost
end
end Signed.RightCost
