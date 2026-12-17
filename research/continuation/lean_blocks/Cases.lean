import Mixed
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1200000
variable {C : Chart} {Z : Fam} {F : Set Word} {x y : LowPoint}

theorem casesMixed (hx : Admit C Z F x) (hy : Admit C Z F y)
    {u : Word} (hu : u ∈ HSet Z) (e : x.out+u=y.out+y.out) :
    (1/2 < y.r ∧ x.r < y.r) ∨
    (x.i ≠ 0 ∧ ((x.j = 0 ∧ x.θ ≤ y.h ∧
      ∀ p, 0 ≤ p → p ≤ 1/2 → 0 < y.phi C p → y.phi C p < x.phi C p) ∨
      (x.j = 1 ∧ 2*y.q ≤ x.q))) := by
  obtain ⟨b,v,s,l,p,rfl,⟨bl,br⟩,⟨vb,v3⟩,_,win,vs⟩ := hu
  obtain ⟨mr,eq⟩ := center e
  by_cases ii : x.i = 0
  · rw [ii] at mr
    norm_num at mr
    have h := real_mid mr (by linarith [hx.r.1,hy.r.2]) (by linarith [hx.r.2,hy.r.1])
    left
    constructor <;> linarith [hx.r.1,hx.r.2]
  right
  refine ⟨ii,?_⟩
  obtain ⟨xr,xa,ex⟩ := hx.extra ii
  have i1 : x.i = 1 := by have := hx.i; omega
  have re : x.r+b=2*y.r := by
    have hm := (heads e).1
    rw [i1] at hm
    norm_num at hm
    exact (terminalSeparation x.r y.r b y.i ⟨hx.r.1,xr⟩ hy.r ⟨bl,br⟩
      (by rw [add_comm 2 x.r]; exact hm)).1
  have v0 : 0 < v := by unfold U at vb; linarith [hy.r.1]
  obtain ⟨ma,me⟩ := center eq
  rcases ex with ⟨j0,bnd,_⟩ | ⟨j1,xh,xk,xs,_⟩
  · rw [j0] at ma
    norm_num at ma
    have ae := real_mid ma (by
      have ya := hy.a.2.2
      unfold U at ya
      linarith [hx.a.1,hy.r.2]) (by linarith [hy.a.1])
    have ueq : U x.r + U b = 2*U y.r := by unfold U; linarith
    left
    refine ⟨j0,?_,phi_mirror hx hy xr xa bnd re ae vb win (heads me).1⟩
    unfold LowPoint.θ LowPoint.h
    linarith
  · rw [j1] at ma
    norm_num at ma
    exact Or.inr ⟨j1,prime_bound hx hy xh xk xs re vb v3 vs ma (center me).1⟩

#print axioms casesMixed
end
end Signed
