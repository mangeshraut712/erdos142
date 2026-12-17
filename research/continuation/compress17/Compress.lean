import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
namespace Compress
theorem case11 (z : ℤ) (h : -8*2 < 7*(1*z) ∧ 7*(1*z) < 8*2) :
    ∃ i j : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ 1*z + (1)*i + (-1)*j = 0 := by
  have lo : -2 ≤ z := by omega
  have hi : z ≤ 2 := by omega
  interval_cases z
  · exact ⟨1, -1, by decide⟩
  · exact ⟨0, -1, by decide⟩
  · exact ⟨-1, -1, by decide⟩
  · exact ⟨-1, 0, by decide⟩
  · exact ⟨-1, 1, by decide⟩
#print axioms case11
theorem case12 (z : ℤ) (h : -8*3 < 7*(1*z) ∧ 7*(1*z) < 8*3) :
    ∃ i j : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ 1*z + (1)*i + (-2)*j = 0 := by
  have lo : -3 ≤ z := by omega
  have hi : z ≤ 3 := by omega
  interval_cases z
  · exact ⟨1, -1, by decide⟩
  · exact ⟨0, -1, by decide⟩
  · exact ⟨-1, -1, by decide⟩
  · exact ⟨0, 0, by decide⟩
  · exact ⟨-1, 0, by decide⟩
  · exact ⟨0, 1, by decide⟩
  · exact ⟨-1, 1, by decide⟩
#print axioms case12
theorem case21 (z : ℤ) (h : -8*3 < 7*(1*z) ∧ 7*(1*z) < 8*3) :
    ∃ i j : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ 1*z + (2)*i + (-1)*j = 0 := by
  have lo : -3 ≤ z := by omega
  have hi : z ≤ 3 := by omega
  interval_cases z
  · exact ⟨1, -1, by decide⟩
  · exact ⟨1, 0, by decide⟩
  · exact ⟨0, -1, by decide⟩
  · exact ⟨0, 0, by decide⟩
  · exact ⟨-1, -1, by decide⟩
  · exact ⟨-1, 0, by decide⟩
  · exact ⟨-1, 1, by decide⟩
#print axioms case21
theorem case22 (z : ℤ) (h : -8*4 < 7*(2*z) ∧ 7*(2*z) < 8*4) :
    ∃ i j : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ 2*z + (2)*i + (-2)*j = 0 := by
  have lo : -2 ≤ z := by omega
  have hi : z ≤ 2 := by omega
  interval_cases z
  · exact ⟨1, -1, by decide⟩
  · exact ⟨0, -1, by decide⟩
  · exact ⟨-1, -1, by decide⟩
  · exact ⟨-1, 0, by decide⟩
  · exact ⟨-1, 1, by decide⟩
#print axioms case22
theorem case111 (z : ℤ) (h : -8*4 < 7*(1*z) ∧ 7*(1*z) < 8*4) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (1)*i + (-2)*j + (1)*k = 0 := by
  have lo : -4 ≤ z := by omega
  have hi : z ≤ 4 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case111
theorem case112 (z : ℤ) (h : -8*5 < 7*(1*z) ∧ 7*(1*z) < 8*5) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (1)*i + (-2)*j + (2)*k = 0 := by
  have lo : -5 ≤ z := by omega
  have hi : z ≤ 5 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨0, -1, 0, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨0, -1, -1, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨0, 0, -1, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨0, 1, -1, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case112
theorem case121 (z : ℤ) (h : -8*6 < 7*(1*z) ∧ 7*(1*z) < 8*6) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (1)*i + (-4)*j + (1)*k = 0 := by
  have lo : -6 ≤ z := by omega
  have hi : z ≤ 6 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨0, 0, 1, by decide⟩
  · exact ⟨-1, 0, 1, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨0, 1, 1, by decide⟩
  · exact ⟨-1, 1, 1, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case121
theorem case122 (z : ℤ) (h : -8*7 < 7*(1*z) ∧ 7*(1*z) < 8*7) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (1)*i + (-4)*j + (2)*k = 0 := by
  have lo : -7 ≤ z := by omega
  have hi : z ≤ 7 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨0, -1, 0, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨0, -1, -1, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨0, 0, 0, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨0, 0, -1, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨0, 1, 0, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨0, 1, -1, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case122
theorem case211 (z : ℤ) (h : -8*5 < 7*(1*z) ∧ 7*(1*z) < 8*5) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (2)*i + (-2)*j + (1)*k = 0 := by
  have lo : -5 ≤ z := by omega
  have hi : z ≤ 5 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨1, -1, 0, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨0, -1, 0, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case211
theorem case212 (z : ℤ) (h : -8*6 < 7*(2*z) ∧ 7*(2*z) < 8*6) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 2*z + (2)*i + (-2)*j + (2)*k = 0 := by
  have lo : -3 ≤ z := by omega
  have hi : z ≤ 3 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case212
theorem case221 (z : ℤ) (h : -8*7 < 7*(1*z) ∧ 7*(1*z) < 8*7) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 1*z + (2)*i + (-4)*j + (1)*k = 0 := by
  have lo : -7 ≤ z := by omega
  have hi : z ≤ 7 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨1, -1, 0, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨0, -1, 0, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨0, 0, 0, by decide⟩
  · exact ⟨-1, 0, 1, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨0, 1, 0, by decide⟩
  · exact ⟨-1, 1, 1, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case221
theorem case222 (z : ℤ) (h : -8*8 < 7*(2*z) ∧ 7*(2*z) < 8*8) :
    ∃ i j k : ℤ, -1 ≤ i ∧ i ≤ 1 ∧ -1 ≤ j ∧ j ≤ 1 ∧ -1 ≤ k ∧ k ≤ 1 ∧ 2*z + (2)*i + (-4)*j + (2)*k = 0 := by
  have lo : -4 ≤ z := by omega
  have hi : z ≤ 4 := by omega
  interval_cases z
  · exact ⟨1, -1, 1, by decide⟩
  · exact ⟨0, -1, 1, by decide⟩
  · exact ⟨-1, -1, 1, by decide⟩
  · exact ⟨-1, -1, 0, by decide⟩
  · exact ⟨-1, -1, -1, by decide⟩
  · exact ⟨-1, 0, 0, by decide⟩
  · exact ⟨-1, 0, -1, by decide⟩
  · exact ⟨-1, 1, 0, by decide⟩
  · exact ⟨-1, 1, -1, by decide⟩
#print axioms case222
end Compress
