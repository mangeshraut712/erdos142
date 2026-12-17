import Midpoint
namespace Signed.Lower
open OrdinaryCells Set RimInput
noncomputable section
set_option maxHeartbeats 2100000

def planeOf (f : Form) : Plane := ⟨f.c,f.r,f.a⟩

theorem corner (c : ℤ) (n : ℕ) (x : ℝ) (h : x ∈ tile n) :
    (c:ℝ)*((n:ℝ) + (if c < 0 then (1:ℝ) else 0)) ≤ 10000*c*x := by
  obtain ⟨l,u⟩ := h
  unfold lo at l u
  push_cast at u
  split
  · next e =>
    have b : (c:ℝ) < 0 := by exact_mod_cast e
    linarith only [mul_le_mul_of_nonpos_left u.le b.le]
  · next e =>
    have b : (0:ℝ) ≤ c := by exact_mod_cast le_of_not_gt e
    linarith only [mul_le_mul_of_nonneg_left l.le b]

theorem cornerCut (f : Form) {i j : ℕ} {r a : ℝ} (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (cutoff f i j:ℝ) ≤ 10000*1000000*(planeOf f).val r a := by
  unfold cutoff planeOf Plane.val
  split_ifs <;> push_cast <;>
    have e := corner f.r i r hr <;> have g := corner f.a j a ha <;>
    split_ifs at e g <;> linarith

theorem knotFloor {i j : ℕ} {r a : ℝ} (hr : r ∈ tile i) (ha : a ∈ tile j)
    (fs : List Form) : (knot i j fs:ℝ) ≤ 1000000*roof (fs.map planeOf) r a := by
  let m := 10000*1000000*roof (fs.map planeOf) r a
  have z : 0 ≤ D0 a := le_max_left _ _
  have p := roof_base (fs.map planeOf) r a
  have mn : 0 ≤ m := by unfold m; linarith
  have b : ∀ (xs : List Form), (∀ f ∈ xs, f ∈ fs) → ∀ y : ℤ, (y:ℝ) ≤ m →
      ((xs.foldl (fun v f => max v (cutoff f i j)) y : ℤ):ℝ) ≤ m := by
    intro xs
    induction xs with
    | nil => exact fun _ _ h => h
    | cons f xs ih =>
      intro sub y hy
      rw [List.foldl_cons]
      apply ih (fun g hg => sub g (List.mem_cons_of_mem _ hg))
      rw [Int.cast_max]
      apply max_le hy
      exact (cornerCut f hr ha).trans (mul_le_mul_of_nonneg_left
        (roof_val _ _ _ _ (List.mem_map.mpr ⟨f,sub _ List.mem_cons_self,rfl⟩)) (by norm_num))
  let y := max 0 ((1414000:ℤ)*j-4360000000)
  have e : (y:ℝ) ≤ m := by
    unfold y
    rw [Int.cast_max]
    push_cast
    refine max_le mn ?_
    have w : V a-1 ≤ D0 a := le_max_right _ _
    have l := ha.1
    unfold lo at l
    unfold V at w
    unfold m
    linarith only [p,w,l]
  let v := fs.foldl (fun v f => max v (cutoff f i j)) y
  have q : (v:ℝ) ≤ m := b fs (fun _ h => h) y e
  have bound : (v.toNat:ℝ) ≤ m := by
    rcases le_total v 0 with l|l
    · rw [Int.toNat_eq_zero.mpr l,Nat.cast_zero]
      exact mn
    · rw [← Int.cast_natCast,Int.toNat_of_nonneg l]
      exact q
  have div : 10000*((v.toNat/10000:ℕ):ℝ) ≤ (v.toNat:ℝ) := by
    exact_mod_cast Nat.mul_div_le v.toNat 10000
  change ((v.toNat/10000:ℕ):ℝ) ≤ _
  unfold m at bound
  linarith only [div,bound]

#print axioms cornerCut
#print axioms knotFloor
end
end Signed.Lower
