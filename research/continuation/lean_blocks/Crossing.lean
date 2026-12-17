import ProfileBridge
namespace Signed.Profiles
open Set Signed.Error
noncomputable section
set_option maxHeartbeats 1000000

/-- The low X cut, in millionths. -/
def cutReal (i k : ℕ) (s t : ℝ) :=
  610000+1500*((k:ℝ)+t)-1000*((i:ℝ)+s)

theorem price {i k : ℕ} (hi : i ≤ 200) (hk : k ≤ 1000)
    (l : 997500 ≤ cutReal i k 0 0) (r : cutReal i k 0 0 ≤ 1002500) :
    payment i k = 115000 := by
  unfold cutReal at l r
  have ll : (997500:ℝ)+1000*i ≤ 610000+1500*k := by linarith only [l]
  have rr : (610000:ℝ)+1500*k ≤ 1002500+1000*i := by linarith only [r]
  have a : 997500+1000*i ≤ 610000+1500*k := by exact_mod_cast ll
  have b : 610000+1500*k ≤ 1002500+1000*i := by exact_mod_cast rr
  unfold payment
  apply ite_eq_left
  simp only [cutPlus,ite_eq_right (show i ≠ 201 by omega),param,ite_eq_left hk]
  omega

theorem crossingPrice {i k : ℕ} {s t : ℝ}
    (hi : i < 200) (hk : k < 1000)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (hit : cutReal i k s t = 1000000) (u v : ℝ) :
    interp payment i (i+1) k u v = 115000 := by
  have p : ∀ a b : ℕ, i ≤ a → a ≤ i+1 → k ≤ b → b ≤ k+1 → payment a b = 115000 := by
    intro a b al ar bl br
    have la : (i:ℝ) ≤ a := by exact_mod_cast al
    have ra : (a:ℝ) ≤ i+1 := by exact_mod_cast ar
    have lb : (k:ℝ) ≤ b := by exact_mod_cast bl
    have rb : (b:ℝ) ≤ k+1 := by exact_mod_cast br
    apply price (by omega) (by omega) <;>
      unfold cutReal at hit ⊢ <;> linarith only [hit,la,ra,lb,rb,hs.1,hs.2,ht.1,ht.2]
  unfold interp line
  rw [p i k (by omega) (by omega) (by omega) (by omega),
    p i (k+1) (by omega) (by omega) (by omega) (by omega),
    p (i+1) k (by omega) (by omega) (by omega) (by omega),
    p (i+1) (k+1) (by omega) (by omega) (by omega) (by omega)]
  ring

theorem onCrossing {i k : ℕ} {s t x y J K : ℝ}
    (hi : i < 200) (hk : k < 1000)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (hit : cutReal i k s t = 1000000)
    (jx : J ≤ 180000000/1000) (jy : K ≤ 180000000*15/10000) :
    (J+K)/4 ≤ interp payment i (i+1) k x y := by
  rw [crossingPrice hi hk hs ht hit]
  linarith

theorem freeLower : mu*(freeFloor:ℝ) ≤ 802533767 ∧
    802533767 < mu*(freeFloor+1:ℝ) ∧ 4*mu^3 > 710/1000 := by
  norm_num [mu,freeFloor]

#print axioms onCrossing
#print axioms freeLower
end
end Signed.Profiles
