import TopRow
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error
noncomputable section
set_option maxHeartbeats 2400000

theorem topArithmetic {a b c d q : ℝ} (hq : 0 < q)
    (p : q*(mu*a+b-10^9*(124/100)/2*c) ≤ 16*d)
    (h : (Scalar.signedHigh:ℝ)*mu*16 ≤ b)
    (e : c*10^9*(124/100)/(32*mu) = GateCost.integralCost) :
    1000*a/16000 + Scalar.signedHigh - GateCost.integralCost ≤ d/(q*mu) := by
  have m : 0 < mu := by norm_num [mu]
  rw [le_div_iff₀ (mul_pos hq m)]
  rw [div_eq_iff (by positivity : 32*mu ≠ 0)] at e
  linarith only [p,mul_le_mul_of_nonneg_left h hq.le,congrArg (fun t : ℝ => q*t) e]

theorem topBound {n : ℕ} (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK concrete d)
    (z : HighZ concrete (n+5)) :
    area hPanel 2000/16000 + Scalar.signedHigh - GateCost.integralCost ≤
      Assembly.highMass (n+5) := by
  have x := topContinuous.intervalIntegrable (-1) 1 (μ:=volume)
  have a := x.const_mul mu
  have y := rowIntegrable bonusInt
  have w := (rowIntegrable rectangleInt).const_mul (10^9*(124/100)/2)
  have e := exceptOne (by norm_num : (-1:ℝ) ≤ 1)
    (((a.add y).sub w).const_mul (unit (n+5))) ((outerInt concrete (n+5) _ _).const_mul 4)
    (-1/2) (fun _ hb ne => highBoth hn p z hb ne)
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_sub (a.add y) w,
    intervalIntegral.integral_add a y,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul] at e
  rw [topArea]
  change _ ≤ volume.real (HighRegion concrete (n+5)) / unit (n+5+1)
  rw [show unit (n+5+1) = unit (n+5)*mu by unfold unit; rw [pow_succ mu (n+5),mul_assoc]]
  refine topArithmetic (unitPos _) ?_ bonusTotal gateExact
  exact e.trans (by linarith only [highIntegral concrete (n+5)])

#check topBound
#print axioms topArithmetic
#print axioms topBound
end
end Signed.Flow
