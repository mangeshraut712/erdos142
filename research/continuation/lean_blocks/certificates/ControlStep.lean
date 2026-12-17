import RealKnots
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles Error Filter
noncomputable section
set_option maxHeartbeats 1800000

def cellProxy (i k : ℕ) (s t : ℝ) :=
  let v := ((i:ℝ)+s)/100 - 1
  let a := ((k:ℝ)+t)/1000
  proxy a (cut v a)

theorem nodes {i k : ℕ} (hi : i < 200) (hk : k < 1000) :
    Corners (cellProxy i k) i (i+1) k := by
  constructor
  · simpa only [cellProxy,gridV,gridW,add_zero] using knotProxy hi.le hk.le
  · simpa only [cellProxy,gridV,gridW,add_zero,Nat.cast_add,Nat.cast_one] using
      knotProxy hi.le (show k+1 ≤ 1000 by omega)
  · simpa only [cellProxy,gridV,gridW,add_zero,Nat.cast_add,Nat.cast_one] using
      knotProxy (show i+1 ≤ 200 by omega) hk.le
  · simpa only [cellProxy,gridV,gridW,Nat.cast_add,Nat.cast_one] using
      knotProxy (show i+1 ≤ 200 by omega) (show k+1 ≤ 1000 by omega)

def Hits (i k : ℕ) : Prop :=
  ∃ s ∈ Icc (0:ℝ) 1, ∃ t ∈ Icc (0:ℝ) 1, cutReal i k s t = 1000000

def Controls : Prop :=
  ∀ i k : ℕ, i < 200 → k < 1000 → ∀ t ∈ Icc (0:ℝ) 1,
    ∃ Js Jt : ℝ,
      Control (cellProxy i k 0) (4595/2) Jt ∧
      Control (cellProxy i k 1) (4595/2) Jt ∧
      Control (fun s => cellProxy i k s t) 940 Js ∧
      Js ≤ 180000000/1000 ∧ Jt ≤ 180000000*15/10000 ∧
      (¬ Hits i k → Js+Jt ≤ 0)

theorem scaledGoal {i k : ℕ} (hi : i < 200) (s t : ℝ) :
    interp goal i (i+1) k s t = mu * 10^9 * Major.blend tab i k s t := by
  simp only [interp,goal,targetValue,ite_eq_right (by omega : i ≠ 201),
    ite_eq_right (by omega : i+1 ≠ 201),Major.blend,tab,line]
  ring

theorem fromControls (q : Controls) : LowComparison := by
  intro i k hi hk s hs t ht v a vl vr al ar
  obtain ⟨x,y,p,r,c,hx,hy,e⟩ := q i k hi hk t ht
  have pay : (x+y)/4 ≤ interp payment i (i+1) k s t := by
    by_cases h : Hits i k
    · obtain ⟨u,hu,w,hw,h⟩ := h
      exact onCrossing hi hk hu hw h hx hy
    · have l (j b : ℕ) : 0 ≤ payment j b := by unfold payment; split <;> norm_num
      have f (j : ℕ) : 0 ≤ line (payment j k) (payment j (k+1)) t := by
        simpa only [line,mul_zero,add_zero] using line_mono ht (l j k) (l j (k+1))
      refine le_trans (by linarith [e h] : (x+y)/4 ≤ 0) ?_
      simpa only [interp,line,mul_zero,add_zero] using line_mono hs (f i) (f (i+1))
  have g : cellProxy i k s t ≤ lowReturn v a + 13 + 1/2 := by
    change proxy a (cut v a) ≤ _
    linarith only [proxyBound (a:=a) (v:=v) ⟨al,ar⟩ ⟨vl,vr⟩]
  have u := Profiles.interior allRows (by omega : i < 202) (by omega : i+1 < 202)
    (by omega : k < 3001) hs ht (nodes hi hk) p r c pay g
  rw [scaledGoal hi] at u
  linarith only [u]

theorem rateFromControls (q : Controls) (step : TerminalStep) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  conditionalRate (fromControls q) step m hm

#check rateFromControls
#print axioms nodes
#print axioms fromControls
#print axioms rateFromControls
end
end Signed.Flow
