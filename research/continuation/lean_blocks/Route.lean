import ScalarBridge
import Credits
namespace Signed
open RimInput MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 1200000

def unit (d : ℕ) := (1/10^28 : ℝ) * mu^d
theorem unitPos (d : ℕ) : 0 < unit d := by
  unfold unit mu
  positivity

/-- The exact two-dimensional section integral of the actual open set,
in units of the previous dimension. -/
def measured (j : ℕ) := (∫ w in (0:ℝ)..4, ∫ a in (0:ℝ)..4,
  volume.real (fiber (fiber (massRegion concrete (j+2)) (ang w)) (ang a))) / (16*unit (j+1))

theorem measured_eq (j : ℕ) :
    measured j = volume.real (massRegion concrete (j+2)) / unit (j+1) := by
  have h := two_slice (massRegion concrete (j+2)) isOpen_interior.measurableSet 0 0
  rw [zero_add] at h
  unfold measured
  rw [← h]
  have u := unitPos (j+1)
  field_simp

/-- Quantified remaining volume comparison. The ordinary functions are
in units before the factor 1/16. The credits and removal costs are already
divided by the corresponding circle factors. -/
structure VolumeComparison (j : ℕ) where
  l : ℕ → ℝ → ℝ
  r : ℕ → ℝ → ℝ
  h : ℕ → ℝ → ℝ
  left : PanelBound l Scalar.left 61430 500
  right : PanelBound r Scalar.right 8430 500
  high : PanelBound h Scalar.high 8430 2000
  extra : ℝ
  signedH : ℝ
  signedL : ℝ
  lossR : ℝ
  lossH : ℝ
  omitted : ℝ
  cells : 663671 ≤ extra
  negativeH : (Scalar.signedHigh:ℝ) ≤ signedH
  negativeL : (Scalar.signedLow:ℝ) ≤ signedL
  rightBound : lossR ≤ 119848
  gateBound : lossH ≤ 16795
  gaps : omitted ≤ 13
  inclusion : ordinaryArea l r h + extra + signedH + 7*signedL - lossR - lossH - omitted ≤ measured j

theorem comparison_mass {j : ℕ} (h : VolumeComparison j) :
    scale*mu^(j+2) ≤ volume.real (massRegion concrete (j+2)) := by
  have m := whole_ordinary h.left h.right h.high
  rw [Scalar.computed] at m
  have sh := h.negativeH
  have sl := h.negativeL
  rw [Scalar.highTotal] at sh
  rw [Scalar.lowTotal] at sl
  push_cast at sh sl m
  have p : 802533767*mu ≤ measured j := by
    unfold mu
    linarith only [m,sh,sl,h.inclusion,h.cells,h.rightBound,h.gateBound,h.gaps]
  rw [measured_eq,le_div_iff₀ (unitPos _)] at p
  refine le_trans (le_of_eq ?_) p
  unfold scale unit
  rw [pow_succ mu (j+1)]
  ring

theorem target_from_comparison
    (cert : ∀ j : ℕ, 40 ≤ j → Nonempty (VolumeComparison j))
    (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      (rate * m)^n ≤ A.card := by
  refine tail_target ?_ m hm
  intro d hd
  obtain ⟨j,rfl⟩ : ∃ j, d=j+2 := ⟨d-2,by omega⟩
  obtain ⟨c⟩ := cert j (by omega)
  exact comparison_mass c

#print axioms target_from_comparison
end
end Signed
