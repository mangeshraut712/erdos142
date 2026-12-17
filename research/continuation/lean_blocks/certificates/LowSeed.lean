import MassStart
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Step
noncomputable section
set_option maxHeartbeats 2000000

def baseLow (n : ℕ) := (4/25:ℝ)*(1/4)^n
def height (n : ℕ) (a : ℝ) := if 1/5 ≤ a then baseLow n else 2/5*baseLow n

theorem baseStep (n : ℕ) : baseLow (n+1) = baseLow n/4 := by
  unfold baseLow
  rw [pow_succ]
  ring

theorem freeSeed (C : Chart) (n : ℕ) (hn : 5 ≤ n) :
    baseLow n ≤ volume.real (massRegion C n) := by
  obtain ⟨k,rfl⟩ : ∃ k, n=k+3 := ⟨n-3,by omega⟩
  refine le_trans ?_ (massFlow C k (by omega))
  have e := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 33/25) (by omega : 2 ≤ k)
  have l := mul_le_mul_of_nonneg_left e (by positivity : 0 ≤ (1/4:ℝ)^k)
  rw [← mul_pow,show (1/4:ℝ)*(33/25)=33/100 by norm_num] at l
  unfold baseLow amp
  rw [pow_add]
  linarith only [l,show 0 ≤ (1/4:ℝ)^k by positivity]

variable {C : Chart} {v a : ℝ} {n : ℕ}

theorem plainSmall (hn : 5 ≤ n) (h : admissible v a) (hc : cut v a < 3/2)
    (ih : ∀ t, 1/5 < t → t < 1 → baseLow n ≤ amount n (tower C n).T a t)
    {l u : ℝ} (hl : 1/5 ≤ l) (hu : u ≤ 1) (p : cut v a-1 ≤ l)
    (q : u ≤ cut v a) (r : l ≤ u) :
    (u-l)*baseLow n/2 ≤ amount (n+1) (tower C (n+1)).T v a := by
  have eq : (tower C (n+1)).T = layer (tower C n).input (n+2) .plain := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+2 ≠ 2)]
  rw [eq]
  refine le_trans ?_ (low_volume C n .plain v a l u h.1 h.2
    ⟨by change cut v a < 2; linarith,Or.inr (by change cut v a < 1886/1000; linarith)⟩
    (by linarith) p q r)
  have fi : IntervalIntegrable (incoming C n .plain a) volume l u :=
    slice_integrable (s := (fun z : ℝ × Torus n => (a,z)) ⁻¹' entrance C n .plain)
      ((measurable_const.prodMk measurable_id) (entrance_open C n .plain).measurableSet) _ _
  have g := intervalIntegral.integral_mono_on_of_le_Ioo r
    (intervalIntegrable_const (c:=baseLow n)) fi (by
      intro t ht
      have e := hl.trans_lt ht.1
      have f := ht.2.trans_le hu
      exact (ih t e f).trans (measureReal_mono
        (fun _ x => Or.inr (Or.inl ⟨⟨by linarith,f⟩,x⟩)) (measure_ne_top _ _)))
  rw [intervalIntegral.integral_const,smul_eq_mul] at g
  exact div_le_div_of_nonneg_right g (by norm_num)

theorem plainLarge (C : Chart) (hn : 5 ≤ n) (h : admissible v a) (hc : 3/2 ≤ cut v a) :
    baseLow (n+1) ≤ amount (n+1) (tower C (n+1)).T v a := by
  let l := max 1 (cut v a-1+trim)
  have m : cut v a < 211/100 := by unfold cut; linarith [h.1.1,h.2.2]
  have tiny : trim < 1/1000 := by norm_num [trim]
  have p : l ≤ cut v a - 1/2 := max_le (by linarith) (by linarith)
  have r : l ≤ 6/5 := max_le (by norm_num) (by linarith)
  have b (i : ℤ) (il : 0 ≤ i) (ir : i ≤ 1) (t : ℝ) (ht : t ∈ Ioo l (l+1/2)) :
      baseLow n ≤ volume.real (fiber (atSlice (n+1) (tower C (n+1)).T v a) (ang (t+2*i))) := by
    obtain ⟨gt,lo⟩ := max_lt_iff.mp ht.1
    have e : common v a t := ⟨h.1,h.2,by linarith,lo,by linarith [ht.2],by linarith [ht.2]⟩
    refine (freeSeed C n hn).trans (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun x hx => seedSub (by omega : 0 < n)
      ⟨t,i,x,⟨il,ir⟩,⟨e,freeEntrance (by omega) gt hx⟩,rfl⟩
  have z := both (slice_open _ _ _ _).measurableSet (by linarith : l ≤ l+1/2)
    (by linarith) (intervalIntegrable_const (c:=baseLow n)) b
  rw [intervalIntegral.integral_const,smul_eq_mul] at z
  rw [baseStep]
  exact (le_of_eq (by ring)).trans z

#print axioms plainSmall
#print axioms plainLarge
end
end Signed.Flow
