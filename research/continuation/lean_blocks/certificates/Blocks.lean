import SumsProof
namespace Signed.Fast
open Signed.Step Signed.NestedCheck
set_option maxHeartbeats 1600000

def Complete (c : ℕ → ℕ) (lin : ℕ) (m : ℕ → ℕ) (a b : ℕ) : Prop :=
  ∀ g, a ≤ g → g < b → ∃ w, block c lin m g w = true

variable {c m : ℕ → ℕ} {lin : ℕ}
theorem join {l u r : ℕ} (x : Complete c lin m l u) (y : Complete c lin m u r) :
    Complete c lin m l r :=
  fun g gl gr => if h : g < u then x g gl h else y g (by omega) gr

theorem single {g a : ℕ} (h : block c lin m g a = true) : Complete c lin m g (g+1) := by
  intro i l r
  obtain rfl : i = g := by omega
  exact ⟨a,h⟩

theorem recursion (co : CoeffOK c lin) (all : Complete c lin m 28 400)
    (j : ℕ) (jl : 140 ≤ j) (jr : j < 2000) (q : ℕ) (hq : q < 178) :
    digit (m (j+1)) q = digit (m j) q + midBill (5*q) j := by
  obtain ⟨a,h⟩ := all (j/5) (by omega) (by omega)
  simp only [block,Bool.and_eq_true] at h
  have b := List.all_eq_true.mp h.2 (j%5) (List.mem_range.mpr (by omega))
  rw [Nat.div_add_mod] at b
  have p := List.all_eq_true.mp b q (List.mem_range.mpr hq)
  rw [beq_iff_eq] at p
  rw [innerEq co,← sameInner j (j/5) (by omega) (by omega)] at h
  rw [p]
  apply congrArg (digit (m j) q + ·)
  exact subSpec (extendE a) (innerBill j)
    (extendSpec _ _ (fun _ hk => auditSpec h.1 hk)) _ _

theorem accumulated (co : CoeffOK c lin) (all : Complete c lin m 28 400)
    (i : ℕ) (hi : i < 886) (l u : ℕ) (hl : 140 ≤ l) (le : l ≤ u) (hu : u ≤ 2000) :
    digit (m u) (i/5) = digit (m l) (i/5) + ∑ j ∈ Finset.Ico l u, midBill i j := by
  induction u, le using Nat.le_induction with
  | base => simp
  | succ u h ih =>
    rw [recursion co all u (by omega) (by omega) _ (by omega),ih (by omega),
      Finset.sum_Ico_succ_top h,sameMid i u,Nat.add_assoc]

def finish (m : ℕ → ℕ) (i : ℕ) :=
  weight (digit (m (stop i)) (i/5) - digit (m (start i)) (i/5))

theorem finishEq (co : CoeffOK c lin) (all : Complete c lin m 28 400)
    {i : ℕ} (hi : i < 886) : finish m i = formula i := by
  have p : start i ≤ stop i := by unfold start stop; omega
  unfold finish
  rw [accumulated co all i hi (start i) (stop i) (le_max_left _ _) p (min_le_left _ _),
    Nat.add_sub_cancel_left]
  rfl

#print axioms finishEq
end Signed.Fast
