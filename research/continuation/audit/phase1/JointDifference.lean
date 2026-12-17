import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Positivity

/-!
Direct proof of the coupled difference inequality for every finite abelian group.
The joint law p is indexed by the difference r = X - Y and the value b = Y.
-/
namespace JointDifference

open Finset
noncomputable section
variable {G : Type*} [AddCommGroup G] [Fintype G]

def R (p : G × G → ℝ) (r : G) : ℝ := ∑ b, p (r,b)

def shift (i j : G × G) : G := i.2 + j.2 + i.1

def mix (w : G → ℝ) (p : G × G → ℝ) (a : G) : ℝ :=
  ∑ i, ∑ j, p i * p j * w (a - shift i j)

def ent (p : G → ℝ) : ℝ := -∑ x, p x * Real.log (p x)

theorem expectation (w : G → ℝ) (p : G × G → ℝ) (f : G → ℝ) :
    ∑ i, p i * ∑ j, p j * ∑ x, w x * f (x + shift i j) =
    ∑ x, mix w p x * f x := by
  unfold mix
  simp only [sum_mul, mul_sum]
  rw [sum_comm (f := fun x i => ∑ j, p i * p j * w (x - shift i j) * f x)]
  apply sum_congr rfl
  intro i _
  rw [sum_comm (f := fun x j => p i * p j * w (x - shift i j) * f x)]
  apply sum_congr rfl
  intro j _
  refine Fintype.sum_equiv (Equiv.addRight (shift i j)) _ _ ?_
  intro x
  simp only [Equiv.coe_addRight,add_sub_cancel_right]
  ring

theorem mix_mass (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∑ x, w x = 1) (hp : ∑ i, p i = 1) :
    ∑ x, mix w p x = 1 := by
  simpa [hw,hp] using (expectation w p (fun _ => 1)).symm

theorem mix_nonneg (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∀ x, 0 ≤ w x) (hp : ∀ i, 0 ≤ p i) (a : G) : 0 ≤ mix w p a :=
  sum_nonneg fun i _ => sum_nonneg fun j _ =>
    mul_nonneg (mul_nonneg (hp i) (hp j)) (hw _)

theorem mix_pos (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∀ x, 0 ≤ w x) (hp : ∀ i, 0 ≤ p i)
    (x : G) (i j : G × G) (hx : 0 < w x) (hi : 0 < p i) (hj : 0 < p j) :
    0 < mix w p (x + shift i j) := by
  unfold mix
  refine lt_of_lt_of_le ?_ (single_le_sum (f := fun a => ∑ b, p a * p b *
      w (x + shift i j - shift a b))
    (fun a _ => sum_nonneg fun b _ => mul_nonneg (mul_nonneg (hp a) (hp b)) (hw _))
    (mem_univ i))
  refine lt_of_lt_of_le ?_ (single_le_sum
    (f := fun b => p i * p b * w (x + shift i j - shift i b))
    (fun b _ => mul_nonneg (mul_nonneg (hp i) (hp b)) (hw _))
    (mem_univ j))
  rw [add_sub_cancel_right]
  exact mul_pos (mul_pos hi hj) hx

omit [AddCommGroup G] in
theorem R_bound (p : G × G → ℝ) (hp : ∀ i, 0 ≤ p i) (i : G × G) :
    p i ≤ R p i.1 := by
  exact single_le_sum (f := fun b => p (i.1,b)) (fun b _ => hp _) (mem_univ i.2)

theorem gibbs (p w u v R : ℝ) (hp : 0 ≤ p) (hw : 0 ≤ w)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hr : p ≤ R)
    (hpos : 0 < p → 0 < w → 0 < u ∧ 0 < v) :
    p * (w * (Real.log u + Real.log v - Real.log w - Real.log R))
      ≤ p/R * (u*v) - p*w := by
  rcases hp.eq_or_lt with h|h
  · simp [← h]
  have hR := h.trans_le hr
  rcases hw.eq_or_lt with h'|h'
  · rw [← h']
    simp only [zero_mul,mul_zero,sub_zero]
    exact mul_nonneg (div_nonneg hp hR.le) (mul_nonneg hu hv)
  obtain ⟨hu',hv'⟩ := hpos h h'
  have hlog := Real.log_le_sub_one_of_pos (div_pos (mul_pos hu' hv') (mul_pos h' hR))
  rw [Real.log_div (mul_pos hu' hv').ne' (mul_pos h' hR).ne',
    Real.log_mul hu'.ne' hv'.ne', Real.log_mul h'.ne' hR.ne'] at hlog
  calc
    _ ≤ p * (w * (u*v/(w*R)-1)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (by linarith only [hlog]) hw) hp
    _ = _ := by field_simp

def corr (u : G → ℝ) (r s : G) : ℝ := ∑ z, u (z+r) * u (z+s)

theorem corr_shift (u : G → ℝ) (i j : G × G) :
    ∑ z, u (z+shift i j)*u (z+shift j i) = corr u i.1 j.1 := by
  refine Fintype.sum_equiv (Equiv.addRight (i.2+j.2)) _ _ ?_
  intro z
  simp only [shift,Equiv.coe_addRight]
  congr 2 <;> abel

theorem corr_mass (u : G → ℝ) (hu : ∑ x, u x = 1) (s : G) :
    ∑ r, corr u r s = 1 := by
  unfold corr
  rw [sum_comm]
  have ha (z : G) : ∑ r, u (z+r) = 1 := by
    exact (Equiv.sum_comp (Equiv.addLeft z) u).trans hu
  simp only [← sum_mul,ha,one_mul]
  exact (Equiv.sum_comp (Equiv.addRight s) u).trans hu

theorem corr_gibbs (u : G → ℝ) (p : G × G → ℝ)
    (hu : ∑ x, u x = 1) (hun : ∀ x, 0 ≤ u x) (s : G) :
    ∑ i, p i/R p i.1 * corr u i.1 s ≤ 1 := by
  rw [Fintype.sum_prod_type]
  apply le_trans _ (corr_mass u hu s).le
  refine sum_le_sum ?_
  intro r _
  change ∑ y, p (r,y) / R p r * corr u r s ≤ corr u r s
  rw [← sum_mul]
  simp only [div_eq_mul_inv, ← sum_mul]
  rw [← div_eq_mul_inv]
  change R p r / R p r * corr u r s ≤ corr u r s
  by_cases h : R p r = 0
  · rw [h,zero_div,zero_mul]
    exact sum_nonneg (fun _ _ => mul_nonneg (hun _) (hun _))
  · rw [div_self h,one_mul]

def gain (u w : G → ℝ) (p : G × G → ℝ) (i j : G × G) : ℝ :=
  ∑ z, w z * (Real.log (u (z+shift i j)) + Real.log (u (z+shift j i)) -
             Real.log (w z) - Real.log (R p i.1))

theorem row_transfer (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∑ x, w x = 1) (hn : ∀ x, 0 ≤ w x)
    (hp : ∑ i, p i = 1) (hm : ∀ i, 0 ≤ p i)
    (j : G × G) (hj : 0 < p j) :
    ∑ i, p i * gain (mix w p) w p i j ≤ 0 := by
  have hu := mix_nonneg w p hn hm
  calc
    _ ≤ ∑ i, (p i/R p i.1 * corr (mix w p) i.1 j.1 - p i) := by
      refine sum_le_sum (fun i _ => ?_)
      unfold gain
      rw [← corr_shift _ i j, show (p i/R p i.1 * ∑ z,
          mix w p (z+shift i j)*mix w p (z+shift j i)) - p i =
           (p i/R p i.1 * ∑ z, mix w p (z+shift i j)*mix w p (z+shift j i)) -
              p i * (∑ z, w z) by rw [hw,mul_one]]
      rw [mul_sum,mul_sum,mul_sum,←sum_sub_distrib]
      refine sum_le_sum (fun z _ => ?_)
      exact gibbs _ _ _ _ _ (hm i) (hn z) (hu _) (hu _) (R_bound p hm i)
        (fun hi hz => ⟨mix_pos w p hn hm z i j hz hi hj,
           mix_pos w p hn hm z j i hz hj hi⟩)
    _ ≤ 0 := by
      rw [sum_sub_distrib,hp]
      exact sub_nonpos.mpr (corr_gibbs _ _ (mix_mass w p hw hp) hu j.1)

theorem global_transfer (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∑ x, w x = 1) (hn : ∀ x, 0 ≤ w x)
    (hp : ∑ i, p i = 1) (hm : ∀ i, 0 ≤ p i) :
    ∑ j, p j * ∑ i, p i * gain (mix w p) w p i j ≤ 0 := by
  apply sum_nonpos
  intro j _
  rcases (hm j).eq_or_lt with h|h
  · rw [← h,zero_mul]
  exact mul_nonpos_of_nonneg_of_nonpos (hm j) (row_transfer w p hw hn hp hm j h)

omit [AddCommGroup G] in
theorem marginal_expectation (p : G × G → ℝ) (f : G → ℝ) :
    ∑ i, p i * f i.1 = ∑ r, R p r * f r := by
  rw [Fintype.sum_prod_type]
  simp only [R,sum_mul]

omit [AddCommGroup G] in
theorem switch (p : G × G → ℝ) (f : (G × G) → (G × G) → ℝ) :
    ∑ j, p j * ∑ i, p i * f i j = ∑ i, p i * ∑ j, p j * f i j := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl (fun i _ => sum_congr rfl (fun j _ => ?_))
  ring

theorem gain_split (u w : G → ℝ) (p : G × G → ℝ)
    (hw : ∑ x, w x = 1) (i j : G × G) :
    gain u w p i j =
      (∑ z, w z * Real.log (u (z+shift i j))) +
      (∑ z, w z * Real.log (u (z+shift j i))) +
       ent w - Real.log (R p i.1) := by
  unfold gain ent
  simp only [mul_sub,mul_add,sum_sub_distrib,sum_add_distrib,← sum_mul,hw,one_mul]
  ring

/-- Entropy of the independent sum of W, X, Y bounds the average of
the entropies of W and the coupled difference X-Y.
The coupling is p(r,b) = Pr[X-Y=r, Y=b]. -/
theorem coupled_difference (w : G → ℝ) (p : G × G → ℝ)
    (hw : ∑ x, w x = 1) (hn : ∀ x, 0 ≤ w x)
    (hp : ∑ i, p i = 1) (hm : ∀ i, 0 ≤ p i) :
    ent w + ent (R p) ≤ 2*ent (mix w p) := by
  let f := fun x => Real.log (mix w p x)
  let g := fun i j => ∑ z, w z * f (z+shift i j)
  have he : ∑ i, p i * ∑ j, p j * g i j = -ent (mix w p) := by
    unfold ent
    rw [neg_neg]
    exact expectation w p f
  have he' := (switch p g).trans he
  have hR : ∑ i, p i * Real.log (R p i.1) = -ent (R p) := by
    unfold ent
    rw [neg_neg]
    exact marginal_expectation p (fun r => Real.log (R p r))
  have hsplit (i j : G × G) : gain (mix w p) w p i j =
      g i j + g j i + ent w - Real.log (R p i.1) := gain_split _ _ _ hw i j
  have h := global_transfer w p hw hn hp hm
  simp only [hsplit,mul_sub,mul_add,sum_sub_distrib,sum_add_distrib,hR] at h
  rw [he',he] at h
  simp only [←sum_mul,hp,one_mul] at h
  linarith

#print axioms expectation
#print axioms mix_mass
#print axioms gibbs
#print axioms corr_mass
#print axioms corr_gibbs
#print axioms row_transfer
#print axioms global_transfer
#print axioms coupled_difference
theorem deficit_iterate (D : ℕ → ℝ) (B C : ℝ)
    (h : D 0 ≤ C) (hstep : ∀ l, 2*D (l+1) ≤ D l+B) (l : ℕ) :
    (2:ℝ)^l * D l ≤ C + ((2:ℝ)^l-1)*B := by
  induction l with
  | zero => simpa using h
  | succ l ih =>
    rw [pow_succ]
    linarith [mul_le_mul_of_nonneg_left (hstep l) (pow_pos (show (0:ℝ)<2 by norm_num) l).le]

theorem pointwise {ι : Type*} [Fintype ι] (p q : ι → ℝ) (u : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (hu : 0 ≤ u) :
    ∑ i, (u^2-u*(max 0 (u-p i) + max 0 (u-q i))) ≤ ∑ i, p i*q i := by
  refine sum_le_sum ?_
  intro i _
  have h1 := mul_le_mul (min_le_right u (p i)) (min_le_right u (q i))
       (le_min hu (hq i)) (hp i)
  have h2 := mul_nonneg (sub_nonneg.mpr (min_le_left u (p i)))
                         (sub_nonneg.mpr (min_le_left u (q i)))
  have h3 (x : ℝ) : max 0 (u-x) = u - min u x := by
    rcases le_total u x with h|h
    · rw [min_eq_left h,max_eq_left (sub_nonpos.mpr h),sub_self]
    · rw [min_eq_right h,max_eq_right (sub_nonneg.mpr h)]
  rw [h3,h3]
  linarith

theorem role_difference {K : Type*} [CommRing K] (a b c d e f : K)
    (h : a+b+c=0) (g : d+e+f=0) :
    (a+d)-(-a-f) = 2*a-e ∧
    (b+e)-(-c-e) = -a+2*e ∧
    (c+f)-(-b-d) = -a-e := by
  have hc : c = -(a+b) := eq_neg_of_add_eq_zero_right h
  have hf : f = -(d+e) := eq_neg_of_add_eq_zero_right g
  rw [hc,hf]
  constructor
  · ring
  · constructor <;> ring

theorem role_inverse {K : Type*} [Field K] (x y : K) (h : (3:K) ≠ 0) :
    ∃ a b : K, 2*a-b=x ∧ -a+2*b=y := by
  refine ⟨(2*x+y)/3,(x+2*y)/3,?_,?_⟩ <;> field_simp <;> ring

#print axioms deficit_iterate
#print axioms pointwise
#print axioms role_difference
#print axioms role_inverse
end
end JointDifference
