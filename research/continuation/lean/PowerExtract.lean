import PowerHolder

/-! Full weighted extraction theorem for every finite abelian group. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]
set_option maxHeartbeats 1200000

def kernel (f : G → ℝ) (s : G) : ℝ := sm f f s / energy f
def alpha (f : G → ℝ) : ℝ := fourth f / energy f
def active (f : G → ℝ) (x : G) : ℝ :=
  if fourth f / 2 ≤ score f x then f x else 0
def cap_fn (f : G → ℝ) (c x : G) : ℝ := active f x * kernel f (x+c)

theorem alpha_pos {f : G → ℝ} (hf : Law f) : 0 < alpha f :=
  div_pos (law_moment_pos (sm_law hf hf)) (law_moment_pos hf)

theorem kernel_energy (f : G → ℝ) : energy (kernel f) = alpha f / energy f := by
  simp only [energy, kernel, alpha, fourth, div_pow, ←sum_div, div_div]
  rw [pow_two (∑ x, f x ^ 2)]

theorem cap_spec {f : G → ℝ} (hf : Law f) (c x : G) :
    0 ≤ cap_fn f c x ∧ cap_fn f c x ≤ f x ∧
      cap_fn f c x ≤ f x * |kernel f (x+c)| ∧
      (0 < cap_fn f c x → fourth f / 2 ≤ score f x) := by
  have hn : 0 ≤ kernel f (x+c) :=
    div_nonneg ((sm_law hf hf).1 _) (law_moment_pos hf).le
  have hu : kernel f (x+c) ≤ 1 := (div_le_one (law_moment_pos hf)).mpr (sm_cap ..)
  rw [abs_of_nonneg hn, cap_fn, active]
  split
  · rename_i e
    exact ⟨mul_nonneg (hf.1 x) hn, mul_le_of_le_one_right (hf.1 x) hu, le_rfl, fun _ => e⟩
  · rw [zero_mul]
    exact ⟨le_rfl,hf.1 x,mul_nonneg (hf.1 x) hn,fun e => (lt_irrefl _ e).elim⟩

theorem cap_correl {f : G → ℝ} (hf : Law f) :
    2 * (alpha f / 4) ≤ ∑ c, f c * ∑ x, cap_fn f c x := by
  have lost (x : G) : f x * score f x ≤ active f x * score f x + f x * (fourth f/2) := by
    have hq : 0 < fourth f := law_moment_pos (sm_law hf hf)
    unfold active
    split
    · exact le_add_of_nonneg_right (mul_nonneg (hf.1 x) (by positivity))
    · rename_i hk
      rw [zero_mul,zero_add]
      exact mul_le_mul_of_nonneg_left (lt_of_not_ge hk).le (hf.1 x)
  have a := sum_le_sum (s := univ) (fun x _ => lost x)
  rw [sum_add_distrib, ←sum_mul, hf.2, one_mul, score_sum] at a
  have e : (∑ c, f c * ∑ x, cap_fn f c x) =
      (∑ x, active f x * score f x) / energy f := by
    simp only [mul_sum,cap_fn,kernel]
    rw [sum_comm, sum_div]
    apply sum_congr rfl
    intro x _
    rw [score,mul_sum,sum_div]
    refine sum_congr rfl ?_
    intro c _
    ring
  rw [e,alpha,show 2 * (fourth f / energy f / 4) = (fourth f/2) / energy f by ring]
  exact div_le_div_of_nonneg_right (by linarith only [a]) (law_moment_pos hf).le

theorem budget_cost {V E A Q b : ℝ} (hE : 0 < E) (hA : 0 < A) (hQ : 0 < Q)
    (cv : V * (A/4)^4 ≤ b^4 * E * E)
    (cq : (b/2/2)^4 * (A*E) ≤ Q) :
    16 * V * (A / E)^2 / Q ≤ 2^20 / (E * A^3) := by
  have e : 16 * V * (A / E)^2 / Q ≤ 2^20 / (E * A^3) ↔
      V * A^5 ≤ 65536 * E * Q := by
    field_simp
    norm_num
    constructor <;> intro hi <;> linarith only [hi]
  apply e.mpr
  have c₁ := mul_le_mul_of_nonneg_right cv hA.le
  have c₂ := mul_le_mul_of_nonneg_left cq hE.le
  nlinarith only [c₁,c₂]

variable [DecidableEq G]

theorem extract {f : G → ℝ} (hf : Law f) :
    ∃ S : Finset G, (∀ x ∈ S, 0 < f x) ∧ alpha f / 16 ≤ ∑ x ∈ S, f x ∧
      (doubled S).card ≤ 2^20 / (energy f * alpha f ^ 3) * (∑ x ∈ S, f x) := by
  have he := law_moment_pos hf
  have ha := alpha_pos hf
  obtain ⟨c,hb,cv⟩ := translate (g := kernel f) (w := cap_fn f) hf hf
    (by exact div_pos ha (by norm_num)) (fun i x => (cap_spec hf i x).1)
    (fun i x => (cap_spec hf i x).2.2.1) (cap_correl hf)
  let w := cap_fn f c
  let b := ∑ x, w x
  have pos : 0 < b := lt_of_lt_of_le (div_pos ha (by norm_num)) hb
  have cap (x : G) := (cap_spec hf c x).2.2.1
  have hw (x : G) := (cap_spec hf c x).2.1
  obtain ⟨h,hs,opt⟩ := minimum w (fun i => (cap_spec hf c i).1)
  obtain ⟨hn,hu,hm⟩ := constraints hs
  have hc : (b/2/2)^4 * (alpha f * energy f) ≤ fourth h := by
    rw [alpha,div_mul_cancel₀ _ he.ne']
    exact fourth_lower (law_moment_pos (sm_law hf hf)) (by positivity)
      hn hm (fun x hx => (cap_spec hf c x).2.2.2 (hx.trans_le (hu x)))
  have hQ : 0 < fourth h := lt_of_lt_of_le (by positivity) hc
  obtain ⟨S,hmS,hdS⟩ := fromCap (B := b/2) (by positivity) rfl
    (show ∑ x, w x = 2*(b/2) by change b = _; ring) hw cap hs opt hQ
  let T := S.filter fun x => 0 < f x
  have eq : ∑ x ∈ T, f x = ∑ x ∈ S, f x := by
    apply sum_subset (filter_subset _ _)
    intro x hx hxt
    exact le_antisymm (not_lt.mp (fun e => hxt (mem_filter.mpr ⟨hx,e⟩))) (hf.1 _)
  have sub : doubled T ⊆ doubled S := by
    intro x hx
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hx
    obtain ⟨ht,ht'⟩ := mem_product.mp hp
    exact mem_image.mpr ⟨p,mem_product.mpr ⟨(mem_filter.mp ht).1,(mem_filter.mp ht').1⟩,rfl⟩
  have cc : ((doubled T).card : ℝ) ≤ (doubled S).card := by exact_mod_cast card_le_card sub
  refine ⟨T, fun _ ht => (mem_filter.mp ht).2, ?_, ?_⟩
  · rw [eq]
    exact le_trans (show alpha f / 16 ≤ b/2/2 by change alpha f / 4 ≤ b at hb; linarith) hmS
  · rw [eq]
    rw [kernel_energy] at hdS
    exact cc.trans (hdS.trans (mul_le_mul_of_nonneg_right (budget_cost he ha hQ cv hc)
      (sum_nonneg (fun _ _ => hf.1 _))))

#print axioms alpha_pos
#print axioms kernel_energy
#print axioms cap_spec
#print axioms cap_correl
#print axioms budget_cost
#print axioms extract
end
end PowerPaths
