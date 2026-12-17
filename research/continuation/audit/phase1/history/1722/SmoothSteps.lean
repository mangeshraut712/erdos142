import Mathlib.Basic.Real.Basic
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Finite arithmetic implications in SMOOTH_STEPS.tex. The analytic results
of CB and SG, the density argument, and asymptotics remain written proofs.
-/
namespace SmoothSteps

theorem nearest (k m b c : ℤ) (u ε η : ℝ)
    (hc : IsCoprime k m) (hk : 1 ≤ (k:ℝ)) (hm : 0 ≤ (m:ℝ))
    (hε : |(k:ℝ)*u - b| ≤ ε) (hη : |(m:ℝ)*u - c| ≤ η)
    (h : m*ε+k*η < 1) :
    ∃ d : ℤ, |u-d| ≤ ε := by
  have hk0 : 0 ≤ (k:ℝ) := by linarith only [hk]
  obtain ⟨hl,hu⟩ := abs_le.mp hε
  obtain ⟨hl',hu'⟩ := abs_le.mp hη
  have ha := mul_le_mul_of_nonneg_left hl hm
  have hb := mul_le_mul_of_nonneg_left hu hm
  have ha' := mul_le_mul_of_nonneg_left hl' hk0
  have hb' := mul_le_mul_of_nonneg_left hu' hk0
  have hlr : (-1:ℝ) < ↑(m*b-k*c) := by
    push_cast
    linarith only [hb,ha',h]
  have hur : (↑(m*b-k*c) : ℝ) < 1 := by
    push_cast
    linarith only [ha,hb',h]
  have hli : (-1:ℤ) < m*b-k*c := by exact_mod_cast hlr
  have hui : m*b-k*c < (1:ℤ) := by exact_mod_cast hur
  have he : m*b = k*c := by omega
  have hd : k ∣ b := hc.dvd_of_dvd_mul_left ⟨c,he⟩
  obtain ⟨d,hd⟩ := hd
  refine ⟨d,?_⟩
  rw [hd, Int.cast_mul, ← mul_sub, abs_mul, abs_of_nonneg hk0] at hε
  exact (le_mul_of_one_le_left (abs_nonneg _) hk).trans hε

theorem digit_bound {α β : Type*} [Fintype α]
    (a k : ℕ) (digit : α → ℕ → β) (code : α → Fin k → Fin a)
    (hfull : ∀ x y, (∀ j < k, digit x j = digit y j) → x = y)
    (hstep : ∀ x y (j : Fin k), (∀ r < j.val, digit x r = digit y r) →
      code x j = code y j → digit x j.val = digit y j.val) :
    Fintype.card α ≤ a^k := by
  have hinj : Function.Injective code := by
    intro x y he
    apply hfull
    intro j
    induction j using Nat.strong_induction_on with
    | h j ih =>
      intro hj
      exact hstep x y ⟨j,hj⟩ (fun r hr => ih r hr (lt_trans hr hj))
        (congrFun he _)
  simpa only [Fintype.card_fun, Fintype.card_fin] using Fintype.card_le_of_injective _ hinj

theorem inject_sums {α β γ δ : Type*} [Fintype α] [Fintype β] [Fintype γ]
    (f : α → β → γ) (r : β → δ) (hr : Function.Injective r)
    (h : ∀ a b a' b', f a b = f a' b' → r b = r b')
    (hs : ∀ a b a', f a b = f a' b → a = a') :
    Fintype.card α * Fintype.card β ≤ Fintype.card γ := by
  let g : α × β → γ := fun x => f x.1 x.2
  have hinj : Function.Injective g := by
    rintro ⟨a,b⟩ ⟨a',b'⟩ he
    change f a b = f a' b' at he
    have hb := hr (h _ _ _ _ he)
    subst b'
    have ha := hs _ _ _ he
    subst a'
    rfl
  simpa using Fintype.card_le_of_injective _ hinj

theorem integer_fiber (M x y u v q : ℤ)
    (hm : 4*q < M) (hx : -q < x-y) (hy : x-y < q)
    (hu : -2*q < u-v) (hv : u-v < 2*q)
    (he : M ∣ (x-y)-(u-v)) : x-y = u-v := by
  obtain ⟨d,hd⟩ := he
  have hp : 0 ≤ M := by omega
  rcases lt_trichotomy d 0 with hl|hz|hg
  · have hh : d ≤ -1 := by omega
    have h := mul_le_mul_of_nonneg_left hh hp
    linarith only [h,hx,hv,hm,hy,hd]
  · rw [hz,mul_zero] at hd
    exact sub_eq_zero.mp hd
  · have hh : 1 ≤ d := by omega
    have h := mul_le_mul_of_nonneg_left hh hp
    linarith only [h,hy,hu,hm,hx,hd]

theorem bin_gap (P Q k a r m : ℝ)
    (hp : 100 ≤ P) (hq : Q = 100*P^3) (hk : k*a ≤ 1/8)
    (ha : 1 ≤ P*a) (hr : 0 ≤ r) (hm : Q*r*m ≤ 1) :
    m*(3*P*r)+k*a < 1 ∧ 3*P*r ≤ a*Q*r := by
  have hp1 : 1 ≤ P := by linarith only [hp]
  have h1 : 1 ≤ P^2 := one_le_pow₀ hp1
  have hp0 : 0 ≤ P := by linarith only [hp]
  constructor
  · have he : (3*P*r*m)*P^2 ≤ 3/100 := by
      rw [hq] at hm
      linarith only [hm]
    by_cases hn : 0 ≤ 3*P*r*m
    · have h := le_mul_of_one_le_right hn h1
      linarith only [he,h,hk]
    · linarith only [hn,hk]
  · have hh := mul_le_mul_of_nonneg_right ha (sq_nonneg P)
    have hh' := le_mul_of_one_le_right hp0 hp1
    apply mul_le_mul_of_nonneg_right _ hr
    rw [hq]
    linarith only [hh,hh',hp]

theorem affine (u x h : ℤ) :
    (x + u*h) - x = u*h ∧ x + (x + u*(2*h)) = 2*(x + u*h) := by
  constructor <;> ring

theorem outer_slack :
    (206:ℚ)/10^9 < 1/10 ∧ (200:ℚ)/10^9 < 1/3 ∧
    (50:ℚ)/10^9 < 1/8 ∧ (28:ℚ)/10^9 < 1/10^4 := by
  norm_num

end SmoothSteps

#print axioms SmoothSteps.nearest
#print axioms SmoothSteps.digit_bound
#print axioms SmoothSteps.inject_sums
#print axioms SmoothSteps.integer_fiber
#print axioms SmoothSteps.bin_gap
#print axioms SmoothSteps.affine
#print axioms SmoothSteps.outer_slack
