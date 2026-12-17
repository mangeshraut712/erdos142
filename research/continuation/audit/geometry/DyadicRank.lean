import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Data.Fintype.Card

/- Slice decomposition of a repeated diagonal.  The index Y enumerates
   centers modulo the order-two subgroup, B their common set of lift
   labels.  This part does not assume a particular ground field. -/
namespace DyadicRank
open Fintype Submodule Module
set_option maxHeartbeats 2200000

variable {K Y J I L B : Type} [Field K] [Fintype Y] [Fintype J]
    [Fintype I] [Fintype L] [Fintype B]

/-- A vector vanishing against J prescribed columns can be chosen
    equal to one except on at most card J entries. -/
theorem manyOnes (v : Y → J → K) :
    ∃ (c : Y → K) (s : Finset Y), s.card + card J ≥ card Y ∧
      (∀ i ∈ s, c i = 1) ∧ ∀ j, ∑ y, c y * v y j = 0 := by
  classical
  obtain ⟨P,a,ha,hs,hi⟩ := exists_linearIndependent' K v
  let _ := ofInjective a ha
  have size : card P ≤ card J := by
    simpa only [finrank_pi] using hi.fintype_card_le_finrank
  have inSpan : (∑ y, v y) ∈ span K (Set.range (v ∘ a)) := by
    rw [hs]
    exact Submodule.sum_mem _ (fun y _ => subset_span (Set.mem_range_self y))
  obtain ⟨r,hr⟩ := (mem_span_range_iff_exists_fun K).mp inSpan
  let c (y : Y) := 1 - ∑ p, if a p = y then r p else 0
  let s := (Finset.univ.image a)ᶜ
  refine ⟨c,s,?_,?_,?_⟩
  · unfold s
    rw [Finset.card_compl, Finset.card_image_of_injective _ ha, Finset.card_univ]
    omega
  · intro i h
    have notin : i ∉ Finset.univ.image a := Finset.mem_compl.mp h
    have ne : ∀ p, a p ≠ i := fun p h => notin (Finset.mem_image.mpr ⟨p,Finset.mem_univ _,h⟩)
    simp [c,ne]
  · intro j
    have coeff := congrFun hr j
    simp only [Fintype.sum_apply, Pi.smul_apply, Function.comp_apply, smul_eq_mul] at coeff
    simp only [c, sub_mul, one_mul, Finset.sum_sub_distrib, Finset.sum_mul]
    rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
      (f := fun y p => (if a p = y then r p else 0) * v y j)]
    simp [ite_mul,coeff]

/-- Contracting a three-slice decomposition produces the identity
    on all retained rows. -/
theorem slices [DecidableEq Y] [DecidableEq B]
    (f : Y × B → I → K) (u : I → Y → Y × B → K)
    (g : L → Y × B → K) (w : L → Y → Y × B → K)
    (v : Y → J → K) (h : J → Y × B → Y × B → K)
    (dec : ∀ (x z : Y × B) (y : Y),
        (if x = z then if x.1 = y then (1:K) else 0 else 0) =
        (∑ i, f x i * u i y z) + (∑ l, w l y x * g l z) +
        ∑ j, v y j * h j x z) :
    card Y * card B ≤ card I + card L + card J * card B := by
  classical
  obtain ⟨c,s,hsize,hc,hzero⟩ := manyOnes v
  let e : s × B → Y × B := fun x => (x.1.val,x.2)
  have inj : Function.Injective e := by
    rintro ⟨a,b⟩ ⟨p,q⟩ eq
    simp only [e, Prod.mk.injEq] at eq
    exact Prod.ext (Subtype.ext eq.1) eq.2
  let A : Matrix (s × B) (I ⊕ L) K := Matrix.of fun x k =>
      Sum.elim (f (e x)) (fun l => ∑ y, c y * w l y (e x)) k
  let D : Matrix (I ⊕ L) (s × B) K := Matrix.of fun k z =>
      Sum.elim (fun i => ∑ y, c y * u i y (e z)) (fun l => g l (e z)) k
  have fac : (1 : Matrix (s × B) (s × B) K) = A * D := by
    ext x z
    have work := Finset.sum_congr (s₁ := Finset.univ) (s₂ := Finset.univ)
        (rfl : (Finset.univ : Finset Y) = Finset.univ)
        (fun y _ => congrArg (c y * ·) (dec (e x) (e z) y))
    have lhs : (∑ y, c y * (if e x = e z then if (e x).1 = y then (1:K) else 0 else 0)) =
        (1 : Matrix (s × B) (s × B) K) x z := by
      by_cases hx : x = z
      · subst z
        simp [mul_ite,e,hc _ x.1.property]
      · simp [hx,show e x ≠ e z from fun he => hx (inj he)]
    rw [lhs] at work
    rw [work,Matrix.mul_apply,Fintype.sum_sum_type]
    simp only [mul_add,Finset.mul_sum, Finset.sum_add_distrib, A, D,
               Matrix.of_apply, Sum.elim_inl, Sum.elim_inr, Finset.sum_mul]
    rw [Finset.sum_comm (f := fun y i => c y * (f (e x) i * u i y (e z))),
        Finset.sum_comm (f := fun y l => c y * (w l y (e x) * g l (e z))),
        Finset.sum_comm (f := fun y j => c y * (v y j * h j (e x) (e z)))]
    have center : ∀ j, (∑ y, c y * (v y j * h j (e x) (e z))) = 0 := by
      intro j
      simp only [← mul_assoc, ← Finset.sum_mul,hzero j,zero_mul]
    simp only [center,Finset.sum_const_zero,add_zero]
    congr 1
    · apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro y _
      exact mul_left_comm _ _ _
    · simp only [mul_assoc]
  have up := (Matrix.rank_mul_le_left A D).trans A.rank_le_card_width
  rw [← fac, Matrix.rank_one, Fintype.card_prod, Fintype.card_coe, Fintype.card_sum] at up
  have mul := Nat.mul_le_mul_right (card B) hsize
  rw [Nat.add_mul] at mul
  exact mul.trans (Nat.add_le_add_right up _)

#print axioms manyOnes
#print axioms slices
end DyadicRank
