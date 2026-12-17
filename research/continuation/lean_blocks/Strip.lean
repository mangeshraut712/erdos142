import TriangleCover
namespace Signed.RightCost
open RimInput
noncomputable section
set_option maxHeartbeats 1400000
set_option maxRecDepth 18000

theorem slopeCheck : source.all (fun p => decide (p.C ≤ 1414000)) = true :=
  by decide +kernel

theorem slopes (p : Plane) (hp : p ∈ old) : p.C ≤ 1414000 := by
  rw [← same] at hp
  obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hp
  exact of_decide_eq_true (List.all_eq_true.mp slopeCheck z hz)

/-- Once the envelope meets the base, increasing a cannot reopen a deletion. -/
theorem persists {r a b : ℝ} (hle : a ≤ b)
    (h : roof old r a ≤ V a-1) : roof old r b ≤ V b-1 := by
  have c := (roof_le _ _ _ _).mp h
  apply (roof_le _ _ _ _).mpr
  constructor
  · have e := (le_max_left 0 _).trans c.1
    unfold D0 V
    unfold V at e
    exact max_le (by linarith) le_rfl
  · intro p hp
    have m : (p.C:ℝ) ≤ 1414000 := by exact_mod_cast slopes p hp
    have t := mul_nonneg (sub_nonneg.mpr hle) (sub_nonneg.mpr m)
    have t' := c.2 p hp
    unfold Plane.val V at t' ⊢
    linarith only [t,t']

def last : Point := ⟨1000,845000⟩

theorem edgeCheck : (List.range 40).all (fun i => decide ((edge i 56).h = 0)) = true ∧
    (edge 39 0).h = 0 ∧ last.h = 0 := by decide +kernel

theorem pair {x y : Point} (hx : 400000 ≤ x.a) (hy : 400000 ≤ y.a)
    (ax : x.h = 0) (ay : y.h = 0) (t b : ℝ)
    (hl : 0 ≤ t) (hr : t ≤ 1) (hb : (1-t)*x.A+t*y.A ≤ b) :
    roof old ((1-t)*x.R+t*y.R) b ≤ V b-1 := by
  have c := cover x y y (1-t) t 0 (sub_nonneg.mpr hr) hl le_rfl (by ring) hx hy hy
  simp only [combination,zero_mul,add_zero,Point.H,ax,ay,Nat.cast_zero,zero_div,mul_zero] at c
  exact persists hb c

theorem outsideTop {i : ℕ} (hi : i < 39) {t b : ℝ}
    (hl : 0 ≤ t) (hr : t ≤ 1) (hb : (1-t)*(edge i 56).A+t*(edge (i+1) 56).A ≤ b) :
    roof old ((1-t)*(edge i 56).R+t*(edge (i+1) 56).R) b ≤ V b-1 := by
  have e (j : ℕ) (h : j < 40) : (edge j 56).h = 0 :=
    of_decide_eq_true (List.all_eq_true.mp edgeCheck.1 _ (List.mem_range.mpr h))
  exact pair (positive_edge i 56 (by omega)) (positive_edge (i+1) 56 (by omega))
    (e i (by omega)) (e (i+1) (by omega)) t b hl hr hb

theorem rightTail {r a : ℝ} (lo : 757/1000 ≤ r) (hi : r ≤ 1) (ha : U r-1 ≤ a) :
    roof old r a ≤ V a-1 := by
  let t := (1000*r-757)/243
  have e : (1-t)*(edge 39 0).R+t*last.R = r := by
    norm_num [edge,Point.R,last,t]; ring
  have b : (1-t)*(edge 39 0).A+t*last.A ≤ a := by
    norm_num [edge,Point.A,last,t]; unfold U at ha; linarith
  have c := pair (positive_edge 39 0 (by decide)) (show 400000 ≤ last.a by decide)
    edgeCheck.2.1 edgeCheck.2.2 t a (by unfold t; linarith) (by unfold t; linarith) b
  rwa [e] at c

#print axioms outsideTop
#print axioms rightTail
end
end Signed.RightCost
