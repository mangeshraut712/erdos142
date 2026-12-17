import Tower
namespace Signed
open Finset
noncomputable section
variable {L : Type} {P : L → Word} {S : Set L} {H : Set Word}

/-- Given any finite family of low points, a score may be chosen *after*
the family is known. Only mixed triples with a positive center matter. -/
def Separates (P : L → Word) (H : Set Word) (s : Finset L) (f : L → ℝ) : Prop :=
  (∃ i ∈ s, 0 < f i) ∧
  (∀ i ∈ s, ∀ j ∈ s, ∀ k ∈ s, P i+P k=P j+P j → 0 < f j →
    2*f j ≤ f i+f k) ∧
  (∀ i ∈ s, ∀ j ∈ s, ∀ z ∈ H, P i+z=P j+P j → 0 < f j → f j < f i)

theorem merge (lo : Thin (P '' S)) (hi : Thin H)
    (both : ∀ x ∈ H, ∀ j ∈ S, ∀ z ∈ H, x+z ≠ P j+P j)
    (sep : ∀ s : Finset L, s.Nonempty → (∀ i ∈ s, i ∈ S) → ∃ f, Separates P H s f) :
    Thin ((P '' S) ∪ H) := by
  classical
  intro I _ _ p hp
  by_cases allH : ∀ i, p i ∈ H
  · exact hi I p allH
  push Not at allH
  obtain ⟨u,hu⟩ := allH
  let A := {i : I // p i ∉ H}
  have mem (i : A) : ∃ l ∈ S, P l = p i.val := (hp i.val).resolve_right i.property
  choose x hx px using mem
  let s := univ.image x
  have au : A := ⟨u,hu⟩
  have sn : s.Nonempty := ⟨x au,mem_image_of_mem x (mem_univ _)⟩
  have ss (l) (hl : l ∈ s) : l ∈ S := by
    obtain ⟨i,_,rfl⟩ := mem_image.mp hl
    exact hx i
  obtain ⟨f,⟨a,ha,fa⟩,conv,mix⟩ := sep s sn ss
  obtain ⟨b,hb,hmax⟩ := exists_max_image s f sn
  let J := {l : L // l ∈ s ∧ f l = f b}
  have : Fintype J := Fintype.ofFinset (s.filter fun l => f l = f b) (fun _ => mem_filter)
  have : Nonempty J := ⟨⟨b,hb,rfl⟩⟩
  obtain ⟨y,hy⟩ := lo J (fun j => P j.val) (fun j => ⟨_,ss _ j.property.1,rfl⟩)
  obtain ⟨m,_,hm⟩ := mem_image.mp y.property.1
  have py : p m.val = P y.val := (px m).symm.trans (congrArg P hm)
  have pos : 0 < f y.val := y.property.2.symm ▸ fa.trans_le (hmax a ha)
  have forbid (i : A) (k : I) (hk : p k ∈ H) (e : p i.val+p k=P y.val+P y.val) : False := by
    have hxi : x i ∈ s := mem_image_of_mem x (mem_univ _)
    have lt := mix _ hxi _ y.property.1 _ hk (by rw [px]; exact e) pos
    linarith [y.property.2,hmax _ hxi]
  refine ⟨m.val,fun i k e => ?_⟩
  rw [py] at e
  by_cases h₁ : p i ∈ H
  · by_cases h₂ : p k ∈ H
    · exact (both _ h₁ _ (ss _ y.property.1) _ h₂ e).elim
    · exact (forbid ⟨k,h₂⟩ i h₁ ((add_comm _ _).trans e)).elim
  by_cases h₂ : p k ∈ H
  · exact (forbid ⟨i,h₁⟩ k h₂ e).elim
  let v : A := ⟨i,h₁⟩
  let w : A := ⟨k,h₂⟩
  have hv : x v ∈ s := mem_image_of_mem x (mem_univ _)
  have hw : x w ∈ s := mem_image_of_mem x (mem_univ _)
  have e' : P (x v)+P (x w)=P y.val+P y.val := by rw [px,px]; exact e
  have le := conv _ hv _ y.property.1 _ hw e' pos
  have fv : f (x v) = f b := by linarith [y.property.2,hmax _ hv,hmax _ hw]
  have fw : f (x w) = f b := by linarith [y.property.2,hmax _ hv,hmax _ hw]
  exact (px v).symm.trans ((hy ⟨_,hv,fv⟩ ⟨_,hw,fw⟩ e').trans (px w))

#print axioms merge
end
end Signed
