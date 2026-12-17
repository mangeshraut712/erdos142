import ZDensity
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error Step
noncomputable section
set_option maxHeartbeats 1900000

def zLeft (k : ℕ) := zSamples (Piece.idx k) + 1700000*k
def zRight (k : ℕ) := zSamples (Piece.idx k+1) + 1700000*((k:ℝ)+1)

theorem zRise (k : ℕ) (hk : k < 3000) : zLeft k ≤ zRight k := by
  have hi : Piece.idx k < 3001 := by unfold Piece.idx; split <;> omega
  have h := Scalar.everyRow _ hi
  simp only [Scalar.rowCheck,Bool.and_eq_true,decide_eq_true_eq] at h
  have hs : Piece.idx k ≠ 1000 := by unfold Piece.idx; split <;> omega
  have w := h.2
  rw [ite_eq_right hs,decide_eq_true_eq] at w
  have t : zSamples (Piece.idx k) ≤ zSamples (Piece.idx k+1)+1700000 := by
    unfold zSamples
    exact_mod_cast w.1
  unfold zLeft zRight
  linarith only [t]

theorem zJoin (k : ℕ) : zRight k ≤ zLeft (k+1) := by
  have e : zSamples (Piece.idx k + 1) ≤ zSamples (Piece.idx (k+1)) := by
    by_cases h : k = 999
    · subst k
      have p := Scalar.everyRow 1000 (by decide)
      simp only [Scalar.rowCheck,Bool.and_eq_true,decide_eq_true_eq,ite_true] at p
      change (Scalar.Z 1000:ℝ) ≤ Scalar.Z 1001
      exact_mod_cast p.2
    · rw [show Piece.idx k+1 = Piece.idx (k+1) by unfold Piece.idx; split_ifs <;> omega]
  unfold zRight zLeft
  push_cast
  exact add_le_add e le_rfl

theorem zChain {i k : ℕ} (hik : i < k) (hk : k < 3000) : zRight i ≤ zLeft k := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases h : i = k
    · exact h ▸ zJoin k
    · exact (ih (by omega) (by omega)).trans ((zRise k (by omega)).trans (zJoin k))

theorem zLine {v : ℝ} (h : 0 < v ∧ v < 3) :
    let k := ⌊1000*v⌋₊
    k < 3000 ∧ 1000*v-k ∈ Icc (0:ℝ) 1 ∧
      zDensity v+1700000000*v = line (zLeft k) (zRight k) (1000*v-k) := by
  intro k
  have l : (k:ℝ) ≤ 1000*v := Nat.floor_le (by linarith [h.1])
  have r : 1000*v < (k:ℝ)+1 := Nat.lt_floor_add_one _
  refine ⟨?_,⟨by linarith,by linarith⟩,?_⟩
  · exact_mod_cast (by linarith [h.2] : (k:ℝ) < 3000)
  · simp only [zDensity,ite_eq_left h,zLeft,zRight,line]
    unfold k
    ring

theorem zSlope {x y : ℝ} (e : x ≤ y) (hy : y < 3) :
    zDensity x+1700000000*x ≤ zDensity y+1700000000*y := by
  by_cases h : 0 < x
  · have hx := zLine ⟨h,e.trans_lt hy⟩
    have hy' := zLine ⟨h.trans_le e,hy⟩
    let i := ⌊1000*x⌋₊
    let k := ⌊1000*y⌋₊
    rw [hx.2.2,hy'.2.2]
    have le : i ≤ k := Nat.floor_mono (by linarith : 1000*x ≤ 1000*y)
    have a := zRise i hx.1
    have b := zRise k hy'.1
    change line (zLeft i) (zRight i) (1000*x-i) ≤ line (zLeft k) (zRight k) (1000*y-k)
    rcases le.eq_or_lt with g|g
    · rw [g]
      unfold line
      linarith only [mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr b)]
    · have d := line_mono hx.2.1 a (le_refl (zRight i))
      have f := line_mono hy'.2.1 (le_refl (zLeft k)) b
      refine d.trans (le_trans ?_ f)
      rw [show ∀ a t, line a a t = a by intros; unfold line; ring,
        show ∀ a t, line a a t = a by intros; unfold line; ring]
      exact zChain g hy'.1
  · have p : zDensity x = 0 := by simp [zDensity,h]
    linarith only [p,(zBound y).1,e]

def zTail (x : ℝ) := ∫ t in x..3, zDensity t

theorem zTailSupport {x y : ℝ} (hx : x < 3) (hy : y < 3) :
    zTail y ≤ zTail x - zDensity x*(y-x) + 850000000*(y-x)^2 := by
  unfold zTail
  rcases le_total x y with e|e
  · have p := intervalIntegral.integral_mono_on_of_le_Ioo e
      (tangentInt x (zDensity x) (-1700000000) x y) (zInt x y) (by
        intro t ht
        unfold tangent
        linarith only [zSlope ht.1.le (ht.2.trans hy)])
    rw [tangentArea] at p
    rw [← intervalIntegral.integral_add_adjacent_intervals (zInt x y) (zInt y 3)]
    linarith only [p]
  · have p := intervalIntegral.integral_mono_on_of_le_Ioo e (zInt y x)
      (tangentInt x (zDensity x) (-1700000000) y x) (by
        intro t ht
        unfold tangent
        linarith only [zSlope ht.2.le hx])
    rw [tangentArea] at p
    rw [← intervalIntegral.integral_add_adjacent_intervals (zInt y x) (zInt x 3)]
    linarith only [p]

#print axioms zSlope
#print axioms zTailSupport
end
end Signed.Flow
