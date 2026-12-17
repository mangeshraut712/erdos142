import Trapezoid
namespace Signed.Piece
open MeasureTheory Signed.Error
noncomputable section
set_option maxHeartbeats 1200000

/-- Physical mesh cell n occupies [n/1000,(n+1)/1000]. -/
def idx (n : ℕ) := if n < 1000 then n else n+1

def panel (y : ℕ → ℝ) (n : ℕ) (u : ℝ) :=
  (∫ t in (0:ℝ)..u, line (y (idx n)) (y (idx n+1)) t) / 1000

def integral (y : ℕ → ℝ) (x : ℕ) :=
  (∑ n ∈ Finset.range (x / 1000), panel y n 1) +
    panel y (x / 1000) ((x % 1000:ℕ) / (1000:ℝ))

def Prefix (f p : ℕ → ℕ) :=
  p 0 = 0 ∧ ∀ i < 3001, p (i+1) = p i + (if i = 1000 then 0 else f i + f (i+1))

theorem panel_eq (y : ℕ → ℝ) (n : ℕ) (u : ℝ) :
    panel y n u = u*((2-u)*y (idx n) + u*y (idx n+1))/2000 := by
  let a := y (idx n)
  let b := y (idx n+1)
  have c : Continuous (fun _ : ℝ => a) := continuous_const
  have l : Continuous (fun t : ℝ => (b-a)*t) := continuous_const.mul continuous_id
  have e : line a b = fun t => a+(b-a)*t := by funext; unfold line; ring
  change (∫ t in (0:ℝ)..u, line a b t) / 1000 = u*((2-u)*a+u*b)/2000
  rw [e,intervalIntegral.integral_add (c.intervalIntegrable _ _) (l.intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,smul_eq_mul]
  ring

theorem next {f p : ℕ → ℕ} (hp : Prefix f p) (n : ℕ) (hn : n < 3000) :
    p (idx (n+1)) = p (idx n) + (f (idx n) + f (idx n+1)) := by
  rcases lt_trichotomy n 999 with h|rfl|h
  · simp only [idx,ite_eq_left (show n+1 < 1000 by omega),ite_eq_left (show n < 1000 by omega)]
    simpa [show n ≠ 1000 by omega] using hp.2 n (by omega)
  · have l := hp.2 999 (by decide)
    have r := hp.2 1000 (by decide)
    norm_num [idx] at l r ⊢
    exact r.trans l
  · simp only [idx,ite_eq_right (show ¬ n+1 < 1000 by omega),ite_eq_right (show ¬ n < 1000 by omega)]
    simpa [show n+1 ≠ 1000 by omega] using hp.2 (n+1) (by omega)

theorem cumulative {f p : ℕ → ℕ} (hp : Prefix f p) (d : ℕ) (n : ℕ) (hn : n ≤ 3000) :
    (∑ i ∈ Finset.range n, panel (fun k => (f k:ℝ)/d) i 1) =
      (p (idx n):ℝ)/(2000*d) := by
  induction n with
  | zero => simp [idx,hp.1]
  | succ n ih =>
    rw [Finset.sum_range_succ,ih (by omega),panel_eq,next hp n hn]
    push_cast
    simp only [div_eq_mul_inv,mul_inv_rev]
    ring

def numer (f p : ℕ → ℕ) (x : ℕ) :=
  let k := idx (x/1000)
  let h := x%1000
  1000000*p k+h*((2000-h)*f k+h*f (k+1))

theorem formula {f p : ℕ → ℕ} (hp : Prefix f p) (d x : ℕ) (hx : x ≤ 3000000) :
    integral (fun k => (f k:ℝ)/d) x = (numer f p x:ℝ)/(2000000000*d) := by
  unfold integral numer
  rw [cumulative hp d _ (by omega),panel_eq]
  dsimp only
  push_cast [Nat.cast_sub (show x%1000 ≤ 2000 by omega)]
  simp only [div_eq_mul_inv,mul_inv_rev]
  ring

theorem rounding (a b : ℕ) (hb : 0 < b) :
    ((a/b:ℕ):ℝ) ≤ (a:ℝ)/b ∧ (a:ℝ)/b < ((a/b:ℕ):ℝ)+1 := by
  have hb' : 0 < (b:ℝ) := by positivity
  rw [le_div_iff₀ hb',div_lt_iff₀ hb']
  exact ⟨by exact_mod_cast Nat.div_mul_le_self a b,
    by exact_mod_cast (Nat.div_lt_iff_lt_mul hb).mp (Nat.lt_succ_self (a/b))⟩

theorem eval {f p : ℕ → ℕ} (hp : Prefix f p) (d x : ℕ) (hd : 0 < d) (hx : x ≤ 3000000) :
    let v := numer f p x / (2000000000*d)
    let q := integral (fun k => (f k:ℝ)/d) x
    (v:ℝ) ≤ q ∧ q < v+1 := by
  dsimp only
  rw [formula hp d x hx]
  simpa only [Nat.cast_mul,Nat.cast_ofNat] using
    rounding (numer f p x) (2000000000*d) (by positivity)

#print axioms eval
end
end Signed.Piece
