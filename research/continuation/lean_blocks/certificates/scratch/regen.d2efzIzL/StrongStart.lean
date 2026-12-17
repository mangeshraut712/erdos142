import LowSeed
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Step Major
noncomputable section
set_option maxHeartbeats 1800000

theorem heightBound (C : Chart) (n : ℕ) {v a : ℝ} (h : admissible v a) :
    height n a ≤ amount n (tower C n).T v a := by
  induction n generalizing v a with
  | zero =>
    refine le_trans ?_ (seedLow C 0 h)
    unfold height
    split <;> norm_num [baseLow,seedBound]
  | succ n ih =>
    by_cases small : n < 5
    · refine le_trans ?_ (seedLow C (n+1) h)
      interval_cases n <;> unfold height <;> split <;> norm_num [baseLow,seedBound]
    have hn : 5 ≤ n := by omega
    have r (t : ℝ) (tl : 1/5 < t) (tu : t < 1) :
        baseLow n ≤ amount n (tower C n).T a t := by
      have m := ih (v:=a) (a:=t) ⟨⟨by linarith [h.2.1],h.2.2⟩,by linarith,tu⟩
      rwa [height,ite_eq_left tl.le] at m
    rcases lt_or_ge (cut v a) (3/2) with hc|hc
    · unfold height
      rw [baseStep]
      split
      · next ha =>
        let l := max (1/5) (cut v a-1)
        have x : 71/100 < cut v a := by unfold cut; linarith [h.1.2]
        have u : l ≤ 1/2 := max_le (by norm_num) (by linarith)
        have z : l ≤ cut v a - 1/2 := max_le (by linarith) (by linarith)
        refine le_trans (le_of_eq ?_) (plainSmall hn h hc r (l:=l) (u:=l+1/2)
          (le_max_left _ _) (by linarith) (le_max_right _ _) (by linarith) (by linarith))
        ring
      · next ha =>
        have p : 41/100 < cut v a := by unfold cut; linarith [h.1.2,h.2.1]
        have q : cut v a < 1 := by unfold cut; linarith [h.1.1]
        refine le_trans (le_of_eq ?_) (plainSmall hn h hc r (l:=1/5) (u:=2/5)
          le_rfl (by norm_num) (by linarith) (by linarith) (by norm_num))
        ring
    · refine le_trans ?_ (plainLarge C hn h hc)
      have g : 0 ≤ baseLow (n+1) := by unfold baseLow; positivity
      unfold height
      split <;> linarith

theorem heightEnough (n : ℕ) (hn : n ≤ 50) (a : ℝ) :
    unit (n+1)*10^9*2 ≤ height n a := by
  have r : 1 ≤ 4*mu := by norm_num [mu]
  have e : 1/10^28*mu*10^9*2*(4*mu)^50 ≤ 2/5*(4/25) := by norm_num [mu]
  have m := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ r hn)
    (by norm_num [mu] : 0 ≤ 1/10^28*mu*10^9*2)).trans e
  have lt : 2/5*baseLow n ≤ height n a := by
    have g : 0 ≤ baseLow n := by unfold baseLow; positivity
    unfold height
    split <;> linarith
  refine le_trans ?_ lt
  rw [mul_pow] at m
  apply le_of_mul_le_mul_right _ (show 0 < (4:ℝ)^n by positivity)
  unfold baseLow unit
  rw [pow_succ mu n,mul_assoc (2/5:ℝ) (_ * _) _,mul_assoc (4/25:ℝ),
    ← mul_pow,show (1/4:ℝ)*4=1 by norm_num,one_pow]
  linarith only [m]

theorem strongStart (C : Chart) (n : ℕ) (hn : n ≤ 50) : LowX C n := by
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
    ((heightEnough n hn w).trans (heightBound C n ⟨⟨vl,vr⟩,wl,wr⟩))

#print axioms strongStart
end
end Signed.Flow
