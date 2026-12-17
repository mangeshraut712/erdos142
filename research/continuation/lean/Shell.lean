import GaussianIteration

namespace LatticeShell
open Finset

/-- Masking, pulling back along an additive map and restricting to
a window of injectivity preserve freedom from nontrivial progressions. -/
theorem transfer {G H : Type*} [AddCommGroup G] [AddCommGroup H]
    (f : G →+ H) (W : Set G) (T : Set H) (offset : G)
    (inj : Set.InjOn f W)
    (noap : ∀ x ∈ T, ∀ y ∈ T, ∀ z ∈ T, x + z = y + y → x = y)
    (x y z : G)
    (hx : x - offset ∈ W ∧ f (x - offset) ∈ T)
    (hy : y - offset ∈ W ∧ f (y - offset) ∈ T)
    (hz : z - offset ∈ W ∧ f (z - offset) ∈ T)
    (hap : x + z = y + y) : x = y := by
  have key : f (x - offset) + f (z - offset) =
             f (y - offset) + f (y - offset) := by
    rw [← map_add, ← map_add, sub_add_sub_comm, sub_add_sub_comm, hap]
  have h := noap _ hx.2 _ hy.2 _ hz.2 key
  simpa using congrArg (fun t : G => t + offset) (inj hx.1 hy.1 h)

/-- If one radius may have full mass and every other radius has
small mass, sum the estimates without any independence assumption. -/
theorem mixture (n : ℕ) (p : ℕ → ℝ) (S : ℕ → Prop) [DecidablePred S]
    (e M : ℝ) (hm : 0 ≤ M)
    (single : ∀ i j, S i → S j → i = j)
    (big : ∀ i, p i ≤ e + M) (small : ∀ i, ¬ S i → p i ≤ e) :
    ∑ j ∈ range n, p j ≤ n * e + M := by
  by_cases h : ∃ j, S j
  · obtain ⟨k, hk⟩ := h
    calc
      _ ≤ ∑ j ∈ range n, (e + if j = k then M else 0) := by
        refine sum_le_sum fun i _ => ?_
        by_cases h' : i = k
        · simpa [h'] using big i
        · simpa [h'] using small i (fun hi => h' (single i k hi hk))
      _ ≤ _ := by
        rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, sum_ite_eq']
        by_cases hk' : k ∈ range n <;> simp [hk', hm]
  · have z : ∑ j ∈ range n, p j ≤ ∑ _ ∈ range n, e :=
      sum_le_sum fun i _ => small i (fun hi => h ⟨i,hi⟩)
    simp only [sum_const, card_range, nsmul_eq_mul] at z
    linarith

/-- Discrete arithmetic spacing and the uniform multiplicity choice. -/
theorem arithmetic (n : ℕ) (p : ℕ → ℝ) (w b s e M : ℝ)
    (hw : 0 < w) (hm : 0 ≤ M) (big : ∀ i, p i ≤ e + M)
    (small : ∀ i : ℕ, w / 2 ≤ |s + i * (2*w) - b| → p i ≤ e) :
    ∑ j ∈ range n, p j ≤ n * e + M := by
  apply mixture n p (fun i => |s + i * (2*w) - b| < w/2) e M hm
  · intro i j
    exact GaussianIteration.one_radius i j s b w hw
  · exact big
  · simpa only [not_lt] using small

#print axioms transfer
#print axioms mixture
#print axioms arithmetic
end LatticeShell
