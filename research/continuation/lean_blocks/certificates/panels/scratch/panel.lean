import ZShape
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
