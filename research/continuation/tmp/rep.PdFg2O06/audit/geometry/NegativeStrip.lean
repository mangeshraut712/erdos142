import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- All circle coordinates have period 4. The low representative is a
   real number, with two allowed lifts differing by 2. -/
namespace NegativeStrip

noncomputable def U (v r : ℝ) := (492 + 1497*r - 80*v)/1000

theorem support (v w τ : ℝ)
    (h₀ : -1 ≤ v) (h₁ : w < 0)
    (h₂ : 5345/10000 ≤ τ) (h₃ : τ < U v w - 3/1000) :
    v < -455/800 ∧ -24/1000 < w ∧ τ < 569/1000 ∧
    0 ≤ 1+τ-U v w ∧ 1+τ-U v w < 1 ∧
    14/10 < 2-U v w := by
  unfold U at *
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

/-- A positive wrap with one low and one high endpoint is impossible
    at the new center. Residual congruence is modulo two. -/
theorem mixed (a b c x y z p q t : ℝ)
    (hab : a+c=2*b) (hw : x+z=2*y+4)
    (hlo : U a x - 1 ≤ p) (hhi : p < 2069/1000)
    (ht₀ : U c (z-2) ≤ t) (ht₁ : t < 3)
    (hq₀ : 5345/10000 ≤ q) (hq₁ : q < U b y - 3/1000)
    (h : ∃ j : ℤ, p+t=2*q+2*j) : False := by
  obtain ⟨j,hj⟩ := h
  unfold U at *
  have h1 : 1 < (j : ℝ) := by linarith
  have h2 : (j : ℝ) < 2 := by linarith
  have h1' : 1 < j := by exact_mod_cast h1
  have h2' : j < 2 := by exact_mod_cast h2
  omega

/-- Every new negative input is available to the two high cuts. -/
theorem access (v w u : ℝ)
    (hv : v < -455/800) (hw : -24/1000 < w)
    (hu : -1 ≤ u) :
    U u v < w ∧ (564+1414*v)/1000 < w := by
  unfold U
  constructor <;> linarith

/-- A high coordinate fed by the extra strip cannot be called in
    the two cases requiring a subsequent lower-coordinate lift. -/
theorem avoid (v a b : ℝ)
    (hv : v < -455/800) (ha : a < 1/2) (hb : 0 ≤ b)
    (h : 2+v = 2+2*b-a) : False := by
  linarith

#print axioms support
#print axioms mixed
#print axioms access
#print axioms avoid
end NegativeStrip
