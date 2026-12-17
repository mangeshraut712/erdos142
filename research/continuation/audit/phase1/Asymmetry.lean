import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Reverse relative entropy and finite scalar steps from ASYMMETRY.tex.
The probabilistic projection and entropy chain rule remain written arguments. -/
namespace Asymmetry
variable {ι κ : Type*}
open Real

theorem jensen (I : Finset ι) (p v : ι → ℝ) (a : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hv : ∀ i ∈ I, 0 < v i)
    (h : ∑ i ∈ I, p i = 1) (ha : 0 < a)
    (hm : ∑ i ∈ I, p i * v i ≤ a) :
    ∑ i ∈ I, p i * log (v i) ≤ log a := by
  have hh (i : ι) (hi : i ∈ I) :
      p i * log (v i) - p i * log a ≤ p i * v i / a - p i := by
    have l := Real.log_le_sub_one_of_pos (div_pos (hv i hi) ha)
    rw [Real.log_div (hv i hi).ne' ha.ne'] at l
    simpa only [mul_sub,mul_one,← mul_div_assoc] using
        mul_le_mul_of_nonneg_left l (hp i hi)
  have l := Finset.sum_le_sum hh
  simp only [Finset.sum_sub_distrib, div_eq_mul_inv,
      ← Finset.sum_mul, h, one_mul] at l
  have hm' := (div_le_one ha).mpr hm
  rw [div_eq_mul_inv] at hm'
  linarith only [l,hm']

theorem reverse_kl (I : Finset ι) (J : Finset κ) (q a : ι → ℝ) (p : κ → ℝ)
    (T : ι → κ → ℝ)
    (hq : ∀ i ∈ I, 0 ≤ q i) (hp : ∀ j ∈ J, 0 ≤ p j)
    (hs : ∑ j ∈ J, p j = 1)
    (ht : ∀ i ∈ I, ∀ j ∈ J, 0 < T i j)
    (ha : ∀ i ∈ I, 0 < a i)
    (hm : ∀ i ∈ I, ∑ j ∈ J, p j * T i j = a i) :
    ∑ i ∈ I, q i * (log (q i) - log (a i)) ≤
      ∑ i ∈ I, q i * (log (q i) - ∑ j ∈ J, p j * log (T i j)) := by
  refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hq i hi)
  exact sub_le_sub_left (jensen J p (T i) (a i) hp (ht i hi) hs (ha i hi)
    (hm i hi).le) _

theorem log_mass (I : Finset ι) (q a : ι → ℝ) (m : ℝ)
    (hq : ∀ i ∈ I, 0 < q i) (ha : ∀ i ∈ I, 0 < a i)
    (hs : ∑ i ∈ I, q i = 1)
    (hp : 0 < m) (hm : ∑ i ∈ I, a i ≤ m) :
    -log m ≤ ∑ i ∈ I, q i * (log (q i) - log (a i)) := by
  have h : ∑ i ∈ I, q i * (a i / q i) ≤ m := by
    refine le_trans (le_of_eq <| Finset.sum_congr rfl ?_) hm
    intro i hi
    exact mul_div_cancel₀ _ (hq i hi).ne'
  have e := jensen I q (fun i => a i / q i) m (fun i hi => (hq i hi).le)
    (fun i hi => div_pos (ha i hi) (hq i hi)) hs hp h
  rw [← neg_le_neg_iff, neg_neg, ← Finset.sum_neg_distrib]
  refine le_trans (le_of_eq <| Finset.sum_congr rfl ?_) e
  intro i hi
  rw [Real.log_div (ha i hi).ne' (hq i hi).ne']
  ring

theorem flat (d δ m M : ℝ) (hd : 0 ≤ d) (hm : 0 < m)
    (h₁ : -log m ≤ δ) (h₂ : d * m ≤ M) :
    d * exp (-δ) ≤ M := by
  have h : exp (-δ) ≤ m := by
    rw [← Real.exp_log hm]
    exact Real.exp_le_exp.mpr (by linarith)
  exact le_trans (mul_le_mul_of_nonneg_left h hd) h₂

theorem renyi (d δ t W A B : ℝ) (ht : 1 < t)
    (h₁ : d-W ≤ δ) (h₂ : t*W ≤ d+(t-1)*A) (h₃ : A ≤ B) :
    (1-1/t)*(d-B) ≤ δ := by
  have htp : 0 < t := by linarith
  field_simp
  linarith only [mul_le_mul_of_nonneg_left h₁ htp.le,h₂,
                 mul_le_mul_of_nonneg_left h₃ (sub_nonneg.mpr ht.le)]

theorem unique_negative [DecidableEq ι] (v u : ι → ℤ) (i j : ι)
    (hu : 0 ≤ u i) (hv : v i = 0)
    (he : ∀ k, v k - (if k=i then 1 else 0) =
                      u k - (if k=j then 1 else 0)) :
    i=j := by
  by_contra h
  have a := he i
  simp [hv,h] at a
  linarith

theorem next_layer (n t d : ℝ)
    (ht : 0 ≤ t)
    (h : n ≤ d*(1+t)) :
    (n+t)/(t+1) ≤ d+1 := by
  rw [div_le_iff₀ (by linarith : 0 < t+1)]
  linarith

theorem dilution (ε d d₀ l : ℝ) (hd : 0 < d)
    (h : ε*d-l ≤ d₀) :
    ε ≤ (d₀+l)/d := by
  rw [le_div_iff₀ hd]
  linarith

end Asymmetry

#print axioms Asymmetry.jensen
#print axioms Asymmetry.reverse_kl
#print axioms Asymmetry.log_mass
#print axioms Asymmetry.flat
#print axioms Asymmetry.renyi
#print axioms Asymmetry.unique_negative
#print axioms Asymmetry.next_layer
#print axioms Asymmetry.dilution

