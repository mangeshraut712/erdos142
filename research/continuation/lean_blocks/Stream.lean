import Thin
import RimInput
namespace Signed
open RimInput AllLengths
noncomputable section

abbrev Word := ℕ → UnitAddCircle
abbrev Slices := ℝ → Set Word
def ang (t : ℝ) : UnitAddCircle := ((t/4 : ℝ) : UnitAddCircle)
def push (t : ℝ) (p : Word) : Word
  | 0 => ang t
  | i+1 => p i

theorem midAng {a b c : ℝ} (he : ang a + ang c = ang b + ang b) : Midpoint a b c := by
  unfold ang at he
  rw [← AddCircle.coe_add, ← AddCircle.coe_add, ← sub_eq_zero, ← AddCircle.coe_sub,
    AddCircle.coe_eq_zero_iff] at he
  obtain ⟨j,hj⟩ := he
  rw [zsmul_eq_mul,mul_one] at hj
  exact ⟨j,by linarith⟩

theorem heads {a b c : ℝ} {x y z : Word}
    (he : push a x + push c z = push b y + push b y) :
    Midpoint a b c ∧ x + z = y + y :=
  ⟨midAng (congrFun he 0),funext fun i => congrFun he (i+1)⟩

theorem fixed {a : ℝ} {T : Set Word} (h : Thin T) :
    Thin {x | ∃ p ∈ T, x = push a p} := by
  apply h.pull (fun x p => x = push a p) (fun _ hx => hx)
  rintro _ _ _ u v w rfl rfl rfl e
  exact ⟨(heads e).2,congrArg (push a)⟩

def pack (D : Slices) : Set Word := {x | ∃ a, ∃ p ∈ D a, x = push a p}
def NoWrap (D : Slices) : Prop :=
  ∀ ⦃a b c : ℝ⦄ ⦃x y z : Word⦄, x ∈ D a → y ∈ D b → z ∈ D c →
    x+z=y+y → a+c ≠ 4+2*b

/-- When choosing the smallest outer representative a positive wrap is the only obstruction. -/
theorem outside {D : Slices} (bound : ∀ a, (D a).Nonempty → -1 < a ∧ a < 3)
    (nw : NoWrap D) (inner : ∀ a, Thin (D a)) : Thin (pack D) := by
  apply Thin.split (A := ℝ) (fun x t => ∃ p ∈ D (-t), x = push (-t) p)
  · rintro x ⟨a,p,hp,rfl⟩
    exact ⟨-a,p,by simpa,by simp⟩
  · rintro _ _ _ a b c ⟨x,hx,rfl⟩ ⟨y,hy,rfl⟩ ⟨z,hz,rfl⟩ he hab hcb
    obtain ⟨⟨j,hj⟩,ht⟩ := heads he
    obtain ⟨_,ha⟩ := bound _ ⟨_,hx⟩
    obtain ⟨hb,_⟩ := bound _ ⟨_,hy⟩
    obtain ⟨_,hc⟩ := bound _ ⟨_,hz⟩
    have lo : 0 ≤ (j:ℝ) := by linarith
    have hi : (j:ℝ) < 2 := by linarith
    have hlo : 0 ≤ j := by exact_mod_cast lo
    have hhi : j < 2 := by exact_mod_cast hi
    rcases (show j = 0 ∨ j = 1 by omega) with rfl|rfl
    · norm_num at hj
      constructor <;> linarith
    · norm_num at hj
      exact (nw hx hy hz ht (by linarith)).elim
  · intro t
    exact fixed (inner (-t))

theorem small {D : Slices} (b : ∀ a, (D a).Nonempty → 0 ≤ a ∧ a < 2)
    (inner : ∀ a, Thin (D a)) : Thin (pack D) := by
  apply outside _ _ inner
  · intro a h
    obtain ⟨h₁,h₂⟩ := b a h
    constructor <;> linarith
  · intro a t c x y z hx hy hz _ eq
    linarith [(b _ ⟨x,hx⟩).2,(b _ ⟨y,hy⟩).1,(b _ ⟨z,hz⟩).2]

def box : ℕ → Set Word
  | 0 => {0}
  | d+1 => pack (fun w => {x | (0 ≤ w ∧ w < 2) ∧ x ∈ box d})

theorem seed (d : ℕ) : Thin (box d) := by
  induction d with
  | zero =>
    intro I _ h p hp
    exact ⟨Classical.choice h,fun i k _ => (show p i = 0 from hp i).trans
      (show p k = 0 from hp k).symm⟩
  | succ d ih =>
    rw [box]
    exact small (fun _ ⟨_,hx⟩ => hx.1) (fun _ => ih.sub fun _ hx => hx.2)

/-- Zero extension to streams, for comparing finite dimensional tori. -/
def pad {d : ℕ} (x : Torus d) : Word :=
  fun i => if hi : i < d then x ⟨i,hi⟩ else 0

def truncSet (d : ℕ) (S : Set Word) : Set (Torus d) := {x | pad x ∈ S}

theorem truncate {S : Set Word} (h : Thin S) (d : ℕ) : Scorable (truncSet d S) := by
  apply Thin.scorable
  apply h.pull (fun x u => u = pad x) (fun x hx => ⟨pad x,hx,rfl⟩)
  rintro x y z _ _ _ rfl rfl rfl e
  constructor
  · funext i
    by_cases hi : i < d
    · simpa [pad,hi] using congrFun e ⟨i,hi⟩
    · simp [pad,hi]
  · intro eq
    funext i
    simpa [pad,i.isLt] using congrFun eq i.val

#print axioms truncate
#print axioms seed
end
end Signed
