import HaarLow
namespace Signed
open Set MeasureTheory AllLengths RimInput Filter
noncomputable section
set_option maxHeartbeats 1500000

def bottom (i : ℤ) (v a : ℝ) :=
  if i = 0 then 772/1000+(2-cut v a)+trim else cut v a-1

def offsetSite (C : Chart) (n : ℕ) (k : Kind) (i : ℤ) :=
  {z : ℝ × ℝ × ℝ × Torus n | (-1 < z.1 ∧ z.1 < 1) ∧ (0 < z.2.1 ∧ z.2.1 < 1) ∧
    1886/1000 < cut z.1 z.2.1 ∧ (bottom i z.1 z.2.1 < z.2.2.1 ∧ z.2.2.1 < 1886/1000) ∧
    z.2 ∈ entrance C n k}

theorem offset_op (C : Chart) (n : ℕ) (k : Kind) (i : ℤ) : IsOpen (offsetSite C n k i) := by
  have f : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => cut z.1 z.2.1) := by unfold cut; fun_prop
  have g : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => bottom i z.1 z.2.1) := by
    by_cases e : i = 0 <;> simp only [bottom,e,ite_true,ite_false] <;> unfold cut <;> fun_prop
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
    ((isOpen_lt continuous_const f).inter
    (((isOpen_lt g continuous_snd.snd.fst).inter (isOpen_lt continuous_snd.snd.fst
      continuous_const)).inter ((entrance_open C n k).preimage continuous_snd))))

variable {C : Chart} {n : ℕ} {k : Kind} {v a t : ℝ} {i : ℤ} {x : Torus n}

theorem offset_push (hn : 2 ≤ n) (hk : k = .plain ∨ k = .signed)
    (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ offsetSite C n k i) :
    lpush t i (pad x) ∈ layer (tower C n).input (n+2) k v a := by
  simp only [offsetSite,mem_ofPred_eq] at h
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩,hc,⟨tl,tu⟩,h⟩ := h
  have p := to_child h
  have eq : raw k v a = cut v a := by rcases hk with rfl|rfl <;> rfl
  have ma : cut v a < 211/100 := by unfold cut; linarith
  have ofst : Offset (2-cut v a) t i := by
    refine ⟨⟨by linarith,by linarith⟩,?_,tu⟩
    rcases show i=0 ∨ i=1 by omega with rfl|rfl
    · exact Or.inl ⟨rfl,tl.le⟩
    · simp only [bottom,one_ne_zero,ite_false] at tl
      exact Or.inr ⟨rfl,by linarith⟩
  have lb := (bounds ofst).1
  refine ⟨vl.le,vr.le,by linarith,by linarith,Or.inl ⟨ar,t,i,pad x,rfl,?_,p.1,
    by linarith,by rw [eq]; linarith,fun e => by linarith,?_⟩⟩
  · unfold rule
    rw [eq,ite_eq_left (And.intro (by omega : 4 ≤ n+2) (And.intro hk.symm hc))]
    exact ofst
  · intro hks _
    have lt := p.2 hks
    refine ⟨?_,fun _ _ tt => by linarith⟩
    rcases ofst.left with ⟨rfl,m⟩|⟨rfl,m⟩
    · left; exact ⟨rfl,by linarith,tu⟩
    · right; norm_num; constructor <;> linarith

theorem offset_open (hn : 2 ≤ n) (hk : k = .plain ∨ k = .signed)
    (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ offsetSite C n k i) :
    insert n (ang (t+2*i),x) ∈ atSlice (n+1) (layer (tower C n).input (n+2) k) v a := by
  let g : ℝ → UnitAddCircle := fun u => ang (u+2*i)
  have og : IsOpenMap g := ang_open.comp (Homeomorph.addRight ((2:ℝ)*i)).isOpenMap
  let f : ℝ × ℝ × ℝ × Torus n → ℝ × ℝ × Torus (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map g id))
  have op : IsOpenMap f := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (og.prodMap IsOpenMap.id)))
  have sub : f '' offsetSite C n k i ⊆ {z | pad z.2.2 ∈ layer (tower C n).input (n+2) k z.1 z.2.1} := by
    rintro _ ⟨⟨w,b,u,p⟩,q,rfl⟩
    change pad (insert n (ang (u+2*i),p)) ∈ layer (tower C n).input (n+2) k w b
    rw [pad_insert]
    exact offset_push hn hk hi q
  exact interior_maximal sub (op _ (offset_op _ _ _ _)) ⟨(v,a,t,x),h,rfl⟩

#print axioms offset_open
end
end Signed
