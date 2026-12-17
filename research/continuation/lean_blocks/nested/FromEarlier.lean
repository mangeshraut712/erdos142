import MeshProfile
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory Profiles Major Error
noncomputable section
set_option maxHeartbeats 1500000
variable {C : Chart} {n i j : ℕ} {v w a : ℝ}

theorem liftedX {i k : ℕ} {s t : ℝ} (h : LowX C n) (hi : i < 100) (hk : k < 1000)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (e : ((i:ℝ)+s)/100 = v) (f : ((k:ℝ)+t)/1000 = w)
    (hv : 0 < v ∧ v < 1) (hw : 0 < w ∧ w < 1) :
    unit (n+1)*10^9*Major.blend X i k s t ≤ amount n (tower C n).T v w := by
  have m := h (100+i) k (by omega) hk s hs t ht
  have eq : ((↑(100+i:ℕ):ℝ)+s)/100-1 = v := by push_cast; linarith
  dsimp only at m
  rw [eq,f] at m
  exact m (by linarith [hv.1]) hv.2 hw.1 hw.2

theorem meshLower (h : LowX C n) (hi : i < 2000) (hj : j < 2000)
    (hv : v ∈ cell i) (hw : w ∈ cell j) :
    pay (n+1) (NestedCheck.base i j) ≤ amount n (tower C n).T v w := by
  let s := 100*v - ↑(i/20:ℕ)
  let t := 1000*w - ↑(j/2:ℕ)
  have a := meshCoords hv 20 100 rfl
  have b := meshCoords hw 2 1000 rfl
  push_cast at a b
  have hs : s ∈ Icc (0:ℝ) 1 := ⟨le_trans (by positivity) a.1.le,a.2.le⟩
  have ht : t ∈ Icc (0:ℝ) 1 := ⟨le_trans (by positivity) b.1.le,b.2.le⟩
  have iq : i/20 < 100 := by omega
  have jq : j/2 < 1000 := by omega
  have e : ((↑(i/20:ℕ):ℝ)+s)/100=v := by unfold s; ring
  have f : ((↑(j/2:ℕ):ℝ)+t)/1000=w := by unfold t; ring
  have l := ordinaryOnCell iq jq hs ht
  rw [e,f] at l
  have g := (add_le_add (leftMinor hj (t:=t) b.1.le) (prodMinor hi hj hv hw)).trans l
  have u := unitPos (n+1)
  refine le_trans ?_ (liftedX h iq jq hs ht e f (below hi hv) (below hj hw))
  refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left g
    (show 0 ≤ unit (n+1)*10^9 by positivity))
  change unit (n+1)*1000*(↑(leftValue j + (1999-i)*(1999-j)/50:ℕ):ℝ) = _
  rw [Nat.cast_add]
  ring

theorem freeLower (h : scale * mu^n ≤ volume.real (massRegion C n)) :
    pay (n+1) 1420000 ≤ volume.real (massRegion C n) := by
  refine le_trans ?_ h
  unfold pay unit
  rw [pow_succ mu n]
  have d : (1/10^28:ℝ)*mu*1000*1420000 ≤ scale := by norm_num [mu,scale]
  have p := mul_le_mul_of_nonneg_right d (show 0 ≤ mu^n by unfold mu; positivity)
  push_cast
  linarith only [p]

theorem fromEarlier (h : LowX C n)
    (h₀ : scale * mu^n ≤ volume.real (massRegion C n))
    (h₁ : scale * mu^(n+1) ≤ volume.real (massRegion C (n+1))) :
    Inputs C n := ⟨fun _ _ hi hj _ hv _ hw => meshLower h hi hj hv hw,
      freeLower h₀,freeLower h₁⟩

theorem smallPositive (h : LowX C n)
    (h₀ : scale * mu^n ≤ volume.real (massRegion C n))
    (h₁ : scale * mu^(n+1) ≤ volume.real (massRegion C (n+1)))
    (hn : 4 ≤ n) (hi : i < 886) (hv : -1 < v) (hw : w < 0)
    (ha : a ∈ cell i) (ha' : a < cut v w) :
    pay (n+4) (formula i) ≤ restrictedT C (n+3) w a :=
  restrictedLower (fromEarlier h h₀ h₁) hn hi hv hw ha ha'

#print axioms smallPositive
end
end Signed.Step
