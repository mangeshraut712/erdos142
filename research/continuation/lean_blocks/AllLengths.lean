import TypeTransfer
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Tactic.Positivity

open Filter
namespace AllLengths

theorem absorb (d b : ℕ) (hd : 0 < d) (C : ℝ) (hc : 1 ≤ C) (hb : C^d < b) :
    ∀ᶠ n : ℕ in atTop, C^n ≤ ((b^(n/d) / (n/d + 1)^b : ℕ) : ℝ) := by
  have hc0 : 0 < C := by linarith
  have hb0 : 0 < (b : ℝ) := (pow_pos hc0 d).trans hb
  have hr : 1 < (b : ℝ) / C^d := (one_lt_div (pow_pos hc0 _)).mpr hb
  have hlim := tendsto_pow_const_div_const_pow_of_one_lt b hr
  obtain ⟨k,hk⟩ := eventually_atTop.mp (hlim.eventually
    (gt_mem_nhds (show 0 < 1 / (2 * (b : ℝ)) by positivity)))
  apply eventually_atTop.mpr
  refine ⟨k*d, fun n hn => ?_⟩
  let q := n/d
  have hq : k ≤ q := (Nat.le_div_iff_mul_le hd).mpr hn
  have ht := hk (q+1) (Nat.le.step hq)
  rw [div_pow, div_div_eq_mul_div, div_lt_div_iff₀ (by positivity) (by positivity),
    pow_succ (b : ℝ)] at ht
  have hs : 2 * (C^d)^(q+1) * ((↑(q+1 : ℕ) : ℝ)^b) < (b : ℝ)^q := by
    apply lt_of_mul_lt_mul_right _ hb0.le
    linarith only [ht]
  have hdv : 0 < (q+1)^b := by positivity
  have hfloor : (b : ℝ)^q < (↑(q+1 : ℕ) : ℝ)^b *
      (((b^q / (q+1)^b : ℕ) : ℝ) + 1) := by
    exact_mod_cast Nat.lt_mul_div_succ (b^q) hdv
  have ht' : 2 * (C^d)^(q+1) < ((b^q / (q+1)^b : ℕ) : ℝ) + 1 := by
    rw [mul_comm] at hfloor
    exact lt_of_mul_lt_mul_right (hs.trans hfloor) (by positivity)
  have hpad : C^n ≤ (C^d)^(q+1) := by
    rw [← pow_mul]
    exact pow_le_pow_right₀ hc (Nat.lt_mul_div_succ n hd).le
  have hge : 1 ≤ C^n := one_le_pow₀ hc
  change C^n ≤ ((b^q / (q+1)^b : ℕ) : ℝ)
  linarith only [hge, ht', hpad]

def Good {m n : ℕ} (s : Finset (Fin n → ZMod m)) : Prop :=
  ∀ x ∈ s, ∀ y ∈ s, ∀ z ∈ s, x + z = y + y → x = z

theorem eventual {m d : ℕ} (hd : 0 < d) (C : ℝ) (hc : 1 ≤ C)
    (B : Finset (Fin d → ZMod m)) (hb : C^d < B.card)
    (f : ↥B → ℝ)
    (weak : ∀ x y z : ↥B, x.val + z.val = y.val + y.val →
      f y + f y ≤ f x + f z)
    (strict : ∀ x y z : ↥B, x.val + z.val = y.val + y.val → x ≠ z →
      f y + f y < f x + f z) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧ C^n ≤ A.card := by
  classical
  filter_upwards [absorb d B.card hd C hc hb] with n hn
  let q := n/d
  obtain ⟨S,hsize,hAP⟩ := TypeTransfer.typeTransfer B q f weak strict
  let idx : Fin q × Fin d ↪ Fin n :=
    finProdFinEquiv.toEmbedding.trans (Fin.castLEEmb (Nat.div_mul_le_self n d))
  let pack : (Fin q → ↥B) → Fin n → ZMod m := fun x =>
    Function.extend idx (fun p => (x p.1).val p.2) (fun _ => 0)
  have read (x : Fin q → ↥B) (i : Fin q) (j : Fin d) :
      pack x (idx (i,j)) = (x i).val j :=
    idx.injective.extend_apply _ _ (i,j)
  have inj : Function.Injective pack := by
    intro x y h
    funext i
    apply Subtype.ext
    funext j
    rw [← read, ← read, h]
  refine ⟨S.image pack, ?_, ?_⟩
  · intro x hx y hy z hz eq
    obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨v,hv,rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨w,hw,rfl⟩ := Finset.mem_image.mp hz
    apply congrArg pack
    apply hAP u hu v hv w hw
    intro i
    funext j
    simpa only [Pi.add_apply, read] using congrFun eq (idx (i,j))
  · rw [Finset.card_image_of_injective S inj]
    exact hn.trans (Nat.cast_le.mpr hsize)

#print axioms eventual
end AllLengths
