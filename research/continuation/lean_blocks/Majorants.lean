import GateShape
import Minorants
namespace Signed.Major
open Signed.Profiles Signed.Error Set
noncomputable section
set_option maxHeartbeats 1800000

def X (i k : ℕ) := (data (100+i) k:ℝ)/10^9

def blend (f : ℕ → ℕ → ℝ) (i k : ℕ) (s t : ℝ) :=
  line (line (f i k) (f i (k+1)) t)
    (line (f (i+1) k) (f (i+1) (k+1)) t) s

def patch (f : ℝ → ℝ → ℝ) (i k : ℕ) :=
  f ((i:ℝ)/100) ((k:ℝ)/1000)

theorem inherit_bound {f g : ℕ → ℕ → ℝ} {i k : ℕ} {s t : ℝ}
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (b : ∀ a z, i ≤ a → a ≤ i+1 → k ≤ z → z ≤ k+1 → f a z ≤ g a z) :
    blend f i k s t ≤ blend g i k s t := by
  apply line_mono hs <;> apply line_mono ht <;> apply b <;> omega

def H (v x : ℝ) := 124/100*GateCost.density v x

theorem gateAt (i k : ℕ) (l : 9 ≤ i) (r : i ≤ 37) (u : k ≤ 85) :
    X i k ≤ patch H i k := by
  have s := Profiles.rectangle gate_major l (show i < 9+29 by omega) (Nat.zero_le k)
    (show k < 0+86 by omega)
  unfold gateMajor at s
  have w := (Nat.cast_le (α := ℝ)).mpr (of_decide_eq_true s)
  push_cast at w
  unfold X patch H GateCost.density
  linarith only [w]

theorem gateOnCell {i k : ℕ} {s t : ℝ} (l : 9 ≤ i) (r : i < 37) (u : k < 85)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    blend X i k s t ≤ H ((i+s)/100) ((k+t)/1000) := by
  have f : blend (patch H) i k s t = H ((i+s)/100) ((k+t)/1000) := by
    unfold blend line patch H GateCost.density
    push_cast
    ring
  rw [← f]
  apply inherit_bound hs ht
  intro a z ha hb hc hd
  apply gateAt <;> omega

def P (a x : ℝ) :=
  (278692 + 1404124*x - 75628*a + 396183*x^2 - 50737*a*x + 1743*a^2) / 10^6
def Q (a x : ℝ) := 116/100*P a x
def margin : ℝ := 1085952272/10^12

theorem rightAt (i k : ℕ) (l : 40 ≤ i) (r : i ≤ 60) (g : 120 ≤ k) (u : k ≤ 450) :
    X i k ≤ patch (fun a x => Q a x - margin) i k := by
  have s := Profiles.rectangle right_major l (show i < 40+21 by omega) g (show k < 120+331 by omega)
  unfold triangle at s
  have w := (Nat.cast_le (α := ℝ)).mpr (of_decide_eq_true s)
  push_cast at w
  unfold X patch Q P margin
  dsimp only
  linarith only [w]

theorem rightOnCell {i k : ℕ} {s t : ℝ} (l : 40 ≤ i) (r : i < 60)
    (g : 120 ≤ k) (u : k < 450) (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    blend X i k s t ≤ Q ((i+s)/100) ((k+t)/1000) := by
  have f : blend (patch (fun a x => Q a x - margin)) i k s t =
      Q ((i+s)/100) ((k+t)/1000) - margin +
        116/100*(396183*t*(1-t)/10^12+1743*s*(1-s)/10^10) := by
    unfold blend line patch Q P
    push_cast
    ring
  refine (inherit_bound (f := X) (g := patch (fun a x => Q a x - margin))
    (i := i) (k := k) hs ht ?_).trans ?_
  · intro a z ha hb hc hd
    apply rightAt <;> omega
  · rw [f]
    unfold margin
    linarith only [sq_nonneg (s-1/2),sq_nonneg (t-1/2)]

#print axioms gateOnCell
#print axioms rightOnCell
end
end Signed.Major
