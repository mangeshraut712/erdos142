import ThirdMixed

/- Successive positive-wrap tests for the deeper negative region.
    This verifies local real-variable comparisons only. All potential
   and volume arguments in nested.tex are separate written arguments. -/
namespace Nested

set_option maxHeartbeats 1500000

noncomputable def cut (v r : ℝ) := (5+15*r-v)/10
def innerScaled (a u : ℝ) := 500000-100000*a+1500000*u
noncomputable def trim : ℝ := 1/1000000000

theorem negative_range (v w τ : ℝ)
    (hv : -1 ≤ v) (hw : w < 0)
    (hl : 467/1000 ≤ τ) (hu : τ < cut v w) :
    -2/5 < w ∧ τ < 3/5 ∧ 7/5 < 2-cut v w := by
  unfold cut at *
  refine ⟨?_,?_,?_⟩ <;> linarith

/-- On the actual lift the required local inequalities are different. -/
theorem mixed (a b c x y z t τ u : ℝ)
    (hv : a+c = 2*b) (hw : x+z = 2*y+4)
    (hτ : 467/1000 ≤ τ ∧ τ < cut b y)
    (hx : (cut a x - 14/10 ≤ t ∧ t < 1934/1000) ∨
          (cut a x + 1 ≤ t ∧ t < 3934/1000))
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

structure Offset (h τ : ℝ) (i : ℤ) : Prop where
  band : -1/10 ≤ h ∧ h < 66/1000
  left : (i=0 ∧ 868/1000+h+trim ≤ τ) ∨ (i=1 ∧ 1-h ≤ τ)
  right : τ < 1934/1000

theorem bounds {h τ : ℝ} {i : ℤ} (hyp : Offset h τ i) :
    768/1000 ≤ τ ∧ τ < 1934/1000 ∧ 0 ≤ i ∧ i ≤ 1 := by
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
    have sum : 1868/1000 ≤ x+z := by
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

open ThirdSupport in
theorem deeper_ceilings (a r u : ℝ) (h : Low r a u) (hr : r ≤ 1/2) :
    C₁ r a u + 1800 ≤ innerScaled a u ∧ 467300 + 1800 ≤ innerScaled a u ∧
    C₂ r a u + 1800 ≤ innerScaled a u ∧ 460000 + 1800 ≤ innerScaled a u := by
  obtain ⟨r0,r1,a0,a1,au,u0,ud,uv,_⟩ := h
  unfold C₁ C₂ innerScaled
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

open ThirdMixed

theorem signed_midpoint (x y z : ℝ)
    (hx : 0 ≤ x ∧ x < 1) (hy : 0 ≤ y ∧ y < 13/8)
    (hz : -2/5 < z ∧ z < 3) (h : Midpoint x y z) :
    x+z=2*y := by
  obtain ⟨j,hj⟩ := h
  have lo : -1 < (j : ℝ) := by linarith [hx.1,hy.2,hz.1]
  have hi : (j : ℝ) < 1 := by linarith [hx.2,hy.1,hz.2]
  have lo' : -1 < j := by exact_mod_cast lo
  have hi' : j < 1 := by exact_mod_cast hi
  have z0 : j=0 := by omega
  simpa [z0] using hj

/-- The second lift has a real inner midpoint even if the high
    representative is negative. -/
theorem second_lift (a b t x y z : ℝ)
    (ha : a < 1/2) (ht : t=2+2*b-a) (ht' : t<3)
    (hx : 0 ≤ x ∧ x < 1) (hy : 0 ≤ y ∧ y < V b)
    (hz : -2/5 < z ∧ z < 3 ∧ V (t-2) ≤ z)
    (h : Midpoint x y z) :
    x+z=2*y ∧ 2*(V b-y) ≤ V a-x := by
  have small : y < 13/8 := by
    have h' := hy.2
    unfold V at h'
    linarith
  have he := signed_midpoint _ _ _ hx ⟨hy.1,small⟩ ⟨hz.1,hz.2.1⟩ h
  refine ⟨he,?_⟩
  have hv := hz.2.2
  unfold V at hv ⊢
  linarith

/-- The third-lift congruences, with the signed range on both
    potentially affected high coordinates. -/
theorem third_lift (a b t x y z p q s : ℝ)
    (ha : a < 1/2) (hb : 0 ≤ b) (ht : t=2+2*b-a)
    (hx : 0 ≤ x ∧ x < 3/8) (hxl : V a - 1 ≤ x)
    (hy : 0 ≤ y ∧ y < V b)
    (hz : z < 3 ∧ V (t-2) ≤ z) (h : Midpoint (2+x) y z)
    (hp : 0 ≤ p ∧ p < 1) (hq : 0 ≤ q ∧ 1000000*q < innerScaled b y)
    (hs : 1 < z → -2/5 < s ∧ s < 3 ∧ innerScaled (t-2) (z-2) ≤ 1000000*s)
    (hh : Midpoint p q s) :
    3/2 < t ∧ 13/8 < z ∧ y < 11/16 ∧ p+s=2*q ∧
    2*(innerScaled b y-1000000*q) ≤ innerScaled a x-1000000*p := by
  have hv : V a + V (t-2)=2*V b := by unfold V; linarith
  obtain ⟨j,hj⟩ := h
  have lo : 0 < (j : ℝ) := by linarith [hz.2,hy.2]
  have hi : (j : ℝ) < 2 := by linarith [hz.1,hx.2,hy.1]
  have lo' : 0 < j := by exact_mod_cast lo
  have hi' : j < 2 := by exact_mod_cast hi
  have one : j=1 := by omega
  rw [one] at hj
  norm_num at hj
  have z0 : 13/8 < z := by linarith [hx.2,hy.1]
  have y1 : y < 11/16 := by linarith [hx.2,hz.1]
  obtain ⟨hs0,hs3,hB⟩ := hs (by linarith)
  have q1 : q < 13/8 := by
    have htq := hq.2
    unfold innerScaled at htq
    linarith
  have he := signed_midpoint _ _ _ hp ⟨hq.1,q1⟩ ⟨hs0,hs3⟩ hh
  refine ⟨by linarith,z0,y1,he,?_⟩
  unfold innerScaled at hB ⊢
  linarith

/-- The two additional jump bounds after division by the profile scale.
    In the first inequality we clear the factor 4 times 0.561. -/
theorem derivative_jumps (z a b M : ℝ)
    (hz : 0 ≤ z ∧ z ≤ 133/1000) (ha : 1/5 ≤ a)
    (hb : b ≤ 127/100) (hM : 7/5 ≤ M) :
    2*(97865/100000)*z+(95/100)*z^2 + 2*(51191730/2000000000) < (4*561/1000)*a ∧
    2*b-M-1258/1000 < 0 := by
  constructor
  · nlinarith [hz.1,hz.2,mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]
  · linarith

#print axioms derivative_jumps
#print axioms negative_range
#print axioms mixed
#print axioms bounds
#print axioms offset_sign
#print axioms deeper_ceilings
#print axioms signed_midpoint
#print axioms second_lift
#print axioms third_lift

end Nested
