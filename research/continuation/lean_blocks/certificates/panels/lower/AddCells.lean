import CellMoney
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
open scoped Classical
noncomputable section
set_option maxHeartbeats 1700000
set_option maxRecDepth 7000

def Free (k : Bit) (f : ℝ → ℝ → ℝ) : Prop :=
  ∀ y x : ℝ, 0 < y → y < 1/2 → 0 < x → x < 1/2 →
    (k = (1,1,0) ∨ (k.1 = 1 ∧ k.2.1 = 0 ∧ ¬ ordinary y x)) → f y x = 0

structure Base (n : ℕ) (k : Bit) (f : ℝ → ℝ → ℝ) : Prop extends Fits n k f where
  full : ∀ y : ℝ, IntervalIntegrable (f y) volume 0 2
  separate : Free k f

variable {k : Bit} {n : ℕ} {f : ℝ → ℝ → ℝ}
def augment (k : Bit) (f : ℝ → ℝ → ℝ) (y x : ℝ) := f y x + bonus k y x

theorem bonusSplit (hk : k ∈ Assembly.bits) (p : priorMass n)
    (h : Free k f) (y x : ℝ) :
    bonus k y x = 0 ∨ (x < 1/2 ∧ f y x = 0 ∧
      unit (n+5)*bonus k y x ≤ ∫ s in (0:ℝ)..2, depth (n+4) k y x s) := by
  by_cases r0 : ∃ r < 5000, y ∈ tile r
  · obtain ⟨r,hr,v⟩ := r0
    rw [bonusAt k hr v]
    by_cases a0 : ∃ a < 5000, x ∈ tile a
    · obtain ⟨a,ha,w⟩ := a0
      rw [tiledAt ha w]
      by_cases c : ∃ i, Valid a r i k
      · obtain ⟨i,hi⟩ := c
        have l := tileUpper v hr
        have u := tileUpper w ha
        norm_num at l u
        exact Or.inr ⟨by linarith,h _ _ (tilePos v) (by linarith) (tilePos w) (by linarith)
          (validSeparate hi v w),cellPaid hk p v w⟩
      · left
        apply Finset.sum_eq_zero
        intro i _
        exact ite_eq_right (fun t => c ⟨i,t⟩)
    · exact Or.inl (tiledElse _ a0)
  · rw [bonusElse k r0]
    exact Or.inl rfl

theorem cashEq (k : Bit) (h : ∀ y : ℝ, IntervalIntegrable (f y) volume 0 2) :
    (fun y => ∫ x in (0:ℝ)..2, augment k f y x) =
      (fun y => (∫ x in (0:ℝ)..2, f y x) + ∫ x in (0:ℝ)..2, bonus k y x) := by
  funext y
  exact intervalIntegral.integral_add (h y) (bonusInt k y)

theorem augmentFits (hk : k ∈ Assembly.bits) (p : priorMass n)
    (h : Base n k f) : Fits n k (augment k f) := by
  refine ⟨fun y _ _ => (h.full y).add (bonusInt k y),?_,?_,?_⟩
  · rw [cashEq k h.full]
    exact h.outside.add (bonusCash k).1
  · intro y hy ny x hx
    unfold augment
    rcases bonusSplit hk p h.separate y x with z|⟨_,b,c⟩
    · rw [z,add_zero]
      exact h.lower y hy ny x hx
    · rw [b,zero_add]
      exact c
  · intro y hy ny x hx
    unfold augment
    rcases bonusSplit hk p h.separate y x with z|⟨l,_,_⟩
    · rw [z,add_zero]
      exact h.upper y hy ny x hx
    · linarith [hx.1]

theorem augmentCash (h : Base n k f) :
    projected (augment k f) = projected f + (total k:ℝ)/(4000*10^12) := by
  rw [← (bonusCash k).2]
  unfold projected
  rw [cashEq k h.full,intervalIntegral.integral_add h.outside (bonusCash k).1]

def raw := ∑ k ∈ Assembly.bits, total k
def deposit := (raw:ℝ)/(4000*10^12*64*mu)
def baseline (g : Bit → ℝ → ℝ → ℝ) := (∑ k ∈ Assembly.bits, projected (g k))/(64*mu)

theorem withCells (hn : 4 ≤ n) (p : priorMass n) {g : Bit → ℝ → ℝ → ℝ}
    (h : ∀ k ∈ Assembly.bits, Base n k (g k)) :
    7*(Scalar.signedLow:ℝ) + baseline g + deposit ≤ Assembly.lowMass (n+5) := by
  have e := seven hn p (g:=fun k => augment k (g k)) (fun k hk => augmentFits hk p (h k hk))
  have eq := Finset.sum_congr (s₁:=Assembly.bits) rfl (fun k hk => augmentCash (h k hk))
  rw [eq,Finset.sum_add_distrib,← Finset.sum_div,← Nat.cast_sum,add_div] at e
  unfold baseline deposit raw
  rw [add_assoc,show (4000*10^12*64*mu:ℝ) = (4000*10^12)*(64*mu) by ring,div_mul_eq_div_div _ (4000*10^12) (64*mu)]
  exact e

#print axioms augmentFits
#print axioms withCells
end
end Signed.Lower
