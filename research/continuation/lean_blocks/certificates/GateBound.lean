import ZPhysical
import GateVolume
namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths Step Error
noncomputable section
set_option maxHeartbeats 2200000
set_option maxRecDepth 15000

def gateStart (b v : ℝ) :=
  if b < -1/2 then max (-41/100) (V v-1) else gate b v

def correction (b v : ℝ) :=
  if b < -1/2 then signedWin (cut v 0) (V v)
  else -(bandValue v (D0 v) (gate b v)/2)

theorem gateWindow {b v : ℝ} (hv : 0 < v ∧ v < 1) (u : U b < v) :
    -41/100 ≤ gateStart b v ∧ V v-1 ≤ gateStart b v ∧ gateStart b v ≤ V v ∧
      (b < -1/2 ∨ gate b v ≤ gateStart b v) := by
  have p : 564/1000 ≤ V v := by unfold V; linarith [hv.1]
  unfold gateStart
  split
  · next h =>
    exact ⟨le_max_left _ _,le_max_right _ _,max_le (by linarith) (by linarith),Or.inl h⟩
  · have l : 0 ≤ D0 v := le_max_left _ _
    have r : V v-1 ≤ D0 v := le_max_right _ _
    have m : D0 v ≤ V v-55/1000 := max_le (by linarith) (by linarith)
    have e : D0 v ≤ gate b v := le_add_of_nonneg_right (le_max_left _ _)
    have g : max 0 (55/1000-65/100*D0 v-28/100*(v-U b)) ≤ 55/1000 :=
      max_le (by norm_num) (by linarith)
    exact ⟨by linarith,r.trans e,by unfold gate; linarith only [m,g],Or.inr le_rfl⟩

theorem gateIdentity {v : ℝ} (hv : 0 < v ∧ v < 1) (b : ℝ) :
    bandValue v (gateStart b v) (V v)/2 = zWin v (V v) + correction b v := by
  unfold gateStart correction zWin
  split
  · rcases le_total (V v) 1 with h|h
    · have g := splitProxy ⟨hv.1.le,hv.2.le⟩ (V v)
      simp only [proxy,positiveProxy,ite_eq_left (by linarith : V v ≤ 1886/1000)] at g
      linarith only [g]
    · rw [max_eq_right (by linarith : -41/100 ≤ V v-1),max_eq_right (sub_nonneg.mpr h)]
      simp [signedWin,startY,max_eq_left (sub_nonpos.mpr h)]
  · change _ = bandValue v (D0 v) (V v)/2 + _
    linarith only [bandAdd hv (D0 v) (gate b v) (V v)]

theorem gateBound {C : Chart} {n : ℕ} {b v : ℝ} (hb : -1 < b ∧ b < 1)
    (hv : 0 < v ∧ v < 1) (u : U b < v)
    (p : SectionLower C n Scalar.Gval v) (q : LowX C (n+4)) (r : volumeOK C (n+4)) :
    unit (n+5)*(zWin v (V v)+correction b v) ≤ upperAt C (n+5) b v := by
  obtain ⟨t,l,h,g⟩ := gateWindow hv u
  have a := gateVolume C (n+4) (by omega) hb hv u t l h g
  have e : entrance C (n+4) .terminal = entrance C (n+4) .plain := by
    ext x
    simp [entrance]
  have f : incoming C (n+4) .terminal = incoming C (n+4) .plain := by
    unfold incoming
    rw [e]
  rw [f] at a
  rw [← gateIdentity hv b,← mul_div_assoc]
  exact (div_le_div_of_nonneg_right (integrateFeed p q r hv h) (by norm_num : (0:ℝ) ≤ 2)).trans a

theorem gateProfile {C : Chart} {n : ℕ} (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    {b : ℝ} (hb : -1 < b ∧ b < 1)
    {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    (hv : 0 < paramA k t ∧ paramA k t < 1) (u : U b < paramA k t) :
    unit (n+5)*(mu * line (Scalar.Z k) (Scalar.Z (k+1)) t + 482 + correction b (paramA k t))
      ≤ upperAt C (n+5) b (paramA k t) := by
  have low (d : ℕ) (hd : d ≤ n+4) : LowX C d :=
    lowPropagation d fun j l r => p j l (by omega)
  have h : Earlier C n := ⟨hn,low n (by omega),low (n+3) (by omega),
    p n (by omega) (by omega),p (n+1) (by omega) (by omega)⟩
  refine le_trans ?_ (gateBound hb hv u (pInput h ⟨by linarith [hv.1],hv.2⟩)
    (low _ le_rfl) (p _ (by omega) le_rfl))
  apply mul_le_mul_of_nonneg_left _ (unitPos _).le
  linarith only [zCompare hk ht]

#check gateProfile
#print axioms gateProfile
end
end Signed.Flow
