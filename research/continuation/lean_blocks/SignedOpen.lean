import Translation
namespace Signed
open AllLengths Set MeasureTheory RimInput
noncomputable section
set_option maxHeartbeats 1800000

def through (i : ℤ) (v a t : ℝ) :=
  (cut v a < 1886/1000 ∧ cut v a-1 < t ∧ t < cut v a) ∨
  (1886/1000 < cut v a ∧ bottom i v a < t ∧ t < 1886/1000)

def freeSite (C : Chart) (n : ℕ) (i : ℤ) :=
  {z : ℝ × ℝ × ℝ × Torus n | (-1 < z.1 ∧ z.1 < 1) ∧ (0 < z.2.1 ∧ z.2.1 < 1) ∧
    1 < z.2.2.1 ∧ through i z.1 z.2.1 z.2.2.1 ∧ z.2.2 ∈ shifted C n i}

theorem free_open (C : Chart) (n : ℕ) (i : ℤ) : IsOpen (freeSite C n i) := by
  have f : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => cut z.1 z.2.1) := by unfold cut; fun_prop
  have g : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => bottom i z.1 z.2.1) := by
    by_cases e : i = 0 <;> simp only [bottom,e,ite_true,ite_false] <;> unfold cut <;> fun_prop
  have t : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => z.2.2.1) := continuous_snd.snd.fst
  have w : IsOpen {z : ℝ × ℝ × ℝ × Torus n | through i z.1 z.2.1 z.2.2.1} :=
    ((isOpen_lt f continuous_const).inter
      ((isOpen_lt (f.sub continuous_const) t).inter (isOpen_lt t f))).union
    ((isOpen_lt continuous_const f).inter ((isOpen_lt g t).inter (isOpen_lt t continuous_const)))
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
    ((isOpen_lt continuous_const t).inter
      (w.inter ((shifted_open C n i).preimage continuous_snd.snd))))

variable {C : Chart} {n : ℕ} {v a t : ℝ} {i : ℤ} {x : Torus n}

theorem push_free (hn : 2 ≤ n) (hi : 0 ≤ i ∧ i ≤ 1)
    (h : (v,a,t,x) ∈ freeSite C n i) :
    lpush t i (pad x) ∈ layer (tower C n).input (n+2) .signed v a := by
  simp only [freeSite,mem_ofPred_eq] at h
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩,ht,tr,h⟩ := h
  have p := shifted_mem (v := a) (by omega : 0 < n) ht h
  have ma : cut v a < 211/100 := by unfold cut; linarith
  have q : t < cut v a ∧ t < 1886/1000 ∧ (i = 1 → cut v a-1 < t) := by
    rcases tr with ⟨u,l,b⟩|⟨u,l,b⟩
    · exact ⟨b,b.trans u,fun _ => l⟩
    · exact ⟨b.trans u,b,fun e => by simpa [bottom,e] using l⟩
  refine ⟨vl.le,vr.le,by linarith,by linarith,Or.inl ⟨ar,t,i,pad x,rfl,?_,p.1,
    by linarith,q.1,fun e => by linarith,fun _ _ => ⟨?_,fun m e _ => p.2 m e⟩⟩⟩
  · change rule (n+2) .signed (cut v a) t i
    unfold rule
    rcases tr with ⟨u,l,b⟩|⟨u,l,b⟩
    · split
      · next e => exact (not_lt_of_ge u.le e.2.2).elim
      · rw [min_eq_right (by linarith : cut v a ≤ 2)]
        exact ⟨l.le,b,hi⟩
    · rw [ite_eq_left (And.intro (by omega : 4 ≤ n+2) (And.intro (Or.inl rfl) u))]
      refine ⟨⟨by linarith,by linarith⟩,?_,b⟩
      rcases show i=0 ∨ i=1 by omega with rfl|rfl
      · exact Or.inl ⟨rfl,l.le⟩
      · simp only [bottom,one_ne_zero,ite_false] at l
        exact Or.inr ⟨rfl,by linarith⟩
  · rcases show i=0 ∨ i=1 by omega with rfl|rfl
    · exact Or.inl ⟨rfl,by linarith,q.2.1⟩
    · right; norm_num; constructor <;> linarith [q.2.2 rfl,q.2.1]

theorem free_lift (hn : 2 ≤ n) (hi : 0 ≤ i ∧ i ≤ 1)
    (h : (v,a,t,x) ∈ freeSite C n i) :
    insert n (ang (t+2*i),x) ∈ atSlice (n+1) (layer (tower C n).input (n+2) .signed) v a := by
  let g : ℝ → UnitAddCircle := fun u => ang (u+2*i)
  have og : IsOpenMap g := ang_open.comp (Homeomorph.addRight ((2:ℝ)*i)).isOpenMap
  let f : ℝ × ℝ × ℝ × Torus n → ℝ × ℝ × Torus (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map g id))
  have op : IsOpenMap f := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (og.prodMap IsOpenMap.id)))
  have sub : f '' freeSite C n i ⊆
      {z | pad z.2.2 ∈ layer (tower C n).input (n+2) .signed z.1 z.2.1} := by
    rintro _ ⟨⟨w,b,u,p⟩,q,rfl⟩
    change pad (insert n (ang (u+2*i),p)) ∈ layer (tower C n).input (n+2) .signed w b
    rw [pad_insert]
    exact push_free hn hi q
  exact interior_maximal sub (op _ (free_open _ _ _)) ⟨(v,a,t,x),h,rfl⟩

#print axioms free_lift
end
end Signed
