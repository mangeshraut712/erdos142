import PDebit
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Major Error Filter
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 6800

def lowP (v a : ℝ) := (paidBand 0 v a + paidBand 1 v a)/(4*mu)
def stepCost (t : ℝ) := if 1 < t then (1000:ℝ)*Scalar.Lval (debitIndex t) else 0
def cumulativeCost (u : ℝ) := ∫ t in (1:ℝ)..u, stepCost t

theorem costInt (l u : ℝ) : IntervalIntegrable stepCost volume l u := by
  have m : Measurable debitIndex := (show Measurable (fun t : ℝ => 500*(t-1)) by fun_prop).nat_floor
  have g : Measurable stepCost := Measurable.ite measurableSet_Ioi
    ((measurable_of_countable (fun j => (1000:ℝ)*Scalar.Lval j)).comp m) measurable_const
  apply (intervalIntegrable_const (c:=(1000:ℝ)*1048576)).mono_fun g.aestronglyMeasurable
  refine Eventually.of_forall fun t => ?_
  change ‖stepCost t‖ ≤ ‖(1000:ℝ)*1048576‖
  rw [Real.norm_eq_abs,Real.norm_eq_abs,abs_of_pos (by norm_num : (0:ℝ)<1000*1048576)]
  unfold stepCost
  split
  · rw [abs_of_nonneg (by positivity)]
    have h : Scalar.Lval (debitIndex t) ≤ 1048576 := (Nat.mod_lt _ (by decide : 0 < 1048576)).le
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast h) (by norm_num)
  · norm_num

theorem belowOne {l : ℝ} (h : l ≤ 1) (u : ℝ) :
    (∫ t in l..u, stepCost t) = cumulativeCost u := by
  have z : (∫ t in l..1, stepCost t) = 0 := by
    rw [← intervalIntegral.integral_zero (a:=l) (b:=1) (μ:=volume)]
    apply intervalIntegral.integral_congr_Ioo_of_le h
    intro t ht
    exact ite_eq_right ht.2.not_gt
  unfold cumulativeCost
  rw [← intervalIntegral.integral_add_adjacent_intervals (costInt l 1) (costInt 1 u),z,zero_add]

theorem paidRewrite (a t : ℝ) : paidModel 0 a t = model a t - (4*mu)*stepCost t := by
  by_cases h : 1 < t
  · simp only [paidModel,stepCost,model,ite_eq_left h,and_true,
      ite_eq_right (by linarith : ¬ t < 0),ite_eq_right (show ¬(0 < t ∧ t < 1) from fun q => h.not_gt q.2)]
    ring
  · simp [paidModel,stepCost,h]

variable {a v : ℝ}
theorem paidZero (ha : 0 < a ∧ a < 1) (v : ℝ) :
    paidBand 0 v a = bandValue a (signedStart 0 v a) (stopAt v a) -
      (4*mu)*cumulativeCost (stopAt v a) := by
  have l : signedStart 0 v a ≤ 1 := by
    unfold signedStart
    split
    · rename_i h
      exact max_le (by norm_num) (by linarith)
    · unfold Signed.bottom trim
      rw [ite_eq_left rfl]
      linarith
  unfold paidBand bandValue
  simp_rw [paidRewrite]
  rw [intervalIntegral.integral_sub (modelInt ha _ _) ((costInt _ _).const_mul _),
    intervalIntegral.integral_const_mul,belowOne l]

theorem paidOne (a v : ℝ) :
    paidBand 1 v a = bandValue a (signedStart 1 v a) (stopAt v a) := by
  simp [paidBand,paidModel,bandValue]

theorem costIdentity (ha : 0 < a ∧ a < 1) (h : cut v a ≠ 1886/1000) :
    lowP v a = lowReturn v a / mu - cumulativeCost (stopAt v a) := by
  unfold lowP
  rw [paidZero ha,paidOne]
  by_cases l : cut v a < 1886/1000
  · simp only [lowReturn,signedStart,stopAt,ordinaryStart,ite_eq_left l,min_eq_left l.le]
    unfold mu
    ring
  · simp only [lowReturn,signedStart,stopAt,ite_eq_right l,ite_eq_right h,
      min_eq_right (le_of_not_gt l)]
    unfold mu
    ring

theorem costLower (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1)
    (h : cut v a ≠ 1886/1000) :
    value v a - cumulativeCost (stopAt v a) ≤ lowP v a := by
  rw [costIdentity ha h]
  apply sub_le_sub _ le_rfl
  apply (le_div_iff₀' (by norm_num [mu] : 0 < mu)).mpr
  let i := ⌊100*(v+1)⌋₊
  let k := ⌊1000*a⌋₊
  have il : (i:ℝ) ≤ 100*(v+1) := Nat.floor_le (by linarith [hv.1])
  have kl : (k:ℝ) ≤ 1000*a := Nat.floor_le (by linarith [ha.1])
  have hi : i < 200 := by exact_mod_cast (by linarith [hv.2] : (i:ℝ) < 200)
  have hk : k < 1000 := by exact_mod_cast (by linarith [ha.2] : (k:ℝ) < 1000)
  have ir : 100*(v+1) < (i:ℝ)+1 := Nat.lt_floor_add_one _
  have kr : 1000*a < (k:ℝ)+1 := Nat.lt_floor_add_one _
  have p := lowComparison i k hi hk (100*(v+1)-i) ⟨by linarith,by linarith⟩
    (1000*a-k) ⟨by linarith,by linarith⟩
  dsimp only at p
  rw [show ((i:ℝ)+(100*(v+1)-i))/100-1=v by ring,
    show ((k:ℝ)+(1000*a-k))/1000=a by ring,mul_assoc] at p
  exact p hv.1 hv.2 ha.1 ha.2

#print axioms costIdentity
#print axioms costLower
end
end Signed.Lower
