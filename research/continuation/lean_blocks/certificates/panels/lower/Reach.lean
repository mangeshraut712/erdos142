import Families
namespace Signed.Lower
open Set Error OrdinaryCells
noncomputable section
set_option maxHeartbeats 2300000

def Hit (E : ℝ → ℝ) (v s : ℝ) :=
  ∃ t ∈ Icc (0:ℝ) 500000, v < s+2*t ∧ s < E t

def Pending (v s t y : ℝ) := s+2*t ≤ v ∧ v+1 ≤ y+2*t

def Covers (E : ℝ → ℝ) (p q l r : ℝ) :=
  ∀ u ∈ Icc (0:ℝ) 1, line l r u ≤ E (line p q u)

theorem slide {E : ℝ → ℝ} {p q l r s v u : ℝ}
    (lo : 0 ≤ p) (hi : q ≤ 500000) (lt : p < q)
    (rise : l+2*p ≤ r+2*q) (c : Covers E p q l r)
    (hu : u ∈ Icc (0:ℝ) 1) (m : v+1 ≤ line l r u+2*line p q u)
    (h : s < line l r u) :
    Hit E v s ∨ Pending v s q r := by
  have bt {t : ℝ} (b : t ∈ Icc (0:ℝ) 1) : line p q t ∈ Icc (0:ℝ) 500000 := by
    have a := line_mono b lo (lo.trans lt.le)
    have d := line_mono b (lt.le.trans hi) hi
    unfold line at *
    constructor <;> linarith only [a,d]
  have mono {x : ℝ} (e : u ≤ x) :
      v+1 ≤ line l r x+2*line p q x := by
    unfold line at m ⊢
    linarith only [m,mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr rise)]
  by_cases a : v < s+2*line p q u
  · exact Or.inl ⟨_,bt hu,a,h.trans_le (c u hu)⟩
  by_cases w : s+2*q ≤ v
  · exact Or.inr ⟨w,by simpa [line] using mono hu.2⟩
  let T := min q ((v+1/2-s)/2)
  have g : line p q u ≤ T := le_min
    (by unfold line; linarith only [mul_nonneg (sub_nonneg.mpr hu.2) (sub_nonneg.mpr lt.le)])
    (by linarith)
  have t : T ≤ q := min_le_left _ _
  have y : v < s+2*T ∧ s+2*T < v+1 := by
    unfold T
    rcases le_total q ((v+1/2-s)/2) with e|e
    · rw [min_eq_left e]; constructor <;> linarith
    · rw [min_eq_right e]; constructor <;> linarith
  let x := (T-p)/(q-p)
  have xu : u ≤ x := by
    unfold x
    rw [le_div_iff₀ (by linarith : 0 < q-p)]
    unfold line at g
    linarith only [g]
  have bx : x ∈ Icc (0:ℝ) 1 := ⟨hu.1.trans xu,
    (div_le_iff₀ (by linarith : 0 < q-p)).mpr (by linarith)⟩
  have ex : line p q x = T := by
    unfold line x
    have e : 0 < q-p := by linarith
    field_simp
    ring
  exact Or.inl ⟨_,bt bx,by rw [ex]; exact y.1,
    lt_of_lt_of_le (by linarith only [ex,y.2,mono xu]) (c _ bx)⟩

theorem crossing {v l r p q : ℕ} (a : l+2*p < v) (b : v ≤ r+2*q)
    (c : r < l) (d : 0 < (2*q+r)-(2*p+l)) :
    ∃ u ∈ Icc (0:ℝ) 1, (v:ℝ) = line l r u+2*line p q u ∧
      (endpoint v l r p q:ℝ) ≤ line l r u := by
  let D := (2*q+r)-(2*p+l)
  have Dp : (0:ℝ) < D := by exact_mod_cast d
  have De : (D:ℝ) = 2*q+r-(2*p+l:ℝ) := by
    unfold D
    rw [Nat.cast_sub (by omega)]
    push_cast
    rfl
  have e : (l:ℝ)+2*p < v := by exact_mod_cast a
  have f : (v:ℝ) ≤ r+2*q := by exact_mod_cast b
  let u := ((v:ℝ)-(l+2*p))/D
  have g : u*(D:ℝ) = v-(l+2*p:ℝ) := div_mul_cancel₀ _ Dp.ne'
  refine ⟨u,⟨div_nonneg (by linarith) Dp.le,(div_le_iff₀ Dp).mpr (by linarith)⟩,?_,?_⟩
  · unfold line
    rw [De] at g
    linarith only [g]
  · simp only [endpoint,ite_eq_right a.not_ge,ite_eq_left (And.intro b (And.intro c d))]
    have h : ((l*(r+2*q-v)+r*(v-l-2*p))/D)*D ≤ l*(r+2*q-v)+r*(v-l-2*p) :=
      Nat.div_mul_le_self _ _
    have t := (Nat.cast_le (α:=ℝ)).mpr h
    rw [Nat.cast_mul,Nat.cast_add,Nat.cast_mul,Nat.cast_mul,
      Nat.cast_sub b,Nat.cast_sub (by omega : 2*p ≤ v-l),Nat.cast_sub (by omega : l ≤ v)] at t
    push_cast at t
    apply le_of_mul_le_mul_right _ Dp
    refine t.trans (le_of_eq ?_)
    unfold line
    linarith only [congrArg (fun x : ℝ => x*(r-l:ℝ)) g,
      congrArg (fun x : ℝ => x*l) De]

theorem advance {E : ℝ → ℝ} {p q l r v : ℕ} {s : ℝ}
    (hi : q ≤ 500000) (lt : p < q) (rise : l+2*p ≤ r+2*q)
    (c : Covers E p q l r) (z : 0 ≤ s)
    (h : Pending v s p l ∨ s < endpoint (v+3) l r p q) :
    Hit E v s ∨ Pending v s q r := by
  have w {u : ℝ} := slide (u:=u) (E:=E) (v:=v) (s:=s) (Nat.cast_nonneg p)
    (by exact_mod_cast hi : (q:ℝ) ≤ 500000) (by exact_mod_cast lt)
    (by exact_mod_cast rise) c
  have start (e : (v:ℝ)+1 ≤ l+2*p) (f : s < l) : Hit E v s ∨ Pending v s q r :=
    w (by simp : (0:ℝ) ∈ Icc (0:ℝ) 1) (by simpa [line]) (by simpa [line])
  rcases h with h|h
  · exact start h.2 (by linarith [h.1,h.2])
  by_cases a : v+3 ≤ l+2*p
  · have g : (v:ℝ)+3 ≤ l+2*p := by exact_mod_cast a
    exact start (by linarith) (by simpa [endpoint,a] using h)
  by_cases b : v+3 ≤ r+2*q ∧ r < l ∧ 0 < (2*q+r)-(2*p+l)
  · obtain ⟨u,m,e,f⟩ := crossing (lt_of_not_ge a) b.1 b.2.1 b.2.2
    push_cast at e
    exact w m (by linarith only [e]) (h.trans_le f)
  · simp only [endpoint,ite_eq_right a,ite_eq_right b,Nat.cast_zero] at h
    linarith

#print axioms slide
#print axioms crossing
#print axioms advance
end
end Signed.Lower
