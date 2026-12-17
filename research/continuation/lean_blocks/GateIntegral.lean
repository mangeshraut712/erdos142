import Trapezoid
namespace Signed.GateCost
open MeasureTheory RimInput
noncomputable section
set_option maxHeartbeats 2500000

def poly (a b c d x : ℝ) := a+b*x+c*x^2+d*x^3
def anti (a b c d x : ℝ) := a*x+b*x^2/2+c*x^3/3+d*x^4/4

theorem integralPoly (a b c d l r : ℝ) :
    (∫ x in l..r, poly a b c d x) = anti a b c d r - anti a b c d l := by
  have h₀ : Continuous (fun _ : ℝ => a) := continuous_const
  have h₁ : Continuous (fun x : ℝ => b*x) := continuous_const.mul continuous_id
  have h₂ : Continuous (fun x : ℝ => c*x^2) := continuous_const.mul (continuous_id.pow 2)
  have h₃ : Continuous (fun x : ℝ => d*x^3) := continuous_const.mul (continuous_id.pow 3)
  have i₁ : Continuous (fun x : ℝ => a+b*x) := h₀.add h₁
  have i₂ : Continuous (fun x : ℝ => a+b*x+c*x^2) := i₁.add h₂
  unfold poly anti
  rw [intervalIntegral.integral_add (i₂.intervalIntegrable _ _)
        (h₃.intervalIntegrable _ _),
      intervalIntegral.integral_add (i₁.intervalIntegrable _ _)
        (h₂.intervalIntegrable _ _),
      intervalIntegral.integral_add (h₀.intervalIntegrable _ _) (h₁.intervalIntegrable _ _),
      intervalIntegral.integral_const,intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,
      integral_id,integral_pow,integral_pow,smul_eq_mul]
  norm_num
  ring

def density (v s : ℝ) := 29/100-7/100*v+156/100*s
def cap (v : ℝ) := 55/1000-65/100*D0 v
def start : ℝ := 915/10000
def first : ℝ := start + (55/1000)/(28/100)
def second : ℝ := (436/1000)/(1414/1000)
def finish : ℝ := second + (55/1000)/(65/100*1414/1000)
def width (v : ℝ) := min (v-start) (cap v/(28/100))
def sectionMass (v : ℝ) :=
  ∫ x in (0:ℝ)..width v, ∫ s in D0 v..(D0 v+cap v-28/100*x), density v s

theorem vertical (v x : ℝ) :
    (∫ s in D0 v..(D0 v+cap v-28/100*x), density v s) =
      poly (density v (D0 v)*cap v+78/100*(cap v)^2)
        (-(28/100)*(density v (D0 v)+156/100*cap v)) (78/100*(28/100)^2) 0 x := by
  have e : density v = poly (29/100-7/100*v) (156/100) 0 0 := by
    funext s; unfold density poly; ring
  rw [e,integralPoly]
  unfold anti poly
  ring

theorem verticalSum (v : ℝ) :
    sectionMass v = density v (D0 v)*(cap v*width v-14/100*(width v)^2)+
      78/100*((cap v)^2*width v-28/100*cap v*(width v)^2+(28/100)^2*(width v)^3/3) := by
  unfold sectionMass
  simp_rw [vertical]
  rw [integralPoly]
  unfold anti
  ring

theorem cuts : start < first ∧ first < second ∧ second < finish ∧ finish < 37/100 := by
  norm_num [start,first,second,finish]

theorem flat {v : ℝ} (h : v ≤ second) : D0 v = 0 := by
  unfold second at h
  unfold D0 V
  exact max_eq_left (by linarith)

theorem slope {v : ℝ} (h : second ≤ v) : D0 v = 1414/1000*v-436/1000 := by
  unfold second at h
  unfold D0 V
  rw [max_eq_right (by linarith : 0 ≤ (564+1414*v)/1000-1)]
  ring

theorem small {v : ℝ} (h : v ≤ first) : sectionMass v =
    poly (-532853862969/250000000000000) (14441899441/500000000000)
      (-7981351/125000000) (3773/125000) v := by
  have g := flat (h.trans cuts.2.1.le)
  have e : width v = v-start := by
    unfold first at h
    unfold width cap
    rw [g,min_eq_left (by linarith : v-start ≤ (55/1000-65/100*0)/(28/100))]
  rw [verticalSum,e]
  unfold density cap poly start
  rw [g]
  ring

theorem broad {v : ℝ} (h : first ≤ v) : width v = cap v/(28/100) := by
  have n : 0 ≤ D0 v := le_max_left _ _
  unfold first at h
  unfold width cap
  exact min_eq_right (by linarith)

theorem middle {v : ℝ} (l : first ≤ v) (r : v ≤ second) : sectionMass v =
    poly (192753/112000000) (-121/320000) 0 0 v := by
  rw [verticalSum,broad l]
  unfold density cap poly
  rw [flat r]
  ring

theorem large {v : ℝ} (h : second ≤ v) : sectionMass v =
    poly (-2395322523/54687500000) (2253711429/3906250000)
      (-1082351856313/500000000000) (5001818494491/2000000000000) v := by
  rw [verticalSum,broad (cuts.2.1.le.trans h)]
  unfold density cap poly
  rw [slope h]
  ring

def integralCost :=
  ((∫ v in start..first, sectionMass v) + (∫ v in first..second, sectionMass v) +
    (∫ v in second..finish, sectionMass v))*10^9*(124/100)/(32*(1169/1000)*mu)

theorem high : integralCost ≤ 16795 := by
  obtain ⟨a,b,c,_⟩ := cuts
  unfold integralCost
  rw [intervalIntegral.integral_congr (fun v hv => small
        (show v ≤ first from (Set.uIcc_of_le a.le ▸ hv : v ∈ Set.Icc start first).2)),
      intervalIntegral.integral_congr (fun v hv => middle
        (Set.uIcc_of_le b.le ▸ hv : v ∈ Set.Icc first second).1
        (Set.uIcc_of_le b.le ▸ hv : v ∈ Set.Icc first second).2),
      intervalIntegral.integral_congr (fun v hv => large
        (Set.uIcc_of_le c.le ▸ hv : v ∈ Set.Icc second finish).1),
      integralPoly,integralPoly,integralPoly]
  norm_num [anti,finish,first,start,second,mu]

#print axioms high
end
end Signed.GateCost
