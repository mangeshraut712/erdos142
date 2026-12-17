import OrdinarySeed
import ProgramBridge
import AllRows
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set Profiles Major
noncomputable section
set_option maxHeartbeats 1500000

theorem tabBound {i k : ℕ} (hi : i ≤ 200) (hk : k ≤ 1000) : tab i k ≤ 2 := by
  have h := allRows i (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true] at h
  have p := List.all_eq_true.mp h.2 k
    (List.mem_range.mpr (by omega))
  simp only [accepts,ite_eq_right (by omega : i ≠ 201),Profiles.valid,
    Bool.and_eq_true,decide_eq_true_eq] at p
  have q : data i k ≤ 2000000000 := p.2.1.1.2
  have r := (Nat.cast_le (α:=ℝ)).mpr q
  push_cast at r
  unfold tab
  linarith only [r]

theorem lowInitial (C : Chart) (n : ℕ) (hn : n ≤ 41) : LowX C n := by
  intro i k hi hk s hs t ht v w vl vr wl wr
  have p : Major.blend tab i k s t ≤ Major.blend (fun _ _ => 2) i k s t := by
    apply inherit_bound hs ht
    intro j a jl ju al au
    exact tabBound (by omega) (by omega)
  have b : Major.blend tab i k s t ≤ 2 := by
    refine p.trans (le_of_eq ?_)
    unfold Major.blend Error.line
    ring
  have z := unitPos (n+1)
  exact (mul_le_mul_of_nonneg_left b (by positivity : 0 ≤ unit (n+1)*10^9)).trans
    ((seedEnough n hn).trans (seedLow C n ⟨⟨vl,vr⟩,wl,wr⟩))

theorem massInitial (C : Chart) (n : ℕ) (hl : 0 < n) (hu : n ≤ 41) :
    scale * mu^n ≤ volume.real (massRegion C n) := by
  refine le_trans ?_ ((seedEnough n hu).trans (massSeed C n hl))
  have g : scale ≤ 1/10^28*mu*10^9*2 := by norm_num [scale,mu]
  have p := mul_le_mul_of_nonneg_right g (show 0 ≤ mu^n by unfold mu; positivity)
  unfold unit
  rw [pow_succ mu n]
  linarith only [p]

theorem earlierInitial (C : Chart) (n : ℕ) (hl : 4 ≤ n) (hu : n ≤ 38) : Earlier C n :=
  ⟨hl,lowInitial C n (by omega),lowInitial C (n+3) (by omega),
    massInitial C n (by omega) (by omega),massInitial C (n+1) (by omega) (by omega)⟩

theorem initialIntegral (C : Chart) (n : ℕ) (hn : 4 ≤ n) (hu : n ≤ 38)
    {v l u : ℝ} (hv : -1 < v ∧ v < 1) (hl : l ≤ u) (hz : u ≤ 0) :
    factor (n+4) / 3 * (area formula (cut v u) - area formula (cut v l)) ≤
      ∫ w in l..u, PSlice C n v w :=
  directCredit (earlierInitial C n hn hu) hv hl hz

#check initialIntegral
#print axioms lowInitial
#print axioms earlierInitial
#print axioms initialIntegral
end
end Signed.Step
