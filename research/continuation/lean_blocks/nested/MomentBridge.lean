import Ramps
namespace Signed.Step
open Scalar
noncomputable section
set_option maxHeartbeats 1800000

def tilt (d y i : ℕ) : ℝ :=
  (↑(y-i*d:ℕ):ℝ)^2 - (↑(y-(i+1)*d:ℕ):ℝ)^2

theorem tiltNonneg (d y i : ℕ) : 0 ≤ tilt d y i := by
  unfold tilt
  apply sub_nonneg.mpr
  gcongr
  omega

theorem tiltMono (d i : ℕ) {x y : ℕ} (h : x ≤ y) : tilt d x i ≤ tilt d y i := by
  unfold tilt
  rw [sq_sub_sq,sq_sub_sq,mul_comm (_ + _) (_ - _),mul_comm (_ + _) (_ - _)]
  have e : x-i*d + (y-(i+1)*d) ≤ y-i*d + (x-(i+1)*d) := by
    rw [Nat.succ_mul]
    omega
  have p := (Nat.cast_le (α:=ℝ)).mpr e
  rw [Nat.cast_add,Nat.cast_add] at p
  apply mul_le_mul
  · linarith only [p]
  · gcongr
  · positivity
  · apply sub_nonneg.mpr
    gcongr
    omega

variable {d n bound : ℕ} {v m t : ℕ → ℕ}
def Moments (d n bound : ℕ) (v m t : ℕ → ℕ) :=
  m 0 = 0 ∧ t 0 = 0 ∧ (List.range n).all (momentCheck d bound v m t) = true

theorem momentPrefix (h : Moments d n bound v m t) (y k : ℕ) (kn : k ≤ n) (ky : k*d ≤ y) :
    (∑ i ∈ Finset.range k, (v i:ℝ)*tilt d y i) + t k = (y:ℝ)*m k := by
  induction k with
  | zero => simp [h.1,h.2.1]
  | succ i ih =>
    have low : i*d ≤ y := by rw [Nat.succ_mul] at ky; omega
    have e := ih (by omega) low
    have j := List.all_eq_true.mp h.2.2 i (List.mem_range.mpr kn)
    obtain ⟨_,mass,mom⟩ := of_decide_eq_true j
    rw [Finset.sum_range_succ,mass,mom]
    unfold tilt at *
    push_cast [Nat.cast_sub low,Nat.cast_sub ky]
    linarith only [e]

theorem momentTail (hd : 0 < d) (y : ℕ) :
    let k := min n (y/d)
    (∑ i ∈ Finset.Ico k n, (v i:ℝ)*tilt d y i) =
      ↑(if k < n then (y-k*d)^2*v k else 0 : ℕ) := by
  intro k
  have kn : k ≤ n := min_le_left _ _
  split
  · next h =>
    have e : k = y/d := min_eq_right (by unfold k at h; omega)
    have u : y < (k+1)*d := (Nat.div_lt_iff_lt_mul hd).mp (by omega)
    rw [Finset.sum_eq_single_of_mem k (Finset.mem_Ico.mpr ⟨le_rfl,h⟩)]
    · unfold tilt
      rw [Nat.sub_eq_zero_of_le u.le]
      push_cast
      ring
    · intro i hi ne
      have p : k+1 ≤ i := by have := (Finset.mem_Ico.mp hi).1; omega
      have q := u.le.trans (Nat.mul_le_mul_right d p)
      have r := q.trans (Nat.mul_le_mul_right d (Nat.le_succ i))
      simp [tilt,Nat.sub_eq_zero_of_le q,Nat.sub_eq_zero_of_le r]
  · next h => simp [show k=n by omega]

theorem momentEval (h : Moments d n bound v m t) (hd : 0 < d) (y : ℕ) :
    (ramp d n v m t y:ℝ) = ∑ i ∈ Finset.range n, (v i:ℝ)*tilt d y i := by
  let k := min n (y/d)
  have kn : k ≤ n := min_le_left _ _
  have ky : k*d ≤ y := (Nat.le_div_iff_mul_le hd).mp (min_le_right _ _)
  have e := momentPrefix h y k kn ky
  have nn : 0 ≤ ∑ i ∈ Finset.range k, (v i:ℝ)*tilt d y i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (by positivity) (tiltNonneg _ _ _)
  have lt : t k ≤ y*m k := by
    have a : (t k:ℝ) ≤ (y:ℝ)*m k := by linarith only [nn,e]
    exact_mod_cast a
  have z := momentTail (n:=n) (v:=v) hd y
  unfold ramp
  dsimp only
  rw [← Finset.sum_range_add_sum_Ico _ kn,z,Nat.cast_sub (lt.trans (Nat.le_add_right _ _)),
    Nat.cast_add,Nat.cast_mul]
  linarith only [e]

theorem momentMono (h : Moments d n bound v m t) (hd : 0 < d) :
    Monotone (ramp d n v m t) := by
  intro x y hxy
  apply (Nat.cast_le (α:=ℝ)).mp
  rw [momentEval h hd,momentEval h hd]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (tiltMono _ _ hxy) (by positivity)

#print axioms momentEval
#print axioms momentMono
end
end Signed.Step
