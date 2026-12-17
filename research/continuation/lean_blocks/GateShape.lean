import GateIntegral
namespace Signed.GateCost
open RimInput
noncomputable section
set_option maxHeartbeats 1400000

theorem bounds {v : ℝ} (h : start ≤ v) (u : v ≤ finish) :
    0 ≤ cap v ∧ 0 ≤ width v ∧ 9/100 ≤ v ∧ v ≤ 37/100 := by
  have q : D0 v ≤ (55/1000)/(65/100) := by
    unfold finish second at u
    unfold D0 V
    apply max_le <;> linarith
  have g : 0 ≤ cap v := by unfold cap; linarith
  refine ⟨g,le_min (by linarith) (by positivity),?_,u.trans cuts.2.2.2.le⟩
  unfold start at h
  linarith

theorem box {v x s : ℝ} (h : start ≤ v) (u : v ≤ finish)
    (l : 0 ≤ x) (e : x ≤ width v)
    (sl : D0 v ≤ s) (su : s ≤ D0 v + cap v-28/100*x) :
    9/100 ≤ v ∧ v ≤ 37/100 ∧ 0 ≤ s ∧ s ≤ 85/1000 := by
  obtain ⟨g,_,a,b⟩ := bounds h u
  unfold cap at g su
  have _ := e
  exact ⟨a,b,(le_max_left 0 _).trans sl,by linarith⟩

theorem support {b v s : ℝ} (hb : -1/2 ≤ b) (hv : U b ≤ v)
    (hs : D0 v ≤ s) (deleted : s < gate b v) :
    start ≤ v ∧ v ≤ finish ∧ 0 ≤ v-U b ∧ v-U b ≤ width v ∧
      s ≤ D0 v + cap v-28/100*(v-U b) := by
  have lo : start ≤ U b := by unfold start U; linarith
  have e : s-D0 v < max 0 (cap v-28/100*(v-U b)) := by
    unfold gate at deleted
    unfold cap
    linarith
  have t := (lt_max_iff.mp e).resolve_left (not_lt_of_ge (sub_nonneg.mpr hs))
  have p : V v-1 ≤ D0 v := le_max_right _ _
  unfold V at p
  unfold cap at t
  refine ⟨lo.trans hv,?_,sub_nonneg.mpr hv,le_min (by linarith) ?_,?_⟩
  · unfold finish second; linarith
  · unfold cap; linarith
  · unfold cap; linarith

#print axioms support
end
end Signed.GateCost
