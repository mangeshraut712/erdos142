import Families
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Filter
noncomputable section
set_option maxHeartbeats 2000000

theorem betweenBase (p q : ℝ) (l h : List Plane)
    (a : Conv (roof l)) (b : Mirror (roof l))
    (c : Conv (roof h)) (d : Mirror (roof h)) (t r x : ℝ) :
    0 ≤ (between t p q ⟨_,a,b⟩ ⟨_,c,d⟩).f r x := by
  let w := max 0 (min 1 ((1000000*t-p)/(q-p)))
  have v : 0 ≤ D0 x := le_max_left _ _
  exact add_nonneg
    (mul_nonneg (sub_nonneg.mpr (show w ≤ 1 from max_le zero_le_one (min_le_left _ _)))
      (v.trans (roof_base l r x)))
    (mul_nonneg (show 0 ≤ w from le_max_left _ _) (v.trans (roof_base h r x)))

theorem roofNonneg (p r a : ℝ) : 0 ≤ concrete.E p r a := by
  change 0 ≤ (panel p).f r a
  unfold panel
  dsimp only
  split_ifs <;> exact betweenBase _ _ _ _ _ _ _ _ _ _ _

def smallSet : Set Region := {z | 0 < z.1 ∧ z.1 < 1/2 ∧ 0 < z.2.1 ∧
  z.2.1 < 1/2 ∧ U z.1-1 < z.2.1 ∧ -218/1000 < z.2.2 ∧
  V z.2.1-1 < z.2.2 ∧ z.2.2 < V z.2.1}

theorem smallOpen : IsOpen smallSet := by
  have u : Continuous (fun z : Region => U z.1-1) := by unfold U; fun_prop
  have w : Continuous (fun z : Region => V z.2.1) := by unfold V; fun_prop
  exact (isOpen_lt continuous_const continuous_fst).inter
    ((isOpen_lt continuous_fst continuous_const).inter
    ((isOpen_lt continuous_const continuous_snd.fst).inter
    ((isOpen_lt continuous_snd.fst continuous_const).inter
    ((isOpen_lt u continuous_snd.fst).inter
    ((isOpen_lt continuous_const continuous_snd.snd).inter
    ((isOpen_lt (w.sub continuous_const) continuous_snd.snd).inter
      (isOpen_lt continuous_snd.snd w)))))))

theorem smallAllowed {k : Bit} {r a s : ℝ} (h : (r,a,s) ∈ smallSet)
    (q : branch k r a s) : (r,a,s) ∈ allowed k := by
  simp only [smallSet,mem_ofPred_eq] at h
  obtain ⟨l,u,b,c,d,f,g,t⟩ := h
  exact ⟨l,by linarith,b,by linarith,d,by change a < U r; unfold U; linarith,
    f,g,t,fun e => (u.not_ge e).elim,q⟩

theorem bitChoice {k : Bit} (h : k ∈ Assembly.bits) (e : k.1 ≠ 0) :
    k.2.1 = 0 ∨ k.2.1 = 1 ∧ k.2.2 = 0 := by
  simp only [Assembly.bits,Finset.mem_insert,Finset.mem_singleton] at h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> first | decide | exact (e rfl).elim

theorem signedOpen {k : Bit} (hk : k ∈ Assembly.bits) {r a s : ℝ}
    (h : (r,a,s) ∈ smallSet) (hs : s < 0) :
    (r,a,s) ∈ interior (allowed k) := by
  have op : IsOpen (smallSet ∩ {z : Region | z.2.2 < 0}) :=
    smallOpen.inter (isOpen_lt continuous_snd.snd continuous_const)
  refine interior_maximal ?_ op (show (r,a,s) ∈ smallSet ∩ _ from ⟨h,hs⟩)
  rintro ⟨u,v,w⟩ ⟨p,n⟩
  change w < 0 at n
  refine smallAllowed p (fun e => ⟨p.2.1,?_⟩)
  rcases bitChoice hk e with l|⟨l,m⟩
  · exact Or.inr (Or.inl ⟨l,p.2.2.2.1,n.trans_le (roofNonneg _ _ _)⟩)
  · have b : V v-1 < w := p.2.2.2.2.2.2.1
    exact Or.inr (Or.inr ⟨l,p.2.2.2.1,m,1/2,by linarith,le_rfl,n.trans_le (roofNonneg _ _ _)⟩)

def outer (j : ℕ) (k : Bit) (r : ℝ) :=
  fiber (Assembly.lower j k) (ang (r+2*k.1))
def middle (j : ℕ) (k : Bit) (r a : ℝ) :=
  fiber (outer j k r) (ang (a+2*k.2.1))
def depth (n : ℕ) (k : Bit) (r a s : ℝ) :=
  volume.real (fiber (middle (n+1) k r a) (ang (s+2*k.2.2)))

theorem sliceMeas {d : ℕ} {S : Set (Torus (d+1))} (m : MeasurableSet S) (x : ℝ) :
    MeasurableSet (fiber S (ang x)) :=
  (insert d).measurable.comp (measurable_const.prodMk measurable_id) m

theorem midMeas (j : ℕ) (k : Bit) (r a : ℝ) : MeasurableSet (middle j k r a) :=
  sliceMeas (sliceMeas isOpen_interior.measurableSet _) _

theorem shiftInt {d : ℕ} {S : Set (Torus (d+1))} (m : MeasurableSet S) (c l u : ℝ) :
    IntervalIntegrable (fun t => volume.real (fiber S (ang (t+c)))) volume l u := by
  simpa only [add_sub_cancel_right] using (fiber_int m (l+c) (u+c)).comp_add_right c

theorem shiftMass {d : ℕ} {S : Set (Torus (d+1))} (m : MeasurableSet S)
    (c : ℝ) {l u : ℝ} (h : l ≤ u) (w : u ≤ l+4) :
    (∫ t in l..u, volume.real (fiber S (ang (t+c)))) ≤ 4*volume.real S := by
  let f (t : ℝ) := volume.real (fiber S (ang t))
  change (∫ t in l..u, f (t+c)) ≤ _
  rw [intervalIntegral.integral_comp_add_right f,real_slice S m (l+c)]
  have p := intervalIntegral.integral_mono_interval (le_refl (l+c)) (add_le_add_left h c)
    (by linarith : u+c ≤ l+c+4) (Eventually.of_forall fun _ => measureReal_nonneg)
    (fiber_int m _ _)
  unfold f
  linarith only [p]

theorem entranceBound {n : ℕ} (hn : 0 < n) {k : Bit} (hk : k ∈ Assembly.bits)
    {r a s : ℝ} (h : (r,a,s) ∈ interior (allowed k)) :
    incoming concrete n .terminal a s ≤ depth n k r a s :=
  measureReal_mono (fun _ p => interiorPoint hk hn h p) (measure_ne_top _ _)

theorem densityBound {n : ℕ} (hn : 0 < n) (px : LowX concrete n)
    {k : Bit} (hk : k ∈ Assembly.bits) {r a s : ℝ} (h : (r,a,s) ∈ interior (allowed k))
    (hs : 0 < s ∧ s < 1) :
    unit (n+1)*value a s ≤ depth n k r a s := by
  have q := interior_subset h
  simp only [allowed,mem_ofPred_eq] at q
  refine (lowPoint px (a:=a) ⟨by linarith [q.2.2.1],q.2.2.2.1⟩ hs).trans
    (le_trans ?_ (entranceBound hn hk h))
  exact measureReal_mono (fun _ p => Or.inr (Or.inl ⟨hs,p⟩)) (measure_ne_top _ _)

#print axioms signedOpen
#print axioms shiftMass
#print axioms densityBound
end
end Signed.Lower
