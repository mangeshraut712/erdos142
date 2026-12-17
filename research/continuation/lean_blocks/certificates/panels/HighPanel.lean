import ZShape
import LowColumn
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error Step
noncomputable section
set_option maxHeartbeats 2400000

theorem zTailCont : Continuous zTail := by
  have e : zTail = fun x => -(∫ v in (3:ℝ)..x, zDensity v) := by
    funext x
    exact intervalIntegral.integral_symm _ _
  rw [e]
  exact (intervalIntegral.continuous_primitive zInt 3).neg

theorem zTailClip (x : ℝ) : zTail x = zTail (max 0 x) := by
  rcases le_total 0 x with h|h
  · rw [max_eq_right h]
  rw [max_eq_left h]
  have e : (∫ v in x..0, zDensity v) = ∫ _ in x..(0:ℝ), (0:ℝ) := by
    apply intervalIntegral.integral_congr_Ioo_of_le h
    intro v hv
    simp [zDensity,hv.2.not_gt]
  unfold zTail
  rw [← intervalIntegral.integral_add_adjacent_intervals (zInt x 0) (zInt 0 3),e]
  simp

theorem zTailPoint {i : ℕ} (hi : i ≤ 2000) :
    (Scalar.high i:ℝ) ≤ zTail (U (gridA i)) := by
  let m := 1169*i-493000
  have u : m ≤ 3000000 := by unfold m; omega
  have e : max 0 (U (gridA i)) = micro m := by
    unfold m micro U gridA
    by_cases h : 493000 ≤ 1169*i
    · have t : (493000:ℝ) ≤ 1169*i := by exact_mod_cast h
      rw [max_eq_right (by linarith)]
      push_cast [Nat.cast_sub h]
      ring
    · have t : 1169*(i:ℝ) < 493000 := by exact_mod_cast lt_of_not_ge h
      rw [max_eq_left (by linarith),Nat.sub_eq_zero_of_le (by omega)]
      norm_num
  rw [zTailClip,e]
  have bound : micro m ≤ 3 := by
    have t : (m:ℝ) ≤ 3000000 := by exact_mod_cast u
    unfold micro
    linarith
  have a : 0 ≤ zTail (micro m) :=
    intervalIntegral.integral_nonneg bound (fun v _ => (zBound v).1)
  have eq : zIntegral m + zTail (micro m) = zIntegral 3000000 := by
    rw [← zPhysical u,← zPhysical (by decide : 3000000 ≤ 3000000),
      show micro 3000000 = 3 by norm_num [micro]]
    exact intervalIntegral.integral_add_adjacent_intervals (zInt _ _) (zInt _ _)
  change ((Scalar.primitive 3000000 - Scalar.primitive m - 1 : ℕ):ℝ) ≤ _
  by_cases h : Scalar.primitive m+1 ≤ Scalar.primitive 3000000
  · rw [Nat.sub_sub,Nat.cast_sub h,Nat.cast_add,Nat.cast_one]
    linarith only [eq,(scalarEval m u).2,(scalarEval 3000000 (by decide)).1]
  · rw [Nat.sub_sub,Nat.sub_eq_zero_of_le (lt_of_not_ge h).le,Nat.cast_zero]
    exact a

def panelArg (i : ℕ) (t : ℝ) := U (gridA i+t/1000)
def hPanel (i : ℕ) (t : ℝ) := zTail (panelArg i t)

theorem panelSupport {i : ℕ} (hi : i < 2000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    ∃ d : ℝ, ∀ u ∈ Icc (0:ℝ) 1,
      hPanel i u - 8430*u^2/2 ≤ hPanel i t - 8430*t^2/2 + d*(u-t) := by
  have lim (s : ℝ) (hs : s ∈ Icc (0:ℝ) 1) : panelArg i s < 3 := by
    have w : (i:ℝ) < 2000 := by exact_mod_cast hi
    unfold panelArg U gridA
    linarith [hs.2]
  refine ⟨-zDensity (panelArg i t)*(1169/1000000)-8430*t,?_⟩
  intro u hu
  have p := zTailSupport (lim t ht) (lim u hu)
  rw [show panelArg i u-panelArg i t = 1169/1000000*(u-t) by unfold panelArg U; ring] at p
  unfold hPanel
  linarith only [p,sq_nonneg (u-t)]

theorem panelShape : PanelBound hPanel Scalar.high 8430 2000 := by
  constructor
  · intro i hi
    simpa only [hPanel,panelArg,zero_div,add_zero] using zTailPoint hi
  · intro i hi
    have e : gridA i + 1/1000 = gridA (i+1) := by unfold gridA; push_cast; ring
    unfold hPanel panelArg
    rw [e]
    exact zTailPoint hi
  · intro i hi
    refine ⟨convex_Icc _ _,?_⟩
    intro x hx y hy a b ha hb hab
    have h := (convex_Icc (𝕜:=ℝ) (0:ℝ) 1) hx hy ha hb hab
    simp only [smul_eq_mul] at h ⊢
    obtain ⟨d,hd⟩ := panelSupport hi h
    let q := hPanel i (a*x+b*y)-8430*(a*x+b*y)^2/2
    have k : (a+b)*(q - d*(a*x+b*y)) = q - d*(a*x+b*y) := by rw [hab,one_mul]
    unfold q at k
    linarith only [k,mul_le_mul_of_nonneg_left (hd x hx) ha,mul_le_mul_of_nonneg_left (hd y hy) hb]
  · intro i _
    exact (zTailCont.comp (show Continuous (panelArg i) by unfold panelArg U; fun_prop)).intervalIntegrable _ _

#print axioms zTailPoint
#print axioms panelShape
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error
noncomputable section
set_option maxHeartbeats 2400000

def HighZ (C : Chart) (j : ℕ) : Prop :=
  ∀ b v : ℝ, -1 < b ∧ b < 1 → U b < v → 1 < v ∧ v < 3 →
    unit (j+1)*zDensity v ≤ amount j (tower C j).Z b v

def topRow (b : ℝ) := zTail (U b)

theorem topContinuous : Continuous topRow :=
  zTailCont.comp (show Continuous U by unfold U; fun_prop)

theorem topArea : area hPanel 2000 = 1000*(∫ b in (-1:ℝ)..1, topRow b) := by
  have eq (k : ℕ) : (∫ t in (0:ℝ)..1, hPanel k t) =
      1000*(∫ b in gridA k..gridA (k+1), topRow b) := by
    have e : hPanel k = fun t => topRow (1/1000*t+gridA k) := by
      funext t
      unfold hPanel topRow panelArg
      rw [show 1/1000*t+gridA k = gridA k+t/1000 by ring]
    rw [e,intervalIntegral.integral_comp_mul_add topRow (by norm_num : (1/1000:ℝ) ≠ 0),smul_eq_mul,
      show 1/1000*(0:ℝ)+gridA k = gridA k by ring,
      show 1/1000*(1:ℝ)+gridA k = gridA (k+1) by unfold gridA; push_cast; ring]
    norm_num
  have h := intervalIntegral.sum_integral_adjacent_intervals (a:=gridA) (n:=2000)
    (fun _ _ => topContinuous.intervalIntegrable (μ:=volume) _ _)
  unfold area
  simp_rw [eq]
  rw [← Finset.mul_sum,h,show gridA 0 = -1 by norm_num [gridA],
    show gridA 2000 = 1 by norm_num [gridA]]

theorem topSplit (b : ℝ) :
    topRow b = (∫ v in lowCut b..1, zDensity v) + zTail (max 1 (U b)) := by
  unfold topRow lowCut
  rw [zTailClip]
  rcases le_total (U b) 1 with h|h
  · rw [max_eq_left h,min_eq_right h]
    exact (intervalIntegral.integral_add_adjacent_intervals (zInt _ _) (zInt _ _)).symm
  · rw [max_eq_right h,min_eq_left h,max_eq_right zero_le_one,
      max_eq_right (zero_le_one.trans h),intervalIntegral.integral_same,zero_add]

variable {C : Chart} {j n : ℕ} {b : ℝ}

theorem highColumn (hj : 2 ≤ j) (p : HighZ C j) (hb : -1 < b ∧ b < 1) :
    unit (j+1)*zTail (max 1 (U b)) ≤ ∫ v in (1:ℝ)..3, upperAt C j b v := by
  have l : (1:ℝ) ≤ max 1 (U b) := le_max_left _ _
  have u : max 1 (U b) ≤ 3 := max_le (by norm_num) (by unfold U; linarith [hb.2])
  have fi (a : ℝ) : IntervalIntegrable (upperAt C j b) volume a 3 :=
    fiber_int (upperMeas _ _ _) _ _
  have e := intervalIntegral.integral_mono_on_of_le_Ioo u
    ((zInt _ _).const_mul (unit (j+1))) (fi _) (by
      intro v hv
      have g := (le_max_right (1:ℝ) _).trans_lt hv.1
      have w := l.trans_lt hv.1
      refine (p b v hb g ⟨w,hv.2⟩).trans (measureReal_mono ?_ (measure_ne_top _ _))
      intro x hx
      exact feedSub C j hj ⟨(b,v,x),⟨hb,⟨g,w⟩,hx⟩,rfl⟩)
  rw [intervalIntegral.integral_const_mul] at e
  exact e.trans (intervalIntegral.integral_mono_interval l u le_rfl
    (Eventually.of_forall (fun _ => measureReal_nonneg)) (fi _))

theorem highBoth (hn : 4 ≤ n) (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    (z : HighZ C (n+5)) (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2) :
    unit (n+5)*(mu * topRow b + (∫ v in (0:ℝ)..1, bonusFn b v)
      - (10^9*(124/100)/2)*(∫ v in (0:ℝ)..1, gateFn b v)) ≤
      4 * outerMass C (n+5) b := by
  have f (x y : ℝ) : IntervalIntegrable (upperAt C (n+5) b) volume x y :=
    fiber_int (upperMeas _ _ _) _ _
  have m : (∫ v in (0:ℝ)..3, upperAt C (n+5) b v)/4 ≤ outerMass C (n+5) b :=
    sector (upperMeas C (n+5) b) (by norm_num) (by norm_num) le_rfl (f _ _) (fun _ _ => le_rfl)
  rw [← intervalIntegral.integral_add_adjacent_intervals (f 0 1) (f 1 3)] at m
  have e := highColumn (by omega) z hb
  rw [show unit (n+5+1) = unit (n+5)*mu by unfold unit; rw [pow_succ mu (n+5),mul_assoc]] at e
  rw [topSplit]
  linarith only [lowColumn hn p hb ne,e,m]

#print axioms topArea
#print axioms highColumn
#print axioms highBoth
end
end Signed.Flow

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

namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Step
noncomputable section
set_option maxHeartbeats 2100000

def priorMass (n : ℕ) : Prop := ∀ k, 1 ≤ k → k ≤ n+6 → volumeOK concrete k

def negativeInput (n : ℕ) (a : ℝ) :=
  factor (n+4) / 3 * (Step.area Scalar.Gval (cut a 0) -
    Step.area Scalar.Gval (cut a (min 0 (V a))))

def PositiveInput (n : ℕ) : Prop :=
  ∀ a : ℝ, -1 < a ∧ a < 1 →
    4*unit (n+5+1)*zDensity (a+2) ≤ negativeInput n a +
      (∫ t in max 0 (V a)..3, PSlice concrete n a t)

theorem posToZ {n : ℕ} (hn : 4 ≤ n) (p : priorMass n) (h : PositiveInput n) :
    HighZ concrete (n+5) := by
  intro b v hb _ hv
  let a := v-2
  have ha : -1 < a ∧ a < 1 := by unfold a; constructor <;> linarith [hv.1,hv.2]
  have low (k : ℕ) (hk : k ≤ n+6) : LowX concrete k :=
    lowPropagation k (fun i hi hl => p i hi (by omega))
  have sec : SectionLower concrete n Scalar.Gval a :=
    pInput ⟨hn,low n (by omega),low (n+3) (by omega),
      p n (by omega) (by omega),p (n+1) (by omega) (by omega)⟩ ha
  have g : negativeInput n a ≤ ∫ t in min 0 (V a)..0, PSlice concrete n a t :=
    integrateSection sec (min_le_left _ _) le_rfl
  have q := (h a ha).trans (add_le_add g (le_refl _))
  rw [show a+2=v by unfold a; ring] at q
  have fi (l r : ℝ) : IntervalIntegrable (PSlice concrete n a) volume l r :=
    amount_int _ _ _ _ _
  have e : (∫ t in min 0 (V a)..0, PSlice concrete n a t) +
      (∫ t in max 0 (V a)..3, PSlice concrete n a t) =
      (∫ t in V a..3, PSlice concrete n a t) := by
    rcases le_total 0 (V a) with l|l
    · rw [min_eq_left l,max_eq_right l,intervalIntegral.integral_same,zero_add]
    · rw [min_eq_right l,max_eq_left l,intervalIntegral.integral_add_adjacent_intervals (fi _ _) (fi _ _)]
  rw [e] at q
  have t := high_volume concrete (n+4) .terminal b v hb hv
  have eq : (tower concrete (n+5)).Z = layer (tower concrete (n+4)).input (n+4+2) .terminal := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+4+2 ≠ 2)]
  rw [eq]
  change (∫ t in max (-1) (V a)..3, PSlice concrete n a t)/4 ≤ _ at t
  rw [max_eq_right (by unfold V; linarith [ha.1] : -1 ≤ V a)] at t
  refine le_trans ?_ t
  linarith only [q]

structure Bottom (n : ℕ) where
  l : ℕ → ℝ → ℝ
  r : ℕ → ℝ → ℝ
  left : PanelBound l Scalar.left 61430 500
  right : PanelBound r Scalar.right 8430 500
  bound : (Signed.area l 500+Signed.area r 500)/16000 + 663671 +
    7*(Scalar.signedLow:ℝ) - RightCost.integralCost - 13 ≤ Assembly.lowMass (n+5)

def InputsLeft : Prop :=
  ∀ n : ℕ, 71 ≤ n → priorMass n → PositiveInput n ∧ Nonempty (Bottom n)

theorem inputsToTerminal (h : InputsLeft) : TerminalStep := by
  intro j hj p _ _
  obtain ⟨n,rfl⟩ : ∃ n, j=n+5 := ⟨j-5,by omega⟩
  obtain ⟨pos,⟨bot⟩⟩ := h n (by omega) p
  have z := posToZ (by omega) p pos
  exact ⟨⟨bot.l,bot.r,hPanel,bot.left,bot.right,panelShape,13,0,
    by norm_num,by rw [sub_zero]; exact topBound (by omega) (fun d l u => p d l (by omega)) z,
    bot.bound⟩⟩

theorem rateFromInputs (h : InputsLeft) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  rateFromTerminal (inputsToTerminal h) m hm

#check rateFromInputs
#print axioms posToZ
#print axioms inputsToTerminal
#print axioms rateFromInputs
end
end Signed.Flow
