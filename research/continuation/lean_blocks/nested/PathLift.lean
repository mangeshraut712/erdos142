import HaarNegative
import HaarOffset
namespace Signed.Step
open AllLengths Set MeasureTheory RimInput
noncomputable section
set_option maxHeartbeats 1600000

abbrev Domain (n : ℕ) := ℝ × ℝ × Torus n
abbrev Site (n : ℕ) := ℝ × Domain n
variable {C : Chart} {n : ℕ} {v a t : ℝ} {i : ℤ} {x : Torus n}

def common (v a t : ℝ) :=
  (-1 < v ∧ v < 1) ∧ (0 < a ∧ a < 1) ∧ 0 < t ∧
  cut v a - 1 + trim < t ∧ t < cut v a ∧ t < 1886/1000

theorem commonOpen : IsOpen {z : Site n | common z.1 z.2.1 z.2.2.1} := by
  have f : Continuous (fun z : Site n => cut z.1 z.2.1) := by unfold cut; fun_prop
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
    ((isOpen_lt continuous_const continuous_snd.snd.fst).inter
    ((isOpen_lt ((f.sub continuous_const).add continuous_const) continuous_snd.snd.fst).inter
    ((isOpen_lt continuous_snd.snd.fst f).inter
      (isOpen_lt continuous_snd.snd.fst continuous_const)))))

theorem commonPush (hn : 2 ≤ n) (hi : 0 ≤ i ∧ i ≤ 1) (h : common v a t)
    (p : (a,t,x) ∈ entrance C n .plain) :
    lpush t i (pad x) ∈ (tower C (n+1)).T v a := by
  rw [tower]
  simp only [advance, ite_eq_right (by omega : n+2 ≠ 2)]
  obtain ⟨hv,ha,ht,hl,hu,hc⟩ := h
  have tiny : 0 < trim := by unfold trim; norm_num
  refine ⟨hv.1.le,hv.2.le,by linarith [ha.1],by linarith [ha.2],
    Or.inl ⟨ha.2,t,i,pad x,rfl,?_,(to_child p).1,by linarith,hu,fun _ => by linarith [ha.1],
    fun e => by cases e⟩⟩
  change rule (n+2) .plain (cut v a) t i
  unfold rule
  split
  · next k =>
    have c := k.2.2
    have m : cut v a < 211/100 := by unfold cut; linarith [hv.1,ha.2]
    refine ⟨⟨by linarith,by linarith⟩,?_,hc⟩
    rcases show i=0 ∨ i=1 by omega with rfl|rfl
    · exact Or.inl ⟨rfl,by linarith⟩
    · exact Or.inr ⟨rfl,by linarith⟩
  · next k =>
    have c : cut v a ≤ 1886/1000 :=
      le_of_not_gt fun b => k ⟨by omega,Or.inr rfl,b⟩
    rw [min_eq_right (by linarith : cut v a ≤ 2)]
    exact ⟨by linarith,hu,hi⟩

def grow (U : Set (Site n)) := {z : Domain (n+1) |
  ∃ (t : ℝ) (i : ℤ) (x : Torus n), (0 ≤ i ∧ i ≤ 1) ∧
  (z.1,z.2.1,t,x) ∈ U ∧ z.2.2 = insert n (ang (t+2*i),x)}

theorem growOpen {U : Set (Site n)} (op : IsOpen U) : IsOpen (grow U) := by
  let f (i : ℤ) : Site n → Domain (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map (fun t : ℝ => ang (t+2*i)) id))
  have eq : grow U = ⋃ (i : ℤ) (_ : 0 ≤ i ∧ i ≤ 1), f i '' U := by
    ext ⟨v,a,y⟩
    simp only [grow,mem_ofPred_eq,mem_iUnion,mem_image]
    constructor
    · rintro ⟨t,i,x,hi,h,rfl⟩
      exact ⟨i,hi,(v,a,t,x),h,rfl⟩
    · rintro ⟨i,hi,⟨w,b,t,x⟩,h,e⟩
      change (w,b,insert n (ang (t+2*i),x)) = (v,a,y) at e
      obtain ⟨rfl,rfl,rfl⟩ := Prod.mk.inj e |>.imp_right Prod.mk.inj
      exact ⟨t,i,x,hi,h,rfl⟩
  rw [eq]
  refine isOpen_iUnion fun i => isOpen_iUnion fun _ => ?_
  have og : IsOpenMap (fun t : ℝ => ang (t+2*i)) :=
    ang_open.comp (Homeomorph.addRight ((2:ℝ)*i)).isOpenMap
  have m : IsOpenMap (f i) := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (og.prodMap IsOpenMap.id)))
  exact m U op

theorem growT {U : Set (Site n)} (op : IsOpen U) (hn : 2 ≤ n)
    (h : ∀ z ∈ U, common z.1 z.2.1 z.2.2.1 ∧ z.2 ∈ entrance C n .plain) :
    grow U ⊆ openFamily (n+1) (tower C (n+1)).T := by
  refine interior_maximal ?_ (growOpen op)
  rintro ⟨v,a,y⟩ ⟨t,i,x,hi,p,e⟩
  change y = _ at e
  subst y
  change pad (insert n (ang (t+2*i),x)) ∈ (tower C (n+1)).T v a
  rw [pad_insert]
  exact commonPush hn hi (h _ p).1 (h _ p).2
#print axioms growT
end
end Signed.Step
