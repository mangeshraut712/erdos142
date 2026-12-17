import KnotFloor
import Reach
namespace Signed.Lower
open Set OrdinaryCells Error RimInput
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 9000

def scaled (r a t : ℝ) := 1000000*concrete.E (t/1000000) r a

theorem segment (P Q : Panel) {p q : ℝ} (lt : p < q) {u : ℝ} (hu : u ∈ Icc (0:ℝ) 1) (r a : ℝ) :
    1000000*(between (line p q u/1000000) p q P Q).f r a =
      line (1000000*P.f r a) (1000000*Q.f r a) u := by
  have e : (1000000*(line p q u/1000000)-p)/(q-p) = u := by
    rw [div_eq_iff (sub_ne_zero.mpr lt.ne')]
    unfold line
    ring
  unfold between Signed.blend
  dsimp only
  rw [e,min_eq_right hu.2,max_eq_right hu.1]
  unfold line
  ring

theorem atLast (P Q : Panel) {p q : ℝ} (lt : p < q) (r a : ℝ) :
    1000000*(between (q/1000000) p q P Q).f r a = 1000000*Q.f r a := by
  simpa [line] using segment P Q lt (show (1:ℝ) ∈ Icc 0 1 by simp) r a

variable {i j : ℕ} {r a : ℝ}

def lev0 (i j : ℕ) := knot i j (charts[0]' (by decide)).2
theorem low0 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev0 i j:ℝ) ≤ 1000000*roof table0 r a :=
  knotFloor hr ha (charts[0]' (by decide)).2

def lev1 (i j : ℕ) := knot i j (charts[1]' (by decide)).2
theorem low1 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev1 i j:ℝ) ≤ 1000000*roof table209000 r a :=
  knotFloor hr ha (charts[1]' (by decide)).2

def lev2 (i j : ℕ) := knot i j (charts[2]' (by decide)).2
theorem low2 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev2 i j:ℝ) ≤ 1000000*roof table269000 r a :=
  knotFloor hr ha (charts[2]' (by decide)).2

def lev3 (i j : ℕ) := knot i j (charts[3]' (by decide)).2
theorem low3 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev3 i j:ℝ) ≤ 1000000*roof table304000 r a :=
  knotFloor hr ha (charts[3]' (by decide)).2

def lev4 (i j : ℕ) := knot i j (charts[4]' (by decide)).2
theorem low4 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev4 i j:ℝ) ≤ 1000000*roof table340000 r a :=
  knotFloor hr ha (charts[4]' (by decide)).2

def lev5 (i j : ℕ) := knot i j (charts[5]' (by decide)).2
theorem low5 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev5 i j:ℝ) ≤ 1000000*roof table380000 r a :=
  knotFloor hr ha (charts[5]' (by decide)).2

def lev6 (i j : ℕ) := knot i j (charts[6]' (by decide)).2
theorem low6 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev6 i j:ℝ) ≤ 1000000*roof table440000 r a :=
  knotFloor hr ha (charts[6]' (by decide)).2

def lev7 (i j : ℕ) := knot i j (charts[7]' (by decide)).2
theorem low7 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev7 i j:ℝ) ≤ 1000000*roof table500000 r a :=
  knotFloor hr ha (charts[7]' (by decide)).2

theorem part0 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 0 209000 (lev0 i j) (lev1 i j) := by
  intro u hu
  refine (line_mono hu (low0 hr ha) (low1 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 0 209000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 0 ≤ 1000000*(line 0 209000 u/1000000) ∧
      1000000*(line 0 209000 u/1000000) ≤ 209000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (0:ℝ) < 209000) hu r a

theorem part1 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 209000 269000 (lev1 i j) (lev2 i j) := by
  intro u hu
  refine (line_mono hu (low1 hr ha) (low2 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 209000 269000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 209000 ≤ 1000000*(line 209000 269000 u/1000000) ∧
      1000000*(line 209000 269000 u/1000000) ≤ 269000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  by_cases b : 1000000*(line 209000 269000 u/1000000) ≤ 209000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (209000:ℝ) 269000 0 = 209000 by norm_num [line],
      atLast _ _ (by norm_num : (0:ℝ) < 209000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (209000:ℝ) < 269000) hu r a

theorem part2 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 269000 304000 (lev2 i j) (lev3 i j) := by
  intro u hu
  refine (line_mono hu (low2 hr ha) (low3 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 269000 304000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 269000 ≤ 1000000*(line 269000 304000 u/1000000) ∧
      1000000*(line 269000 304000 u/1000000) ≤ 304000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 269000 304000 u/1000000) ≤ 209000)]
  by_cases b : 1000000*(line 269000 304000 u/1000000) ≤ 269000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (269000:ℝ) 304000 0 = 269000 by norm_num [line],
      atLast _ _ (by norm_num : (209000:ℝ) < 269000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (269000:ℝ) < 304000) hu r a

theorem part3 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 304000 340000 (lev3 i j) (lev4 i j) := by
  intro u hu
  refine (line_mono hu (low3 hr ha) (low4 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 304000 340000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 304000 ≤ 1000000*(line 304000 340000 u/1000000) ∧
      1000000*(line 304000 340000 u/1000000) ≤ 340000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 304000 340000 u/1000000) ≤ 209000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 304000 340000 u/1000000) ≤ 269000)]
  by_cases b : 1000000*(line 304000 340000 u/1000000) ≤ 304000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (304000:ℝ) 340000 0 = 304000 by norm_num [line],
      atLast _ _ (by norm_num : (269000:ℝ) < 304000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (304000:ℝ) < 340000) hu r a

theorem part4 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 340000 380000 (lev4 i j) (lev5 i j) := by
  intro u hu
  refine (line_mono hu (low4 hr ha) (low5 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 340000 380000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 340000 ≤ 1000000*(line 340000 380000 u/1000000) ∧
      1000000*(line 340000 380000 u/1000000) ≤ 380000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 340000 380000 u/1000000) ≤ 209000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 340000 380000 u/1000000) ≤ 269000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 340000 380000 u/1000000) ≤ 304000)]
  by_cases b : 1000000*(line 340000 380000 u/1000000) ≤ 340000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (340000:ℝ) 380000 0 = 340000 by norm_num [line],
      atLast _ _ (by norm_num : (304000:ℝ) < 340000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (340000:ℝ) < 380000) hu r a

theorem part5 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 380000 440000 (lev5 i j) (lev6 i j) := by
  intro u hu
  refine (line_mono hu (low5 hr ha) (low6 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 380000 440000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 380000 ≤ 1000000*(line 380000 440000 u/1000000) ∧
      1000000*(line 380000 440000 u/1000000) ≤ 440000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 380000 440000 u/1000000) ≤ 209000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 380000 440000 u/1000000) ≤ 269000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 380000 440000 u/1000000) ≤ 304000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 380000 440000 u/1000000) ≤ 340000)]
  by_cases b : 1000000*(line 380000 440000 u/1000000) ≤ 380000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (380000:ℝ) 440000 0 = 380000 by norm_num [line],
      atLast _ _ (by norm_num : (340000:ℝ) < 380000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  rw [ite_eq_left t.2]
  exact segment _ _ (by norm_num : (380000:ℝ) < 440000) hu r a

theorem part6 (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) 440000 500000 (lev6 i j) (lev7 i j) := by
  intro u hu
  refine (line_mono hu (low6 hr ha) (low7 hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line 440000 500000 u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : 440000 ≤ 1000000*(line 440000 500000 u/1000000) ∧
      1000000*(line 440000 500000 u/1000000) ≤ 500000 := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 440000 500000 u/1000000) ≤ 209000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 440000 500000 u/1000000) ≤ 269000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 440000 500000 u/1000000) ≤ 304000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 440000 500000 u/1000000) ≤ 340000)]
  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line 440000 500000 u/1000000) ≤ 380000)]
  by_cases b : 1000000*(line 440000 500000 u/1000000) ≤ 440000
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line (440000:ℝ) 500000 0 = 440000 by norm_num [line],
      atLast _ _ (by norm_num : (380000:ℝ) < 440000)]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
  exact segment _ _ (by norm_num : (440000:ℝ) < 500000) hu r a

#print axioms part0
#print axioms part6
end
end Signed.Lower
