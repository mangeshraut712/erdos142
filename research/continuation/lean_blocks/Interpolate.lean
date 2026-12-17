import Supports
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1200000
theorem boundBlend (P Q : Panel) (a b w : ℝ) (l : 0 ≤ w) (h : w ≤ 1)
    (g : Bound old a P.f) (j : Bound old b Q.f) :
    Bound old ((1-w)*a+w*b) (blend P Q w l h).f := by
  have wl := sub_nonneg.mpr h
  have together (x y z : ℝ) (hx : x ≤ z) (hy : y ≤ z) : (1-w)*x+w*y ≤ z := by
    linarith only [mul_le_mul_of_nonneg_left hx wl,mul_le_mul_of_nonneg_left hy l]
  refine ⟨?_,?_,?_⟩
  · intro r t rl rh al ah u
    obtain ⟨p,c⟩ := g.1 r t rl rh al ah u
    obtain ⟨q,d⟩ := j.1 r t rl rh al ah u
    refine ⟨together _ _ _ p q,?_⟩
    change (1-w)*P.f r t+w*Q.f r t ≤ _
    linarith only [mul_le_mul_of_nonneg_left c wl,mul_le_mul_of_nonneg_left d l]
  · exact fun r t rl rh al ah =>
      together _ _ _ (g.2.1 r t rl rh al ah) (j.2.1 r t rl rh al ah)
  · exact fun r t ah k hk loc =>
      together _ _ _ (g.2.2 r t ah k hk loc) (j.2.2 r t ah k hk loc)

theorem boundBetween (P Q : Panel) (t a b : ℝ)
    (ab : a < b) (l : a ≤ 1000000*t) (h : 1000000*t ≤ b)
    (g : Bound old a P.f) (j : Bound old b Q.f) :
    Bound old (1000000*t) (between t a b P Q).f := by
  let w := (1000000*t-a)/(b-a)
  have h₀ : 0 ≤ w := div_nonneg (by linarith) (by linarith)
  have h₁ : w ≤ 1 := (div_le_one (by linarith : 0 < b-a)).mpr (by linarith)
  have e : (1-w)*a+w*b = 1000000*t := by
    have hw : w*(b-a) = 1000000*t-a := div_mul_cancel₀ _ (by linarith)
    linarith only [hw]
  have res := boundBlend P Q a b w h₀ h₁ g j
  rw [e] at res
  have q : between t a b P Q = blend P Q w h₀ h₁ := by
    have he : max 0 (min 1 w) = w := by rw [min_eq_right h₁,max_eq_right h₀]
    unfold between
    generalize_proofs h1 h2
    exact (show ∀ (v : ℝ) (hv : 0 ≤ v) (hu : v ≤ 1), v = w →
      blend P Q v hv hu = blend P Q w h₀ h₁ from
        fun v hv hu ev => by subst v; rfl) _ _ _ he
  rw [q]
  exact res

theorem panelBound (t : ℝ) (l : 0 ≤ t) (h : t ≤ 1/2) :
    Bound old (1000000*t) (panel t).f := by
  unfold panel
  dsimp only
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support0 support209000
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support209000 support269000
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support269000 support304000
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support304000 support340000
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support340000 support380000
  split
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support380000 support440000
  · exact boundBetween _ _ _ _ _ (by norm_num) (by linarith) (by linarith) support440000 support500000

#print axioms panelBound
end
end Signed
