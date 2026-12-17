import Interpolate
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1800000

def valK (u : ℝ) (p : ℝ × ℝ) := (1000*u-p.2)/p.1

theorem fold_le (u a b : ℝ) (ps : List (ℝ × ℝ)) :
    ps.foldl (fun v k => max v (valK u k)) a ≤ b ↔
    a ≤ b ∧ ∀ p ∈ ps, valK u p ≤ b := by
  induction ps generalizing a with
  | nil => simp
  | cons p ps ih =>
    rw [List.foldl_cons,ih,max_le_iff]
    simp [and_assoc]

theorem k_le (u : ℝ) (p : ℝ × ℝ) (hp : p ∈ knots) : valK u p ≤ slope u :=
  ((fold_le u 0 _ knots).mp (show _ ≤ slope u from le_max_right _ _)).2 p hp

theorem segmentFacts {s : Segment} (hs : s ∈ segs) :
    0 < (s.l:ℝ) ∧ (s.l:ℝ) < s.r ∧
      ((s.l:ℝ),(s.y:ℝ)) ∈ knots ∧
      (((s.r:ℝ),(s.z:ℝ)) ∈ knots ∨ (s.l = 645 ∧ s.y = 0 ∧ s.z = 0)) := by
  simp only [segs,List.mem_cons,List.not_mem_nil,or_false] at hs
  rcases hs with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num [knots]

theorem vanish_seg (x : LowPoint) (s : Segment) (hs : s ∈ segs)
    (hx : OnSeg s x.r x.a) (u : ℝ) : x.psi concrete u ≤ 0 := by
  obtain ⟨l,lr,p,q⟩ := segmentFacts hs
  obtain ⟨l',r',h⟩ := hx
  have low : 1000*u-s.y ≤ slope u*s.l := (div_le_iff₀ l).mp (k_le u _ p)
  have high : 1000*u-s.z ≤ slope u*s.r := by
    rcases q with m|⟨_,e,e'⟩
    · exact (div_le_iff₀ (l.trans lr)).mp (k_le u _ m)
    · rw [e'] 
      rw [e] at low
      exact low.trans (mul_le_mul_of_nonneg_left lr.le (le_max_left _ _))
  have m := mul_le_mul_of_nonneg_right low (sub_nonneg.mpr r')
  have n := mul_le_mul_of_nonneg_right high (sub_nonneg.mpr l')
  have eq : 1000*x.a-1169*x.r+324=1000*x.h := by unfold LowPoint.h U; ring
  rw [eq] at h
  apply max_le le_rfl
  change u-x.h-slope u*x.r ≤ 0
  apply le_of_mul_le_mul_left _ (sub_pos.mpr lr)
  linarith only [m,n,h]

def Below (x : LowPoint) :=
  ∀ k ∈ knots, x.h < (k.1/1000-x.r+2*x.r*(k.2/1000))/(k.1/1000+x.r)

theorem q_positive (x : LowPoint) (r : 0 ≤ x.r) (a : x.a < U x.r) (h : Below x) :
    0 < x.psi concrete x.θ := by
  have base : (0:ℝ)*x.r < x.θ-x.h := by unfold LowPoint.θ LowPoint.h; linarith
  have below (p : ℝ × ℝ) (hp : p ∈ knots) : valK x.θ p*x.r < x.θ-x.h := by
    have l : 0 < p.1 := by
      simp only [knots,List.mem_cons,List.not_mem_nil,or_false] at hp
      rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num
    have m := (lt_div_iff₀ (by linarith : 0 < p.1/1000+x.r)).mp (h p hp)
    unfold valK LowPoint.θ
    rw [div_mul_eq_mul_div,div_lt_iff₀ l]
    linarith
  have fold (ps : List (ℝ × ℝ)) (sub : ∀ p ∈ ps, p ∈ knots)
      (v : ℝ) (hv : v*x.r < x.θ-x.h) :
      ps.foldl (fun w k => max w (valK x.θ k)) v*x.r < x.θ-x.h := by
    induction ps generalizing v with
    | nil => exact hv
    | cons p ps ih =>
      rw [List.foldl_cons]
      apply ih (fun q hq => sub q (List.mem_cons_of_mem _ hq))
      rw [max_mul_of_nonneg _ _ r]
      exact max_lt hv (below p (sub p List.mem_cons_self))
  have key : slope x.θ*x.r < x.θ-x.h := by
    unfold slope
    rw [max_mul_of_nonneg _ _ r]
    exact max_lt base (fold knots (fun _ h' => h') 0 base)
  apply lt_of_lt_of_le _ (le_max_right _ _)
  change 0 < x.θ-x.h-slope x.θ*x.r
  linarith

#print axioms vanish_seg
#print axioms q_positive
end
end Signed
