import Mathlib.Topology.Sion
import Mathlib.Analysis.Convex.StdSimplex
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

/-!
Finite minimax and several arithmetic steps of MIXED_ANCHORS.tex.
The reduction to a diagonal matrix bound is a written proof.
-/
namespace MixedAnchors

open Finset

def probabilities (ι : Type*) [Fintype ι] : Set (ι → ℝ) :=
  Set.Icc 0 1 ∩ {x | ∑ i, x i = 1}

theorem diagonal_to_simultaneous {ι : Type*} [Fintype ι] [Nonempty ι]
    (M : ι → ι → ℝ) (A : ℝ)
    (h : ∀ x ∈ probabilities ι, A ≤ ∑ i, x i * ∑ j, M i j * x j) :
    ∃ y ∈ probabilities ι, ∀ j, A ≤ ∑ i, y i * M i j := by
  classical
  let S := probabilities ι
  let f := fun x y : ι → ℝ => ∑ i, y i * ∑ j, M i j * x j
  have hj (j : ι) : Pi.single j (1:ℝ) ∈ S := by
    refine ⟨⟨?_,?_⟩,?_⟩
    · intro i
      simp only [Pi.zero_apply,Pi.single_apply]
      split <;> norm_num
    · intro i
      simp only [Pi.one_apply,Pi.single_apply]
      split <;> norm_num
    · change ∑ i, (Pi.single j (1:ℝ) : ι → ℝ) i = 1
      simp [Pi.single_apply]
  have hs : S.Nonempty := ⟨_,hj (Classical.arbitrary ι)⟩
  have hc : Convex ℝ S := by
    intro x hx y hy a b _ha _hb hab
    refine ⟨(convex_Icc (0:ι → ℝ) 1) hx.1 hy.1 _ha _hb hab,?_⟩
    change ∑ i, (a • x + b • y) i = 1
    simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,sum_add_distrib,← mul_sum]
    have hxx : ∑ i, x i = 1 := hx.2
    have hyy : ∑ i, y i = 1 := hy.2
    rw [hxx,hyy,mul_one,mul_one,hab]
  have hk : IsCompact S := by
    apply IsCompact.inter_right isCompact_Icc
    exact isClosed_eq (by fun_prop) continuous_const
  have hy : ∀ y ∈ S, LowerSemicontinuousOn (fun x => f x y) S := by
    intro y _
    exact (show Continuous (fun x => f x y) by unfold f; fun_prop).continuousOn.lowerSemicontinuousOn
  have hx : ∀ x ∈ S, UpperSemicontinuousOn (fun y => f x y) S := by
    intro x _
    exact (show Continuous (fun y => f x y) by unfold f; fun_prop).continuousOn.upperSemicontinuousOn
  have hcy : ∀ y ∈ S, QuasiconvexOn ℝ S (fun x => f x y) := by
    intro y _ r x hx z hz a b ha hb hab
    refine ⟨hc hx.1 hz.1 ha hb hab,?_⟩
    have he : f (a • x + b • z) y = a*f x y + b*f z y := by
      unfold f
      simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,mul_add,
        ← Finset.sum_add_distrib,Finset.mul_sum]
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      ring
    change f (a • x + b • z) y ≤ r
    rw [he]
    exact (add_le_add (mul_le_mul_of_nonneg_left hx.2 ha)
      (mul_le_mul_of_nonneg_left hz.2 hb)).trans (by rw [← add_mul,hab,one_mul])
  have hcx : ∀ x ∈ S, QuasiconcaveOn ℝ S (fun y => f x y) := by
    intro x _ r y hy z hz a b ha hb hab
    refine ⟨hc hy.1 hz.1 ha hb hab,?_⟩
    have he : f x (a • y + b • z) = a*f x y + b*f x z := by
      unfold f
      simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,add_mul,
        ← Finset.sum_add_distrib,Finset.mul_sum]
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      ring
    change r ≤ f x (a • y + b • z)
    rw [he]
    apply le_trans _ (add_le_add (mul_le_mul_of_nonneg_left hy.2 ha)
      (mul_le_mul_of_nonneg_left hz.2 hb))
    rw [← add_mul,hab,one_mul]
  obtain ⟨x,hx',y,hy',hxy⟩ :=
    Sion.exists_isSaddlePointOn' (f:=f) hs hk hy hcy hc hk hx hcx hc hs
  refine ⟨y,hy',?_⟩
  intro j
  have h' : A ≤ f (Pi.single j 1) y :=
    (h x hx').trans (hxy _ (hj j) _ hx')
  simpa [f,Pi.single_apply] using h'

theorem offsets (x y z : ℤ) :
    (x+y-2*z)+(x-y)=2*(x-z) ∧
    x+y-2*z=(x-y)-2*(z-y) ∧ x-z=(x-y)-(z-y) := by
  constructor
  · ring
  · constructor <;> ring

theorem displacement (x h d y z : ℤ) :
    (x+d)-2*(x+h+z)+(x+2*h+y)=d-(2*z-y) := by ring

theorem posterior (τ ε K p : ℝ) (hp : 0 < K)
    (h : (1-3*τ-ε)^2 ≤ K^2*p) :
    (1-3*τ-ε)^2/K^2 ≤ p := by
  exact (div_le_iff₀ (pow_pos hp 2)).2 (by rw [mul_comm p]; exact h)

theorem integer_lift (n N R a b c v : ℤ)
    (hn : 2*N+6*R<n) (ha : 0 ≤ a) (ha' : a<N)
    (hb : 0 ≤ b) (hb' : b<N) (hc : 0 ≤ c) (hc' : c<N)
    (hv : -6*R≤v) (hv' : v≤6*R) (h : n ∣ a-2*b+c-v) :
    a-2*b+c=v := by
  obtain ⟨d,hd⟩ := h
  have hnp : 0 ≤ n := by omega
  rcases lt_trichotomy d 0 with h1|h1|h1
  · have h' := mul_le_mul_of_nonneg_left (show d ≤ -1 by omega) hnp
    omega
  · rw [h1,mul_zero] at hd
    omega
  · have h' := mul_le_mul_of_nonneg_left (show 1 ≤ d by omega) hnp
    omega

end MixedAnchors

#print axioms MixedAnchors.diagonal_to_simultaneous
#print axioms MixedAnchors.offsets
#print axioms MixedAnchors.displacement
#print axioms MixedAnchors.posterior
#print axioms MixedAnchors.integer_lift
