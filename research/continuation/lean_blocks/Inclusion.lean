import Hinge
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1400000

/-- Terminal alternatives in terms of the cuts, prior to requiring any
inequalities for the ordered scores. The extra branches use strict slack. -/
def Addition (x : LowPoint) :=
  (x.j = 0 ∧ Below x) ∨
  (x.j = 0 ∧ x.a < 1/2 ∧ x.s < concrete.E 0 x.r x.a) ∨
  (x.j = 1 ∧ x.a < 1/2 ∧ x.k = 0 ∧ x.q/2 < x.witness ∧
   x.witness ≤ 1/2 ∧ x.s < concrete.E x.witness x.r x.a)

structure Cuts (Z : Fam) (F : Set Word) (x : LowPoint) : Prop where
  r : 0 ≤ x.r ∧ x.r < 1
  i : 0 ≤ x.i ∧ x.i ≤ 1
  a : 0 ≤ x.a ∧ U x.r-1 ≤ x.a ∧ x.a < U x.r
  j : 0 ≤ x.j ∧ x.j ≤ 1
  k : 0 ≤ x.k ∧ x.k ≤ 1
  win : x.a < 1 → V x.a-1 ≤ x.s ∧ x.s < V x.a ∧ -218/1000 ≤ x.s
  next : x.rest ∈ (if x.a < 1 then Z x.r x.a else F)
  deletion : 1/2 ≤ x.r → (∃ g ∈ segs, OnSeg g x.r x.a) ∧
    (x.a < 1 → roof old x.r x.a ≤ x.s)
  parts : x.i ≠ 0 → x.r < 1/2 ∧ x.a < 1 ∧ Addition x

variable {Z : Fam} {F : Set Word} {x : LowPoint}

theorem cut_support (h : Cuts Z F x) {t : ℝ} (l : 0 ≤ t) (r : t ≤ 1/2)
    (pos : 0 < x.phi concrete t) : x.r < 1/2 ∧ x.a < 1/2 ∧ t < x.q := by
  have b := panelBound t l r
  unfold LowPoint.phi at pos
  split at pos
  · next ax =>
    have hp : x.s < (panel t).f x.r x.a :=
      sub_pos.mp ((lt_max_iff.mp pos).resolve_left (lt_irrefl _))
    have rs : x.r < 1/2 := by
      by_contra! hr
      obtain ⟨⟨g,hg,loc⟩,rem⟩ := h.deletion hr
      exact (not_lt_of_ge ((b.2.2 _ _ ax.le g hg loc).trans (rem ax))) hp
    have small : x.a < 1/2 := by
      by_contra! au
      have d := b.2.1 _ _ h.r.1 rs.le au ax.le
      have m : 0 ≤ V x.a-1 := by unfold V; linarith
      rw [D0,max_eq_right m] at d
      exact (not_lt_of_ge (d.trans (h.win ax).1)) hp
    have ceil := (b.1 _ _ h.r.1 rs.le h.a.1 small.le h.a.2.1).2
    refine ⟨rs,small,?_⟩
    unfold LowPoint.q
    linarith only [hp,ceil]
  · exact (lt_irrefl _ pos).elim

theorem cuts_admit (h : Cuts Z F x) : Admit concrete Z F x := by
  refine ⟨h.r,h.i,h.a,h.j,h.k,h.win,h.next,fun _ => cut_support h,?_,?_⟩
  · intro u pos
    by_contra! r
    obtain ⟨g,hg,loc⟩ := (h.deletion r).1
    exact (not_lt_of_ge (vanish_seg _ g hg loc u)) pos
  · intro i
    obtain ⟨r,a,p⟩ := h.parts i
    have ht (t) (e : x.s < concrete.E t x.r x.a) : 0 < x.phi concrete t := by
      unfold LowPoint.phi
      rw [ite_eq_left a]
      exact lt_of_lt_of_le (sub_pos.mpr e) (le_max_right _ _)
    refine ⟨r,a,?_⟩
    rcases p with ⟨j,q⟩|⟨j,aa,e⟩|⟨j,aa,k,wl,wr,e⟩
    · have quot := q (500,159) (by simp [knots])
      change 1+x.a-U x.r < (500/1000-x.r+2*x.r*(159/1000))/(500/1000+x.r) at quot
      rw [show (500:ℝ)/1000=1/2 by norm_num] at quot
      have qb := qBound x.r x.a ⟨h.r.1,r.le⟩ (by linarith)
      exact Or.inl ⟨j,by linarith [h.r.1],Or.inl (q_positive _ h.r.1 h.a.2.2 q)⟩
    · exact Or.inl ⟨j,by linarith,Or.inr (ht 0 e)⟩
    · have w0 : 0 ≤ x.witness := by
        have p0 : 0 < x.q := sub_pos.mpr (h.win a).2.1
        linarith
      have ceiling := ((panelBound _ w0 wr).1 _ _ h.r.1 r.le h.a.1 aa.le h.a.2.1).1
      exact Or.inr ⟨j,aa,k,e.le.trans ceiling,wl,wr,ht _ e⟩

theorem includeLow (h : Cuts Z F x) : x.out ∈ terminal concrete Z F :=
  Or.inl ⟨x,cuts_admit h,rfl⟩

#print axioms includeLow
end
end Signed
