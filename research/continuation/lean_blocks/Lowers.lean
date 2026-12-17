import Majorants
import InnerGrid
namespace Signed.Major
open Signed.Profiles Signed.Error Set
noncomputable section
set_option maxHeartbeats 1800000

def tab (i k : ℕ) := (data i k:ℝ)/10^9

def affine (c m : ℝ) (i k : ℕ) := c+m*((k:ℝ)/1000) + 0*i

theorem affine_low {i k : ℕ} {c m s t : ℝ}
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (h : ∀ a z, i ≤ a → a ≤ i+1 → k ≤ z → z ≤ k+1 → affine c m a z ≤ tab a z) :
    c+m*((k+t)/1000) ≤ blend tab i k s t := by
  refine le_trans ?_ (inherit_bound hs ht h)
  unfold blend line affine
  push_cast
  exact le_of_eq (by ring)

theorem offset {i k : ℕ} {s t : ℝ} (il : 185 ≤ i) (iu : i < 200)
    (kl : 660 ≤ k) (ku : k < 1000) (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    819/1000 + 430/1000*((k+t)/1000) ≤ blend tab i k s t := by
  apply affine_low hs ht
  intro a z al ar zl zr
  have h := Profiles.rectangle (i := a) (k := z) tail_minor (by omega) (by omega)
    (by omega) (by omega)
  unfold tail at h
  have p := (Nat.cast_le (α := ℝ)).mpr (of_decide_eq_true h)
  push_cast at p
  unfold affine tab
  linarith only [p]

theorem negativeTail {i k : ℕ} {s t : ℝ} (il : 88 ≤ i) (iu : i < 100)
    (kl : 443 ≤ k) (ku : k < 610) (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    567/1000 + 9/10*((k+t)/1000) ≤ blend tab i k s t := by
  apply affine_low hs ht
  intro a z al ar zl zr
  have h := Profiles.rectangle (i := a) (k := z) signed_minor (by omega) (by omega)
    (by omega) (by omega)
  unfold signed at h
  have p := (Nat.cast_le (α := ℝ)).mpr (of_decide_eq_true h)
  push_cast at p
  unfold affine tab
  linarith only [p]

def basicValue (k : ℕ) :=
  ((50-k%50)*(pRow[k/50]?.getD 0)+k%50*(pRow[k/50+1]?.getD 0) : ℕ)

def reference (i k : ℕ) :=
  (basicValue k:ℝ)/50000 + 8/100*(1-i/100:ℝ)*(1-k/1000:ℝ)

theorem ordinaryAt (i k : ℕ) (hi : i ≤ 100) (hk : k ≤ 1000) :
    reference i k ≤ X i k := by
  have h := inside i k (Nat.zero_le _) (by omega) (by omega)
  unfold lower at h
  have g : basicValue k*20000 + 800*(100-i)*(1000-k) + 1594156 ≤ data (i+100) k :=
    of_decide_eq_true h
  have p := (Nat.cast_le (α := ℝ)).mpr g
  push_cast [Nat.cast_sub hi,Nat.cast_sub hk] at p
  unfold reference X
  rw [Nat.add_comm 100 i]
  linarith only [p]

theorem ordinaryOnCell {i k : ℕ} {s t : ℝ} (hi : i < 100) (hk : k < 1000)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    line (basicValue k) (basicValue (k+1)) t / 50000 +
      8/100*(1-(i+s)/100)*(1-(k+t)/1000) ≤ blend X i k s t := by
  have h : blend reference i k s t ≤ blend X i k s t := by
    apply inherit_bound hs ht
    intro a b al ar bl br
    apply ordinaryAt <;> omega
  refine le_trans (le_of_eq ?_) h
  unfold blend reference line
  push_cast
  ring

#print axioms offset
#print axioms negativeTail
#print axioms ordinaryOnCell
end
end Signed.Major
