import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The affine change of additive coordinates for admissible triples. -/
namespace NearJoint

theorem order_changes {K : Type*} [CommRing K] (a b c : K) :
    let z := a-2*b+c
    (b+b,a+c,c+a)=(2*b,2*b+z,2*b+z) ∧
    (a+c,b+b,c+a)=(2*b+z,2*b,2*b+z) := by
  simp only [Prod.mk.injEq]
  constructor <;> constructor <;> try constructor
  all_goals ring

theorem inverse_basis {K : Type*} [CommRing K] (x y z : K) :
    ∃ c u v : K, c+v=x ∧ c+u=y ∧ c+u+v=z := by
  refine ⟨x+y-z,z-x,z-y,?_,?_,?_⟩ <;> ring

theorem labels (a b c : ℤ) (ha : a=0 ∨ a=1) (hb : b=0 ∨ b=1) (hc : c=0 ∨ c=1)
    (hne : a-2*b+c ≠ 0) :
    a-2*b+c = -2 ∨ a-2*b+c = -1 ∨ a-2*b+c = 1 ∨ a-2*b+c = 2 := by omega

theorem support (x y z a b c d : ℤ) (h : (x+a*d)-2*(y+b*d)+(z+c*d)=0) :
    x-2*y+z = -(a-2*b+c)*d := by linarith

#print axioms order_changes
#print axioms inverse_basis
#print axioms labels
#print axioms support
end NearJoint
