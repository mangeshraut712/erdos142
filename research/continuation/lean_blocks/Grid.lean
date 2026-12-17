import AllLengths
import Mathlib.Topology.Instances.AddCircle.Real
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Group.Measure
import Mathlib.Tactic.Abel

open MeasureTheory Filter Finset
namespace AllLengths
abbrev Torus (d : ℕ) := Fin d → UnitAddCircle
variable {d m : ℕ}

def Scorable (F : Set (Torus d)) : Prop :=
  ∀ P : Finset (Torus d), (∀ x ∈ P, x ∈ F) →
    ∃ f : Torus d → ℝ, ∀ x ∈ P, ∀ y ∈ P, ∀ z ∈ P, x + z = y + y →
      f y + f y ≤ f x + f z ∧ (x ≠ z → f y + f y < f x + f z)

noncomputable def grid [NeZero m] (x : Fin d → ZMod m) : Torus d :=
  fun i => ZMod.toAddCircle (x i)

theorem hit [NeZero m] (ν : Measure (Torus d)) [IsProbabilityMeasure ν]
    [ν.IsAddLeftInvariant] (F : Set (Torus d)) (hF : MeasurableSet F)
    (c : ℝ) (h : c^d < ν.real F) :
    ∃ (t : Torus d) (B : Finset (Fin d → ZMod m)),
     (c * (m : ℝ))^d < B.card ∧ ∀ x ∈ B, grid x + t ∈ F := by
  classical
  let T (x : Fin d → ZMod m) := (fun t => grid x + t) ⁻¹' F
  let I (x : Fin d → ZMod m) := (T x).indicator (1 : Torus d → ℝ)
  have ht (x) : MeasurableSet (T x) := hF.preimage (measurable_const_add _)
  have hi (x) (_ : x ∈ univ) : Integrable (I x) ν := (integrable_const (1 : ℝ)).indicator (ht x)
  have hmass (x) : (∫ t, I x t ∂ν) = ν.real F := by
    dsimp [I]
    rw [integral_indicator_one (ht x)]
    unfold Measure.real T
    rw [measure_preimage_add]
  have hsum : (∫ t, ∑ x, I x t ∂ν) = (m : ℝ)^d * ν.real F := by
    rw [integral_finsetSum univ hi]
    simp only [hmass, sum_const, card_univ, Fintype.card_fun, Fintype.card_fin, ZMod.card,
      nsmul_eq_mul, Nat.cast_pow]
  by_contra no
  have lim : (fun t => ∑ x, I x t) ≤ (fun _ => (c * (m : ℝ))^d) := by
    intro t
    let B := univ.filter (fun x : Fin d → ZMod m => grid x + t ∈ F)
    have bd : (B.card : ℝ) ≤ (c * (m : ℝ))^d :=
      le_of_not_gt (fun hn => no ⟨t,B,hn,fun x hx => (mem_filter.mp hx).2⟩)
    have he : ∑ x, I x t = (B.card : ℝ) := by
      simp only [I,T,Set.indicator,Set.mem_preimage,Pi.one_apply]
      exact sum_boole _ _
    exact he.le.trans bd
  have hle := integral_mono (integrable_finsetSum univ hi) (integrable_const _) lim
  rw [hsum, integral_const, probReal_univ, one_smul, mul_pow, mul_comm] at hle
  have hmpos : 0 < (m : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne m)
  exact (not_lt_of_ge hle) (mul_lt_mul_of_pos_right h (by positivity))

theorem fromTorus [NeZero m] (ν : Measure (Torus d)) [IsProbabilityMeasure ν]
    [ν.IsAddLeftInvariant] (F : Set (Torus d)) (hF : MeasurableSet F)
    (sc : Scorable F) (hd : 0 < d) (c : ℝ) (hc : 1 ≤ c * (m : ℝ))
    (h : c^d < ν.real F) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧ (c * (m : ℝ))^n ≤ A.card := by
  classical
  obtain ⟨t,B,hB,mem⟩ := hit (m:=m) ν F hF c h
  let j (x : Fin d → ZMod m) := grid x + t
  have inj : Function.Injective j := by
    intro x y hxy
    have eq : grid x = grid y := add_right_cancel hxy
    exact funext (fun i => ZMod.toAddCircle_injective m (congrFun eq i))
  have map (x y z : Fin d → ZMod m) (e : x+z=y+y) : j x + j z = j y + j y := by
    funext i
    have hh : x i + z i = y i + y i := congrFun e i
    have he := congrArg (ZMod.toAddCircle (N:=m)) hh
    rw [map_add, map_add] at he
    simp only [j, grid, Pi.add_apply]
    rw [add_add_add_comm, he]
    abel
  obtain ⟨f,hf⟩ := sc (B.image j) (by
    intro x hx
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
    exact mem u hu)
  have inside (x : ↥B) := mem_image_of_mem j x.property
  apply eventual hd _ hc B hB (fun x => f (j x.val))
  · exact fun x y z e => (hf _ (inside x) _ (inside y) _ (inside z) (map _ _ _ e)).1
  · exact fun x y z e ne => (hf _ (inside x) _ (inside y) _ (inside z) (map _ _ _ e)).2
      (fun he => ne (Subtype.ext (inj he)))

def Blocks : Prop :=
  ∀ d : ℕ, 11 ≤ d → ∃ (ν : Measure (Torus d)) (F : Set (Torus d)),
    IsProbabilityMeasure ν ∧ ν.IsAddLeftInvariant ∧ MeasurableSet F ∧ Scorable F ∧
    (802533767 / 10^28 : ℝ) * (562123001 / 10^9 : ℝ)^d ≤ ν.real F

theorem target (blocks : Blocks) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123 / 1000000 : ℝ) * m)^n ≤ A.card := by
  have : NeZero m := ⟨by omega⟩
  let c := (562123 / 1000000 : ℝ)
  let r := (562123001 / 10^9 : ℝ)
  have hp : 0 < r := by norm_num [r]
  have hlim := tendsto_pow_atTop_nhds_zero_of_lt_one
    (show 0 ≤ c / r by norm_num [c,r]) (by norm_num [c,r])
  obtain ⟨d,hd,hdv⟩ := ((eventually_ge_atTop 11).and
    (hlim.eventually (gt_mem_nhds (show (0:ℝ) < 802533767 / 10^28 by norm_num)))).exists
  obtain ⟨ν,F,hpν,hiν,hF,sc,hv⟩ := blocks d hd
  have := hpν
  have := hiν
  have hc : 1 ≤ c * (m : ℝ) := by
    have h2 : (2:ℝ) ≤ m := by exact_mod_cast hm
    unfold c
    linarith
  rw [div_pow, div_lt_iff₀ (pow_pos hp d)] at hdv
  exact fromTorus ν F hF sc (by omega) c hc (hdv.trans_le hv)

#print axioms target
end AllLengths
