import TailInput
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory
noncomputable section
set_option maxHeartbeats 1600000

def clipped (y : ℝ) (i : ℕ) := min y (edge i)
def smallMass (b : ℕ → ℕ) (y : ℝ) :=
  ∑ i ∈ Finset.range 886, (b i:ℝ) * (clipped y (i+1) - clipped y i)
def cumulative (b : ℕ → ℕ) (y : ℝ) := smallMass b y + tailMass y

theorem clipMono (y : ℝ) (i : ℕ) : clipped y i ≤ clipped y (i+1) := by
  unfold clipped edge
  gcongr
  omega

theorem clipInterior {y t : ℝ} {i : ℕ} (h : t ∈ Ioo (clipped y i) (clipped y (i+1))) :
    t ∈ cell i ∧ t < y := by
  obtain ⟨u,r⟩ := lt_min_iff.mp h.2
  exact ⟨⟨(min_lt_iff.mp h.1).resolve_left u.not_gt,r⟩,u⟩

variable {C : Chart} {n : ℕ} {v w : ℝ} {b : ℕ → ℕ}

def SliceCells (C : Chart) (n : ℕ) (b : ℕ → ℕ) (v w : ℝ) : Prop :=
  ∀ i < 886, ∀ t ∈ cell i, t < cut v w →
    factor (n+4) * b i ≤ res C (n+3) w t

theorem smallByCells (cells : SliceCells C n b v w) (hy : 0 ≤ cut v w) :
    factor (n+4) * smallMass b (cut v w) ≤
      ∫ t in (0:ℝ)..min (cut v w) (443/1000), res C (n+3) w t := by
  let y := cut v w
  have z : clipped y 0 = 0 := by simp [clipped,edge,y,hy]
  have e : clipped y 886 = min y (443/1000) := by norm_num [clipped,edge]
  have m := intervalIntegral.sum_integral_adjacent_intervals (a:=clipped y) (n:=886)
    (fun _ _ => resInt C (n+3) w _ _)
  rw [z,e] at m
  rw [← m]
  unfold smallMass
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  have ix := Finset.mem_range.mp hi
  have lo (t : ℝ) (p : t ∈ Ioo (clipped y i) (clipped y (i+1))) :
      factor (n+4) * b i ≤ res C (n+3) w t := by
    obtain ⟨ht,lt⟩ := clipInterior p
    exact cells i ix t ht lt
  have q := intervalIntegral.integral_mono_on_of_le_Ioo (clipMono y i)
    (intervalIntegrable_const (c:=factor (n+4)*(b i:ℝ))) (resInt _ _ _ _ _) lo
  rw [intervalIntegral.integral_const,smul_eq_mul] at q
  exact le_trans (le_of_eq (by dsimp [y]; ring)) q

theorem nonpositive (b : ℕ → ℕ) {y : ℝ} (hy : y ≤ 0) : cumulative b y = 0 := by
  have c (i : ℕ) : clipped y i = y := min_eq_left (hy.trans (by unfold edge; positivity))
  have e : excess y = 0 := max_eq_left (by linarith)
  simp [cumulative,smallMass,tailMass,e,c]

theorem sectionByCells (later : LowX C (n+3)) (cells : SliceCells C n b v w)
    (hv : -1 < v ∧ v < 1) (hw : w < 0) :
    factor (n+4) * cumulative b (cut v w) / 2 ≤
      amount (n+4) (tower C (n+4)).P v w := by
  rcases le_total (cut v w) 0 with hy|hy
  · rw [nonpositive b hy,mul_zero,zero_div]
    exact measureReal_nonneg
  have p := add_le_add (smallByCells cells hy) (tailBound later hv.1 hw)
  rw [intervalIntegral.integral_add_adjacent_intervals (resInt _ _ _ _ _)
    (resInt _ _ _ _ _),← mul_add] at p
  have q := negative_volume C (n+3) v w hv hw hy
  have eq : (tower C (n+4)).P = layer (tower C (n+3)).input (n+3+2) .signed := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+3+2 ≠ 2),ite_eq_right (by omega : n+3+2 ≠ 3)]
  rw [eq]
  exact (div_le_div_of_nonneg_right p (by norm_num : (0:ℝ) ≤ 2)).trans q

theorem negativeSection (hn : 4 ≤ n) (h : Inputs C n) (later : LowX C (n+3))
    (hb : ∀ i < 886, b i ≤ formula i)
    (hv : -1 < v ∧ v < 1) (hw : w < 0) :
    factor (n+4) * cumulative b (cut v w) / 2 ≤
      amount (n+4) (tower C (n+4)).P v w := by
  refine sectionByCells later ?_ hv hw
  intro i ix t ht lt
  refine le_trans ?_ (restrictedLower h hn ix hv.1 hw ht lt)
  exact mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (hb i ix))
    (mul_nonneg (unitPos _).le (by norm_num : (0:ℝ) ≤ 1000))

#print axioms sectionByCells
#print axioms negativeSection
end
end Signed.Step
