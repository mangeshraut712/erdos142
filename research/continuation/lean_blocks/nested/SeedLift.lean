import SeedMass
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set
noncomputable section
set_option maxHeartbeats 1500000

variable {C : Chart} {v a t : ℝ} {n : ℕ}
def admissible (v a : ℝ) := (-1 < v ∧ v < 1) ∧ (0 < a ∧ a < 1)
def seedSite (C : Chart) (n : ℕ) := {z : Site n |
  common z.1 z.2.1 z.2.2.1 ∧ z.2 ∈ entrance C n .plain}

theorem seedSiteOpen : IsOpen (seedSite C n) :=
  commonOpen.inter ((entrance_open _ _ _).preimage continuous_snd)

theorem plainOne {i : ℤ} {x : Torus 1} (hi : 0 ≤ i ∧ i ≤ 1)
    (h : common v a t) (p : (a,t,x) ∈ entrance C 1 .plain) :
    lpush t i (pad x) ∈ (tower C 2).T v a := by
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩,ht,hl,hu,hc⟩ := h
  change lpush t i (pad x) ∈ layer (tower C 1).input 3 .plain v a
  refine ⟨vl.le,vr.le,by linarith,by linarith,Or.inl ⟨ar,t,i,pad x,rfl,?_,
    (to_child p).1,by linarith,hu,fun _ => by linarith,fun e => by cases e⟩⟩
  change ordinary (min 2 (cut v a)) t i
  have tiny : 0 < trim := by norm_num [trim]
  exact ⟨by linarith [min_le_right (2:ℝ) (cut v a)],lt_min (by linarith) hu,hi⟩

theorem seedSub (hn : 0 < n) :
    grow (seedSite C n) ⊆ openFamily (n+1) (tower C (n+1)).T := by
  by_cases h : 2 ≤ n
  · exact growT seedSiteOpen h (fun _ p => p)
  obtain rfl : n = 1 := by omega
  refine interior_maximal ?_ (growOpen seedSiteOpen)
  rintro ⟨w,b,y⟩ ⟨r,i,x,hi,⟨f,p⟩,e⟩
  change y = _ at e
  subst y
  change pad (insert 1 (ang (r+2*i),x)) ∈ (tower C 2).T w b
  rw [pad_insert]
  exact plainOne hi f p

theorem commonWindow (h : admissible v a) :
    ∃ l : ℝ, (∀ t ∈ Ioo l (l+2/5), common v a t) ∧
      ((∀ t ∈ Ioo l (l+2/5), t < 1) ∨ (∀ t ∈ Ioo l (l+2/5), 1 < t)) := by
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩⟩ := h
  have lo : 41/100 < cut v a := by unfold cut; linarith
  have up : cut v a < 211/100 := by unfold cut; linarith
  have tiny : trim < 1/1000 := by norm_num [trim]
  by_cases b : cut v a < 159/100
  · let l := max 0 (cut v a-1+trim)
    have u : l < 3/5 := max_lt (by norm_num) (by linarith)
    have c : l < cut v a-2/5 := max_lt (by linarith) (by linarith)
    refine ⟨l,?_,Or.inl (fun _ p => by linarith [p.2])⟩
    intro t ht
    obtain ⟨tl,tr⟩ := max_lt_iff.mp ht.1
    exact ⟨⟨vl,vr⟩,⟨al,ar⟩,tl,tr,by linarith [ht.2],by linarith [ht.2]⟩
  · refine ⟨23/20,?_,Or.inr (fun _ p => by linarith [p.1])⟩
    rintro t ⟨l,r⟩
    exact ⟨⟨vl,vr⟩,⟨al,ar⟩,by linarith,by linarith,by linarith,by linarith⟩

theorem seedIntegral {s : Set (Torus (n+1))} (op : IsOpen s) (l : ℝ)
    (p : ∀ i : ℤ, 0 ≤ i → i ≤ 1 → ∀ t ∈ Ioo l (l+2/5),
      seedBound n ≤ volume.real (fiber s (ang (t+2*i)))) :
    seedBound (n+1) ≤ volume.real s := by
  have b := both op.measurableSet (by linarith : l ≤ l+2/5) (by linarith)
    (intervalIntegrable_const (c:=seedBound n)) p
  rw [intervalIntegral.integral_const,smul_eq_mul] at b
  rw [seedStep]
  linarith only [b]

theorem seedAdvance (hn : 0 < n) (h : admissible v a)
    (ih : ∀ r, 0 < r → r < 1 → seedBound n ≤ amount n (tower C n).T a r) :
    seedBound (n+1) ≤ amount (n+1) (tower C (n+1)).T v a := by
  obtain ⟨l,g,e⟩ := commonWindow h
  apply seedIntegral (slice_open _ _ _ _) l
  intro i il ir r hr
  have f := g r hr
  have q : seedBound n ≤ incoming C n .plain a r := by
    rcases e with m|m
    · refine (ih r f.2.2.1 (m r hr)).trans (measureReal_mono ?_ (measure_ne_top _ _))
      exact fun _ p => Or.inr (Or.inl ⟨⟨f.2.2.1,m r hr⟩,p⟩)
    · refine (massSeed C n hn).trans (measureReal_mono ?_ (measure_ne_top _ _))
      exact fun _ p => freeEntrance hn (m r hr) p
  refine q.trans (measureReal_mono ?_ (measure_ne_top _ _))
  exact fun x p => seedSub hn ⟨r,i,x,⟨il,ir⟩,⟨f,p⟩,rfl⟩

#print axioms seedAdvance
end
end Signed.Step
