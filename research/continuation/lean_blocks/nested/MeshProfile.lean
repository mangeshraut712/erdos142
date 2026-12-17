import NestedMass
import Lowers
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory Profiles Major Error
noncomputable section
set_option maxHeartbeats 1200000
set_option maxRecDepth 16000

def leftValue (k : ℕ) := 10*((100-k%100)*pRow[k/100]?.getD 0 + k%100*pRow[k/100+1]?.getD 0)
def goodLeft (k : ℕ) := decide
  (basicValue (k/2) ≤ basicValue (k/2+1) ∧
    leftValue k = 10*((2-k%2)*basicValue (k/2) + k%2*basicValue (k/2+1)))

set_option maxHeartbeats 12000000 in
theorem allLeft : (List.range 2000).all goodLeft = true := by decide +kernel

theorem leftMinor {k : ℕ} {t : ℝ} (hk : k < 2000) (ht : (↑(k%2:ℕ):ℝ)/2 ≤ t) :
    (leftValue k:ℝ)/1000000 ≤ line (basicValue (k/2)) (basicValue (k/2+1)) t / 50000 := by
  obtain ⟨h,e⟩ := of_decide_eq_true
    (List.all_eq_true.mp allLeft k (List.mem_range.mpr hk))
  have l := (Nat.cast_le (α:=ℝ)).mpr h
  have p := mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr l)
  rw [e]
  push_cast [Nat.cast_sub (by omega : k%2 ≤ 2)]
  unfold line
  linarith only [p]

theorem prodMinor {i k : ℕ} {a t : ℝ} (hi : i < 2000) (hk : k < 2000)
    (ha : a ∈ cell i) (ht : t ∈ cell k) :
    (((1999-i)*(1999-k)/50:ℕ):ℝ)/1000000 ≤ 8/100*(1-a)*(1-t) := by
  have h := (Nat.cast_le (α:=ℝ)).mpr (Nat.div_mul_le_self ((1999-i)*(1999-k)) 50)
  push_cast [Nat.cast_sub (by omega : i ≤ 1999),Nat.cast_sub (by omega : k ≤ 1999)] at h
  have l : 1999-(i:ℝ) ≤ 2000*(1-a) := by linarith [(ends ha).2]
  have r : 1999-(k:ℝ) ≤ 2000*(1-t) := by linarith [(ends ht).2]
  have p := mul_le_mul l r (by have : (k:ℝ) ≤ 1999 := by exact_mod_cast (by omega : k ≤ 1999)
                               linarith) (by linarith [(below hi ha).2])
  linarith only [h,p]

def LowX (C : Chart) (n : ℕ) : Prop :=
  ∀ i k : ℕ, i < 200 → k < 1000 → ∀ s ∈ Icc (0:ℝ) 1, ∀ t ∈ Icc (0:ℝ) 1,
    let v := (i+s)/100 - 1
    let w := (k+t)/1000
    (-1 < v) → v < 1 → 0 < w → w < 1 →
    unit (n+1) * 10^9 * Major.blend tab i k s t ≤ amount n (tower C n).T v w

theorem meshCoords {i : ℕ} {a : ℝ} (h : a ∈ cell i) (d q : ℕ) (e : d*q=2000) :
    (↑(i%d:ℕ):ℝ)/d < (q:ℝ)*a - ↑(i/d:ℕ) ∧ (q:ℝ)*a - ↑(i/d:ℕ) < 1 := by
  have dn : 0 < (d:ℝ) := by
    exact_mod_cast (show 0 < d from Nat.pos_of_ne_zero (fun h => by simp [h] at e))
  have eq := congrArg (Nat.cast (R:=ℝ)) (Nat.mod_add_div i d)
  have dq := congrArg (Nat.cast (R:=ℝ)) e
  push_cast at eq dq
  have r := congrArg (fun x : ℝ => x*a) dq
  have b := (Nat.cast_le (α:=ℝ)).mpr (show i%d+1 ≤ d from Nat.mod_lt i
    (by exact_mod_cast dn))
  push_cast at b
  obtain ⟨l,u⟩ := ends h
  constructor
  · rw [div_lt_iff₀ dn]
    linarith only [l,r,eq]
  · apply lt_of_mul_lt_mul_left _ dn.le
    linarith only [u,r,eq,b]

#print axioms allLeft
#print axioms meshCoords
end
end Signed.Step
