import FirstCredits
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set
noncomputable section
set_option maxHeartbeats 1600000

theorem growSeed {n : ℕ} {U : Set (Site n)} (h : IsOpen U) {v a : ℝ} (l : ℝ)
    (b : ∀ t ∈ Ioo l (l+2/5), seedBound n ≤ volume.real {x : Torus n | (v,a,t,x) ∈ U}) :
    seedBound (n+1) ≤ fee (grow U) v a := by
  have op : IsOpen {x : Torus (n+1) | (v,a,x) ∈ grow U} :=
    (growOpen h).preimage (show Continuous (fun x : Torus (n+1) => (v,a,x)) by fun_prop)
  apply seedIntegral op l
  intro i il ir t ht
  exact (b t ht).trans (measureReal_mono
    (fun x p => ⟨t,i,x,⟨il,ir⟩,p,rfl⟩) (measure_ne_top _ _))

theorem cappedWindow {v a : ℝ} (h : admissible v a) (hv : 0 < v) :
    ∃ l : ℝ, (∀ t ∈ Ioo l (l+2/5), common v a t ∧ t < cap a) ∧
      ((∀ t ∈ Ioo l (l+2/5), t < 1) ∨ (∀ t ∈ Ioo l (l+2/5), 1 < t)) := by
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩⟩ := h
  have lo : 41/100 < cut v a := by unfold cut; linarith
  have up : cut v a < 211/100 := by unfold cut; linarith
  have tiny : trim < 1/1000 := by norm_num [trim]
  have ct : cut v a-66/1000 ≤ cap a := by
    unfold cap cut
    exact le_max_of_le_left (by linarith)
  by_cases b : cut v a < 159/100
  · let l := max 0 (cut v a-1+trim)
    have u : l < 3/5 := max_lt (by norm_num) (by linarith)
    have c : l < cut v a-2/5 := max_lt (by linarith) (by linarith)
    have r : l < cap a-2/5 := by
      apply max_lt
      · have q : 444/1000+3*a/2 ≤ cap a := le_max_left _ _
        linarith
      · linarith
    refine ⟨l,?_,Or.inl (fun _ p => by linarith [p.2])⟩
    intro t ht
    obtain ⟨tl,tr⟩ := max_lt_iff.mp ht.1
    exact ⟨⟨⟨vl,vr⟩,⟨al,ar⟩,tl,tr,by linarith [ht.2],by linarith [ht.2]⟩,by linarith [ht.2]⟩
  · refine ⟨28/25,?_,Or.inr (fun _ p => by linarith [p.1])⟩
    rintro t ⟨l,r⟩
    exact ⟨⟨⟨vl,vr⟩,⟨al,ar⟩,by linarith,by linarith,by linarith,by linarith⟩,by linarith⟩

theorem sigmaWindow {v w a : ℝ} (hv : -1 < v) (hw : w < 0) (a0 : 0 < a)
    (a1 : a < 443/1000) (ac : a < cut v w) :
    ∃ l : ℝ, ∀ t ∈ Ioo l (l+2/5), common w a t ∧ 7/100 < t ∧ t < 1 ∧
      t < 4955/10000+3*a/2 := by
  unfold cut at ac
  have wl : -41/100 < w := by linarith
  have up : cut w a < 5/4 := by unfold cut; linarith
  have lo : 51/100+3*a/2 ≤ cut w a := by unfold cut; linarith
  have tiny : trim < 1/1000 := by norm_num [trim]
  let l := max (7/100) (cut w a-1+trim)
  have u : l < 3/5 := max_lt (by norm_num) (by linarith)
  have r : l < 4955/10000+3*a/2-2/5 := max_lt (by linarith) (by unfold cut; linarith)
  refine ⟨l,?_⟩
  intro t ht
  obtain ⟨tl,tr⟩ := max_lt_iff.mp ht.1
  have tu := ht.2
  exact ⟨⟨⟨by linarith,by linarith⟩,⟨a0,by linarith⟩,by linarith,tr,by linarith,
    by linarith⟩,tl,by linarith,by linarith⟩

#print axioms growSeed
#print axioms cappedWindow
#print axioms sigmaWindow
end
end Signed.Step
