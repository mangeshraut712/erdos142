import Grid
import Doubling

namespace Signed
open Finset AllLengths
noncomputable section
variable {G H : Type} [Add G] [Add H]

/-- Every nonempty finite selection has a point that is no proper midpoint.
The selection may have repeated labels. -/
def Thin (S : Set G) : Prop :=
  ∀ (I : Type) [Fintype I] [Nonempty I] (p : I → G), (∀ i, p i ∈ S) →
    ∃ j, ∀ i k, p i + p k = p j + p j → p i = p k

variable {S : Set G}
theorem Thin.sub {T : Set G} (h : Thin T) (incl : S ⊆ T) : Thin S :=
  fun I _ _ p hp => h I p (fun i => incl (hp i))

theorem Thin.pull {T : Set H} (h : Thin T) (R : G → H → Prop)
    (cov : ∀ x ∈ S, ∃ u ∈ T, R x u)
    (step : ∀ {x y z u v w}, R x u → R y v → R z w → x+z=y+y →
      u+w=v+v ∧ (u=w → x=z)) : Thin S := by
  intro I _ _ p hp
  choose u hu hr using fun i => cov _ (hp i)
  obtain ⟨j,hj⟩ := h I u hu
  refine ⟨j, fun i k e => ?_⟩
  obtain ⟨he,back⟩ := step (hr i) (hr j) (hr k) e
  exact back (hj i k he)

/-- Choose a maximal fiber, and repeat there. The ordering can itself be
lexicographic. No separation constant for a real score is needed. -/
theorem Thin.split {A : Type} [LinearOrder A] (R : G → A → Prop)
    (cov : ∀ x ∈ S, ∃ a, R x a)
    (step : ∀ {x y z a b c}, R x a → R y b → R z c → x+z=y+y →
      a ≤ b → c ≤ b → a=b ∧ c=b)
    (child : ∀ a, Thin {x | R x a}) : Thin S := by
  classical
  intro I _ _ p hp
  choose f hf using fun i => cov _ (hp i)
  obtain ⟨j,_,hj⟩ := exists_max_image univ f univ_nonempty
  let J := {i : I // f i = f j}
  have : Nonempty J := ⟨⟨j,rfl⟩⟩
  have mem (i : J) : R (p i.val) (f j) := Eq.mp (congrArg (R (p i.val)) i.property) (hf i.val)
  obtain ⟨m,hm⟩ := child (f j) J (fun i => p i.val) mem
  refine ⟨m.val,fun i k he => ?_⟩
  obtain ⟨hi,hk⟩ := step (hf i) (mem m) (hf k) he (hj i (mem_univ _)) (hj k (mem_univ _))
  exact hm ⟨i,hi⟩ ⟨k,hk⟩ he

theorem Thin.strictScore (h : Thin S) (s : Finset G) (hs : ∀ x ∈ s, x ∈ S) :
    ∃ f : G → ℝ, (∀ x, 0 ≤ f x) ∧ ∀ x ∈ s, ∀ y ∈ s, ∀ z ∈ s,
      x+z=y+y → x ≠ z → f y + f y < f x + f z := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with rfl|hne
    · exact ⟨fun _ => 0,fun _ => le_rfl,by simp⟩
    have : Nonempty ↥s := hne.to_subtype
    obtain ⟨a,ha⟩ := h ↥s Subtype.val (fun x => hs _ x.property)
    obtain ⟨f,hf,lt⟩ := ih _ (erase_ssubset a.property)
      (fun x hx => hs x (mem_erase.mp hx).2)
    obtain ⟨u,_,hu⟩ := exists_max_image s f hne
    let g (x : G) := if x = a.val then f u + f u + 1 else f x
    have nn (x) : 0 ≤ g x := by
      unfold g
      split
      · linarith [hf u]
      · exact hf x
    refine ⟨g,nn,fun x hx y hy z hz e ne => ?_⟩
    have ya : y ≠ a.val := by
      intro eq
      subst y
      exact ne (ha ⟨x,hx⟩ ⟨z,hz⟩ e)
    have gy : g y = f y := ite_eq_right ya
    rw [gy]
    by_cases xa : x = a.val
    · rw [show g x = _ from ite_eq_left xa]
      linarith [hu y hy,nn z]
    by_cases za : z = a.val
    · rw [show g z = _ from ite_eq_left za]
      linarith [hu y hy,nn x]
    simpa only [g,ite_eq_right xa,ite_eq_right za] using lt x (mem_erase.mpr ⟨xa,hx⟩)
      y (mem_erase.mpr ⟨ya,hy⟩) z (mem_erase.mpr ⟨za,hz⟩) e ne

theorem Thin.scorable {d : ℕ} {F : Set (Torus d)} (h : Thin F) : Scorable F := by
  classical
  intro P hp
  obtain ⟨f,_,hf⟩ := h.strictScore P hp
  obtain ⟨g,hg⟩ := Doubling.repair P (fun x => f x.val) (fun x y z e ne =>
    hf _ x.property _ y.property _ z.property e (fun eq => ne (Subtype.ext eq)))
  let u (x : Torus d) := if hx : x ∈ P then g ⟨x,hx⟩ else 0
  refine ⟨u,fun x hx y hy z hz e => ?_⟩
  simp only [u,dite_eq_left hx,dite_eq_left hy,dite_eq_left hz]
  have step := hg ⟨x,hx⟩ ⟨y,hy⟩ ⟨z,hz⟩ e
  exact ⟨step.1,fun ne => step.2 (fun eq => ne (congrArg Subtype.val eq))⟩

#print axioms Thin.scorable
end
end Signed
