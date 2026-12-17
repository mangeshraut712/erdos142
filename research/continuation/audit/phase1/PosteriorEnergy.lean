import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite scalar implications for POSTERIOR_ENERGY.tex. -/
namespace PosteriorEnergy

theorem interval_entropy (h u n E S I T : ℝ)
    (hlo : u*h-E ≤ S) (hhi : T ≤ (u-n)*h) (hsub : S ≤ I+T) :
    n*h-E ≤ I := by
  linarith only [hlo,hhi,hsub]

theorem merge (i j k a b e : ℝ) (hab : k+a+b-e ≤ i+a+(j+b)) :
    k ≤ i+j+e := by
  linarith only [hab]

theorem adjacent (a b c d x y A B T e U V : ℝ)
    (h₁ : T+U ≤ a+A+(d+B)) (h₂ : T+V ≤ b+A+(c+B))
    (h₃ : x-y ≤ U+V)
    (h₄ : y+A+B-e ≤ T) :
    y ≤ a+b+c+d-x+2*e := by
  linarith only [h₁,h₂,h₃,h₄]

theorem initial (s d a b e : ℝ)
    (h₁ : a ≤ 2*s-d+e) (h₂ : b ≤ s+e) :
    a+b ≤ 3*s-d+2*e := by linarith only [h₁,h₂]

theorem next (z s d e a b c : ℝ)
    (h₁ : c ≤ s+z-d+e)
    (h₂ : a ≤ s+2*c-d+e)
    (h₃ : b ≤ z+3*s-2*d+3*e) :
    a+b ≤ 3*z+6*s-5*d+6*e := by
  linarith only [h₁,h₂,h₃]

theorem finite_sum (n : ℕ) (Z e : ℕ → ℝ) (s d : ℝ)
    (hp : 0 ≤ Z n)
    (hz : Z 0 ≤ 3*s-d+2*e 0)
    (hn : ∀ i < n, Z (i+1) ≤ 3*Z i+6*s-5*d+6*e (i+1)) :
    0 ≤ 3*s-d+2*e 0 +
        ∑ i ∈ Finset.range n, (6*s-5*d+6*e (i+1)) / 3^(i+1) := by
  let w := fun i : ℕ => Z i / 3^i
  have h : ∀ i ∈ Finset.range n, w (i+1)-w i ≤ (6*s-5*d+6*e (i+1)) / 3^(i+1) := by
    intro i hi
    dsimp [w]
    rw [pow_succ]
    have p := hn i (Finset.mem_range.mp hi)
    field_simp
    linarith only [p]
  have htot := Finset.sum_le_sum h
  rw [Finset.sum_range_sub] at htot
  have hp' : 0 ≤ w n := div_nonneg hp (by positivity)
  have hz' : w 0 ≤ 3*s-d+2*e 0 := by simpa [w] using hz
  linarith only [htot,hp',hz']

theorem endpoint (s d E : ℝ) (h : 0 ≤ 3*s-d+(6*s-5*d)/2+E) :
    7/12*d ≤ s+E/6 := by linarith only [h]

theorem energy (s d h m w y : ℝ)
    (hp : 2*(d+h)=m+y-4*w)
    (hs : s=d+y-2*h) :
    s=3*d+4*w-m := by
  linarith only [hp,hs]

theorem exponent (s d w m E β : ℝ)
    (h : s = 3*d+4*w-m)
    (hp : 4*w ≤ -β*d)
    (hi : 7/12*d ≤ s+E) :
    m ≤ (29/12-β)*d+E := by
  linarith only [h,hp,hi]

theorem rescale (p β : ℝ) (h : p*β=4) :
    β*(3*p/4-1)=3-β := by linarith only [h]

end PosteriorEnergy

#print axioms PosteriorEnergy.interval_entropy
#print axioms PosteriorEnergy.merge
#print axioms PosteriorEnergy.adjacent
#print axioms PosteriorEnergy.initial
#print axioms PosteriorEnergy.next
#print axioms PosteriorEnergy.finite_sum
#print axioms PosteriorEnergy.endpoint
#print axioms PosteriorEnergy.energy
#print axioms PosteriorEnergy.exponent
#print axioms PosteriorEnergy.rescale
