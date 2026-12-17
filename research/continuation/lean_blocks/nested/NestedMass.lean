import CellCuts
import CenterGrow
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory
noncomputable section
set_option maxHeartbeats 2000000
local notation "bot" => NestedCheck.bottom
local notation "top" => NestedCheck.top

def withFree (b : ℕ → ℕ) (k : ℕ) := if k < 2000 then b k else 1420000
def innerBill (i j : ℕ) :=
  if i < 200 ∧ 1320 ≤ j then 0 else
    total (bot i j) (min (NestedCheck.cap j) (top i j)) (withFree (NestedCheck.base j))
def midBill (i j : ℕ) := total (bot i j) (top i j) (withFree (innerBill j))
def formula (i : ℕ) := total (start i) (stop i) (midBill i)

structure Inputs (C : Chart) (n : ℕ) : Prop where
  base : ∀ j k : ℕ, j < 2000 → k < 2000 → ∀ a ∈ cell j, ∀ t ∈ cell k,
    pay (n+1) (NestedCheck.base j k) ≤ amount n (tower C n).T a t
  free0 : pay (n+1) 1420000 ≤ volume.real (massRegion C n)
  free1 : pay (n+2) 1420000 ≤ volume.real (massRegion C (n+1))

variable {C : Chart} {n i j : ℕ} {v w a : ℝ}

theorem innerBound (h : Inputs C n) (hn : 4 ≤ n)
    (hi : i < 2000) (hj : j < 2000) (hv : v ∈ cell i) (ha : a ∈ cell j) :
    pay (n+2) (innerBill i j) ≤ fee (grow (innerSite C n)) v a := by
  unfold innerBill
  split
  · simp only [pay,Nat.cast_zero,mul_zero]
    exact measureReal_nonneg
  · have ub := (NestedCheck.floorValid i j hi hj).2.2.1
    apply growBound innerOpen (by omega)
    intro k hk t ht
    obtain ⟨l,r⟩ := Finset.mem_Ico.mp hk
    obtain ⟨r₁,r₂⟩ := lt_min_iff.mp r
    have c := cutCell hi hj hv ha l r₂ ht
    have ca := capCell ha r₁ ht
    unfold withFree
    split
    · next kl =>
      refine (h.base j k hj kl a ha t (inside ht)).trans
        (measureReal_mono ?_ (measure_ne_top _ _))
      exact fun _ p => ⟨c,ca,Or.inr (Or.inl ⟨below kl (inside ht),p⟩)⟩
    · next ku =>
      refine h.free0.trans (measureReal_mono ?_ (measure_ne_top _ _))
      exact fun _ p => ⟨c,ca,freeEntrance (by omega) (above (by omega) ht) p⟩

theorem midBound (h : Inputs C n) (hn : 4 ≤ n)
    (hi : i < 2000) (hj : j < 2000) (hv : v ∈ cell i) (ha : a ∈ cell j) :
    pay (n+3) (midBill i j) ≤ fee (grow (midSite C n)) v a := by
  have ub := (NestedCheck.floorValid i j hi hj).2.2.1
  unfold midBill
  apply growBound midOpen (by omega)
  intro k hk t ht
  obtain ⟨l,r⟩ := Finset.mem_Ico.mp hk
  have c := cutCell hi hj hv ha l r ht
  unfold withFree
  split
  · next kl =>
    refine (innerBound h hn hj kl ha (inside ht)).trans
      (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨c,Or.inl ⟨(below kl (inside ht)).2,p⟩⟩
  · next ku =>
    refine h.free1.trans (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨c,Or.inr ⟨above (by omega) ht,p⟩⟩

theorem restrictedLower (h : Inputs C n) (hn : 4 ≤ n)
    (hi : i < 886) (hv : -1 < v) (hw : w < 0) (ha : a ∈ cell i) (ha' : a < cut v w) :
    pay (n+4) (formula i) ≤ restrictedT C (n+3) w a := by
  refine le_trans (b:=fee (grow (outerSite C n)) w a) ?_
    (measureReal_mono (fun _ p => included hn p) (measure_ne_top _ _))
  unfold formula
  apply growBound outerOpen (by unfold stop; omega)
  intro j hj t ht
  obtain ⟨l,r⟩ := Finset.mem_Ico.mp hj
  obtain ⟨c,tl,tu,tc⟩ := outerCell hi hv hw ha ha' l r ht
  have jm : j < 2000 := by unfold stop at r; omega
  refine (midBound h hn (by omega : i < 2000) jm ha (inside ht)).trans
    (measureReal_mono ?_ (measure_ne_top _ _))
  exact fun _ p => ⟨c,tl,tu,tc,p⟩

#print axioms restrictedLower
end
end Signed.Step
