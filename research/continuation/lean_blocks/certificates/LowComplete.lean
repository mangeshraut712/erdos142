import Pieces
namespace Signed.Flow
open Set Step AllLengths MeasureTheory Filter
noncomputable section
set_option maxHeartbeats 2100000
set_option maxRecDepth 15000

theorem nearSupport {a b : ℝ} {i : ℕ} (hi : i < 200) (e : b-a=1/1000)
    {x : ℝ} (hx : x ∈ region) : |D b i x-D a i x| ≤ 65000 := by
  have y (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) : |dens b i u-dens a i u| ≤ 130000 := by
    have h := yParam hi hu (weight a i) (weight b i)
    rw [show weight b i-weight a i = 1/10 by unfold weight; linarith only [e],
      abs_of_pos (by norm_num : (0:ℝ) < 1/10)] at h
    unfold dens
    linarith only [h]
  have low : 41/100 ≤ x := hx.1
  unfold D stitch
  split
  · next u =>
    split
    · next v =>
      split
      · next w =>
        have q := abs_le.mp (y x ⟨by linarith,w.le⟩)
        unfold dA
        rw [abs_le]
        constructor <;> linarith only [q.1,q.2]
      · next w =>
        have q := abs_le.mp (y (x-1) ⟨by linarith,by linarith⟩)
        unfold dB
        rw [abs_le]
        constructor <;> linarith only [q.1,q.2]
    · next v =>
      have q := abs_le.mp (y (x-1) ⟨by linarith,by linarith⟩)
      unfold dC dB
      rw [abs_le]
      constructor <;> linarith only [q.1,q.2]
  · norm_num

theorem supportEstimate : SupportEstimate := by
  intro k hk w hw
  let i := 100+k/10
  have lo : 100 ≤ i := by unfold i; omega
  have hi : i < 200 := by unfold i; omega
  have r (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : InRow (paramA k t) i :=
    ⟨paramOK hk ht,lo,hi,paramCell k ht⟩
  refine ⟨D (paramA k 0) i w,D (paramA k 1) i w,?_,?_,?_⟩
  · exact globalSupport (r 0 (by simp)) w hw
  · exact globalSupport (r 1 (by simp)) w hw
  · exact nearSupport hi (by unfold paramA; ring) hw

theorem regularEstimate : RegularEstimate := regularOfSupport supportEstimate
theorem lowComparison : LowComparison := fromRegular regularEstimate

theorem lowPropagation {C : Chart} (d : ℕ)
    (h : ∀ k, 1 ≤ k → k < d → volumeOK C k) : LowX C d :=
  lowThrough lowComparison d h

theorem initialLow (C : Chart) (d : ℕ) (hd : d ≤ 78) : LowX C d :=
  lowPropagation d fun k l u => massStart C k l (by omega)

theorem sectionThrough (C : Chart) (n : ℕ) (hn : 4 ≤ n) (hu : n ≤ 75)
    {v : ℝ} (hv : -1 < v ∧ v < 1) : SectionLower C n Scalar.Gval v :=
  pInput ⟨hn,initialLow C n (by omega),initialLow C (n+3) (by omega),
    massStart C n (by omega) (by omega),massStart C (n+1) (by omega) (by omega)⟩ hv

theorem blockFromTerminal (step : TerminalStep) : Signed.Remaining :=
  allMass lowComparison step blockDim (by decide)

theorem rateFromTerminal (step : TerminalStep) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  Signed.conditional (blockFromTerminal step) m hm

#check lowComparison
#check rateFromTerminal
#print axioms supportEstimate
#print axioms regularEstimate
#print axioms lowComparison
#print axioms lowPropagation
#print axioms initialLow
#print axioms sectionThrough
#print axioms blockFromTerminal
#print axioms rateFromTerminal
end
end Signed.Flow
