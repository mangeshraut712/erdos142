import FirstCredits
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter Step
noncomputable section
set_option maxHeartbeats 1600000

def amp (n : ℕ) : ℝ := 1/20*(33/100)^n
def state (n : ℕ) (x : ℝ) := if x ≤ 5/2 then amp n else 11/25*amp n
def StrongHigh (_C : Chart) (n : ℕ) (f : Fam) : Prop :=
  ∀ v a : ℝ, -1 < v ∧ v < 1 → 1 < a ∧ a < 3 → state n a ≤ amount (n+1) f v a

theorem ampPos (n : ℕ) : 0 < amp n := by unfold amp; positivity

theorem firstP (C : Chart) : StrongHigh C 0 (tower C 1).P := by
  intro v a hv ha
  have m : max (-1) (raw .first v (a-2)) ≤ 8/5 := by
    simp only [raw]
    exact max_le (by norm_num) (by linarith [ha.2])
  have c : (∫ t in (8/5:ℝ)..2, seedBound 0) ≤
      ∫ t in (8/5:ℝ)..2, amount 0 (tower C 0).P (a-2) t := by
    apply intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num)
      intervalIntegrable_const (amount_int _ _ _ _ _)
    intro t ht
    let U : Set (Domain 0) := {z | (0 < z.2.1 ∧ z.2.1 < 2) ∧ z.2.2 ∈ seedRect 0}
    have op : IsOpen U := ((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
      ((seedRectOpen 0).preimage continuous_snd.snd)
    have sub : U ⊆ openFamily 0 (tower C 0).P := by
      refine interior_maximal ?_ op
      rintro ⟨w,b,x⟩ ⟨⟨l,r⟩,p⟩
      exact ⟨⟨l.le,r⟩,seedIn 0 p⟩
    refine (seedMeasure 0).trans (measureReal_mono ?_ (measure_ne_top _ _))
    intro x hx
    exact sub ⟨⟨by change 0 < t; linarith [ht.1],ht.2⟩,hx⟩
  have p := c.trans (intervalIntegral.integral_mono_interval m (by norm_num)
    (by norm_num : (2:ℝ) ≤ 3) (Eventually.of_forall fun _ => measureReal_nonneg)
    (amount_int _ _ _ _ _))
  refine le_trans ?_ (high_volume C 0 .first v a hv ha)
  rw [intervalIntegral.integral_const,smul_eq_mul] at p
  norm_num [seedBound] at p
  unfold state amp
  split <;> norm_num <;> linarith only [p]

theorem highStep {C : Chart} {n : ℕ} (h : StrongHigh C n (tower C (n+1)).P) (k : Kind) :
    StrongHigh C (n+1) (layer (tower C (n+1)).input (n+1+2) k) := by
  intro v a hv ha
  let f := amount (n+1) (tower C (n+1)).P (a-2)
  have fi : ∀ l u, IntervalIntegrable f volume l u := amount_int _ _ _
  let w := max (-1) (raw k v (a-2))
  have e (l : ℝ) (ll : 1 ≤ l) (lu : l ≤ 5/2) (wl : w ≤ l) :
      (5/2-l)*amp n + (3-5/2)*(11/25*amp n) ≤ ∫ t in w..3, f t := by
    have ar : -1 < a-2 ∧ a-2 < 1 := by constructor <;> linarith [ha.1,ha.2]
    have c := intervalIntegral.integral_mono_on_of_le_Ioo lu
      (intervalIntegrable_const (c:=amp n)) (fi _ _) (by
        intro t ht
        have p := h _ _ ar ⟨ll.trans_lt ht.1,by linarith [ht.2]⟩
        rw [state,ite_eq_left ht.2.le] at p
        exact p)
    have d := intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num : (5/2:ℝ) ≤ 3)
      (intervalIntegrable_const (c:=11/25*amp n)) (fi _ _) (by
        intro t ht
        have p := h _ t ar ⟨by linarith [ht.1],ht.2⟩
        rw [state,ite_eq_right ht.1.not_ge] at p
        exact p)
    have q := add_le_add c d
    rw [intervalIntegral.integral_add_adjacent_intervals (fi _ _) (fi _ _),
      intervalIntegral.integral_const,intervalIntegral.integral_const,smul_eq_mul,smul_eq_mul] at q
    exact q.trans (intervalIntegral.integral_mono_interval wl (by linarith) le_rfl
      (Eventually.of_forall fun _ => measureReal_nonneg) (fi _ _))
  refine le_trans ?_ (high_volume C (n+1) k v a hv ha)
  change state (n+1) a ≤ (∫ t in w..3, f t)/4
  have ap : amp (n+1) = amp n * (33/100) := by unfold amp; rw [pow_succ]; ring
  unfold state
  rw [ap]
  split
  · next b =>
    have m : w ≤ 7/5 := by
      refine max_le (by norm_num) ?_
      cases k <;> simp only [raw,cut,V] <;> linarith [hv.1]
    linarith only [e (7/5) (by norm_num) (by norm_num) m]
  · have m : w ≤ 211/100 := by
      refine max_le (by norm_num) ?_
      cases k <;> simp only [raw,cut,V] <;> linarith [hv.1,ha.2]
    linarith only [e (211/100) (by norm_num) (by norm_num) m,ampPos n]

theorem allP (C : Chart) (n : ℕ) : StrongHigh C n (tower C (n+1)).P := by
  induction n with
  | zero => exact firstP C
  | succ n ih => exact highStep ih (if n+1+2=2 then .first else if n+1+2=3 then .plain else .signed)

theorem allZ (C : Chart) (n : ℕ) : StrongHigh C n (tower C (n+1)).Z := by
  cases n with
  | zero => exact firstP C
  | succ n => exact highStep (allP C n) (if n+1+2=2 then .first else .terminal)

#print axioms allZ
end
end Signed.Flow
