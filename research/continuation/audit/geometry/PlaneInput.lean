import HighInput

/- Plane clipping, its local midpoint implications, and the comparison
   between the two real-valued charge functions in plane_input.tex. -/
namespace PlaneInput
open Nested ThirdMixed
set_option maxHeartbeats 2000000

theorem mixed_start (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 0 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 14/10 ≤ t ∧ t < 1912/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3912/1000))
    (hz : cut c (z-2) ≤ u ∧ u < 3)
    (h : Midpoint t τ u) :
    t+u=4+2*τ ∧ 1+2*τ<t ∧ 2088/1000+2*τ < u ∧ τ<456/1000 := by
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

noncomputable def shear (x : ℝ) := 3*(x-1912/1000)/2+3/10
noncomputable def level (x : ℝ) := 215*x/100-3152/1000

/-- Move the translation to the center before applying the carry test.
    The original s coordinate may exceed three after translation. -/
theorem shiftCarry (wz tx tz sx sz τ σ : ℝ)
    (hw : wz<3) (ht : tx<1912/1000 ∧ tx+tz=4+2*τ)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (hσ : 15/100≤σ ∧ σ<416/1000+3*τ/2)
    (ms : Midpoint (sx+shear tx) σ sz) :
    1<sx ∧ 1<sz ∧ sx+sz=4+2*σ-shear tx := by
  obtain ⟨tx0,te⟩ := ht
  obtain ⟨sx0,sx3,sz3,sz0⟩ := hs
  let q := σ - shear tx/2
  have q0 : 0 ≤ q := by unfold q shear; linarith
  have lift : 2*q < sx+sz := by
    unfold q shear
    unfold cut at sz0
    linarith only [hw,hσ.2,te,sx0,sz0]
  have eq : Midpoint sx q sz := by
    obtain ⟨j,hj⟩ := ms
    exact ⟨j,by unfold q; linarith⟩
  obtain ⟨se,_,sx1,sz1⟩ := force_wrap sx q sz sx3 q0 sz3 lift eq
  exact ⟨sx1,sz1,by unfold q at se; linarith⟩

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
theorem excluded (wz tx tz sx sz ax az bx bz τ σ η φ : ℝ)
    (hw : wz<3) (ht : tx<1912/1000 ∧ tx+tz=4+2*τ)
    (hs : 0≤sx ∧ sx<3 ∧ sz<3 ∧ cut (wz-2) (tz-2) ≤ sz)
    (ha : 1<sx → 1<sz → ax<3 ∧ az<3 ∧ level tx+3*(sx-2)/2 ≤ ax ∧
          cut (tz-2) (sz-2) ≤ az)
    (hb : 1<sx → 1<sz → 1<ax → 1<az → bx<3 ∧ bz<3 ∧
          V (ax-2) ≤ bx ∧ cut (sz-2) (az-2) ≤ bz)
    (hσ : 15/100≤σ ∧ σ<416/1000+3*τ/2)
    (hη : 0≤η ∧ η<cut τ σ)
    (hφ : η<1 → 0≤φ ∧ φ<439/1000+3*η/2)
    (ms : Midpoint (sx+shear tx) σ sz) (ma : Midpoint ax η az)
    (mb : Midpoint bx φ bz)
    (ih : 1<sx → 1<sz → 1<ax → 1<az → ax+az=4+2*η → η<1 →
          1<bx → 1<bz → φ<1 → bx+bz ≠ 4+2*φ) : False := by
  obtain ⟨sx1,sz1,se⟩ := shiftCarry wz tx tz sx sz τ σ hw ht hs hσ ms
  specialize ha sx1 sz1
  obtain ⟨ae,η1,ax1,az1⟩ := planeCarry tx tz sx sz ax az τ σ η ht.2 se ha hη ma
  obtain ⟨bx3,bz3,bx0,bz0⟩ := hb sx1 sz1 ax1 az1
  obtain ⟨φ0,φ1⟩ := hφ η1
  unfold V at bx0
  unfold cut at bz0
  have liftB : 2*φ < bx+bz := by linarith only [φ1,bx0,bz0,ae,ha.1,hs.2.2.1]
  obtain ⟨be,φh,bx1,bz1⟩ := force_wrap bx φ bz bx3 φ0 bz3 liftB mb
  exact ih sx1 sz1 ax1 az1 ae η1 bx1 bz1 φh be

/-- The first of the twelve g knots controls the entire Q projection. -/
theorem qBound (r a : ℝ) (h : 0 ≤ r ∧ r ≤ 1/2)
    (ha : a ≤ terminalCut r-1+(1/2-r+2*r*(159/1000))/(1/2+r)) :
    a ≤ 676/1000 := by
  unfold terminalCut at ha
  have den : 0 < 1/2+r := by linarith
  have lo : (1/2-r+2*r*(159/1000))/(1/2+r) ≤ 1-1169*r/1000 := by
    rw [div_le_iff₀ den]
    nlinarith [h.1,h.2,mul_nonneg h.1 (sub_nonneg.mpr h.2)]
  linarith

theorem jumps (z a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 84/1000) (ha : 3/10 ≤ a)
    (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(9632/10000)*z+(95/100)*z^2 + 2*(429341582/2000000000) <
        (4*562/1000)*a ∧ 2*b-M-1256/1000 < 0 := by
  constructor
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · linarith

noncomputable def scalarCost (t : ℝ) :=
    61/100000 + min (855/100000) (41/1000*max 0 (level t+4895/10000)) +
    135/1000*(max 0 (level t-345/1000))^2

noncomputable def density (t : ℝ) :=
    9/10000 + 60/1000*(max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)) +
    192/1000*(max 0 (215*t/100-3497/1000))^2

theorem densityFormula (t : ℝ) :
    density t = 9/10000 + 60/1000*min (204/1000) (max 0 (level t+4895/10000)) +
                 192/1000*(max 0 (level t-345/1000))^2 := by
  have eq : max 0 (215*t/100-26625/10000)-max 0 (215*t/100-28665/10000)
      = min (204/1000) (max 0 (level t+4895/10000)) := by
    unfold level
    simp only [max_def,min_def]
    split_ifs <;> linarith
  have eh : 215*t/100-3497/1000 = level t-345/1000 := by unfold level; linarith
  unfold density
  rw [eq,eh]

theorem densityBound (t : ℝ) (ht : t ≤ 1912/1000) : density t < 86/1000 := by
  rw [densityFormula]
  have lo := le_max_left (0:ℝ) (level t-345/1000)
  have hi : max 0 (level t-345/1000) ≤ 6138/10000 := by
    rw [max_le_iff]
    unfold level
    constructor <;> linarith
  have q := min_le_left (204/1000:ℝ) (max 0 (level t+4895/10000))
  nlinarith [mul_nonneg lo (sub_nonneg.mpr hi)]

theorem densityPays (t μ : ℝ) (hm : 561/1000 < μ) :
    scalarCost t < 4*μ^3*density t := by
  rw [densityFormula]
  unfold scalarCost
  let x := max 0 (level t+4895/10000)
  let y := (max 0 (level t-345/1000))^2
  have h : 0 ≤ x := le_max_left _ _
  have k : 0 ≤ y := sq_nonneg _
  have base : 0 ≤ 9/10000 + 60/1000*min (204/1000) x + 192/1000*y := by
    have hm' : (0:ℝ) ≤ min (204/1000) x := le_min (by norm_num) h
    linarith
  have rising : (561/1000:ℝ)^3 ≤ μ^3 :=
    pow_le_pow_left₀ (by norm_num) hm.le 3
  apply lt_of_lt_of_le _ (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left rising (by norm_num : (0:ℝ) ≤ 4)) base)
  change 61/100000 + min (855/100000) (41/1000*x) + 135/1000*y <
    4*(561/1000)^3*(9/10000 + 60/1000*min (204/1000) x + 192/1000*y)
  rcases le_total (204/1000:ℝ) x with hl | hr
  · rw [min_eq_left hl]
    linarith [min_le_left (855/100000:ℝ) (41/1000*x)]
  · rw [min_eq_right hr]
    linarith [min_le_right (855/100000:ℝ) (41/1000*x)]

#print axioms mixed_start
#print axioms shiftCarry
#print axioms planeCarry
#print axioms excluded
#print axioms qBound
#print axioms jumps
#print axioms densityFormula
#print axioms densityBound
#print axioms densityPays
end PlaneInput
