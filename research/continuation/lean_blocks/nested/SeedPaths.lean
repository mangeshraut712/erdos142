import BoxWindows
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set Scalar
noncomputable section
set_option maxHeartbeats 1800000

variable {C : Chart} {v w a : ℝ} {n : ℕ}

theorem innerSeed (C : Chart) (hn : 4 ≤ n) (hv : 0 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) :
    seedBound (n+1) ≤ fee (grow (innerSite C n)) v a := by
  obtain ⟨l,b,e⟩ := cappedWindow ⟨⟨by linarith [hv.1],hv.2⟩,ha⟩ hv.1
  apply growSeed innerOpen l
  intro t ht
  obtain ⟨q,c⟩ := b t ht
  rcases e with left|right
  · have h : admissible a t := ⟨⟨by linarith [ha.1],ha.2⟩,q.2.2.1,left t ht⟩
    refine (seedLow C n h).trans (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨q,c,Or.inr (Or.inl ⟨h.2,p⟩)⟩
  · refine (massSeed C n (by omega)).trans (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨q,c,freeEntrance (by omega) (right t ht) p⟩

theorem middleSeed (C : Chart) (hn : 4 ≤ n) (hv : 0 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) :
    seedBound (n+2) ≤ fee (grow (midSite C n)) v a := by
  obtain ⟨l,b,e⟩ := commonWindow (v:=v) (a:=a) ⟨⟨by linarith [hv.1],hv.2⟩,ha⟩
  apply growSeed midOpen l
  intro t ht
  have q := b t ht
  rcases e with left|right
  · refine (innerSeed C hn ha ⟨q.2.2.1,left t ht⟩).trans
      (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨q,Or.inl ⟨left t ht,p⟩⟩
  · refine (massSeed C (n+1) (by omega)).trans (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ p => ⟨q,Or.inr ⟨right t ht,p⟩⟩

theorem centerSeed (C : Chart) (hn : 4 ≤ n) (hv : -1 < v) (hw : w < 0)
    (a0 : 0 < a) (a1 : a < 443/1000) (ac : a < cut v w) :
    seedBound (n+3) ≤ restrictedT C (n+3) w a := by
  obtain ⟨l,b⟩ := sigmaWindow hv hw a0 a1 ac
  refine le_trans (b:=fee (grow (outerSite C n)) w a) ?_
    (measureReal_mono (fun _ p => included hn p) (measure_ne_top _ _))
  apply growSeed outerOpen l
  intro t ht
  obtain ⟨q,r,s,u⟩ := b t ht
  refine (middleSeed C hn ⟨a0,by linarith⟩ ⟨q.2.2.1,s⟩).trans
    (measureReal_mono ?_ (measure_ne_top _ _))
  exact fun _ p => ⟨q,r,s,u,p⟩

theorem initialCells (C : Chart) (hn : 4 ≤ n) (hu : n ≤ 38) (hv : -1 < v) (hw : w < 0) :
    SliceCells C n Gval v w := by
  intro i hi t ht lt
  have m := (of_decide_eq_true
    (List.all_eq_true.mp gMoments.2.2.2 i (List.mem_range.mpr hi))).1
  have g : (Gval i:ℝ) ≤ 1000000 := by exact_mod_cast m
  have e : (i:ℝ)+1 ≤ 886 := by exact_mod_cast hi
  have low := (below (by omega : i < 2000) ht).1
  have up : t < 443/1000 := by linarith [(ends ht).2]
  refine le_trans ?_ (centerSeed C hn hv hw low up lt)
  refine le_trans ?_ (seedEnough (n+3) (by omega))
  have z := unitPos (n+4)
  have p : 1000*(Gval i:ℝ) ≤ 10^9*2 := by linarith only [g]
  unfold factor
  rw [mul_assoc,mul_assoc]
  exact mul_le_mul_of_nonneg_left p z.le

theorem initialSection (C : Chart) (hn : 4 ≤ n) (hu : n ≤ 38) (hv : -1 < v ∧ v < 1) :
    SectionLower C n Gval v :=
  fun _ hw => sectionByCells (lowInitial C (n+3) (by omega)) (initialCells C hn hu hv.1 hw) hv hw

theorem initialCredit (C : Chart) (n : ℕ) (hn : 4 ≤ n) (hu : n ≤ 38)
    (hv : -1 < v ∧ v < 1) (z s : ℕ) (hz : cut v 0 = micro z) :
    unit (n+5) * (negative z s:ℝ) ≤ ∫ w in -micro s..0, PSlice C n v w :=
  fromSection (initialSection C hn hu hv) z s hz

#check initialCredit
#print axioms initialCredit
end
end Signed.Step
