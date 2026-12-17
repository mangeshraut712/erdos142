import Nested

/- Real-variable argument for the mixed negative exclusion in nested.tex.
   Membership in a geometric piece must imply its branch assumptions.
   The positive-wrap exclusion passed in the H case is an induction input.
   This file formalizes neither those membership implications nor the induction. -/
namespace Nested

open ThirdMixed
set_option maxHeartbeats 2400000

noncomputable def terminalCut (r : ℝ) := (676+1169*r)/1000

theorem force_wrap (x y z : ℝ) (hx : x < 3) (hy : 0 ≤ y)
    (hz : z < 3) (hs : 2*y < x+z) (hm : Midpoint x y z) :
    x+z=4+2*y ∧ y<1 ∧ 1<x ∧ 1<z := by
  obtain ⟨j,hj⟩ := hm
  have lo : 0 < (j : ℝ) := by linarith
  have hi : (j : ℝ) < 2 := by linarith
  have lo' : 0 < j := by exact_mod_cast lo
  have hi' : j < 2 := by exact_mod_cast hi
  have eq : j=1 := by omega
  rw [eq] at hj
  norm_num at hj
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

/-- A first mixed congruence is possible only for the lower lift. -/
theorem mixed_start (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 0 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 14/10 ≤ t ∧ t < 1934/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3934/1000))
    (hz : cut c (z-2) ≤ u ∧ u < 3)
    (h : Midpoint t τ u) :
    t+u=4+2*τ ∧ 1<t ∧ 2066/1000+2*τ < u ∧ τ<467/1000 := by
  obtain ⟨h₀,h₁⟩ := hτ
  obtain ⟨h₂,h₃⟩ := hz
  unfold cut at *
  rcases hx with ⟨hl,hu⟩ | ⟨hl,hu⟩
  · obtain ⟨e,_,_,_⟩ := force_wrap t τ u (by linarith) h₀ h₃ (by linarith) h
    refine ⟨e,?_,?_,?_⟩ <;> linarith
  · obtain ⟨j,hj⟩ := h
    have h1 : 1 < (j : ℝ) := by linarith
    have h2 : (j : ℝ) < 2 := by linarith
    have h1' : 1 < j := by exact_mod_cast h1
    have h2' : j < 2 := by exact_mod_cast h2
    omega

/-- Consequences of membership in one of the terminal pieces of F.
    The first disjunct includes the positive-wrap induction hypothesis.
    The remaining possibilities cover Q, Q with an additional hinge,
    and the second and third lifts. -/
def terminalBranch (s a b c az bz η φ : ℝ) : Prop :=
  (terminalCut (s-2) ≤ a ∧
   (1<a → V (a-2) ≤ b) ∧
   (1<a → 1<az → a+az=4+2*η → φ<1 → b+bz ≠ 4+2*φ)) ∨
  (s<5/2 ∧ terminalCut (s-2)-1 ≤ a ∧
    (a<1 ∨
      (a<5/2 ∧ V (a-2)-1 ≤ b ∧
        (b<1 ∨ (b<19/8 ∧ cut (a-2) (b-2)-1 ≤ c ∧ c<1)))))

/-- A uniform description of the projected restrictions at the center. -/
def continuedCenter (τ σ η φ χ : ℝ) : Prop :=
  0≤σ ∧ σ<499/2000+3*τ/2 ∧
  0≤η ∧ η<3725/10000+3*σ/2 ∧
  (σ<3/4 → η< -4475/100000+3*σ/2) ∧
  (η<1 → 0≤φ ∧ φ<439/1000+3*η/2 ∧
    (σ<3/4 → η<3/4 → φ< -395/10000+3*η/2) ∧
    (σ<3/4 → η<3/4 → φ<11/16 → 0≤χ ∧ χ<cut η φ-1/2))

/-- Starting immediately after the first mixed congruence, all four types
    of terminal endpoint are impossible. Each coordinate equation needs
    only an ordinary congruence, with the integer lift unrestricted. -/
theorem continuation (wz tz sx sz ax az bx bz cx cz τ σ η φ χ : ℝ)
    (hw : wz<3) (ht : 2066/1000 + 2*τ < tz ∧ tz<3)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (ha : ax<3 ∧ az<3 ∧ (1<sz → cut (tz-2) (sz-2) ≤ az))
    (hb : bx<3 ∧ bz<3 ∧ (1<az → cut (sz-2) (az-2) ≤ bz))
    (hc : cz<3 ∧ (1<bz → cut (az-2) (bz-2) ≤ cz))
    (hF : terminalBranch sx ax bx cx az bz η φ)
    (hY : continuedCenter τ σ η φ χ)
    (ms : Midpoint sx σ sz) (ma : Midpoint ax η az)
    (mb : Midpoint bx φ bz) (mc : Midpoint cx χ cz) : False := by
  obtain ⟨σ0,σ1,η0,η1,η2,more⟩ := hY
  obtain ⟨sx0,sx3,sz3,sz0⟩ := hs
  obtain ⟨ax3,az3,az0⟩ := ha
  obtain ⟨bx3,bz3,bz0⟩ := hb
  obtain ⟨cz3,cz0⟩ := hc
  have hs' : 2*σ<sx+sz := by
    unfold cut at sz0
    linarith only [σ1,ht.1,hw,sz0,sx0]
  obtain ⟨se,_,_,sz1⟩ := force_wrap sx σ sz sx3 σ0 sz3 hs' ms
  specialize az0 sz1
  unfold cut at az0
  rcases hF with ⟨ax0,bx0,exclude⟩ | ⟨sx2,ax0,rest⟩
  · unfold terminalCut at ax0
    have liftA : 2*η < ax+az := by
      linarith only [η1,se,sx3,ax0,az0,ht.2]
    obtain ⟨ae,ηh,ax1,az1⟩ := force_wrap ax η az ax3 η0 az3 liftA ma
    obtain ⟨φ0,φ1,_,_⟩ := more ηh
    specialize bx0 ax1
    specialize bz0 az1
    unfold V at bx0
    unfold cut at bz0
    have liftB : 2*φ < bx+bz := by linarith only [φ1,bx0,bz0,ae,ax3,sz3]
    obtain ⟨be,φh,_,_⟩ := force_wrap bx φ bz bx3 φ0 bz3 liftB mb
    exact exclude ax1 az1 ae φh be
  · have σh : σ<3/4 := by linarith only [sx2,se,sz3]
    specialize η2 σh
    unfold terminalCut at ax0
    have liftA : 2*η < ax+az := by
      linarith only [η2,se,sx2,ax0,az0,ht.2]
    obtain ⟨ae,ηh,ax1,az1⟩ := force_wrap ax η az ax3 η0 az3 liftA ma
    rcases rest with small | ⟨ax2,bx0,rest⟩
    · linarith only [small,ax1]
    have ηs : η<3/4 := by linarith only [ae,ax2,az3]
    obtain ⟨φ0,_,φ2,last⟩ := more ηh
    specialize φ2 σh ηs
    specialize bz0 az1
    unfold V at bx0
    unfold cut at bz0
    have liftB : 2*φ < bx+bz := by linarith only [φ2,bx0,bz0,ae,ax2,sz3]
    obtain ⟨be,_,bx1,bz1⟩ := force_wrap bx φ bz bx3 φ0 bz3 liftB mb
    rcases rest with small | ⟨bx2,cx0,cx1⟩
    · linarith only [small,bx1]
    have φs : φ<11/16 := by linarith only [be,bx2,bz3]
    obtain ⟨χ0,χ1⟩ := last σh ηs φs
    specialize cz0 bz1
    unfold cut at cx0 cz0 χ1
    have liftC : 2*χ < cx+cz := by linarith only [cx0,cz0,ae,be,χ1]
    obtain ⟨_,_,cxh,_⟩ := force_wrap cx χ cz (by linarith only [cx1]) χ0 cz3 liftC mc
    linarith only [cxh,cx1]

#print axioms force_wrap
#print axioms mixed_start
#print axioms continuation

end Nested
