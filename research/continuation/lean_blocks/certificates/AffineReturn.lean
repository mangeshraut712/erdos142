import SignedMesh
import PositiveData
namespace Signed.Flow
open AllLengths Step Major Error Set MeasureTheory Filter
noncomputable section
set_option maxHeartbeats 2000000

def paramA (k : ℕ) (t : ℝ) := ((k:ℝ)+t)/1000

theorem paramOK {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    paramA k t ∈ Icc (0:ℝ) 1 := by
  have u : (k:ℝ)+1 ≤ 1000 := by exact_mod_cast (show k+1 ≤ 1000 by omega)
  unfold paramA
  constructor <;> linarith [ht.1,ht.2,Nat.cast_nonneg (α:=ℝ) k]

theorem paramCell (k : ℕ) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    100*(paramA k t+1) ∈ Icc (((100+k/10:ℕ):ℝ)) (((100+k/10:ℕ):ℝ)+1) := by
  have b : (10:ℝ)*((k/10:ℕ):ℝ) ≤ (k:ℝ) := by exact_mod_cast (show 10*(k/10) ≤ k by omega)
  have c : (k:ℝ)+1 ≤ 10*((k/10:ℕ):ℝ)+10 := by exact_mod_cast (show k+1 ≤ 10*(k/10)+10 by omega)
  unfold paramA
  push_cast
  constructor <;> linarith [ht.1,ht.2]

theorem atParam {i : ℕ} {a : ℝ} (hl : 100*(a+1) ∈ Icc (i:ℝ) (i+1)) (x : ℝ) :
    value a x = 10^9 * Major.blend tab i ⌊1000*x⌋₊ (100*(a+1)-i) (1000*x-⌊1000*x⌋₊) := by
  have h : 0 ≤ 100*(a+1) := le_trans (by positivity) hl.1
  unfold value
  dsimp only
  rcases hl.2.eq_or_lt with e|e
  · have q : ⌊100*(a+1)⌋₊ = i+1 := by
      apply (Nat.floor_eq_iff h).mpr
      push_cast
      constructor <;> linarith
    rw [q,e]
    push_cast
    unfold Major.blend line
    ring
  · rw [(Nat.floor_eq_iff h).mpr ⟨hl.1,e⟩]

theorem alignedPoint (k : ℕ) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) (x : ℝ) (hx : 0 < x) :
    model (paramA k t) x = line (model (paramA k 0) x) (model (paramA k 1) x) t := by
  have o : (0:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have p : (1:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  simp only [model,ite_eq_right hx.not_gt]
  split
  · rw [atParam (paramCell k ht),atParam (paramCell k o),atParam (paramCell k p)]
    unfold Major.blend paramA line
    ring
  · unfold line
    ring

theorem alignedBand {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    {l u : ℝ} (hl : 0 ≤ l) (hu : l ≤ u) :
    bandValue (paramA k t) l u = line (bandValue (paramA k 0) l u) (bandValue (paramA k 1) l u) t := by
  have o := closedInt (paramOK hk (show (0:ℝ) ∈ Icc (0:ℝ) 1 by simp)) l u
  have p := closedInt (paramOK hk (show (1:ℝ) ∈ Icc (0:ℝ) 1 by simp)) l u
  have e : bandValue (paramA k t) l u =
      ∫ x in l..u, ((1-t)*model (paramA k 0) x + t*model (paramA k 1) x) := by
    apply intervalIntegral.integral_congr_Ioo_of_le hu
    intro x h
    exact alignedPoint k ht x (hl.trans_lt h.1)
  rw [e,intervalIntegral.integral_add (o.const_mul _) (p.const_mul _),
    intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul]
  rfl

theorem alignedReturn {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    {w : ℝ} (hw : 0 ≤ w) :
    positiveProxy (paramA k t) w =
    line (positiveProxy (paramA k 0) w) (positiveProxy (paramA k 1) w) t := by
  unfold positiveProxy
  split
  · rw [alignedBand hk ht (le_max_left _ _) (max_le hw (by linarith : w-1 ≤ w))]
    unfold line
    ring
  · next h =>
    have m : 1 ≤ min 2 w := le_min (by norm_num) (by linarith)
    rw [alignedBand hk ht (sub_nonneg.mpr m) (by linarith : min 2 w-1 ≤ min 2 w)]
    unfold line
    ring

#print axioms alignedReturn
end
end Signed.Flow

namespace Signed.Flow
open AllLengths Step Major Error Set MeasureTheory Filter
noncomputable section
set_option maxHeartbeats 2400000

def region := Icc (41/100:ℝ) (211/100)
def supportsAt (a w d : ℝ) : Prop := ∀ u ∈ region,
    positiveProxy a u ≤ positiveProxy a w + d*(u-w) + 425000000*(u-w)^2

def SupportEstimate : Prop :=
  ∀ k : ℕ, k < 1000 → ∀ w ∈ region, ∃ d e : ℝ,
    supportsAt (paramA k 0) w d ∧ supportsAt (paramA k 1) w e ∧ |e-d| ≤ 65000

theorem windowRange {i k : ℕ} (hi : i < 200) (hk : k < 1000) {s t : ℝ}
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) : W i k s t ∈ region := by
  have q : (i:ℝ)+1 ≤ 200 := by exact_mod_cast (show i+1 ≤ 200 by omega)
  obtain ⟨l,r⟩ := paramOK hk ht
  unfold paramA at l r
  unfold W RimInput.cut
  constructor <;> linarith [hs.1,hs.2,Nat.cast_nonneg (α:=ℝ) i]

theorem supportChord {x y d e s a b w : ℝ} (hs : s ∈ Icc (0:ℝ) 1)
    (hx : x ∈ region) (hy : y ∈ region) (hw : line x y s = w)
    (p : supportsAt a w d) (q : supportsAt b w e)
    {c : ℝ} (hc : (e-d)*(y-x)+425000000*(y-x)^2 ≤ c) (hn : 0 ≤ c) :
    line (positiveProxy a x) (positiveProxy b y) s ≤
    line (positiveProxy a w) (positiveProxy b w) s + c/4 := by
  refine (line_mono hs (p x hx) (q y hy)).trans ?_
  have z := mul_le_mul_of_nonneg_left hc (mul_nonneg hs.1 (sub_nonneg.mpr hs.2))
  have j := mul_le_mul_of_nonneg_right (show s*(1-s) ≤ 1/4 by nlinarith [sq_nonneg (s-1/2)]) hn
  rw [← hw]
  unfold line
  linarith only [z,j]

theorem supportAll (g : SupportEstimate) {k : ℕ} (hk : k < 1000)
    {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) {w : ℝ} (hw : w ∈ region) :
    ∃ d, supportsAt (paramA k t) w d := by
  obtain ⟨d,e,p,q,_⟩ := g k hk w hw
  refine ⟨line d e t,?_⟩
  intro u hu
  have h := line_mono ht (p u hu) (q u hu)
  have nn {x : ℝ} (h : x ∈ region) : 0 ≤ x := le_trans (by norm_num : (0:ℝ) ≤ 41/100) h.1
  rw [alignedReturn hk ht (nn hu),alignedReturn hk ht (nn hw)]
  unfold line at h ⊢
  linarith only [h]

theorem positiveError (g : SupportEstimate) {i k : ℕ} (hi : i < 200) (hk : k < 1000)
    {s t : ℝ} (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    bilinear (regularCell i k) s t ≤ regularCell i k s t + 5915/16 := by
  have o : (0:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have z : (1:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have row (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) :
      line (regularCell i k u 0) (regularCell i k u 1) t ≤ regularCell i k u t+4215/16 := by
    have m := windowRange hi hk hu ht
    obtain ⟨d,e,p,q,b⟩ := g k hk _ m
    have c := supportChord ht (windowRange hi hk hu o) (windowRange hi hk hu z)
      (Wrow i k u t) p q (c:=4215/4) (by
        rw [show W i k u 1-W i k u 0 = 15/10000 by unfold W RimInput.cut; ring]
        linarith only [(abs_le.mp b).2]) (by norm_num)
    rw [removeSigned i k hk u o,removeSigned i k hk u z,removeSigned i k hk u ht]
    change line (positiveProxy (paramA k 0) _) (positiveProxy (paramA k 1) _) t ≤
      positiveProxy (paramA k t) _ + _
    rw [alignedReturn hk ht (le_trans (by norm_num : (0:ℝ) ≤ 41/100) m.1)]
    linarith only [c]
  have col : line (regularCell i k 0 t) (regularCell i k 1 t) s ≤ regularCell i k s t+425/4 := by
    obtain ⟨d,p⟩ := supportAll g hk ht (windowRange hi hk hs ht)
    have c := supportChord hs (windowRange hi hk o ht) (windowRange hi hk z ht)
      (Wcol i k s t) p p (c:=425) (by
        rw [show W i k 1 t-W i k 0 t = -(1/1000) by unfold W RimInput.cut; ring]
        norm_num) (by norm_num)
    rw [show line (positiveProxy (paramA k t) (W i k s t))
      (positiveProxy (paramA k t) (W i k s t)) s = positiveProxy (paramA k t) (W i k s t)
      by unfold line; ring] at c
    rw [removeSigned i k hk 0 ht,removeSigned i k hk 1 ht,removeSigned i k hk s ht]
    exact c
  linarith only [twice hs (row 0 o) (row 1 z) col]

theorem regularOfSupport (g : SupportEstimate) : RegularEstimate := by
  intro i k hi hk s hs t ht
  linarith only [positiveError g hi hk hs ht]

#print axioms positiveError
#print axioms regularOfSupport
end
end Signed.Flow
