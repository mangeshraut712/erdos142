import FromEarlier
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory Major
noncomputable section
set_option maxHeartbeats 1800000

def tail (t : ℝ) := 965700 + 900000*(t-443/1000)
def factor (d : ℕ) := unit d * 1000

theorem coords {x : ℝ} {l u : ℕ} (a : (l:ℝ) ≤ x) (b : x < (u:ℝ)) :
    ∃ i : ℕ, l ≤ i ∧ i < u ∧ ∃ s ∈ Icc (0:ℝ) 1, (i:ℝ)+s=x := by
  let i := ⌊x⌋₊
  have le : (i:ℝ) ≤ x := Nat.floor_le (le_trans (by positivity) a)
  have lt : x < (i:ℝ)+1 := Nat.lt_floor_add_one x
  exact ⟨i,Nat.le_floor a,by exact_mod_cast le.trans_lt b,x-i,
    ⟨by linarith,by linarith⟩,by ring⟩

variable {C : Chart} {n : ℕ} {v w t : ℝ}
theorem largePositive (h : LowX C n) (hv : -1 < v) (hw : w < 0)
    (ht : 443/1000 < t) (hu : t < cut v w) :
    factor (n+1) * tail t ≤ restrictedT C n w t := by
  unfold cut at hu
  obtain ⟨i,il,iu,s,hs,e⟩ := coords (x:=100*(w+1)) (l:=88) (u:=100)
    (by push_cast; linarith) (by push_cast; linarith)
  obtain ⟨k,kl,ku,r,hr,f⟩ := coords (x:=1000*t) (l:=443) (u:=610)
    (by push_cast; linarith) (by push_cast; linarith)
  have ew : (i+s)/100-1=w := by linarith
  have et : (k+r)/1000=t := by linarith
  have m := h i k (by omega) (by omega) s hs r hr
  dsimp only at m
  rw [ew,et] at m
  rw [wholeT C n w t ht]
  refine le_trans ?_ (m (by linarith) (by linarith) (by linarith) (by linarith))
  have a := negativeTail il iu kl ku hs hr
  rw [et] at a
  have p := unitPos (n+1)
  refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left a
    (show 0 ≤ unit (n+1)*10^9 by positivity))
  unfold factor tail
  ring

def excess (y : ℝ) := max 0 (y-443/1000)
def tailMass (y : ℝ) := 965700*excess y + 450000*(excess y)^2

theorem tailIntegral (d : ℕ) (y : ℝ) (hy : 443/1000 ≤ y) :
    (∫ t in (443/1000:ℝ)..y, factor d * tail t) = factor d * tailMass y := by
  have f : tail = fun t => 567000+900000*t := by funext; unfold tail; ring
  rw [intervalIntegral.integral_const_mul,f,intervalIntegral.integral_add
    (intervalIntegrable_const (c:=(567000:ℝ))) ((show Continuous (fun t : ℝ => 900000*t) by fun_prop).intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,smul_eq_mul]
  unfold tailMass excess
  rw [max_eq_right (sub_nonneg.mpr hy)]
  ring

def res (C : Chart) (n : ℕ) (w : ℝ) := restrictedT C n w
theorem resInt (C : Chart) (n : ℕ) (w l u : ℝ) :
    IntervalIntegrable (res C n w) volume l u :=
  slice_integrable (s := (fun z : ℝ × Torus n => (w,z)) ⁻¹' negEntry C n)
    ((measurable_const.prodMk measurable_id) (neg_op C n).measurableSet) _ _

theorem tailBound (h : LowX C n) (hv : -1 < v) (hw : w < 0) :
    factor (n+1) * tailMass (cut v w) ≤
      ∫ t in min (cut v w) (443/1000)..cut v w, res C n w t := by
  rcases le_total (443/1000:ℝ) (cut v w) with b|b
  · rw [min_eq_right b,← tailIntegral _ _ b]
    have c : Continuous (fun t => factor (n+1)*tail t) := by unfold tail; fun_prop
    apply intervalIntegral.integral_mono_on_of_le_Ioo b (c.intervalIntegrable _ _)
      (resInt _ _ _ _ _)
    exact fun _ p => largePositive h hv hw p.1 p.2
  · rw [min_eq_left b,intervalIntegral.integral_same]
    simp [tailMass,excess,max_eq_left (sub_nonpos.mpr b)]

#print axioms tailBound
end
end Signed.Step
