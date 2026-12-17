import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

/- Finite independent-layer extension bounds for arbitrary uniform hypergraphs.
   No hypotheses on codegrees or densities. -/
namespace SparseExtension

variable {α : Type*} [DecidableEq α]

/-- All independent i-sets of the given ground set. -/
def layer (U : Finset α) (E : Finset (Finset α)) (i : ℕ) : Finset (Finset α) :=
  (U.powersetCard i).filter (fun I => ∀ e ∈ E, ¬ e ⊆ I)

/-- Ordered independent i-tuples, counted by i! times the number of i-sets. -/
def orderCount (U : Finset α) (E : Finset (Finset α)) (i : ℕ) : ℕ :=
  i.factorial * (layer U E i).card

theorem mem_layer {U : Finset α} {E : Finset (Finset α)} {i : ℕ} {I : Finset α} :
    I ∈ layer U E i ↔ (I ⊆ U ∧ I.card = i) ∧ ∀ e ∈ E, ¬ e ⊆ I := by
  simp only [layer, Finset.mem_filter, Finset.mem_powersetCard]

theorem zero_count {U : Finset α} {E : Finset (Finset α)} {k : ℕ}
    (hk : 0 < k) (uniform : ∀ e ∈ E, e.card = k) :
    orderCount U E 0 = 1 := by
  have hL : layer U E 0 = {∅} := by
    ext I
    rw [mem_layer, Finset.mem_singleton]
    constructor
    · intro h
      exact Finset.card_eq_zero.mp h.1.2
    · rintro rfl
      refine ⟨⟨Finset.empty_subset _, rfl⟩, ?_⟩
      intro e he he'
      have hcard := Finset.card_le_card he'
      rw [uniform e he, Finset.card_empty] at hcard
      exact Nat.not_le_of_lt hk hcard
  simp [orderCount,hL]

/-- All attempts to add one new vertex can be covered by the successful
    attempts and the encodings of the rejected attempts. -/
theorem layer_extension (U : Finset α) (E : Finset (Finset α)) (k i : ℕ)
    (hk : 0 < k) (uniform : ∀ e ∈ E, e.card = k) :
    (U.card - i) * (layer U E i).card ≤
    (i + 1) * (layer U E (i+1)).card +
      (if k ≤ i+1 then k * E.card * (layer U E (i+1-k)).card else 0) := by
  let attempts : Finset ((_ : Finset α) × α) :=
    (layer U E i).sigma (fun I => U \ I)
  let good := (layer U E (i+1)).biUnion (fun J =>
      J.image (fun x => (⟨J.erase x,x⟩ : (_ : Finset α) × α)))
  let available := E.filter (fun e => e.card ≤ i+1)
  let rest := layer U E (i+1-k)
  let codes := fun (e : Finset α) (x : α) =>
    rest.image (fun T => (⟨e.erase x ∪ T,x⟩ : (_ : Finset α) × α))
  let bad := available.biUnion (fun e => e.biUnion (codes e))
  have cover : attempts ⊆ good ∪ bad := by
    rintro ⟨I,x⟩ h
    obtain ⟨hI,hx⟩ := Finset.mem_sigma.mp h
    obtain ⟨⟨hU,hi⟩,hfree⟩ := mem_layer.mp hI
    obtain ⟨hxU,hxI⟩ := Finset.mem_sdiff.mp hx
    have hsize : (insert x I).card = i+1 := by
      rw [Finset.card_insert_of_notMem hxI, hi]
    by_cases hJ : ∀ e ∈ E, ¬ e ⊆ insert x I
    · apply Finset.mem_union_left
      refine Finset.mem_biUnion.mpr ⟨insert x I, mem_layer.mpr
        ⟨⟨Finset.insert_subset hxU hU, hsize⟩, hJ⟩, ?_⟩
      exact Finset.mem_image.mpr ⟨x, Finset.mem_insert_self _ _, by simp [hxI]⟩
    · push Not at hJ
      obtain ⟨e,he,hes⟩ := hJ
      have hxe : x ∈ e := by
        by_contra hne
        apply hfree e he
        intro y hy
        exact (Finset.mem_insert.mp (hes hy)).resolve_left
          (fun heq => hne (heq ▸ hy))
      have hsub : e.erase x ⊆ I := by
        intro y hy
        obtain ⟨hne,hye⟩ := Finset.mem_erase.mp hy
        exact (Finset.mem_insert.mp (hes hye)).resolve_left hne
      have hlen : e.card ≤ i+1 := hsize ▸ Finset.card_le_card hes
      apply Finset.mem_union_right
      refine Finset.mem_biUnion.mpr
        ⟨e,Finset.mem_filter.mpr ⟨he,hlen⟩,Finset.mem_biUnion.mpr
          ⟨x,hxe,Finset.mem_image.mpr ⟨I \ (e.erase x), ?_, ?_⟩⟩⟩
      · refine mem_layer.mpr ⟨⟨?_,?_⟩,?_⟩
        · intro y hy
          exact hU (Finset.mem_sdiff.mp hy).1
        · rw [Finset.card_sdiff_of_subset hsub, hi, Finset.card_erase_of_mem hxe,
              uniform e he]
          omega
        · intro f hf hfs
          exact hfree f hf (fun _ hy => (Finset.mem_sdiff.mp (hfs hy)).1)
      · simp only [Finset.union_sdiff_of_subset hsub]
  have count : attempts.card = (U.card-i) * (layer U E i).card := by
    rw [Nat.mul_comm]
    unfold attempts
    rw [Finset.card_sigma]
    apply Finset.sum_const_nat
    intro I hI
    have hi := (mem_layer.mp hI).1
    rw [Finset.card_sdiff_of_subset hi.1,hi.2]
  have gc : good.card ≤ (i+1) * (layer U E (i+1)).card := by
    rw [Nat.mul_comm]
    apply Finset.card_biUnion_le_card_mul
    intro J hJ
    exact Finset.card_image_le.trans ((mem_layer.mp hJ).1.2.le)
  have bc : bad.card ≤ if k ≤ i+1 then k * E.card * rest.card else 0 := by
    split
    · rw [Nat.mul_comm k E.card, Nat.mul_assoc]
      apply le_trans _ (Nat.mul_le_mul_right _ (Finset.card_filter_le E (fun e => e.card ≤ i+1)))
      apply Finset.card_biUnion_le_card_mul
      intro e he
      rw [← uniform e (Finset.mem_filter.mp he).1]
      exact Finset.card_biUnion_le_card_mul e (codes e) _ (fun _ _ => Finset.card_image_le)
    · rename_i hsmall
      have no : available = ∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro e he
        obtain ⟨he,hle⟩ := Finset.mem_filter.mp he
        rw [uniform e he] at hle
        exact hsmall hle
      simp [bad,no]
  rw [← count]
  exact (Finset.card_le_card cover).trans
    ((Finset.card_union_le good bad).trans (Nat.add_le_add gc bc))

#print axioms layer_extension

/-- Rejected extension count in ordered form. The descending factorial vanishes
    automatically when the attempted extension is smaller than an edge. -/
theorem ordered_extension (U : Finset α) (E : Finset (Finset α)) (k i : ℕ)
    (hk : 0 < k) (uniform : ∀ e ∈ E, e.card = k) :
    (U.card - i) * orderCount U E i ≤
      orderCount U E (i+1) +
        k * E.card * i.descFactorial (k-1) * orderCount U E (i-(k-1)) := by
  have h := Nat.mul_le_mul_left i.factorial (layer_extension U E k i hk uniform)
  unfold orderCount
  rw [Nat.factorial_succ]
  have first : (U.card - i) * (i.factorial * (layer U E i).card) =
      i.factorial * ((U.card - i) * (layer U E i).card) := by ring
  rw [first]
  refine le_trans h (le_of_eq ?_)
  rw [Nat.mul_add]
  congr 1
  · ring
  · split
    · rename_i hsize
      have hfact := Nat.factorial_mul_descFactorial (show k-1 ≤ i by omega)
      rw [show i+1-k=i-(k-1) by omega, ← hfact]
      ring
    · rename_i hsize
      rw [Nat.descFactorial_eq_zero_iff_lt.mpr (show i < k-1 by omega)]
      simp

/-- Multiplication of lower bounds on successive ratios, without division. -/
theorem chain {A : ℕ → ℕ} {G i j : ℕ} (leq : j ≤ i)
    (rise : ∀ n < i, G * A n ≤ A (n+1)) :
    G ^ (i-j) * A j ≤ A i := by
  induction i, leq using Nat.le_induction with
  | base => simp
  | succ n h ih =>
    rw [show n+1-j = n-j+1 by omega, pow_succ', Nat.mul_assoc]
    exact (Nat.mul_le_mul_left G (ih (fun m hm => rise m (by omega)))).trans
      (rise n (by omega))

/-- If the independent ordered counts have crossed a positive threshold G^t,
    their one-step lower bounds force the ground-set inequality below. -/
theorem descent_bound {A : ℕ → ℕ} {G d D M t : ℕ}
    (ht : 0 < t) (hG : 0 < G) (hzero : A 0 = 1) (hcross : A t ≤ G^t)
    (recurrence : ∀ i < t,
      (M-i)*A i ≤ A (i+1) + D * i.descFactorial d * A (i-d)) :
    (M+1)*G^d ≤ (G+t)*G^d + D * (t-1).descFactorial d := by
  apply Nat.le_of_not_gt
  intro hno
  have grows : ∀ i < t, G * A i < A (i+1) := by
    intro i
    induction i using Nat.strong_induction_on with
    | h i ih =>
      intro hit
      have prev : ∀ n < i, G * A n ≤ A (n+1) :=
        fun n hn => (ih n hn (by omega)).le
      have pos : 0 < A i := by
        have h := chain (Nat.zero_le i) prev
        rw [Nat.sub_zero, hzero, Nat.mul_one] at h
        exact lt_of_lt_of_le (Nat.pow_pos hG) h
      have small : (G+i+1)*G^d + D * i.descFactorial d < (M+1)*G^d := by
        exact lt_of_le_of_lt (Nat.add_le_add
          (Nat.mul_le_mul_right _ (show G+i+1 ≤ G+t by omega))
          (Nat.mul_le_mul_left _ (Nat.descFactorial_le _ (by omega)))) hno
      have hi : G+i+1 < M+1 :=
        Nat.lt_of_mul_lt_mul_right (lt_of_le_of_lt (Nat.le_add_right _ _) small)
      have step : G*G^d + D * i.descFactorial d < (M-i)*G^d := by
        rw [show G+i+1 = G+(i+1) by omega, Nat.add_mul,
            show M+1 = M-i+(i+1) by omega, Nat.add_mul (M-i) (i+1)] at small
        omega
      have loss : D * i.descFactorial d * A (i-d) * G^d ≤
          D * i.descFactorial d * A i := by
        by_cases hdi : d ≤ i
        · have hh := chain (Nat.sub_le i d) prev
          rw [show i-(i-d)=d by omega] at hh
          rw [Nat.mul_assoc, Nat.mul_comm (A (i-d))]
          exact Nat.mul_le_mul_left _ hh
        · rw [Nat.descFactorial_eq_zero_iff_lt.mpr (show i < d by omega)]
          simp
      have strong : G * A i + D * i.descFactorial d * A (i-d) < (M-i)*A i := by
        refine Nat.lt_of_mul_lt_mul_right (show _ * G^d < _ * G^d from ?_)
        calc
          _ = G * G^d * A i + D * i.descFactorial d * A (i-d) * G^d := by ring
          _ ≤ G * G^d * A i + D * i.descFactorial d * A i := Nat.add_le_add_left loss _
          _ = (G * G^d + D * i.descFactorial d) * A i := by ring
          _ < (M-i)*G^d * A i := Nat.mul_lt_mul_of_pos_right step pos
          _ = _ := by ring
      have bound := recurrence i hit
      omega
  have before := chain (Nat.zero_le (t-1)) (fun j hj => (grows j (by omega)).le)
  rw [Nat.sub_zero, hzero, Nat.mul_one] at before
  have final := lt_of_le_of_lt (Nat.mul_le_mul_left G before) (grows (t-1) (by omega))
  rw [← pow_succ', show t-1+1=t by omega] at final
  exact Nat.not_lt_of_ge hcross final

theorem finite_necessary (U : Finset α) (E : Finset (Finset α)) (k g t : ℕ)
    (hk : 0 < k) (hg : 0 < g) (ht : 0 < t)
    (uniform : ∀ e ∈ E, e.card = k)
    (cross : orderCount U E t ≤ (g*t)^t) :
    (U.card+1)*(g*t)^(k-1) ≤ (g+1)*t*(g*t)^(k-1)
      + k * E.card * (t-1).descFactorial (k-1) := by
  rw [Nat.add_mul g 1, Nat.one_mul]
  exact descent_bound ht (Nat.mul_pos hg ht) (zero_count hk uniform) cross
    (fun i _ => ordered_extension U E k i hk uniform)

#print axioms ordered_extension
#print axioms descent_bound
#print axioms finite_necessary

/-- An ambient crossing simultaneously tests every induced subhypergraph. -/
theorem induced_necessary (U B : Finset α) (E : Finset (Finset α)) (k g t : ℕ)
    (hk : 0 < k) (hg : 0 < g) (ht : 0 < t)
    (uniform : ∀ e ∈ E, e.card = k) (inc : B ⊆ U)
    (cross : orderCount U E t ≤ (g*t)^t) :
    (B.card+1)*(g*t)^(k-1) ≤ (g+1)*t*(g*t)^(k-1)
      + k * (E.filter (fun e => e ⊆ B)).card * (t-1).descFactorial (k-1) := by
  let EB := E.filter (fun e => e ⊆ B)
  have mono : layer B EB t ⊆ layer U E t := by
    intro I hI
    obtain ⟨⟨hIB,hi⟩,hfree⟩ := mem_layer.mp hI
    refine mem_layer.mpr ⟨⟨Finset.Subset.trans hIB inc,hi⟩,?_⟩
    intro e he hes
    exact hfree e (Finset.mem_filter.mpr ⟨he,Finset.Subset.trans hes hIB⟩) hes
  exact finite_necessary B EB k g t hk hg ht
    (fun e he => uniform e (Finset.mem_filter.mp he).1)
    ((Nat.mul_le_mul_left t.factorial (Finset.card_le_card mono)).trans cross)

/-- Clearing the remaining powers of t leaves no rounding constants. -/
theorem linear_necessary (U B : Finset α) (E : Finset (Finset α)) (k g t : ℕ)
    (hk : 0 < k) (hg : 0 < g) (ht : 0 < t)
    (uniform : ∀ e ∈ E, e.card = k) (inc : B ⊆ U)
    (cross : orderCount U E t ≤ (g*t)^t) :
    (B.card+1)*g^(k-1) ≤ (g+1)*t*g^(k-1)
      + k * (E.filter (fun e => e ⊆ B)).card := by
  have h := induced_necessary U B E k g t hk hg ht uniform inc cross
  have hf : (t-1).descFactorial (k-1) ≤ t^(k-1) :=
    (Nat.descFactorial_le_pow _ _).trans (Nat.pow_le_pow_left (Nat.sub_le t 1) _)
  have bound := h.trans (Nat.add_le_add_left (Nat.mul_le_mul_left _ hf) _)
  apply Nat.le_of_mul_le_mul_right _ (show 0 < t^(k-1) from Nat.pow_pos ht)
  rw [Nat.add_mul _ _ (t^(k-1)), Nat.mul_assoc (B.card+1), Nat.mul_assoc ((g+1)*t), ← Nat.mul_pow]
  exact bound

#print axioms induced_necessary
#print axioms linear_necessary
end SparseExtension
