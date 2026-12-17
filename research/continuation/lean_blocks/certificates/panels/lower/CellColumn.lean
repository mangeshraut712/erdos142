import Tiling
import Admission
import Seven
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Error Major
open scoped Classical
noncomputable section
set_option maxHeartbeats 1900000
set_option maxRecDepth 7000

def credit (k : Bit) (r a i : ℕ) := if Valid a r i k then amountCell a i else 0
def density (k : Bit) (r a : ℕ) (x : ℝ) (i : ℕ) (s : ℝ) :=
  if Valid a r i k then value x s else 0
def entry (k : Bit) (r a i : ℕ) (x : ℝ) :=
  if Valid a r i k then value x (mid i)/10000 else 0
def cells (k : Bit) (r a : ℕ) (x : ℝ) := ∑ i ∈ Finset.range 5640, entry k r a i x

theorem valueIntS (x : ℝ) (i : ℕ) :
    IntervalIntegrable (value x) volume (lo i) (lo (i+1)) := by
  let j := ⌊100*(x+1)⌋₊
  let l := i/10
  let g (s : ℝ) := 10^9 * Major.blend tab j l (100*(x+1)-j) (1000*s-l)
  apply tileInt (h:=g)
  · unfold g Major.blend line
    fun_prop
  · intro s hs
    simp only [value,coordS hs]
    rfl

theorem valueIntA (a : ℕ) (s : ℝ) :
    IntervalIntegrable (fun x => value x s) volume (lo a) (lo (a+1)) := by
  let j := 100+a/100
  let l := ⌊1000*s⌋₊
  let g (x : ℝ) := 10^9 * Major.blend tab j l (100*(x+1)-j) (1000*s-l)
  apply tileInt (h:=g)
  · unfold g Major.blend line
    fun_prop
  · intro x hx
    simp only [value,coord hx]
    rfl

variable {k : Bit} {r a n : ℕ} {y x : ℝ}
theorem cellSum (k : Bit) (r a : ℕ) (x : ℝ) :
    IntervalIntegrable (tiled 5640 (density k r a x)) volume 0 2 ∧
    (∫ s in (0:ℝ)..2, tiled 5640 (density k r a x) s) = cells k r a x := by
  have h := tiledInt (f:=density k r a x) (by norm_num [lo] : lo 5640 ≤ 2) (by
    intro i _
    by_cases v : Valid a r i k
    · rw [show density k r a x i = value x by funext; simp [density,v]]
      exact valueIntS x i
    · simp only [show density k r a x i = fun _ => 0 by funext; simp [density,v]]
      exact intervalIntegrable_const)
  refine ⟨h.1,h.2.trans (Finset.sum_congr rfl ?_)⟩
  intro i _
  by_cases v : Valid a r i k <;> simp [density,entry,v,meanSigma]

theorem cellPaid (hk : k ∈ Assembly.bits) (p : priorMass n)
    (hr : y ∈ tile r) (ha : x ∈ tile a) :
    unit (n+5)*cells k r a x ≤ ∫ s in (0:ℝ)..2, depth (n+4) k y x s := by
  have px : LowX concrete (n+4) := lowPropagation _ (fun j l u => p j l (by omega))
  have b := cellSum k r a x
  rw [← b.2,← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num) (b.1.const_mul _) (depthInt _ _ _ _ _ _)
  intro s _
  by_cases c : ∃ i < 5640, s ∈ tile i
  · obtain ⟨i,hi,hs⟩ := c
    rw [tiledAt hi hs,density]
    split
    · rename_i v
      have t := tileUpper hs hi
      norm_num at t
      exact densityBound (by omega) px hk (pixelInterior v hr ha hs) ⟨tilePos hs,by linarith⟩
    · rw [mul_zero]
      exact measureReal_nonneg
  · rw [tiledElse _ c,mul_zero]
    exact measureReal_nonneg

#print axioms cellSum
#print axioms cellPaid
end
end Signed.Lower
