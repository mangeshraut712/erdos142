import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Exact support implications for the two new planes in third_window.tex.
   C₁, C₂ and B are scaled by one million. All variables are unscaled reals. -/
namespace ThirdSupport

def C₁ (r a u : ℝ) : ℝ := -19340+573763*r+647914*a-2182716*u
def C₂ (r a u : ℝ) : ℝ := 334950+566590*r-564680*a-7687500*u
def B (a u : ℝ) : ℝ := 492000-80000*a+1497000*u

structure Low (r a u : ℝ) : Prop where
  r0 : 0 ≤ r
  r1 : r ≤ 1
  a0 : 0 ≤ a
  a1 : a ≤ 1
  au : 1169*r - 324 ≤ 1000*a
  u0 : 0 ≤ u
  ud : 1414*a - 436 ≤ 1000*u
  uv : 1000*u ≤ 564+1414*a
  right : 1 ≤ 2*r → 166481+370778*r-161750*a ≤ 1000000*u

/-- The coordinate restrictions used at an active center. -/
def Active (r a u : ℝ) : Prop :=
   2*r < 1 ∧ 2*a < 1 ∧ 8*u < 3 ∧ 500 + 1000*u < 564+1414*a ∧
   (1000*a < 440 ∨ 1000*a - 176 < 1169*r)

set_option maxHeartbeats 1000000

theorem first (r a u : ℝ) (h : Low r a u) (hp : 0 < C₁ r a u) :
    Active r a u ∧ C₁ r a u ≤ B a u ∧ 467300 ≤ B a u := by
  obtain ⟨r0,r1,a0,a1,au,u0,ud,uv,right⟩ := h
  unfold C₁ at *
  unfold Active B
  have hr : 2*r < 1 := by
    by_contra! he
    have hx := right he
    linarith
  have ha : 2*a < 1 := by linarith
  have hu : 8*u < 3 := by linarith
  refine ⟨⟨hr,ha,hu,?_,?_⟩,?_,?_⟩
  · linarith
  · by_cases he : 1000*a < 440
    · exact Or.inl he
    · exact Or.inr (by linarith)
  · linarith
  · linarith

theorem second (r a u : ℝ) (h : Low r a u) (hp : 0 < C₂ r a u) :
    Active r a u ∧ C₂ r a u ≤ B a u ∧ 460000 ≤ B a u := by
  obtain ⟨r0,r1,a0,a1,au,u0,ud,uv,right⟩ := h
  unfold C₂ at *
  unfold Active B
  have hr : 2*r < 1 := by
    by_contra! he
    have hx := right he
    linarith
  have ha : 2*a < 1 := by linarith
  have hu : 8*u < 3 := by linarith
  refine ⟨⟨hr,ha,hu,?_,?_⟩,?_,?_⟩
  · linarith
  · by_cases he : 1000*a < 440
    · exact Or.inl he
    · exact Or.inr (by linarith)
  · linarith
  · linarith

/-- The external endpoint hinges vanish on the entire required high slice. -/
theorem external (b v u : ℝ) (hb : -1 ≤ 2*b)
    (hv : 676+1169*b ≤ 1000*v)
    (hu : 0 ≤ u) (hu' : 1414*v-436 ≤ 1000*u) :
    C₁ b v u ≤ 0 ∧ C₂ b v u ≤ 0 := by
  unfold C₁ C₂
  constructor <;> linarith

#print axioms first
#print axioms second
#print axioms external

end ThirdSupport
