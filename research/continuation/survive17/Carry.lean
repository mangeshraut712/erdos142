import Mathlib.Tactic.Linarith
namespace Carry

theorem low_range (p R b l : ℤ) (pl : p=2*l+1) (_nonneg : 0 ≤ l)
    (_lo : 3*p ≤ R) (hi : 2*R ≤ 7*p)
    (left : p+l < b) (right : 2*b ≤ R) :
    -l ≤ b-2*p ∧ b-2*p ≤ l ∧ -l ≤ b-R+2*p ∧ b-R+2*p ≤ l := by omega

theorem ternary (l q r : ℤ) (_hl : 0 ≤ l) (hr : 0 ≤ r ∧ r < 3)
    (lo : -(3*l+1)-1 ≤ 3*q+r) (hi : 3*q+r ≤ 3*l+1) :
    -l-1 ≤ q ∧ q ≤ l ∧
    (r=0 → -l ≤ q ∧ q ≤ l) ∧ (r=2 → -l ≤ q+1 ∧ q+1 ≤ l) ∧
    ((-l ≤ q ∧ q ≤ l) ∨ (-l ≤ q+1 ∧ q+1 ≤ l)) := by omega

theorem high (L u h : ℤ) (_hl : 4 ≤ L)
    (hu : 0 ≤ u ∧ u ≤ 5*L+2) (hh : -L-4 ≤ 2*h ∧ 2*h ≤ L+4) :
    -(5*L+2) ≤ u-h ∧ u-h ≤ 2*(5*L+2) := by omega

theorem count (A s : ℤ) (inc : 10*(3*s) ≤ 2*A) : 15*s ≤ A := by omega
end Carry
#print axioms Carry.low_range
#print axioms Carry.ternary
#print axioms Carry.high
#print axioms Carry.count
