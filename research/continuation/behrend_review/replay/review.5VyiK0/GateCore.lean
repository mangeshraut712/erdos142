import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
Exact verification of nonnegative combinations of six-variable affine
inequalities. A coefficient is its integer numerator after the witness
denominators have been cleared. The index outside the list contributes
the zero row. The witness includes the coefficient of the constant 1.
-/
namespace Gate
structure Point where
  r : ℝ
  t : ℝ
  b : ℝ
  v : ℝ
  s : ℝ
  u : ℝ

structure Row where
  c : Int
  r : Int
  t : Int
  b : Int
  v : Int
  s : Int
  u : Int
deriving DecidableEq

def constRow (n : Int) : Row := ⟨n,0,0,0,0,0,0⟩
def plus (a b : Row) : Row :=
  ⟨a.c+b.c,a.r+b.r,a.t+b.t,a.b+b.b,a.v+b.v,a.s+b.s,a.u+b.u⟩
def smul (n : Nat) (a : Row) : Row :=
  ⟨n*a.c,n*a.r,n*a.t,n*a.b,n*a.v,n*a.s,n*a.u⟩

abbrev Terms := List (Nat × Nat)
abbrev Witness := Nat × Terms
abbrev Test := List Row × Row

def atIndex (d : Nat) (A : List Row) : Row := A[d]?.getD (constRow 0)

def comb (A : List Row) : Terms → Row
  | [] => constRow 0
  | (i,n) :: l => plus (smul n (atIndex i A)) (comb A l)

def verify (T : Test) (w : Witness) : Bool :=
  decide (0 < w.1) && decide (comb (T.1 ++ [constRow 1]) w.2 = smul w.1 T.2)

def check : List Test → List Witness → Bool
  | [], [] => true
  | T :: ts, w :: ws => verify T w && check ts ws
  | _, _ => false

noncomputable section
def eval (p : Point) (a : Row) : ℝ :=
  a.c + a.r*p.r + a.t*p.t + a.b*p.b + a.v*p.v + a.s*p.s + a.u*p.u

theorem eval_plus (p : Point) (a b : Row) :
    eval p (plus a b) = eval p a + eval p b := by
  simp only [eval, plus, Int.cast_add]
  ring

theorem eval_mul (p : Point) (n : Nat) (a : Row) :
    eval p (smul n a) = (n : ℝ) * eval p a := by
  simp only [eval, smul, Int.cast_mul, Int.cast_natCast]
  ring

theorem atIndex_nonneg {p : Point} {A : List Row}
    (h : ∀ a ∈ A, 0 ≤ eval p a) (i : Nat) :
    0 ≤ eval p (atIndex i A) := by
  unfold atIndex
  by_cases hi : i < A.length
  · rw [List.getElem?_eq_getElem hi]
    exact h _ (List.getElem_mem hi)
  · rw [List.getElem?_eq_none (Nat.le_of_not_gt hi)]
    simp [eval, constRow]

theorem comb_nonneg {p : Point} {A : List Row}
    (h : ∀ a ∈ A, 0 ≤ eval p a) (l : Terms) :
    0 ≤ eval p (comb A l) := by
  induction l with
  | nil => simp [comb, eval, constRow]
  | cons x l ih =>
    rcases x with ⟨i,n⟩
    rw [comb, eval_plus, eval_mul]
    exact add_nonneg (mul_nonneg (Nat.cast_nonneg _) (atIndex_nonneg h i)) ih

def Implied (T : Test) : Prop :=
  ∀ p : Point, (∀ a ∈ T.1, 0 ≤ eval p a) → 0 ≤ eval p T.2

def Valid (ts : List Test) : Prop := ∀ t ∈ ts, Implied t

theorem check_one {T : Test} {w : Witness} (hw : verify T w = true) : Implied T := by
  simp only [verify, Bool.and_eq_true, decide_eq_true_eq] at hw
  intro p h
  have ha : ∀ a ∈ T.1 ++ [constRow 1], 0 ≤ eval p a := by
    intro a ha
    rcases List.mem_append.mp ha with h1|h1
    · exact h a h1
    · rw [List.mem_singleton.mp h1]
      simp [eval, constRow]
  have hne := comb_nonneg ha w.2
  rw [hw.2, eval_mul] at hne
  exact nonneg_of_mul_nonneg_right hne (Nat.cast_pos.mpr hw.1)

theorem sound (ts : List Test) (ws : List Witness) (hw : check ts ws = true) : Valid ts := by
  induction ts generalizing ws with
  | nil => intro t h; simp at h
  | cons T ts ih =>
    cases ws with
    | nil => simp [check] at hw
    | cons w ws =>
      rw [check, Bool.and_eq_true] at hw
      intro t ht
      rcases List.mem_cons.mp ht with rfl | h
      · exact check_one hw.1
      · exact ih ws hw.2 t h
end
end Gate
