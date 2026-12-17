import Simplex
import Majorants
import Strip
import Mathlib.MeasureTheory.Integral.DominatedConvergence
namespace Signed.Simplex
open MeasureTheory GateCost
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 4000

structure Average (f : ℝ → ℝ → ℝ) (v : ℝ) : Prop where
  cont : Continuous (Function.uncurry f)
  value : avg f = v

namespace Average
variable {f g : ℝ → ℝ → ℝ} {v w : ℝ}

theorem outer (hf : Average f v) :
    IntervalIntegrable (fun x => ∫ y in (0:ℝ)..(1-x), f x y) volume 0 1 :=
  (intervalIntegral.continuous_parametric_intervalIntegral_of_continuous
    hf.cont (continuous_const.sub continuous_id)).intervalIntegrable 0 1

theorem plus (hf : Average f v) (hg : Average g w) :
    Average (fun x y => f x y+g x y) (v+w) := by
  refine ⟨hf.cont.add hg.cont,?_⟩
  have e (x : ℝ) : (∫ y in (0:ℝ)..(1-x), f x y+g x y) =
      (∫ y in (0:ℝ)..(1-x), f x y) + (∫ y in (0:ℝ)..(1-x), g x y) :=
    intervalIntegral.integral_add ((hf.cont.uncurry_left x).intervalIntegrable _ _)
      ((hg.cont.uncurry_left x).intervalIntegrable _ _)
  rw [← hf.value,← hg.value]
  unfold avg
  simp_rw [e]
  rw [intervalIntegral.integral_add hf.outer hg.outer,mul_add]

theorem times (hf : Average f v) (a : ℝ) : Average (fun x y => a*f x y) (a*v) := by
  refine ⟨continuous_const.mul hf.cont,?_⟩
  rw [← hf.value]
  unfold avg
  simp_rw [intervalIntegral.integral_const_mul]
  ring
end Average

def moment2 (p q : Triple) := (p.sum*q.sum+dot p q)/12

theorem av1 (p : Triple) : Average (aff p) (p.sum/3) :=
  ⟨by unfold Function.uncurry aff; fun_prop,single p⟩

theorem av2 (p q : Triple) : Average (fun x y => aff p x y * aff q x y) (moment2 p q) :=
  ⟨(av1 p).cont.mul (av1 q).cont,double p q⟩

theorem av3 (p q r : Triple) : Average (fun x y => aff p x y * aff q x y * aff r x y)
    (moment3 p q r) := ⟨(av2 p q).cont.mul (av1 r).cont,triple p q r⟩

def verticalIntegral (h a s : ℝ) := ∫ b in s..(s+h), Major.P a b

theorem verticalEq (h a s : ℝ) :
    verticalIntegral h a s =
    (278692*h + 1404124*(h*s+(1/2)*(h*h)) + (-75628)*(h*a) +
      396183*(h*s*s+h*s*h+(1/3)*(h*h*h)) + (-50737)*(h*a*s+(1/2)*(h*a*h)) +
      1743*(h*a*a)) / 10^6 := by
  have e : Major.P a = poly ((278692-75628*a+1743*a^2)/10^6)
      ((1404124-50737*a)/10^6) (396183/10^6) 0 := by
    funext b; unfold Major.P poly; ring
  unfold verticalIntegral
  rw [e,integralPoly]
  unfold anti
  ring

def integrated (h a s : Triple) :=
  (278692*(h.sum/3) + 1404124*(moment2 h s+(1/2)*moment2 h h) +
    (-75628)*moment2 h a + 396183*(moment3 h s s+moment3 h s h+(1/3)*moment3 h h h) +
    (-50737)*(moment3 h a s+(1/2)*moment3 h a h) + 1743*moment3 h a a) / 10^6

theorem solid (h a s : Triple) :
    avg (fun x y => verticalIntegral (aff h x y) (aff a x y) (aff s x y)) =
      integrated h a s := by
  have p := (av1 h).times 278692
  have q := ((av2 h s).plus ((av2 h h).times (1/2))).times 1404124
  have r := (av2 h a).times (-75628)
  have l := (((av3 h s s).plus (av3 h s h)).plus ((av3 h h h).times (1/3))).times 396183
  have m := ((av3 h a s).plus ((av3 h a h).times (1/2))).times (-50737)
  have n := (av3 h a a).times 1743
  have t := ((((((p.plus q).plus r).plus l).plus m).plus n).times ((10^6)⁻¹)).value
  simp_rw [verticalEq]
  unfold integrated
  simpa only [div_eq_inv_mul] using t

#print axioms solid
end
end Signed.Simplex
