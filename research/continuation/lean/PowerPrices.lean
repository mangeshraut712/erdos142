import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Certification of the five bounds in the unequal moment comparison,
and the maximum principle, including the larger index. -/
namespace PowerPrices

set_option maxRecDepth 10000
set_option maxHeartbeats 1000000
def Price (a r : ℕ) : Prop := 10^7452 ≤ a^1000 * r^613

theorem checks :
    Price 169234 4239 ∧ Price 133798 6219 ∧ Price 102936 9539 ∧
    Price 97026 10505 ∧ Price 157444 4769 := by
  unfold Price
  exact ⟨by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel⟩

theorem fractions (m a b c d : ℕ) (hm : 100000 ≤ m)
    (ha : 250*a ≤ 106*m) (ha' : 106*m < 250*(a+2))
    (hb : 500*b ≤ 311*m) (hb' : 311*m < 500*(b+2))
    (hc : a+b+c = 2*m) (hd : 2*(b+c) < 3*(d+1)) :
    4239*m ≤ 10000*a ∧ 6219*m ≤ 10000*b ∧ 9539*m ≤ 10000*c ∧
    10505*m ≤ 10000*d ∧ 4769*m ≤ 5000*c := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem compensation {z t u w v h : ℝ}
    (hz : 0 ≤ z)
    (ht : 10^5*t ≤ 169234*z) (hu : 10^5*u ≤ 133798*z)
    (hw : 10^5*w ≤ 102936*z) (hv : 10^5*v ≤ 97026*z)
    (hh : 10^5*h ≤ 157444*z) :
    t + u + 2*w + 3*v + h/10000 ≤ 8*z := by
  linarith

theorem principle (x y : ℕ → ℝ) (R : ℝ)
    (bound : ∀ n, x n - y n ≤ R)
    (eqn : ∀ n, x n ≤ y n ∨ ∃ a b c d e : ℕ,
      8*(x n - y n) ≤ x a - y a + (x b - y b) + 2*(x c - y c) +
        3*(x d - y d) + (x e - y e)/10000) :
    ∀ n, x n ≤ y n := by
  let S := Set.range (fun n => max (x n - y n) 0)
  have bdd : BddAbove S := by
    refine ⟨max R 0, ?_⟩
    rintro _ ⟨n, rfl⟩
    exact max_le_max (bound n) le_rfl
  have hi (n : ℕ) : max (x n - y n) 0 ≤ sSup S :=
    le_csSup bdd (Set.mem_range_self n)
  have nn : 0 ≤ sSup S := (le_max_right ..).trans (hi 0)
  have h (n : ℕ) : x n - y n ≤ sSup S := (le_max_left ..).trans (hi n)
  have lo : sSup S ≤ 7.0001 / 8 * sSup S := by
    apply csSup_le (Set.range_nonempty _)
    rintro _ ⟨n, rfl⟩
    apply max_le
    · rcases eqn n with h' | ⟨a,b,c,d,e,h'⟩
      · linarith
      · linarith [h a, h b, h c, h d, h e]
    · linarith
  intro n
  linarith [h n]

#print axioms checks
#print axioms fractions
#print axioms compensation
#print axioms principle
end PowerPrices
