import Stream
namespace Signed
open RimInput
noncomputable section

abbrev Rule := ℝ → ℤ → Prop

def GoodRule (R : Rule) : Prop :=
  ∀ ⦃a b c : ℝ⦄ ⦃i j k : ℤ⦄, R a i → R b j → R c k →
    Midpoint (a+2*i) (b+2*j) (c+2*k) →
    a ≤ b → c ≤ b → a=b ∧ c=b ∧ i=k

def ordinary (u t : ℝ) (i : ℤ) : Prop :=
  u-1 ≤ t ∧ t < u ∧ 0 ≤ i ∧ i ≤ 1

theorem ordinary_ok (u : ℝ) : GoodRule (ordinary u) := by
  intro a b c i j k ha hb hc h l r
  obtain ⟨e,eq⟩ := signedMidpoint u u u a b c i j k (by ring)
    ⟨ha.1,ha.2.1⟩ ⟨hb.1,hb.2.1⟩ ⟨hc.1,hc.2.1⟩ ha.2.2 hc.2.2 h
  exact ⟨by linarith,by linarith,eq⟩

theorem offset_ok (u : ℝ) : GoodRule (Offset u) := by
  intro a b c i j k ha hb hc h l r
  rcases offset_sign u u u a b c i j k ha hb hc (by unfold trim; constructor <;> linarith) h
    with ⟨e,eq⟩|e
  · exact ⟨by linarith,by linarith,eq⟩
  · linarith

def liftSet (R : Rule) (T : Slices) : Set Word :=
  {x | ∃ t i, R t i ∧ ∃ p ∈ T t, x = push (t+2*i) p}

theorem lifted {R : Rule} (hr : GoodRule R) {T : Slices} (inner : ∀ t, Thin (T t)) :
    Thin (liftSet R T) := by
  apply Thin.split (fun x t => ∃ i, R t i ∧ ∃ p ∈ T t, x = push (t+2*i) p)
  · exact fun _ hx => hx
  · rintro _ _ _ a b c ⟨i,hi,x,_,rfl⟩ ⟨j,hj,y,_,rfl⟩ ⟨k,hk,z,_,rfl⟩ he hl hr'
    obtain ⟨l,r,_⟩ := hr hi hj hk (heads he).1 hl hr'
    exact ⟨l,r⟩
  · intro t
    apply (inner t).pull (fun x p => ∃ i, R t i ∧ x = push (t+2*i) p)
    · rintro x ⟨i,hi,p,hp,rfl⟩
      exact ⟨p,hp,i,hi,rfl⟩
    · rintro _ _ _ x y z ⟨i,hi,rfl⟩ ⟨j,hj,rfl⟩ ⟨k,hk,rfl⟩ e
      obtain ⟨_,_,rfl⟩ := hr hi hj hk (heads e).1 le_rfl le_rfl
      exact ⟨(heads e).2,congrArg _⟩

theorem sliceThin {D : Slices} (h : Thin (pack D)) (t : ℝ) : Thin (D t) := by
  apply h.pull (fun x p => p = push t x) (fun x hx => ⟨_,⟨t,x,hx,rfl⟩,rfl⟩)
  rintro x y z _ _ _ rfl rfl rfl e
  constructor
  · funext i
    cases i with
    | zero => rfl
    | succ j => exact congrFun e j
  · exact fun he => funext (fun i => congrFun he (i+1))

theorem translated {T : Set Word} (h : Thin T) (v : Word) :
    Thin {p | ∃ u ∈ T, p = u + v} := by
  apply h.pull (fun x p => x = p + v) (fun _ hx => hx)
  rintro _ _ _ u t w rfl rfl rfl he
  rw [add_add_add_comm, add_add_add_comm t, add_left_inj] at he
  exact ⟨he, fun h' => by rw [h']⟩

/-- Profile slices at fixed parameter. The index in the high branch and
the input family chosen on the low branch can depend on the outer slice. -/
theorem recurrent {D : Slices} (bound : ∀ a, (D a).Nonempty → -1 < a ∧ a < 3)
    (nw : NoWrap D)
    (high : ∀ a, 1 ≤ a → ∃ T : Set Word, Thin T ∧ D a ⊆ T)
    (low : ∀ a, a < 1 → ∃ (R : Rule) (T : Slices),
      GoodRule R ∧ (∀ t, Thin (T t)) ∧ D a ⊆ liftSet R T) :
    Thin (pack D) := by
  apply outside bound nw
  intro a
  rcases lt_or_ge a 1 with smallA|largeA
  · obtain ⟨_,_,r,h,inc⟩ := low a smallA
    exact (lifted r h).sub inc
  · obtain ⟨_,ht,inc⟩ := high a largeA
    exact ht.sub inc

#print axioms ordinary_ok
#print axioms offset_ok
#print axioms recurrent
end
end Signed
