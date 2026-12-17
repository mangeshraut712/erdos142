import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Local inequalities for the signed torus construction in geometry_rim.tex.
   The implications assume the indicated branch memberships. The potential,
   induction and asymptotic comparisons remain written arguments. -/
namespace RimInput
set_option maxHeartbeats 2000000

noncomputable def cut (v r : ℝ) := (51+150*r-10*v)/100
noncomputable def V (r : ℝ) := (564+1414*r)/1000
noncomputable def U (r : ℝ) := (676+1169*r)/1000
noncomputable def trim : ℝ := 1/1000000000
def Midpoint (x y z : ℝ) : Prop := ∃ j : ℤ, x+z = 2*y + 4*j

theorem negative_range (v w τ : ℝ)
    (hv : -1 ≤ v) (hw : w < 0)
    (hl : 0 ≤ τ) (hu : τ < cut v w) :
    -41/100 < w ∧ τ < 61/100 ∧ 139/100 < 2-cut v w := by
  unfold cut at *
  refine ⟨?_,?_,?_⟩ <;> linarith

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

theorem mixed_start (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 0 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 145/100 ≤ t ∧ t < 1886/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3886/1000))
    (hz : cut c (z-2) ≤ u ∧ u < 3)
    (h : Midpoint t τ u) :
    t+u=4+2*τ ∧ 1+2*τ<t ∧ 2114/1000+2*τ < u ∧ τ<443/1000 := by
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

noncomputable def shear (x : ℝ) := 3*(x-1886/1000)/2+41/100
noncomputable def level (x : ℝ) := 215*x/100-29185/10000

noncomputable def rim (x : ℝ) := max 0 (shear x - 14/100)
noncomputable def cap (x : ℝ) := max (444/1000+3*x/2) ((1423+4300*x)/3000)

theorem rimBounds (x t : ℝ) (hx : x≤1886/1000) (ht : x≤t) :
    0 ≤ rim x ∧ rim x ≤ 27/100 ∧ rim x ≤ rim t ∧ level x+3/4 < 2 := by
  unfold rim shear level
  refine ⟨le_max_left _ _,max_le (by norm_num) (by linarith),
      max_le (le_max_left _ _) (le_trans ?_ (le_max_right _ _)),by linarith⟩
  linarith

/-- Move the translation to the center before applying the carry test.
    The original s coordinate may exceed three after translation. -/
theorem shiftCarry (wz tx tz sx sz τ σ : ℝ)
    (hw : wz<3) (ht : tx<1886/1000 ∧ tx+tz=4+2*τ ∧ tz<3)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (hσ : 7/100≤σ ∧ σ<4955/10000+3*τ/2)
    (hr : sx < 1-rim tx ∨ 1 < sx ∧ sx < 3-rim tx)
    (ms : Midpoint (sx+shear tx) σ sz) :
    1<sx ∧ 1<sz ∧ sx+sz=4+2*σ-shear tx := by
  obtain ⟨tx0,te,tz0⟩ := ht
  obtain ⟨sx0,sx3,sz3,sz0⟩ := hs
  let q := σ - shear tx/2
  have d0 : 0 ≤ rim tx ∧ rim tx ≤ 27/100 := by
    obtain ⟨h1,h2,_,_⟩ := rimBounds tx tx tx0.le le_rfl
    exact ⟨h1,h2⟩
  have q0 : -(rim tx) ≤ 2*q := by
    have bound : shear tx - 14/100 ≤ rim tx := le_max_right _ _
    unfold q
    linarith [hσ.1]
  have lift : 2*q < sx+sz := by
    unfold q shear
    unfold cut at sz0
    linarith only [hw,hσ.2,te,sx0,sz0]
  have eq : Midpoint sx q sz := by
    obtain ⟨j,hj⟩ := ms
    exact ⟨j,by unfold q; linarith⟩
  obtain ⟨j,hj⟩ := eq
  have h1 : 0 < (j : ℝ) := by linarith
  have h2 : (j : ℝ) < 2 := by linarith [d0.2]
  have h1' : 0 < j := by exact_mod_cast h1
  have h2' : j < 2 := by exact_mod_cast h2
  have h3 : j=1 := by omega
  subst j
  norm_num at hj
  rcases hr with hsx | ⟨hsx,hsu⟩
  · linarith
  · refine ⟨hsx,by linarith,?_⟩
    unfold q at hj
    linarith

/-- The rising plane cancels the x dependence exactly. A point of Q
    cannot be the x endpoint, since it would have ax<1. -/
theorem planeCarry (tx tz sx sz ax az τ σ η : ℝ)
    (ht : tx+tz=4+2*τ)
    (hs : sx+sz=4+2*σ-shear tx)
    (ha : ax<3 ∧ az<3 ∧ level tx+3*(sx-2)/2 ≤ ax ∧
          cut (tz-2) (sz-2) ≤ az)
    (hη : 0≤η ∧ η<cut τ σ) (ma : Midpoint ax η az) :
    ax+az=4+2*η ∧ η<1 ∧ 1<ax ∧ 1<az := by
  obtain ⟨ax3,az3,ax0,az0⟩ := ha
  have lo : 2*cut τ σ ≤ ax+az := by
    unfold level at ax0
    unfold shear at hs
    unfold cut at az0 ⊢
    linarith only [ht,hs,ax0,az0]
  exact force_wrap ax η az ax3 hη.1 az3 (by linarith [hη.2]) ma

/-- Work with successively activated branches. The final hypothesis is
    exactly the positive-wrap exclusion passed down by induction. -/
theorem capSum (ax az bx bz sz tz η : ℝ)
    (ha : ax<3 ∧ ax+az=4+2*η) (ht : sz<3 ∧ tz<3)
    (hz : cut (tz-2) (sz-2) ≤ az)
    (hx : V (ax-2) ≤ bx) (hb : cut (sz-2) (az-2) ≤ bz) :
    cap η*2 ≤ bx+bz := by
  unfold V at hx
  unfold cut at hb hz
  unfold cap
  rw [max_mul_of_nonneg _ _ (by norm_num : (0:ℝ) ≤ 2)]
  refine max_le ?_ ?_ <;> linarith [ha.1,ha.2,ht.1,ht.2]

theorem excluded (wz tx tz sx sz ax az bx bz τ σ η φ : ℝ)
    (hw : wz<3) (ht : tx<1886/1000 ∧ tx+tz=4+2*τ ∧ tz<3)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (ha : 1<sx → 1<sz → ax<3 ∧ az<3 ∧ level tx+3*(sx-2)/2 ≤ ax ∧
          cut (tz-2) (sz-2) ≤ az)
    (hb : 1<sx → 1<sz → 1<ax → 1<az → bx<3 ∧ bz<3 ∧
          V (ax-2) ≤ bx ∧ cut (sz-2) (az-2) ≤ bz)
    (hσ : 7/100≤σ ∧ σ<4955/10000+3*τ/2)
    (hr : sx < 1-rim tx ∨ 1 < sx ∧ sx < 3-rim tx)
    (hη : 0≤η ∧ η<cut τ σ)
    (hφ : η<1 → 0≤φ ∧ φ<cap η)
    (ms : Midpoint (sx+shear tx) σ sz) (ma : Midpoint ax η az)
    (mb : Midpoint bx φ bz)
    (ih : 1<sx → 1<sz → 1<ax → 1<az → ax+az=4+2*η → η<1 →
          1<bx → 1<bz → φ<1 → bx+bz ≠ 4+2*φ) : False := by
  obtain ⟨sx1,sz1,se⟩ := shiftCarry wz tx tz sx sz τ σ hw ht hs hσ hr ms
  specialize ha sx1 sz1
  obtain ⟨ae,η1,ax1,az1⟩ := planeCarry tx tz sx sz ax az τ σ η ht.2.1 se ha hη ma
  obtain ⟨bx3,bz3,bx0,bz0⟩ := hb sx1 sz1 ax1 az1
  obtain ⟨φ0,φ1⟩ := hφ η1
  have bound := capSum ax az bx bz sz tz η ⟨ha.1,ae⟩ ⟨hs.2.2.1,ht.2.2⟩ ha.2.2.2 bx0 bz0
  have liftB : 2*φ < bx+bz := by linarith only [φ1,bound]
  obtain ⟨be,φh,bx1,bz1⟩ := force_wrap bx φ bz bx3 φ0 bz3 liftB mb
  exact ih sx1 sz1 ax1 az1 ae η1 bx1 bz1 φh be

structure Offset (h τ : ℝ) (i : ℤ) : Prop where
  band : -110/1000 ≤ h ∧ h < 114/1000
  left : (i=0 ∧ 772/1000+h+trim ≤ τ) ∨ (i=1 ∧ 1-h ≤ τ)
  right : τ < 1886/1000

theorem bounds {h τ : ℝ} {i : ℤ} (hyp : Offset h τ i) :
    662/1000 ≤ τ ∧ τ < 1886/1000 ∧ 0 ≤ i ∧ i ≤ 1 := by
  obtain ⟨⟨hh,hh'⟩,hl,hr⟩ := hyp
  unfold trim at hl
  rcases hl with ⟨rfl,hl⟩ | ⟨rfl,hl⟩
  · exact ⟨by linarith,hr,by omega,by omega⟩
  · exact ⟨by linarith,hr,by omega,by omega⟩

/-- Within a single small interval the negative defect cannot occur.
    When the defect is zero, the two endpoint lift bits agree. -/
theorem offset_sign (a b c x y z : ℝ) (l m r : ℤ)
    (hx : Offset a x l) (hy : Offset b y m) (hz : Offset c z r)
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
    have sum : 1772/1000 ≤ x+z := by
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

/-- At a low center the real high indices still have correct midpoint. -/
theorem outerCenter (x y z : ℝ)
    (hx : 1 < x ∧ x < 3) (hy : 0 ≤ y ∧ y < 1) (hz : 1 < z ∧ z < 3)
    (h : Midpoint x y z) : (x-2)+(z-2) = 2*y := by
  obtain ⟨j,hj⟩ := h
  have hj0 : 0 < (j:ℝ) := by linarith
  have hj2 : (j:ℝ) < 2 := by linarith
  have h₀ : 0 < j := by exact_mod_cast hj0
  have h₂ : j < 2 := by exact_mod_cast hj2
  have h₁ : j=1 := by omega
  subst j
  norm_num at hj
  linarith

/-- In the signed case one cannot infer that both inputs are high.
    The induction is used on the *entire* P block. -/
theorem signedCenter (a b c t τ u : ℝ)
    (hs : a+c = 2*b) (hx : a ≤ t ∧ t < 3)
    (hy : -41/100 < τ ∧ τ < b) (hz : c ≤ u ∧ u < 3)
    (h : Midpoint t τ u) (ih : t+u ≠ 4+2*τ) : False := by
  obtain ⟨j,hj⟩ := h
  have hj0 : 0 < (j:ℝ) := by linarith
  have hj2 : (j:ℝ) < 2 := by linarith
  have h₀ : 0 < j := by exact_mod_cast hj0
  have h₂ : j < 2 := by exact_mod_cast hj2
  have h₁ : j=1 := by omega
  subst j
  norm_num at hj
  exact ih (by linarith)

theorem signedMidpoint (a b c x y z : ℝ) (i j k : ℤ)
    (hs : a+c = 2*b) (hx : a-1 ≤ x ∧ x < a)
    (hy : b-1 ≤ y ∧ y < b) (hz : c-1 ≤ z ∧ z < c)
    (hi : 0 ≤ i ∧ i ≤ 1) (hk : 0 ≤ k ∧ k ≤ 1)
    (h : Midpoint (x+2*i) (y+2*j) (z+2*k)) :
    x+z=2*y ∧ i=k := by
  obtain ⟨l,hl⟩ := h
  have h1 : -1 < ((i+k-2*j-2*l : ℤ):ℝ) := by push_cast; linarith
  have h2 : ((i+k-2*j-2*l : ℤ):ℝ) < 1 := by push_cast; linarith
  have h₁ : -1 < i+k-2*j-2*l := by exact_mod_cast h1
  have h₂ : i+k-2*j-2*l < 1 := by exact_mod_cast h2
  have h₃ : ((i+k-2*j-2*l : ℤ):ℝ) = 0 := by
    exact_mod_cast (by omega : i+k-2*j-2*l=0)
  push_cast at h₃
  exact ⟨by linarith,by omega⟩

theorem lowProjection (x a : ℝ) (hx : -41/100 < x ∧ x < 0 ∧ a-1 ≤ x) :
    1 < x+2 ∧ a < x+2 := by
  constructor <;> linarith

theorem terminalSeparation (x y b : ℝ) (i : ℤ)
    (hx : 0 ≤ x ∧ x < 1/2) (hy : 0 ≤ y ∧ y < 1)
    (hb : -1 < b ∧ b < 1) (h : Midpoint (2+x) (y+2*i) (2+b)) :
    x+b=2*y ∧ -1/2 < b := by
  obtain ⟨j,hj⟩ := h
  have h1 : 0 < ((i+j:ℤ):ℝ) := by push_cast; linarith
  have h2 : ((i+j:ℤ):ℝ) < 2 := by push_cast; linarith
  have h₁ : 0 < i+j := by exact_mod_cast h1
  have h₂ : i+j < 2 := by exact_mod_cast h2
  have h₃ : ((i+j : ℤ):ℝ) = 1 := by exact_mod_cast (by omega : i+j=1)
  push_cast at h₃
  constructor <;> linarith

theorem terminalRectangle (a b v : ℝ) (hb : b < (a-676/1000)/(1169/1000))
    (hv : a ≤ v ∧ v ≤ 308/1000) : U b < v ∧ V v < 1 := by
  unfold U V
  constructor <;> linarith

/-- Chord of the positive part on [-a,b] exceeds zero by at most width/4. -/
theorem corner (a b : ℝ) (h : 0 < a+b) : a*b/(a+b) ≤ (a+b)/4 := by
  rw [div_le_iff₀ h]
  nlinarith [sq_nonneg (a-b)]

theorem support (r a s : ℝ) (hr : 0 ≤ r) (ha : 0 ≤ a)
    (hs : V a-1+2/1000000 ≤ s ∧ s ≤ -2/1000000) :
    a<309/1000 ∧ V a<1 ∧ 0<V a-s ∧ V a-s≤1-2/1000000 ∧
    (165660+249985*r-81744*a)/1000000 > 14/100 := by
  unfold V at hs ⊢
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem witnesses (a s E : ℝ) (ha : 0 ≤ a) (he : 0 ≤ E)
    (hs : V a-1+2/1000000 ≤ s ∧ s ≤ -2/1000000 ∧ -218/1000≤s) :
    E≥s+1/1000000 ∧ 1/2≥(V a-s)/2+1/1000000 ∧
    s<V a ∧ s+4>3 ∧ s+2<2 := by
  unfold V at hs ⊢
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

/-- All projected centers, including negative ones, lie in this interval.
    No case split by sign is required in the first-lift congruence. -/
theorem widthOne (a b c x y z : ℝ) (j : ℤ)
    (hv : a+c=2*b) (hx : V a - 1 ≤ x ∧ x < V a)
    (hy : V b - 1 ≤ y ∧ y < V b) (hz : V c - 1 ≤ z ∧ z < V c)
    (he : x+z=2*y + 2*j) : x+z=2*y := by
  unfold V at *
  have j0 : -1 < (j:ℝ) := by linarith
  have j1 : (j:ℝ) < 1 := by linarith
  have h0 : -1 < j := by exact_mod_cast j0
  have h1 : j < 1 := by exact_mod_cast j1
  have h : j=0 := by omega
  subst j
  simpa using he

/-- At the second lift the real identity uses both lower endpoints. -/
theorem secondLift (a b x y z : ℝ)
    (hx : -218/1000 ≤ x ∧ x ≤ 563999/1000000 ∧ V a-1 ≤ x)
    (hy : -218/1000 ≤ y ∧ y < V b) (hb : 0 ≤ b ∧ b < 3/4)
    (hz : -41/100 < z ∧ z < 3 ∧ V (2*b-a) ≤ z)
    (he : Midpoint x y z) :
    x+z=2*y ∧ 2*(V b-y) ≤ V a-x ∧ 0 < y := by
  obtain ⟨j,hj⟩ := he
  unfold V at *
  have j0 : -1 < (j:ℝ) := by linarith
  have j1 : (j:ℝ) < 1 := by linarith
  have h0 : -1 < j := by exact_mod_cast j0
  have h1 : j < 1 := by exact_mod_cast j1
  have h : j=0 := by omega
  subst j
  norm_num at hj
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem scalarDomain (r a : ℝ) (hr : 0 ≤ r)
    (ha : 0 ≤ a ∧ a ≤ 308/1000) (hu : 1169*r ≤ 324 + 1000*a) :
    U r-1 ≤ a ∧ a < U r ∧ V a < 1 := by
  unfold U V
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem signedLength (a b z : ℝ) (h : a ≤ b) (hz : z≥V b-1+2/1000000) :
    z≥V a-1+2/1000000 := by
  unfold V at *
  linarith

theorem jumps (z s a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 108/1000) (hs : 0 ≤ s ∧ s ≤ 67/1000)
    (ha : 36/100 ≤ a) (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(9657/10000)*z+(90/100)*z^2 + 2*(497981927/2000000000) <
        (4*563/1000)*a ∧
    2*(9657/10000)*s+(90/100)*s^2 + 2*(497981927/2000000000) <
        (4*563/1000)*2*(18/100) ∧ 2*b-M-1249/1000 < 0 := by
  refine ⟨?_,?_,?_⟩
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · nlinarith [hs.1,hs.2,mul_nonneg hs.1 (sub_nonneg.mpr hs.2)]
  · linarith

/-- The first of the twelve g knots controls the entire Q projection. -/
theorem qBound (r a : ℝ) (h : 0 ≤ r ∧ r ≤ 1/2)
    (ha : a ≤ U r-1+(1/2-r+2*r*(159/1000))/(1/2+r)) :
    a ≤ 676/1000-513*r/1000 := by
  unfold U at ha
  have den : 0 < 1/2+r := by linarith
  have lo : (1/2-r+2*r*(159/1000))/(1/2+r) ≤ 1-1682*r/1000 := by
    rw [div_le_iff₀ den]
    nlinarith [h.1,h.2,mul_nonneg h.1 (sub_nonneg.mpr h.2)]
  linarith

/-- Cell width estimates at fixed a, with already rounded endpoints.
    These imply the inequalities for h and q in the comparison. -/
theorem cellHigh (r a A t l u b c d : ℝ)
    (hr : -1 ≤ r ∧ r ≤ 1) (ha : l ≤ a ∧ a ≤ u ∧ U r ≤ a)
    (hf : a < t+3*r/2 ∨ 1-d ≤ r) (ht : t ≤ A)
    (hb : b ≤ (l-A)/(3/2)) (hc : (u-676/1000)/(1169/1000) ≤ c) :
    max (-1) (min b (1-d)) ≤ r ∧ r ≤ min 1 c := by
  unfold U at ha
  refine ⟨max_le hr.1 ?_,le_min hr.2 (by linarith [ha.2.1,ha.2.2])⟩
  rcases hf with he|he
  · exact le_trans (min_le_left _ _) (by linarith [ha.1])
  · exact le_trans (min_le_right _ _) he

theorem cellLow (r a A t l u b c d : ℝ)
    (hr : 0 ≤ r ∧ r ≤ 1/2)
    (ha : l ≤ a ∧ a ≤ u ∧ U r-1 ≤ a ∧ a ≤ 676/1000-513*r/1000)
    (hf : a < t+3*r/2) (ht : t ≤ A)
    (hb : b ≤ (l-A)/(3/2)) (hc : (u+324/1000)/(1169/1000) ≤ c)
    (hd : (676/1000-l)/(513/1000) ≤ d) :
    max 0 b ≤ r ∧ r ≤ min (1/2) (min c d) := by
  unfold U at ha
  refine ⟨max_le hr.1 ?_,le_min hr.2 (le_min ?_ ?_)⟩ <;>
    linarith [ha.1,ha.2.1,ha.2.2.1,ha.2.2.2]

#print axioms negative_range
#print axioms force_wrap
#print axioms mixed_start
#print axioms rimBounds
#print axioms capSum
#print axioms shiftCarry
#print axioms planeCarry
#print axioms excluded
#print axioms bounds
#print axioms offset_sign
#print axioms outerCenter
#print axioms signedCenter
#print axioms signedMidpoint
#print axioms lowProjection
#print axioms terminalSeparation
#print axioms terminalRectangle
#print axioms corner
#print axioms support
#print axioms witnesses
#print axioms widthOne
#print axioms secondLift
#print axioms scalarDomain
#print axioms signedLength
#print axioms jumps
#print axioms qBound
#print axioms cellHigh
#print axioms cellLow
end RimInput
