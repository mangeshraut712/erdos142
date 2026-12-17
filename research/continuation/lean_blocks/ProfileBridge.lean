import Range
import Continuum

namespace Signed.Profiles
open Set Signed.Error
noncomputable section
set_option maxHeartbeats 1500000

def payment (i k : ℕ) : ℝ :=
  if i ≠ 201 ∧ k ≤ 1000 ∧ 997500 ≤ cutPlus i k - 2000000 ∧
    cutPlus i k - 2000000 ≤ 1002500 then 115000 else 0

def net (i k : ℕ) : ℝ :=
  ((entry i k).1:ℝ)/4 - ((entry i k).2:ℝ)/4 + payment i k

def goal (i k : ℕ) : ℝ := mu * (targetValue i k:ℝ)

theorem atKnot {i k : ℕ} (h : covers i k) :
    goal i k + 742 + payment i k ≤ net i k := by
  have e : 1000000000*((entry i k).2+4*742) + 4*562123001*targetValue i k ≤
      1000000000*(entry i k).1 := by
    unfold covers at h
    dsimp only at h
    refine le_trans (Nat.add_le_add_right (Nat.mul_le_mul_left _
      (Nat.add_le_add_left (Nat.mul_le_mul_left _ ?_) _)) _) h
    split <;> decide
  have r := (Nat.cast_le (α := ℝ)).mpr e
  push_cast at r
  unfold net goal mu
  linarith only [r]

def interp (g : ℕ → ℕ → ℝ) (i j k : ℕ) (s t : ℝ) :=
  line (line (g i k) (g i (k+1)) t) (line (g j k) (g j (k+1)) t) s

theorem line_add {a b c d x y t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    (p : a+742+x ≤ c) (q : b+742+y ≤ d) :
    line a b t+742+line x y t ≤ line c d t := by
  apply le_trans _ (line_mono ht p q)
  unfold line
  exact le_of_eq (by ring)

structure Corners (f : ℝ → ℝ → ℝ) (i j k : ℕ) : Prop where
  a : net i k ≤ f 0 0
  b : net i (k+1) ≤ f 0 1
  c : net j k ≤ f 1 0
  d : net j (k+1) ≤ f 1 1

theorem interior {f : ℝ → ℝ → ℝ} {i j k : ℕ} {s t Js Jt actual : ℝ}
    (rows : Rows 0 202) (hi : i < 202) (hj : j < 202) (hk : k < 3001)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (values : Corners f i j k)
    (row0 : Control (f 0) (4595/2) Jt)
    (row1 : Control (f 1) (4595/2) Jt)
    (col : Control (fun x => f x t) 940 Js)
    (jump : (Js+Jt)/4 ≤ interp payment i j k s t)
    (gaps : f s t ≤ actual + 13 + 1/2) :
    interp goal i j k s t + 5181/16 ≤ actual := by
  have bound := fun a b (ha : a < 202) (hb : b < 3002) =>
    atKnot (entryBound (rows a (Nat.zero_le _) ha) hb)
  have l := line_add ht ((bound i k hi (by omega)).trans values.a)
    ((bound i (k+1) hi (by omega)).trans values.b)
  have r := line_add ht ((bound j k hj (by omega)).trans values.c)
    ((bound j (k+1) hj (by omega)).trans values.d)
  apply reserve _ (cell hs ht row0 row1 col) gaps
  exact (add_le_add le_rfl jump).trans (line_add hs l r)

#print axioms interior
end
end Signed.Profiles
