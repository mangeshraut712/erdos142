import Cases
namespace Signed
open RimInput Finset
noncomputable section
set_option maxHeartbeats 1800000
variable {C : Chart} {Z : Fam} {F : Set Word} {s : Finset LowPoint}
  (ok : ∀ x ∈ s, Admit C Z F x)
include ok

theorem byPhi {t : ℝ} (tl : 0 ≤ t) (tu : t ≤ 1/2)
    (pos : ∃ x ∈ s, 0 < x.phi C t)
    (dom : ∀ x ∈ s, x.i ≠ 0 → x.j = 1 → x.q/2 < t) :
    Separates LowPoint.out (HSet Z) s (fun x => x.phi C t) := by
  refine ⟨pos,fun x hx y hy z hz he => phi_mid (ok x hx) (ok y hy) (ok z hz) he tl tu,?_⟩
  intro x hx y hy z hz e py
  obtain ⟨r,_,q⟩ := (ok y hy).support t tl tu py
  rcases casesMixed (ok x hx) (ok y hy) hz e with ⟨h,_⟩|⟨ii,⟨_,_,gt⟩|⟨jj,le⟩⟩
  · linarith
  · exact gt t tl tu py
  · linarith [dom x hx ii jj]

theorem byPsi {u : ℝ} (pos : ∃ x ∈ s, 0 < x.psi C u)
    (dom : ∀ x ∈ s, x.i ≠ 0 → x.j ≠ 1 ∧ u ≤ x.θ) :
    Separates LowPoint.out (HSet Z) s (fun x => x.psi C u) := by
  refine ⟨pos,?_,?_⟩
  · intro x hx y hy z hz e py
    obtain ⟨r,a,_⟩ := low_mid (ok x hx) (ok y hy) (ok z hz) e
    have h : x.h+z.h=2*y.h := by unfold LowPoint.h U; linarith
    have k := congrArg (fun w => C.κ u*w) r
    change C.κ u*(x.r+z.r)=C.κ u*(2*y.r) at k
    have g : 0 < u-y.h-C.κ u*y.r := (lt_max_iff.mp py).resolve_left (lt_irrefl _)
    change 2*y.psi C u ≤ x.psi C u+z.psi C u
    unfold LowPoint.psi
    rw [max_eq_right g.le]
    linarith only [h,k,le_max_right (0:ℝ) (u-x.h-C.κ u*x.r),
      le_max_right (0:ℝ) (u-z.h-C.κ u*z.r)]
  · intro x hx y hy z hz e py
    have r := (ok y hy).vanish u py
    rcases casesMixed (ok x hx) (ok y hy) hz e with ⟨h,_⟩|⟨ii,⟨_,le,_⟩|⟨jj,_⟩⟩
    · linarith
    · have g : 0 < u-y.h-C.κ u*y.r := (lt_max_iff.mp py).resolve_left (lt_irrefl _)
      linarith only [g,le,(dom x hx ii).2,mul_nonneg (C.kn u) (ok y hy).r.1]
    · exact ((dom x hx ii).1 jj).elim

theorem byL (sn : s.Nonempty) (h : ∀ x ∈ s, x.i = 0) :
    Separates LowPoint.out (HSet Z) s (fun x => 1-x.r) := by
  obtain ⟨a,ha⟩ := sn
  refine ⟨⟨a,ha,sub_pos.mpr (ok a ha).r.2⟩,?_,?_⟩
  · intro x hx y hy z hz he _
    linarith [(low_mid (ok x hx) (ok y hy) (ok z hz) he).1]
  · intro x hx y hy z hz he _
    rcases casesMixed (ok x hx) (ok y hy) hz he with ⟨_,lt⟩|⟨ne,_⟩
    · linarith
    · exact (ne (h x hx)).elim

theorem select (sn : s.Nonempty) : ∃ f, Separates LowPoint.out (HSet Z) s f := by
  classical
  let primes := s.filter fun x => x.i ≠ 0 ∧ x.j = 1
  have info (x) (hx : x ∈ primes) : x ∈ s ∧ x.q/2 < x.witness ∧
      x.witness ≤ 1/2 ∧ 0 < x.phi C x.witness ∧ 0 < x.q := by
    obtain ⟨m,i,j⟩ := mem_filter.mp hx
    obtain ⟨_,a,e⟩ := (ok x m).extra i
    rcases e with ⟨j0,_⟩|⟨_,_,_,_,q,p,t⟩
    · omega
    · exact ⟨m,q,p,t,sub_pos.mpr ((ok x m).win a).2.1⟩
  by_cases h : primes.Nonempty
  · obtain ⟨x,hx,mx⟩ := exists_max_image _ LowPoint.witness h
    obtain ⟨m,q,p,t,g⟩ := info x hx
    exact ⟨_,byPhi ok (by linarith : 0 ≤ x.witness) p ⟨x,m,t⟩
      (fun z hz i j => let hm : z ∈ primes := mem_filter.mpr ⟨hz,i,j⟩
                       (info z hm).2.1.trans_le (mx z hm))⟩
  have no (x) (m : x ∈ s) (i : x.i ≠ 0) : x.j ≠ 1 :=
    fun j => h ⟨x,mem_filter.mpr ⟨m,i,j⟩⟩
  by_cases hp : ∃ x ∈ s, 0 < x.phi C 0
  · exact ⟨_,byPhi ok le_rfl (by norm_num) hp (fun x m i j => (no x m i j).elim)⟩
  let extras := s.filter fun x => x.i ≠ 0
  by_cases he : extras.Nonempty
  · obtain ⟨x,hx,mn⟩ := exists_min_image _ LowPoint.θ he
    obtain ⟨m,i⟩ := mem_filter.mp hx
    have pos : 0 < x.psi C x.θ := by
      rcases ((ok x m).extra i).2.2 with ⟨_,_,t|p⟩|⟨j,_⟩
      · exact t
      · exact (hp ⟨x,m,p⟩).elim
      · exact (no x m i j).elim
    exact ⟨_,byPsi ok ⟨x,m,pos⟩ (fun z hz i' => ⟨no z hz i',mn z (mem_filter.mpr ⟨hz,i'⟩)⟩)⟩
  exact ⟨_,byL ok sn (fun x m => Classical.byContradiction fun i => he ⟨x,mem_filter.mpr ⟨m,i⟩⟩)⟩

omit ok in
theorem terminalThin (C : Chart) (safe : Safe Z)
    (hz : ∀ r, Thin (pack (Z r))) (hf : Thin F) : Thin (terminal C Z F) := by
  apply merge (lowThin C hz hf) (highThin hz)
  · exact fun _ hu _ hy _ hw => HH safe hy hu hw
  · exact fun _ sn hs => select hs sn

#print axioms terminalThin
end
end Signed
