import NestedMixed

/- Local arithmetic in the restricted high input. Geometric membership,
   state update and volume induction are separate arguments. -/
namespace HighInput
open Nested ThirdMixed
set_option maxHeartbeats 1800000

theorem mixed (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 456/1000 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 14/10 ≤ t ∧ t < 1912/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3912/1000))
    (hz : cut c (z-2) ≤ u ∧ u < 3)
    (h : ∃ j : ℤ, t+u = 2*τ+4*j) : False := by
  obtain ⟨j,hj⟩ := h
  obtain ⟨h₀,h₁⟩ := hτ
  obtain ⟨h₂,h₃⟩ := hz
  unfold cut at *
  rcases hx with ⟨hl,hu⟩ | ⟨hl,hu⟩
  · have h0 : 0 < (j : ℝ) := by linarith
    have h1 : (j : ℝ) < 1 := by linarith
    have h0' : 0 < j := by exact_mod_cast h0
    have h1' : j < 1 := by exact_mod_cast h1
    omega
  · have h1 : 1 < (j : ℝ) := by linarith
    have h2 : (j : ℝ) < 2 := by linarith
    have h1' : 1 < j := by exact_mod_cast h1
    have h2' : j < 2 := by exact_mod_cast h2
    omega

structure Edge (h τ : ℝ) (i : ℤ) : Prop where
  band : -1/10 ≤ h ∧ h < 88/1000
  left : (i=0 ∧ 824/1000+h+trim ≤ τ) ∨ (i=1 ∧ 1-h ≤ τ)
  right : τ < 1912/1000

theorem bounds {h τ : ℝ} {i : ℤ} (hyp : Edge h τ i) :
    724/1000 ≤ τ ∧ τ < 1912/1000 ∧ 0 ≤ i ∧ i ≤ 1 := by
  obtain ⟨⟨hh,hh'⟩,hl,hr⟩ := hyp
  unfold trim at hl
  rcases hl with ⟨rfl,hl⟩ | ⟨rfl,hl⟩
  · exact ⟨by linarith,hr,by omega,by omega⟩
  · exact ⟨by linarith,hr,by omega,by omega⟩

/-- Within a single small interval the negative defect cannot occur.
    When the defect is zero, the two endpoint lift bits agree. -/
theorem offset_sign (a b c x y z : ℝ) (l m r : ℤ)
    (hx : Edge a x l) (hy : Edge b y m) (hz : Edge c z r)
    (hac : a-c ≤ trim ∧ c-a ≤ trim)
    (h : ∃ j : ℤ, (x+2*l)+(z+2*r) = 2*(y+2*m)+4*j) :
    (x+z=2*y ∧ l=r) ∨ x+z=2*y+2 := by
  obtain ⟨j,hj⟩ := h
  obtain ⟨x0,x1,l0,l1⟩ := bounds hx
  obtain ⟨y0,y1,_,_⟩ := bounds hy
  obtain ⟨z0,z1,r0,r1⟩ := bounds hz
  let k := 2*m+2*j-l-r
  have eq : x+z = 2*y+2*(k : ℝ) := by
    unfold k
    push_cast
    linarith
  have lo : -2 < (k : ℝ) := by linarith
  have hi : (k : ℝ) < 2 := by linarith
  have lo' : -2 < k := by exact_mod_cast lo
  have hi' : k < 2 := by exact_mod_cast hi
  have hcases : k = -1 ∨ k = 0 ∨ k = 1 := by omega
  rcases hcases with hneg | heq | hpos
  · have opp : l ≠ r := by unfold k at hneg; omega
    have sum : 1824/1000 ≤ x+z := by
      rcases hx.left with ⟨hx',hx0⟩ | ⟨hx',hx0⟩ <;>
        rcases hz.left with ⟨hz',hz0⟩ | ⟨hz',hz0⟩
      · omega
      · linarith [hac.2]
      · linarith [hac.1]
      · omega
    rw [hneg] at eq
    norm_num at eq
    linarith
  · left
    refine ⟨?_,?_⟩
    · simpa [heq] using eq
    · unfold k at heq
      omega
  · right
    simpa [hpos] using eq

/-- A first mixed congruence is possible only for the lower lift. -/
theorem mixed_start (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 1/16 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 14/10 ≤ t ∧ t < 1912/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3912/1000))
    (hz : cut c (z-2) ≤ u ∧ u < 3)
    (h : Midpoint t τ u) :
    t+u=4+2*τ ∧ 9/8<t ∧ 2088/1000+2*τ < u ∧ τ<456/1000 := by
  obtain ⟨h₀,h₁⟩ := hτ
  obtain ⟨h₂,h₃⟩ := hz
  unfold cut at *
  rcases hx with ⟨hl,hu⟩ | ⟨hl,hu⟩
  · obtain ⟨e,_,_,_⟩ := force_wrap t τ u (by linarith) (by linarith) h₃ (by linarith) h
    refine ⟨e,?_,?_,?_⟩ <;> linarith
  · obtain ⟨j,hj⟩ := h
    have h1 : 1 < (j : ℝ) := by linarith
    have h2 : (j : ℝ) < 2 := by linarith
    have h1' : 1 < j := by exact_mod_cast h1
    have h2' : j < 2 := by exact_mod_cast h2
    omega

noncomputable def shear (x : ℝ) := (x-1912/1000)/15

/-- In the ordinary b window, a projection larger than the original lower
    edge by at least the trim fits both lower lifts in the changed region. -/
theorem changed_edge (s a b : ℝ) (h : 2-cut s a<88/1000)
    (hl : cut s a-1+trim ≤ b) (hu : b<1912/1000) :
    824/1000+(2-cut s a)+trim ≤ b ∧ 1-(2-cut s a) ≤ b ∧ b<cut s a := by
  unfold trim at *
  refine ⟨?_,?_,?_⟩ <;> linarith

/-- The affine translation gives a fixed cap deficit .0819 irrespective
    of the location of the first mixed endpoint. -/
theorem carry (wz tx tz sx sz ax az bx bz τ σ η φ : ℝ)
    (hw : wz<3) (ht : tx<1912/1000 ∧ tz<3 ∧ tx+tz=4+2*τ)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (ha : ax<3 ∧ az<3 ∧ (1<sx → terminalCut (sx-2) ≤ ax) ∧
          (1<sz → cut (tz-2) (sz-2) ≤ az))
    (hb : bx<3 ∧ bz<3 ∧ (1<ax → V (ax-2) ≤ bx) ∧
          (1<az → cut (sz-2) (az-2) ≤ bz))
    (hσ : 0≤σ ∧ σ<266/1000+3*τ/2)
    (hη : 0≤η ∧ η<cut τ σ-819/10000)
    (hφ : η<1 → 0≤φ ∧ φ<439/1000+3*η/2)
    (ms : Midpoint (sx+shear tx) σ sz) (ma : Midpoint ax η az)
    (mb : Midpoint bx φ bz) :
    ax+az=4+2*η ∧ 1<ax ∧ 1<az ∧ η<1 ∧ φ<1 ∧
        bx+bz=4+2*φ ∧ 1<bx ∧ 1<bz := by
  obtain ⟨tx0,_,te⟩ := ht
  obtain ⟨sx0,sx3,sz3,sz0⟩ := hs
  obtain ⟨ax3,az3,ax0,az0⟩ := ha
  obtain ⟨bx3,bz3,bx0,bz0⟩ := hb
  have sh : shear tx < 0 := by unfold shear; linarith
  have liftS : 2*σ < sx+shear tx+sz := by
    unfold cut at sz0
    unfold shear
    linarith only [hσ.2,te,hw,tx0,sx0,sz0]
  obtain ⟨se,_,sx1,sz1⟩ :=
    force_wrap (sx+shear tx) σ sz (by linarith) hσ.1 sz3 liftS ms
  specialize ax0 (by linarith only [sh,sx1])
  specialize az0 sz1
  have liftA : 2*η < ax+az := by
    have upper := hη.2
    unfold terminalCut at ax0
    unfold cut at az0 upper
    unfold shear at se
    linarith only [upper,se,sx3,ax0,az0,te]
  obtain ⟨ae,η1,ax1,az1⟩ := force_wrap ax η az ax3 hη.1 az3 liftA ma
  specialize bx0 ax1
  specialize bz0 az1
  obtain ⟨φ0,φ1⟩ := hφ η1
  unfold V at bx0
  unfold cut at bz0
  have liftB : 2*φ < bx+bz := by linarith only [φ1,bx0,bz0,ae,ax3,sz3]
  obtain ⟨be,φh,bx1,bz1⟩ := force_wrap bx φ bz bx3 φ0 bz3 liftB mb
  exact ⟨ae,ax1,az1,η1,φh,be,bx1,bz1⟩

/-- Both rate-sensitive estimates used at the interpolation breakpoints. -/
theorem jumps (z a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 144/1000) (ha : 3/10 ≤ a)
    (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(9632/10000)*z+(95/100)*z^2 + 2*(282286245/2000000000) <
        (4*562/1000)*a ∧ 2*b-M-1256/1000 < 0 := by
  constructor
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · linarith

theorem charge (μ : ℝ) (hm : 561/1000 < μ) :
    163/10000 < (13/1000)*(4*μ^2) := by
  nlinarith [sq_nonneg (μ-561/1000)]

#print axioms mixed
#print axioms bounds
#print axioms offset_sign
#print axioms mixed_start
#print axioms changed_edge
#print axioms carry
#print axioms jumps
#print axioms charge

end HighInput
