import Tally
namespace Signed.Lower
open AllLengths RimInput Set OrdinaryCells Flow
noncomputable section
set_option maxHeartbeats 1800000

def height (a : ℕ) := 564000+(1414*(a+1)+9)/10
def bottom (a : ℕ) := (height a+101-1000000)/100
def gap (a r : ℕ) := 1000*a+3240000-1169*(r+1)
def cap (a r : ℕ) (k : Bit) : ℕ :=
  if k = (1,1,0) then (tops a r (height a)).1
  else if k.1 = 1 ∧ k.2.1 = 0 ∧ admits (gap a r) r = true then
    (tops a r (height a)).2.1 else 0

structure Valid (a r i : ℕ) (k : Bit) : Prop where
  row : a < 5000
  col : r < 5000
  index : i < 5640
  base : 1169*(r+1) ≤ 1000*a+3240000
  above : bottom a ≤ i
  slack : 0 < (tops a r (height a)).2.2
  below : i < cap a r k

variable {a r i : ℕ} {k : Bit} {x y s : ℝ}
theorem edges (h : x ∈ tile a) :
    (a:ℝ) < 10000*x ∧ 10000*x < (a:ℝ)+1 := by
  obtain ⟨l,u⟩ := h
  unfold lo at l u
  push_cast at u
  constructor <;> linarith

theorem tilePos (h : x ∈ tile a) : 0 < x := by
  linarith [(edges h).1,Nat.cast_nonneg (α:=ℝ) a]

theorem tileUpper {b : ℕ} (h : x ∈ tile a) (u : a < b) : 10000*x < (b:ℝ) :=
  (edges h).2.trans_le (by exact_mod_cast (show a+1 ≤ b from u))

theorem heightBound (h : x ∈ tile a) : 1000000*V x ≤ (height a:ℝ) := by
  have e : 5640000+1414*((a:ℝ)+1) ≤ 10*(height a:ℝ) := by
    exact_mod_cast (by unfold height; omega : 5640000+1414*(a+1) ≤ 10*height a)
  unfold V
  linarith [(edges h).2]

theorem aboveBound (v : Valid a r i k) (h : s ∈ tile i) :
    (height a:ℝ) < 1000000*s+1000000 := by
  have p := v.above
  unfold bottom at p
  have e : (height a:ℝ) ≤ 100*(i:ℝ)+1000000 := by
    exact_mod_cast (by omega : height a ≤ 100*i+1000000)
  linarith [(edges h).1]

theorem smallPixel (v : Valid a r i k) (hr : y ∈ tile r) (ha : x ∈ tile a)
    (hs : s ∈ tile i) : (y,x,s) ∈ smallSet := by
  have c : 1169*((r:ℝ)+1) ≤ 1000*(a:ℝ)+3240000 := by exact_mod_cast v.base
  have u := tileUpper hr v.col
  have w := tileUpper ha v.row
  have d := tileUpper hs v.index
  norm_num at u w d
  refine ⟨tilePos hr,by linarith,tilePos ha,by linarith,?_,?_,?_,?_⟩
  · change U y-1 < x
    unfold U
    linarith [(edges hr).2,(edges ha).1]
  · change -218/1000 < s
    linarith [tilePos hs]
  · change V x-1 < s
    linarith [heightBound ha,aboveBound v hs]
  · change s < V x
    unfold V
    linarith [tilePos ha]

theorem pixelAllowed (v : Valid a r i k) (hr : y ∈ tile r) (ha : x ∈ tile a)
    (hs : s ∈ tile i) : (y,x,s) ∈ allowed k := by
  have u := tileUpper hr v.col
  have w := tileUpper ha v.row
  norm_num at u w
  apply smallAllowed (smallPixel v hr ha hs)
  intro _
  refine ⟨by linarith,Or.inr ?_⟩
  have pay := v.below
  unfold cap at pay
  split at pay
  · rename_i eq
    subst k
    have hit := certifiedHit hr ha (by linarith [tilePos hs]) (aboveBound v hs)
      v.slack (by linarith [tileUpper hs pay])
    obtain ⟨t,⟨_,hi⟩,m,b⟩ := hit
    refine Or.inr ⟨rfl,by linarith,rfl,t/1000000,?_,by linarith,?_⟩
    · linarith [heightBound ha]
    · unfold scaled at b
      linarith
  · split at pay
    · rename_i e
      have g := leftHit hr ha (s:=1000000*s) (v:=height a) (by linarith [tileUpper hs pay])
      unfold scaled at g
      rw [zero_div] at g
      exact Or.inl ⟨e.2.1,by linarith,by linarith⟩
    · omega

theorem pixelInterior (v : Valid a r i k) (hr : y ∈ tile r) (ha : x ∈ tile a)
    (hs : s ∈ tile i) : (y,x,s) ∈ interior (allowed k) := by
  refine interior_maximal (show tile r ×ˢ (tile a ×ˢ tile i) ⊆ allowed k from ?_)
    (isOpen_Ioo.prod (isOpen_Ioo.prod isOpen_Ioo)) (show (y,x,s) ∈ tile r ×ˢ (tile a ×ˢ tile i)
      from ⟨hr,ha,hs⟩)
  rintro ⟨_,_,_⟩ ⟨h,g,z⟩
  exact pixelAllowed v h g z

#print axioms pixelInterior
end
end Signed.Lower
