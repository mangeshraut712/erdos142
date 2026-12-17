import TypeTransfer
import Mathlib.Data.Finset.Max

open Finset
namespace Doubling
/-- For finite sets, taking a maximum on each doubling fiber repairs a score
    that is strict on proper triples but uncontrolled on repeated endpoints. -/
theorem repair {G : Type*} [Add G] (B : Finset G) (f : ↥B → ℝ)
    (hs : ∀ x y z : ↥B, x.val + z.val = y.val + y.val → x ≠ z →
       f y + f y < f x + f z) :
    ∃ g : ↥B → ℝ, ∀ x y z : ↥B, x.val + z.val = y.val + y.val →
      g y + g y ≤ g x + g z ∧ (x ≠ z → g y + g y < g x + g z) := by
  classical
  let D (x : ↥B) := x.val + x.val
  let F (x : ↥B) := univ.filter (fun u : ↥B => D u = D x)
  have best (x : ↥B) : ∃ u : ↥B, D u = D x ∧ ∀ v : ↥B, D v = D x → f v ≤ f u := by
    have hx : x ∈ F x := mem_filter.mpr ⟨mem_univ _,rfl⟩
    obtain ⟨u,hu,mx⟩ := exists_max_image (F x) f ⟨x,hx⟩
    exact ⟨u,(mem_filter.mp hu).2,fun v hv => mx v (mem_filter.mpr ⟨mem_univ _,hv⟩)⟩
  choose top ht hmax using best
  refine ⟨fun x => f (top x), ?_⟩
  intro x y z e
  by_cases ne : x ≠ z
  · have h := hs x (top y) z (e.trans (ht y).symm) ne
    have h' := h.trans_le (add_le_add (hmax x x rfl) (hmax z z rfl))
    exact ⟨h'.le, fun _ => h'⟩
  · have h : x = z := not_ne_iff.mp ne
    subst z
    have hle := hmax x (top y) ((ht y).trans e.symm)
    exact ⟨add_le_add hle hle, fun h => (h rfl).elim⟩

#print axioms repair
end Doubling
