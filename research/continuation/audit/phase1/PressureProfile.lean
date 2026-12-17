import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite hypergraph implications used by the two pressure proofs. -/
namespace PressureProfile

open Finset
noncomputable section
variable {α : Type*} [DecidableEq α]

def edges (F : Finset (Finset α)) (B : Finset α) :=
  F.filter fun e => e ⊆ B

def degree (F : Finset (Finset α)) (B : Finset α) (x : α) :=
  ((edges F B).filter fun e => x ∈ e).card

def score (h : ℝ) (F : Finset (Finset α)) (B : Finset α) :=
  h * B.card - (edges F B).card

theorem erase_edges (F : Finset (Finset α)) (B : Finset α) (x : α) :
    edges F (B.erase x) = (edges F B).filter (fun e => x ∉ e) := by
  ext e
  simp only [edges, mem_filter]
  constructor
  · rintro ⟨he,h⟩
    exact ⟨⟨he,fun _ hy => (mem_erase.mp (h hy)).2⟩,
        fun hx => (mem_erase.mp (h hx)).1 rfl⟩
  · rintro ⟨⟨he,h⟩,hx⟩
    refine ⟨he,fun y hy => mem_erase.mpr ⟨?_,h hy⟩⟩
    rintro rfl
    exact hx hy

theorem erase_identity (h : ℝ) (F : Finset (Finset α)) (B : Finset α)
    (x : α) (hx : x ∈ B) :
    score h F (B.erase x) - score h F B = degree F B x - h := by
  have h1 : ((B.erase x).card : ℝ) + 1 = B.card := by
    exact_mod_cast card_erase_add_one hx
  have h2 : (degree F B x : ℝ) + (edges F (B.erase x)).card = (edges F B).card := by
    rw [erase_edges]
    unfold degree
    exact_mod_cast card_filter_add_card_filter_not (s := edges F B) (fun e : Finset α => x ∈ e)
  unfold score
  rw [← h1,← h2]
  ring

theorem internal (h : ℝ) (F : Finset (Finset α)) (B : Finset α)
    (x : α) (hx : x ∈ B) (hopt : score h F (B.erase x) < score h F B) :
    (degree F B x : ℝ) < h := by
  linarith [erase_identity h F B x hx]

theorem external (h : ℝ) (F : Finset (Finset α)) (B : Finset α)
    (x : α) (hx : x ∉ B) (hopt : score h F (insert x B) ≤ score h F B) :
    h ≤ degree F (insert x B) x := by
  have hd := erase_identity h F (insert x B) x (mem_insert_self x B)
  rw [erase_insert hx] at hd
  linarith

theorem sum_deg (F : Finset (Finset α)) (B : Finset α) (k : ℕ)
    (hk : ∀ e ∈ F, e.card = k) :
    ∑ x ∈ B, degree F B x = (edges F B).card * k := by
  classical
  unfold degree
  simp only [card_filter]
  rw [sum_comm]
  calc
    _ = ∑ _e ∈ edges F B, k := by
      refine sum_congr rfl ?_
      intro e he
      rw [← card_filter]
      have hb : e ⊆ B := (mem_filter.mp he).2
      have h : B.filter (fun x => x ∈ e) = e := by
        ext x
        simp only [mem_filter]
        exact ⟨And.right,fun hx => ⟨hb hx,hx⟩⟩
      rw [h,hk e (mem_filter.mp he).1]
    _ = _ := by simp

theorem bounded_score (h : ℝ) (F : Finset (Finset α)) (B : Finset α) (k : ℕ)
    (hk : ∀ e ∈ F, e.card = k)
    (hd : ∀ x ∈ B, (degree F B x : ℝ) ≤ h) :
    (k-1 : ℝ)*h*B.card ≤ k*score h F B := by
  have he : ((edges F B).card : ℝ) * k ≤ (B.card : ℝ) * h := by
    calc
      _ = ∑ x ∈ B, (degree F B x : ℝ) := by exact_mod_cast (sum_deg F B k hk).symm
      _ ≤ ∑ _x ∈ B, h := sum_le_sum hd
      _ = _ := by simp
  unfold score
  linarith

theorem low_digit (x y z a b c s : ℤ)
    (hx : 0 ≤ x) (hx' : x < s) (hy : 0 ≤ y) (hy' : y < s)
    (hz : 0 ≤ z) (hz' : z < s)
    (hap : (x+2*s*a)+(z+2*s*c)=2*(y+2*s*b)) :
    x+z=2*y ∧ a+c=2*b := by
  have hs : 0 < s := by omega
  have he : a+c=2*b := by
    rcases lt_trichotomy (a+c) (2*b) with h|h|h
    · have ht := mul_le_mul_of_nonneg_left (show a+c+1 ≤ 2*b by omega) hs.le
      linarith
    · exact h
    · have ht := mul_le_mul_of_nonneg_left (show 2*b+1 ≤ a+c by omega) hs.le
      linarith
  exact ⟨by linarith [congrArg (fun t => 2*s*t) he],he⟩

theorem bin_loss (t M : ℝ) (ht : 0 ≤ t) (h : t ≤ M) :
    t*(t-1)/2 + 2*t*(M-1) ≤ t*(5*M)/2 := by
  nlinarith [mul_le_mul_of_nonneg_left h ht]

theorem scale_test (a b n e c : ℝ)
    (h : n-e*a ≤ c) :
    (b-a)*e ≤ c-(n-e*b) := by
  linarith

theorem priority_loss (t M s : ℝ) (hm : 2*t-1 ≤ M)
    (hs : 9*M ≤ 2*s+2) : 2*(M-1)+(t-1)/2 < s/2 := by
  linarith

#print axioms erase_edges
#print axioms erase_identity
#print axioms internal
#print axioms external
#print axioms sum_deg
#print axioms bounded_score
#print axioms low_digit
#print axioms bin_loss
#print axioms scale_test
#print axioms priority_loss
end
end PressureProfile
