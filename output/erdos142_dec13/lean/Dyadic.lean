import Universal

/-!
Separate all near-doubling pairs by a common shift of the logarithmic scale.
An arbitrary free set far enough to the right then has two disjoint parts
which can separately be joined to any free subset of the fixed prefix.
-/
open MeasureTheory Set OAI.Erdos3
open scoped ENNReal BigOperators
namespace PrivateAudit.Dyadic
noncomputable section

def height (x : ℕ) : ℝ := Real.log (x : ℝ) / Real.log 2
def slot (t : ℝ) (x : ℕ) : ℤ := ⌊height x - t⌋
def colour (t : ℝ) (x : ℕ) : ℤ := slot t x % 2

private theorem one_floor {u v t d : ℝ} (ht : t ∈ Icc (0:ℝ) (1/2)) (hd : d ≤ 1/2)
    (he : t ∉ Ioo (u - (⌊u⌋:ℝ) - d) (u - (⌊u⌋:ℝ) + d))
    (hu : v ≤ u+1) (hl : u+1-d ≤ v) :
    ⌊v-t⌋ = ⌊u-t⌋ + (1:ℤ) := by
  have ha := Int.floor_le u
  have hb := Int.lt_floor_add_one u
  have hm := Int.lt_floor_add_one (u-t)
  have hn := Int.floor_le (u-t)
  have hc : (⌊u-t⌋:ℝ) + d ≤ u-t := by
    by_cases h : t ≤ u - (⌊u⌋:ℝ)
    · have eq : ⌊u-t⌋ = ⌊u⌋ := Int.floor_eq_iff.mpr ⟨by linarith,by linarith [ht.1]⟩
      rw [eq]
      by_contra! bad
      exact he ⟨by linarith,by linarith⟩
    · have eq : ⌊u-t⌋ = ⌊u⌋ - 1 := by
        apply Int.floor_eq_iff.mpr
        push_cast
        constructor <;> linarith [ht.2]
      rw [eq]
      push_cast
      linarith [ht.2]
  apply Int.floor_eq_iff.mpr
  push_cast
  constructor <;> linarith

theorem shifted {S : Set ℕ} (d : ℕ → ℝ)
    (hp : ∀ i ∈ S, 0 ≤ d i)
    (hs : ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S → ∑ i ∈ F, d i < 1/4) :
    ∃ t ∈ Icc (0:ℝ) (1/2), ∀ x ∈ S, ∀ y,
      height y ≤ height x + 1 → height x + 1 - d x ≤ height y →
      slot t y = slot t x + 1 := by
  classical
  let u (x : ℕ) := height x - (⌊height x⌋:ℝ)
  let U (i : S) := Ioo (u i - d i) (u i + d i)
  have h₁ : ¬ Icc (0:ℝ) (1/2) ⊆ ⋃ i : S, U i := by
    intro sub
    obtain ⟨F,hF⟩ := isCompact_Icc.elim_finite_subcover U (fun _ => isOpen_Ioo) sub
    have h₂ : ∑ i ∈ F, d i < 1/4 := by
      have his : ((F.image Subtype.val : Finset ℕ) : Set ℕ) ⊆ S := by
        intro x hx
        obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hx
        exact i.property
      have h := hs (F.image Subtype.val) his
      rw [Finset.sum_image (fun i _ j _ eq => Subtype.ext eq)] at h
      exact h
    have h₃ := (measure_mono (μ:=volume) hF).trans (measure_biUnion_finset_le F U)
    have hv (i : S) : volume (U i) = ENNReal.ofReal (2*d i) := by
      unfold U
      rw [Real.volume_Ioo]
      congr 1
      ring
    simp_rw [hv] at h₃
    have hpos (i : S) (_ : i ∈ F) : 0 ≤ 2*d i := mul_nonneg (by norm_num) (hp i i.property)
    rw [Real.volume_Icc, sub_zero, ← ENNReal.ofReal_sum_of_nonneg hpos, ← Finset.mul_sum] at h₃
    exact (not_lt.mpr h₃) ((ENNReal.ofReal_lt_ofReal_iff (by norm_num)).mpr (by linarith))
  obtain ⟨t,ht,he⟩ := Set.not_subset.mp h₁
  refine ⟨t,ht,?_⟩
  intro x hx y hu hl
  have hd := hs {x} (by simpa using hx)
  simp only [Finset.sum_singleton] at hd
  exact one_floor ht (by linarith : d x ≤ 1/2)
      (fun ha => he (mem_iUnion.mpr ⟨⟨x,hx⟩,ha⟩)) hu hl

private theorem near {x y b : ℕ} (hx : 0 < x) (hxy : x < y)
    (hlo : 2*x ≤ y + b) (hhi : y ≤ 2*x) :
    height y ≤ height x + 1 ∧
    height x + 1 - 2*(b:ℝ)*(x:ℝ)⁻¹ ≤ height y := by
  have hx' : 0 < (x:ℝ) := by exact_mod_cast hx
  have hy : 0 < (y:ℝ) := by exact_mod_cast (hx.trans hxy)
  have hxy' : (x:ℝ) ≤ y := by exact_mod_cast hxy.le
  have hlo' : 2*(x:ℝ) ≤ y+(b:ℝ) := by exact_mod_cast hlo
  have hhi' : (y:ℝ) ≤ 2*x := by exact_mod_cast hhi
  have ht : 0 < Real.log 2 := by linarith [Real.log_two_gt_d9]
  have two : height x + 1 = Real.log (2*(x:ℝ)) / Real.log 2 := by
    unfold height
    rw [Real.log_mul (by norm_num) hx'.ne', add_div, div_self ht.ne', add_comm]
  rw [two]
  constructor
  · exact div_le_div_of_nonneg_right (Real.log_le_log hy hhi') ht.le
  have hratio : 2*(x:ℝ)/y-1 ≤ (b:ℝ)/y := by
    rw [sub_le_iff_le_add]
    field_simp
    linarith
  have hlog : Real.log (2*(x:ℝ)) - Real.log y ≤ (b:ℝ)/x := by
    rw [← Real.log_div (by positivity) hy.ne']
    exact (Real.log_le_sub_one_of_pos (by positivity)).trans
      (hratio.trans (div_le_div_of_nonneg_left (by positivity) hx' hxy'))
  unfold height
  have hh : (b:ℝ)/x ≤ 2*b*(x:ℝ)⁻¹ * Real.log 2 := by
    rw [div_eq_mul_inv]
    nlinarith [mul_nonneg (by positivity : 0 ≤ (b:ℝ)*(x:ℝ)⁻¹)
                       (show 0 ≤ 2 * Real.log 2 - 1 by linarith [Real.log_two_gt_d9])]
  rw [sub_le_comm, ← sub_div, div_le_iff₀ ht]
  exact hlog.trans hh

theorem adjacent (h : ReciprocalProgressionTheorem) (k b : ℕ) (hk : 3 ≤ k) :
    ∃ M : ℕ, 2*b < M ∧ ∀ S : Set ℕ, APFree S k → (∀ x ∈ S, M ≤ x) →
    ∃ t ∈ Icc (0:ℝ) (1/2), ∀ x ∈ S, ∀ y : ℕ, x < y → 2*x ≤ y+b → y ≤ 2*x →
      slot t y = slot t x + 1 := by
  have hf := qualitative_uniform_iff.mp h k hk
  let u : ℝ := 2*(b:ℝ) + 1
  have hu : 0 < u := by unfold u; positivity
  obtain ⟨N,hN⟩ := hf (1/4/u) (by positivity)
  refine ⟨max (2*b+1) N, by omega, ?_⟩
  intro S hS hs
  let d (x : ℕ) : ℝ := 2*(b:ℝ)*(x:ℝ)⁻¹
  have small (F : Finset ℕ) (hF : (F : Set ℕ) ⊆ S) : ∑ i ∈ F, d i < 1/4 := by
    have hc := hN F (hS.mono hF) (fun x hx => (le_max_right _ _).trans (hs x (hF hx)))
    have ht := (lt_div_iff₀ hu).mp hc
    unfold d
    rw [← Finset.mul_sum, mul_comm]
    apply lt_of_le_of_lt _ ht
    exact mul_le_mul_of_nonneg_left (by unfold u; linarith) (Finset.sum_nonneg (by intros; positivity))
  obtain ⟨t,ht,he⟩ := shifted d (fun x _ => by unfold d; positivity) small
  refine ⟨t,ht,?_⟩
  intro x hx y hxy hlo hhi
  have ht' := hs x hx
  have hh := near (by omega : 0 < x) hxy hlo hhi
  exact he x hx y hh.1 hh.2

private theorem no_mixed {k b : ℕ} (hk : 3 ≤ k) {F T : Set ℕ}
    (hF : APFree F k) (hf : ∀ x ∈ F, x ≤ b)
    (hT : APFree T k) (ht : ∀ x ∈ T, 2*b < x)
    (hd : ∀ x ∈ T, ∀ y ∈ T, x < y → 2*x ≤ y+b → y ≤ 2*x → False) :
    APFree (F ∪ T) k := by
  rintro ⟨a,d,hs,h⟩
  have h₀ : a ∈ F ∪ T := by simpa using h 0 (by omega)
  have h₁ : a+d ∈ F ∪ T := by simpa using h 1 (by omega)
  have h₂ : a+2*d ∈ F ∪ T := h 2 (by omega)
  rcases h₀ with h₀ | h₀
  · have ha := hf a h₀
    rcases h₁ with h₁ | h₁
    · have hb := hf _ h₁
      apply hF
      refine ⟨a,d,hs,?_⟩
      intro i hi
      induction i with
      | zero => simpa using h₀
      | succ i ih =>
        have he := hf _ (ih (by omega))
        rcases h (i+1) hi with he' | he'
        · exact he'
        · have hh := ht _ he'
          rw [Nat.succ_mul i d] at hh
          omega
    have hhi := ht _ h₁
    rcases h₂ with h₂ | h₂
    · have := hf _ h₂
      omega
    exact hd _ h₁ _ h₂ (by omega) (by omega) (by omega)
  · have ha := ht _ h₀
    apply hT
    refine ⟨a,d,hs,?_⟩
    intro i hi
    rcases h i hi with hu | hu
    · have := hf _ hu
      omega
    exact hu

theorem extend_both (h : ReciprocalProgressionTheorem) (k b : ℕ) (hk : 3 ≤ k) :
    ∃ M : ℕ, 2*b < M ∧ ∀ S : Set ℕ, APFree S k → (∀ x ∈ S, M ≤ x) →
    ∃ t ∈ Icc (0:ℝ) (1/2), ∀ F : Set ℕ, APFree F k → (∀ i ∈ F, i ≤ b) →
    ∀ c : ℤ, APFree (F ∪ {i ∈ S | colour t i = c}) k := by
  obtain ⟨M,hM,hm⟩ := adjacent h k b hk
  refine ⟨M,hM,?_⟩
  intro S hs hlo
  obtain ⟨t,ht,hstep⟩ := hm S hs hlo
  refine ⟨t,ht,?_⟩
  intro F hf hhi c
  refine no_mixed hk hf hhi (hs.mono fun i hi => hi.1)
    (fun i hi => hM.trans_le (hlo i hi.1)) ?_
  intro x hx y hy hxy h₁ h₂
  have he := hstep x hx.1 y hxy h₁ h₂
  have hc : colour t x = colour t y := hx.2.trans hy.2.symm
  unfold colour at hc
  omega

theorem half_weight (h : ReciprocalProgressionTheorem) (k b : ℕ) (hk : 3 ≤ k) :
    ∃ M : ℕ, 2*b < M ∧ ∀ S : Finset ℕ, APFree (S : Set ℕ) k → (∀ x ∈ S, M ≤ x) →
      ∀ w : ℕ → ℝ, ∃ T ⊆ S, (∑ x ∈ S, w x) ≤ 2*(∑ x ∈ T, w x) ∧
        ∀ F : Set ℕ, APFree F k → (∀ i ∈ F, i ≤ b) → APFree (F ∪ (T : Set ℕ)) k := by
  obtain ⟨M,hM,hm⟩ := extend_both h k b hk
  refine ⟨M,hM,?_⟩
  intro S hs hlo w
  obtain ⟨t,_,h⟩ := hm S hs hlo
  let L := S.filter (fun x => colour t x = 0)
  let R := S.filter (fun x => ¬ colour t x = 0)
  have he : ∑ i ∈ L, w i + ∑ i ∈ R, w i = ∑ i ∈ S, w i :=
    Finset.sum_filter_add_sum_filter_not S (fun x => colour t x = 0) w
  by_cases hb : (∑ i ∈ R, w i) ≤ ∑ i ∈ L, w i
  · refine ⟨L, Finset.filter_subset _ _, by linarith, ?_⟩
    intro F hf ht
    apply (h F hf ht 0).mono
    exact Set.union_subset_union (Set.Subset.rfl) (fun i hi => Finset.mem_filter.mp hi)
  · refine ⟨R, Finset.filter_subset _ _, by linarith, ?_⟩
    intro F hf ht
    apply (h F hf ht 1).mono
    apply Set.union_subset_union Set.Subset.rfl
    intro i hi
    obtain ⟨hm,hc⟩ := Finset.mem_filter.mp hi
    exact ⟨hm, by unfold colour at *; omega⟩

end

#print axioms shifted
#print axioms adjacent
#print axioms extend_both
#print axioms half_weight
end PrivateAudit.Dyadic
