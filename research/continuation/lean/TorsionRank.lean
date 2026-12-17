import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

/-! The subgroup rank step in the sampling argument of EXACT_TORSION.
The selected elements generate a finite commutative group G. Inside
G we count independent vectors killed by p. The integer p can be
composite in this counting statement. -/

namespace TorsionRank
open Finset
variable {G : Type*} [AddCommGroup G] {ι : Type*} [Fintype ι]

def digits {p : ℕ} (f : ι → G) (v : ι → Fin p) :=
  ∑ j, (v j).val • f j

def Generated (f : ι → G) : Prop :=
  ∀ x : G, ∃ a : ι → ℕ, (∑ j, a j • f j) = x

theorem decompose {p : ℕ} (hp : 0 < p) {f : ι → G} (hg : Generated f) (x : G) :
    ∃ v : ι → Fin p, ∃ y : G, digits f v + p • y = x := by
  obtain ⟨a,rfl⟩ := hg x
  refine ⟨fun j => ⟨a j % p, Nat.mod_lt _ hp⟩, ∑ j, (a j / p) • f j, ?_⟩
  unfold digits
  rw [← sum_nsmul, ← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  change (a j % p) • f j + p • (a j / p) • f j = _
  rw [← mul_nsmul, Nat.mul_comm (a j / p), ← add_nsmul, Nat.mod_add_div]

theorem killed {p : ℕ} {b : ι → G} (hb : ∀ j, p • b j = 0) (v : ι → Fin p) :
    p • digits b v = 0 := by
  rw [digits, ← sum_nsmul]
  apply sum_eq_zero
  intro j _
  rw [← mul_nsmul, Nat.mul_comm, mul_nsmul, hb, nsmul_zero]

theorem inject_translate {p : ℕ} {b : ι → G}
    (hb : ∀ j, p • b j = 0) (hi : Function.Injective (digits (p := p) b))
    {Y : Type*} (s : Y → G) (hs : Function.Injective (fun y => p • s y)) :
    Function.Injective (fun t : (ι → Fin p) × Y => digits b t.1 + s t.2) := by
  rintro ⟨v,y⟩ ⟨w,z⟩ e
  change digits b v + s y = digits b w + s z at e
  have h := congrArg (fun x : G => p • x) e
  change p • (digits b v + s y) = p • (digits b w + s z) at h
  rw [nsmul_add, nsmul_add, killed hb, killed hb, zero_add, zero_add] at h
  have yz : y = z := hs h
  subst z
  have vw := hi (add_right_cancel e)
  subst w
  rfl

theorem generator_bound {p : ℕ} (hp : 1 < p)
    {κ : Type*} [Fintype κ] [Fintype G]
    {f : κ → G} (hg : Generated f)
    {b : ι → G} (hb : ∀ j, p • b j = 0)
    (hi : Function.Injective (digits (p := p) b)) :
    Fintype.card ι ≤ Fintype.card κ := by
  classical
  let m : G → G := fun x => p • x
  let Y := Set.range m
  let : Fintype Y := Fintype.ofFinite Y
  let : Nonempty Y := ⟨⟨m 0,0,rfl⟩⟩
  let s : Y → G := fun y => Classical.choose y.property
  have hs (y : Y) : p • s y = y.val := Classical.choose_spec y.property
  have hj : Function.Injective (fun y => p • s y) := by
    intro y z e
    apply Subtype.ext
    exact (hs y).symm.trans (e.trans (hs z))
  have h₁ := Fintype.card_le_of_injective _ (inject_translate hb hi s hj)
  let A : (κ → Fin p) × Y → G := fun t => digits f t.1 + t.2.val
  have hA : Function.Surjective A := by
    intro x
    obtain ⟨v,y,h⟩ := decompose (Nat.lt_trans Nat.zero_lt_one hp) hg x
    exact ⟨(v,⟨m y,y,rfl⟩),h⟩
  have h₂ := Fintype.card_le_of_surjective A hA
  have h₃ := h₁.trans h₂
  rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_fun, Fintype.card_fun,
      Fintype.card_fin] at h₃
  exact (Nat.pow_le_pow_iff_right hp).mp
    (Nat.le_of_mul_le_mul_right h₃ (Fintype.card_pos (α := Y)))

#print axioms decompose
#print axioms killed
#print axioms inject_translate
#print axioms generator_bound
end TorsionRank
