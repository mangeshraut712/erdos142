import Credits
import Sections
namespace Signed
open AllLengths RimInput MeasureTheory Set
noncomputable section
set_option maxHeartbeats 1100000

variable {Z : Fam} {F : Set Word} {x y : LowPoint} {C : Chart}

theorem disjoint_high (safe : Safe Z) (h : Admit C Z F x) :
    x.out ∉ HSet Z := fun member => HH safe h member member rfl

theorem decode (h : Admit C Z F x) (g : Admit C Z F y) (e : x.out = y.out) :
    x.r = y.r ∧ x.a = y.a ∧ x.i = y.i ∧ x.j = y.j ∧ x.rest = y.rest ∧
    (x.a < 1 → x.s = y.s ∧ x.k = y.k ∧ x.p = y.p) := by
  have twice : x.out+y.out=x.out+x.out := congrArg (x.out+·) e.symm
  obtain ⟨r,a,s⟩ := low_mid h h g twice
  obtain ⟨i,f⟩ := heads twice
  obtain ⟨j,b⟩ := heads f
  have ri := signedMidpoint 1 1 1 _ _ _ _ _ _ (by norm_num)
    ⟨by linarith [h.r.1],h.r.2⟩ ⟨by linarith [h.r.1],h.r.2⟩
    ⟨by linarith [g.r.1],g.r.2⟩ h.i g.i i
  have ua : U x.r + U y.r = 2*U x.r := by unfold U; linarith
  have aj := signedMidpoint _ _ _ _ _ _ _ _ _ ua h.a.2 h.a.2 g.a.2 h.j g.j j
  refine ⟨by linarith,by linarith,ri.2,aj.2,(add_left_cancel b).symm,?_⟩
  intro ax
  have ay : y.a < 1 := by linarith
  obtain ⟨k,c⟩ := heads b
  have vs : V x.a + V y.a = 2*V x.a := by unfold V; linarith
  have sk := signedMidpoint _ _ _ _ _ _ _ _ _ vs
    ⟨(h.win ax).1,(h.win ax).2.1⟩ ⟨(h.win ax).1,(h.win ax).2.1⟩
    ⟨(g.win ay).1,(g.win ay).2.1⟩ h.k g.k k
  exact ⟨by linarith [s ax ax ay],sk.2,(add_left_cancel c).symm⟩

def code (x : LowPoint) := (x.i,x.j,if x.a < 1 then x.k else 0)
def piece (C : Chart) (Z : Fam) (F : Set Word) (j : ℤ × ℤ × ℤ) :=
  LowPoint.out '' {x | Admit C Z F x ∧ code x = j}

theorem separate {j k : ℤ × ℤ × ℤ} (h : j ≠ k) :
    Disjoint (piece C Z F j) (piece C Z F k) := by
  rw [Set.disjoint_left]
  rintro _ ⟨x,⟨hx,rfl⟩,rfl⟩ ⟨y,⟨hy,rfl⟩,e⟩
  obtain ⟨_,a,i,u,_,b⟩ := decode hx hy e.symm
  apply h
  unfold code
  rw [i,u,← a]
  split
  · next t => rw [(b t).2.1]
  · rfl

local instance circleProb : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

/-- Haar lower bound for arbitrary disjoint open subfamilies of the terminal pieces. -/
theorem combine_terminal {d : ℕ} (safe : Safe Z) (s : Finset (ℤ × ℤ × ℤ))
    (family : ℤ × ℤ × ℤ → Set (Torus d)) (high : Set (Torus d))
    (oh : IsOpen high) (h : high ⊆ truncSet d (HSet Z))
    (op : ∀ j ∈ s, IsOpen (family j))
    (inc : ∀ j ∈ s, family j ⊆ truncSet d (piece C Z F j)) :
    volume.real high + (∑ j ∈ s, volume.real (family j)) ≤
      volume.real (interior (truncSet d (terminal C Z F))) := by
  have allOpen : IsOpen (⋃ j ∈ s, family j) :=
    isOpen_biUnion fun j hj => op j hj
  have dh : Disjoint high (⋃ j ∈ s, family j) := by
    rw [Set.disjoint_left]
    intro t ht hm
    obtain ⟨j,hj,hf⟩ := mem_iUnion₂.mp hm
    obtain ⟨x,⟨hx,_⟩,e⟩ := inc j hj hf
    exact disjoint_high safe hx (e.symm ▸ (show pad t ∈ HSet Z from h ht))
  have dj : (s:Set (ℤ × ℤ × ℤ)).PairwiseDisjoint family := by
    intro i hi j hj ne
    rw [Function.onFun,Set.disjoint_left]
    exact fun _ hx hy => Set.disjoint_left.mp (separate ne) (inc i hi hx) (inc j hj hy)
  have mem : high ∪ (⋃ j ∈ s, family j) ⊆ truncSet d (terminal C Z F) := by
    rintro t (a|a)
    · exact Or.inr (h a)
    · obtain ⟨j,hj,hf⟩ := mem_iUnion₂.mp a
      obtain ⟨x,⟨hx,_⟩,e⟩ := inc j hj hf
      exact Or.inl ⟨x,hx,e⟩
  have b := measureReal_mono (μ := volume) (interior_maximal mem (oh.union allOpen))
    (measure_ne_top _ _)
  rw [measureReal_union dh allOpen.measurableSet (measure_ne_top _ _) (measure_ne_top _ _),
    measureReal_biUnion_finset dj (fun i hi => (op i hi).measurableSet) (fun _ _ => measure_ne_top _ _)] at b
  exact b

#print axioms combine_terminal
end
end Signed
