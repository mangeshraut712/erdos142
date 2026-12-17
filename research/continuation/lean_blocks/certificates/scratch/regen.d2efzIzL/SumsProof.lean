import Fast
import ProgramBridge
namespace Signed.Fast
open Signed.Step Signed.NestedCheck
set_option maxHeartbeats 1800000

theorem boundsFive (i j g : ℕ) (hl : 5*g ≤ i) (hr : i < 5*g+5) :
    NestedCheck.bottom i j = NestedCheck.bottom (5*g) j ∧ top i j = top (5*g) j := by
  unfold NestedCheck.bottom top
  rcases show j = 2*(j/2) ∨ j = 2*(j/2)+1 by omega with e|e <;> rw [e] <;> omega

theorem sameInner (i g : ℕ) (hl : 5*g ≤ i) (hr : i < 5*g+5) :
    innerBill i = innerBill (5*g) := by
  funext j
  obtain ⟨l,r⟩ := boundsFive i j g hl hr
  unfold innerBill
  simp only [l,r,show i < 200 ↔ 5*g < 200 by omega]

theorem sameMid (i j : ℕ) : midBill i j = midBill (5*(i/5)) j := by
  obtain ⟨l,r⟩ := boundsFive i j (i/5) (by omega) (by omega)
  unfold midBill
  rw [l,r]

theorem auditSpec {a : ℕ} {f : ℕ → ℕ} (ok : audit a f = true)
    {k : ℕ} (hk : k ≤ 2000) :
    digit a k = ∑ j ∈ Finset.range k, f j := by
  simp only [audit,Bool.and_eq_true,beq_iff_eq] at ok
  induction k with
  | zero => simpa using ok.1
  | succ k ih =>
    have g := List.all_eq_true.mp ok.2 k (List.mem_range.mpr hk)
    simp only [good,beq_iff_eq] at g
    rw [g,ih (by omega),Finset.sum_range_succ]

theorem extendSpec (p f : ℕ → ℕ) (hp : ∀ k ≤ 2000, p k = ∑ j ∈ Finset.range k, f j)
    (k : ℕ) :
    p (min 2000 k) + 1420000*(k-2000) = ∑ j ∈ Finset.range k, withFree f j := by
  rw [← Step.extendSpec]
  unfold extend
  rw [primitiveSpec _ _ _ (min_le_left _ _),hp _ (min_le_left _ _)]
  rfl

theorem subSpec (p f : ℕ → ℕ) (hp : ∀ k, p k = ∑ j ∈ Finset.range k, withFree f j)
    (l u : ℕ) : weight (p u - p l) = total l u (withFree f) := by
  rw [← bandSpec]
  unfold NestedCheck.band
  rw [hp,hp,Step.extendSpec,Step.extendSpec]

theorem affineBase (j k : ℕ) :
    base j k = base (1999-(1999-j)%50) k + (1999-j)/50*(1999-k) := by
  have x : 1999-(1999-(1999-j)%50) = (1999-j)%50 := by omega
  unfold base
  dsimp only
  rw [x, Nat.add_assoc]
  congr 1
  have a : (1999-j)*(1999-k) =
      ((1999-j)%50)*(1999-k) + 50*((1999-j)/50*(1999-k)) := by
    rw [← Nat.mul_assoc,← Nat.add_mul,Nat.mod_add_div]
  rw [a,Nat.add_mul_div_left _ _ (by decide : 0 < 50)]

def CoeffOK (c : ℕ → ℕ) (lin : ℕ) : Prop :=
  audit lin (fun k => 1999-k) = true ∧
  ∀ r < 50, audit (c r) (base (1999-r)) = true

theorem rawPrefix {c : ℕ → ℕ} {lin : ℕ} (h : CoeffOK c lin) (j k : ℕ) (hk : k ≤ 2000) :
    rawSum c lin j k = ∑ t ∈ Finset.range k, base j t := by
  unfold rawSum
  rw [auditSpec (h.2 _ (by omega)) hk,auditSpec h.1 hk,Finset.mul_sum,← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun t _ => (affineBase j t).symm

theorem innerEq {c : ℕ → ℕ} {lin : ℕ} (h : CoeffOK c lin) (i : ℕ) :
    innerAt c lin i = innerBill i := by
  funext j
  unfold innerAt innerBill
  split
  · rfl
  · exact subSpec (extendB c lin j) (base j)
      (extendSpec _ _ (rawPrefix h j)) _ _

#print axioms innerEq
#print axioms sameInner
end Signed.Fast
