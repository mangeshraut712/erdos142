import SamePlanes
namespace Signed.RightCost
open RimInput
noncomputable section
set_option maxHeartbeats 1900000
set_option maxRecDepth 10000

def Point.R (v : Point) := (v.r:ℝ)/1000
def Point.A (v : Point) := (v.a:ℝ)/1000000
def Point.H (v : Point) := (v.h:ℝ)/1000000000

def value (v : Point) (p : Row) :=
  1000000*p.A + (1000*v.r:ℕ)*p.B + v.a*p.C
def highest (v : Point) := source.foldl (fun n p => max n (value v p)) 0

theorem fold_bound (v : Point) (l : List Row) (n : ℤ) :
    let s := l.foldl (fun m p => max m (value v p)) n
    n ≤ s ∧ ∀ p ∈ l, value v p ≤ s := by
  induction l generalizing n with
  | nil => simp
  | cons a l ih =>
    have h := ih (max n (value v a))
    refine ⟨(le_max_left _ _).trans h.1,?_⟩
    intro p hp
    rcases List.mem_cons.mp hp with rfl|g
    · exact (le_max_right _ _).trans h.1
    · exact h.2 _ g

theorem up (v : Point) {p : Row} (h : p ∈ source) :
    value v p ≤ 1000*(v.base:ℤ)+1000*(v.h:ℤ) := by
  have hh : value v p ≤ highest v := (fold_bound v source 0).2 _ h
  have he : v.h = ((highest v).toNat-1000*v.base+999)/1000 := rfl
  omega

theorem hNonneg (v : Point) : 0 ≤ v.H :=
  div_nonneg (Nat.cast_nonneg v.h) (by norm_num)

theorem point (v : Point) (ha : 400000 ≤ v.a) :
    roof old v.R v.A ≤ V v.A-1+v.H := by
  have b : v.base = 1414*v.a-436000000 := rfl
  have bp : 436000000 ≤ 1414*v.a := by omega
  apply (roof_le _ _ _ _).mpr
  constructor
  · have p := hNonneg v
    have q : (400000:ℝ) ≤ v.a := by exact_mod_cast ha
    unfold D0 V Point.A
    apply max_le <;> linarith only [q,p]
  intro z hz
  rw [← same] at hz
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hz
  have e := (Int.cast_le (R := ℝ)).mpr (up v hp)
  unfold value at e
  rw [b] at e
  push_cast [Nat.cast_sub bp] at e
  simp only [Plane.val,Point.R,Point.A,Point.H,V]
  linarith only [e]

def combination (x y z : Point) (u v w : ℝ) (f : Point → ℝ) :=
  u*f x + v*f y + w*f z

theorem cover (x y z : Point) (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (total : u+v+w=1) (hx : 400000 ≤ x.a) (hy : 400000 ≤ y.a) (hz : 400000 ≤ z.a) :
    let mix := combination x y z u v w
    roof old (mix Point.R) (mix Point.A) ≤ V (mix Point.A)-1+mix Point.H := by
  dsimp only
  have affine : V (combination x y z u v w Point.A)-1+combination x y z u v w Point.H =
      u*(V x.A-1+x.H)+v*(V y.A-1+y.H)+w*(V z.A-1+z.H) := by
    unfold V combination
    linarith only [total]
  rw [affine]
  have useP (p : Point) (h : 400000 ≤ p.a) := (roof_le _ _ _ _).mp (point p h)
  apply (roof_le _ _ _ _).mpr
  constructor
  · unfold D0
    apply max_le
    · have p := mul_nonneg hu ((le_max_left 0 _).trans (useP x hx).1)
      have q := mul_nonneg hv ((le_max_left 0 _).trans (useP y hy).1)
      have r := mul_nonneg hw ((le_max_left 0 _).trans (useP z hz).1)
      exact add_nonneg (add_nonneg p q) r
    · rw [← affine]
      apply le_add_of_nonneg_right
      exact add_nonneg (add_nonneg (mul_nonneg hu (hNonneg x)) (mul_nonneg hv (hNonneg y)))
        (mul_nonneg hw (hNonneg z))
  · intro p hp
    have b := add_le_add (add_le_add
      (mul_le_mul_of_nonneg_left ((useP x hx).2 p hp) hu)
      (mul_le_mul_of_nonneg_left ((useP y hy).2 p hp) hv))
      (mul_le_mul_of_nonneg_left ((useP z hz).2 p hp) hw)
    refine (le_of_eq ?_).trans b
    unfold Plane.val combination
    linarith only [congrArg (fun t : ℝ => t*p.A) total]

theorem start_edges : (List.range 40).all
    (fun i => decide (400000 ≤ (edge i 0).a)) = true := by decide +kernel

theorem positive_edge (i j : ℕ) (hi : i < 40) : 400000 ≤ (edge i j).a := by
  have h := of_decide_eq_true (List.all_eq_true.mp start_edges i (List.mem_range.mpr hi))
  have g (a : ℕ) : a+2000*0-324000 ≤ a+2000*j-324000 := by omega
  exact h.trans (g _)

#print axioms point
#print axioms cover
#print axioms positive_edge
end
end Signed.RightCost
