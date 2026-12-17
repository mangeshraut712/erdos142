import Geometry
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Error Major Profiles OrdinaryCells
noncomputable section
set_option maxHeartbeats 2600000
set_option maxRecDepth 7000

def lo (i : ℕ) := (i:ℝ)/10000
def mid (i : ℕ) := ((i:ℝ)+1/2)/10000
def tile (i : ℕ) := Ioo (lo i) (lo (i+1))

theorem order (i : ℕ) : lo i < lo (i+1) := by unfold lo; push_cast; linarith
theorem center (i : ℕ) : mid i ∈ tile i := by
  unfold tile mid lo
  push_cast
  constructor <;> linarith

def rowTable (j : ℕ) : Array ℕ := Array.ofFn (fun i : Fin 565 => data (100+j) i.val)
def amountCell (a i : ℕ) := cell (rowTable (a/100)) (rowTable (a/100+1)) a i

theorem tableAt (j k : ℕ) (hk : k < 565) : (rowTable j)[k]?.getD 0 = data (100+j) k := by
  rw [Array.getElem?_eq_getElem (by simp [rowTable,hk])]
  simp [rowTable]

theorem coord {a : ℕ} {x : ℝ} (h : x ∈ tile a) :
    ⌊100*(x+1)⌋₊ = 100+a/100 := by
  obtain ⟨l,r⟩ := h
  unfold lo at l r
  push_cast at r
  have p : 100*((a/100:ℕ):ℝ) ≤ (a:ℝ) := by exact_mod_cast (by omega : 100*(a/100) ≤ a)
  have q : (a:ℝ)+1 ≤ 100*(((a/100:ℕ):ℝ)+1) := by
    exact_mod_cast (by omega : a+1 ≤ 100*(a/100+1))
  apply (Nat.floor_eq_iff (by linarith [Nat.cast_nonneg (α:=ℝ) a])).mpr
  push_cast
  constructor <;> linarith

theorem coordS {i : ℕ} {s : ℝ} (h : s ∈ tile i) :
    ⌊1000*s⌋₊ = i/10 := by
  obtain ⟨l,r⟩ := h
  unfold lo at l r
  push_cast at r
  have p : 10*((i/10:ℕ):ℝ) ≤ (i:ℝ) := by exact_mod_cast (by omega : 10*(i/10) ≤ i)
  have q : (i:ℝ)+1 ≤ 10*(((i/10:ℕ):ℝ)+1) := by
    exact_mod_cast (by omega : i+1 ≤ 10*(i/10+1))
  apply (Nat.floor_eq_iff (by linarith [Nat.cast_nonneg (α:=ℝ) i])).mpr
  constructor <;> linarith

theorem valueCenter (a i : ℕ) (hi : i < 5640) :
    value (mid a) (mid i) = (amountCell a i:ℝ)/4000 := by
  have p : (a:ℝ) = 100*((a/100:ℕ):ℝ)+((a%100:ℕ):ℝ) := by
    exact_mod_cast (by omega : a = 100*(a/100)+a%100)
  have q : (i:ℝ) = 10*((i/10:ℕ):ℝ)+((i%10:ℕ):ℝ) := by
    exact_mod_cast (by omega : i = 10*(i/10)+i%10)
  have x : 100*(mid a+1)-((100+a/100:ℕ):ℝ) = (2*((a%100:ℕ):ℝ)+1)/200 := by
    unfold mid
    push_cast
    linarith only [p]
  have y : 1000*mid i-((i/10:ℕ):ℝ) = (2*((i%10:ℕ):ℝ)+1)/20 := by
    unfold mid
    linarith only [q]
  simp only [value,coord (center a),coordS (center i),x,y,amountCell,OrdinaryCells.cell,
    tableAt _ _ (by omega : i/10 < 565),tableAt _ _ (by omega : i/10+1 < 565)]
  unfold Major.blend line tab
  rw [show 100+(a/100+1)=100+a/100+1 by omega]
  simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_one,Nat.cast_ofNat,Nat.cast_sub (by omega : 2*(a%100)+1 ≤ 200),
    Nat.cast_sub (by omega : 2*(i%10)+1 ≤ 20)]
  ring

theorem meanAffine (i : ℕ) (f : ℝ → ℝ) (c d : ℝ)
    (h : ∀ t ∈ tile i, f t = c+d*t) :
    (∫ t in lo i..lo (i+1), f t) = f (mid i)/10000 := by
  have e : (∫ t in lo i..lo (i+1), f t) = ∫ t in lo i..lo (i+1), c+d*t :=
    intervalIntegral.integral_congr_Ioo_of_le (order i).le h
  rw [e,h _ (center i),intervalIntegral.integral_add (intervalIntegrable_const (c:=c))
    ((show Continuous (fun t : ℝ => d*t) by fun_prop).intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,smul_eq_mul]
  unfold lo mid
  push_cast
  ring

theorem meanSigma (x : ℝ) (i : ℕ) :
    (∫ s in lo i..lo (i+1), value x s) = value x (mid i)/10000 := by
  let j := ⌊100*(x+1)⌋₊
  let k := i/10
  let g (s : ℝ) := 10^9 * Major.blend tab j k (100*(x+1)-j) (1000*s-k)
  apply meanAffine i _ (g 0) (g 1-g 0)
  intro t ht
  simp only [value,coordS ht]
  unfold g Major.blend line j k
  ring

theorem meanA (a : ℕ) (s : ℝ) :
    (∫ x in lo a..lo (a+1), value x s) = value (mid a) s/10000 := by
  let j := 100+a/100
  let k := ⌊1000*s⌋₊
  let g (x : ℝ) := 10^9 * Major.blend tab j k (100*(x+1)-j) (1000*s-k)
  apply meanAffine a _ (g 0) (g 1-g 0)
  intro t ht
  simp only [value,coord ht]
  unfold g Major.blend line j k
  ring

theorem cellIntegral (r a i : ℕ) (hi : i < 5640) :
    (∫ _ in lo r..lo (r+1), ∫ x in lo a..lo (a+1), ∫ s in lo i..lo (i+1), value x s) =
      (amountCell a i:ℝ)/(4000*10^12) := by
  simp_rw [meanSigma]
  rw [intervalIntegral.integral_div,meanA,valueCenter a i hi,intervalIntegral.integral_const,smul_eq_mul]
  unfold lo
  push_cast
  ring

#print axioms tableAt
#print axioms valueCenter
#print axioms cellIntegral
end
end Signed.Lower
