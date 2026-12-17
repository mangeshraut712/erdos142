import ThirdSupport

/- Congruence and order calculations for the extra lift in third_window.tex.
   X, Y, Z are real coordinates, taken in their indicated ranges.
   No torus membership or volume claim is included in this file. -/
namespace ThirdMixed

def Midpoint (x y z : ℝ) : Prop := ∃ j : ℤ, x+z = 2*y + 4*j

/-- A lift by two on the first endpoint and a high threshold on
    the other endpoint force a positive lift there as well. -/
theorem lifted (x y z lx ly lz : ℝ)
    (hx : 0 ≤ x ∧ x < 1) (hy : 0 ≤ y ∧ y < 2) (hz : 0 ≤ z ∧ z < 3)
    (h : Midpoint (2+x) y z)
    (hlo : lx-1 ≤ x) (hmid : y < ly) (hhi : lz ≤ z) (hlin : lx+lz = 2*ly) :
    z = 2+2*y-x ∧ 1 < z ∧ 2*y < 1+x ∧ y < 1 := by
  obtain ⟨j,hj⟩ := h
  obtain ⟨hx0,hx1⟩ := hx
  obtain ⟨hy0,hy2⟩ := hy
  obtain ⟨hz0,hz3⟩ := hz
  have h0 : 0 < (j : ℝ) := by linarith
  have h2 : (j : ℝ) < 2 := by linarith
  have h0' : 0 < j := by exact_mod_cast h0
  have h2' : j < 2 := by exact_mod_cast h2
  have hj1 : j = 1 := by omega
  subst j
  norm_num at hj
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem real_midpoint (x y z : ℝ)
    (hx : 0 ≤ x ∧ x < 1) (hy : 0 ≤ y ∧ y < 2) (hz : 0 ≤ z ∧ z < 3)
    (h : Midpoint x y z) : x+z = 2*y := by
  obtain ⟨j,hj⟩ := h
  obtain ⟨hx0,hx1⟩ := hx
  obtain ⟨hy0,hy2⟩ := hy
  obtain ⟨hz0,hz3⟩ := hz
  have h0 : -1 < (j : ℝ) := by linarith
  have h2 : (j : ℝ) < 1 := by linarith
  have h0' : -1 < j := by exact_mod_cast h0
  have h2' : j < 1 := by exact_mod_cast h2
  have hj1 : j = 0 := by omega
  subst j
  simpa using hj

noncomputable def U (r : ℝ) : ℝ := (676+1169*r)/1000
noncomputable def V (a : ℝ) : ℝ := (564+1414*a)/1000

open ThirdSupport in
/-- The last comparison is the q-star ordering in the third-lift case.
    B is scaled by one million. -/
theorem transfer (r₀ r₁ r₂ a₀ a₁ t₂ u₀ u₁ s₂ e₀ e₁ l₂ : ℝ)
    (hr : r₀+r₂ = 2*r₁)
    (ha₀ : 0 ≤ a₀ ∧ a₀ < 1) (ha₁ : 0 ≤ a₁ ∧ a₁ < 2)
    (ht₂ : 0 ≤ t₂ ∧ t₂ < 3)
    (hat : Midpoint (2+a₀) a₁ t₂)
    (hau : U r₀-1 ≤ a₀) (hay : a₁ < U r₁) (haz : U r₂ ≤ t₂)
    (hu₀ : 0 ≤ u₀ ∧ 8*u₀ < 3) (hu₁ : 0 ≤ u₁ ∧ u₁ < 2)
    (hs₂ : 1 < t₂ → 0 ≤ s₂ ∧ s₂ < 3 ∧ V (t₂-2) ≤ s₂)
    (hus : Midpoint (2+u₀) u₁ s₂)
    (huv : V a₀-1 ≤ u₀) (huy : a₁ < 1 → u₁ < V a₁)
    (he₀ : 0 ≤ e₀ ∧ e₀ < 1) (he₁ : 0 ≤ e₁ ∧ e₁ < 2)
    (hl₂ : 1 < t₂ → 1 < s₂ →
      0 ≤ l₂ ∧ l₂ < 3 ∧ B (t₂-2) (s₂-2) ≤ 1000000*l₂)
    (hel : Midpoint e₀ e₁ l₂) :
    1 < t₂ ∧ a₁ < 1 ∧ 1 < s₂ ∧ 4*u₁ < 3 ∧
    e₀+l₂ = 2*e₁ ∧ 2*(B a₁ u₁-1000000*e₁) ≤ B a₀ u₀-1000000*e₀ := by
  have hU : U r₀ + U r₂ = 2*U r₁ := by unfold U; linarith
  obtain ⟨ht,hth,_,hal⟩ := lifted _ _ _ _ _ _ ha₀ ha₁ ht₂ hat hau hay haz hU
  obtain ⟨hs0,hs3,hv⟩ := hs₂ hth
  have hV : V a₀ + V (t₂-2) = 2*V a₁ := by unfold V; linarith
  have hu : 0 ≤ u₀ ∧ u₀ < 1 := ⟨hu₀.1, by linarith [hu₀.2]⟩
  obtain ⟨hs,hsh,hub,_⟩ :=
    lifted _ _ _ _ _ _ hu hu₁ ⟨hs0,hs3⟩ hus huv (huy hal) hv hV
  obtain ⟨hl0,hl3,hB⟩ := hl₂ hth hsh
  have he := real_midpoint _ _ _ he₀ he₁ ⟨hl0,hl3⟩ hel
  refine ⟨hth,hal,hsh,?_,he,?_⟩
  · linarith [hu₀.2]
  · unfold B at hB ⊢
    linarith

#print axioms lifted
#print axioms real_midpoint
#print axioms transfer
end ThirdMixed
