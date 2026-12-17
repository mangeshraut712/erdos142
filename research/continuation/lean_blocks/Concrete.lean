import Data
import Volume
namespace Signed
open MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 1200000

structure Panel where
  f : ℝ → ℝ → ℝ
  cv : Conv f
  mir : Mirror f

def blend (P Q : Panel) (w : ℝ) (hw : 0 ≤ w) (hu : w ≤ 1) : Panel where
  f r a := (1-w)*P.f r a + w*Q.f r a
  cv := by
    intro r a s b t c e h
    have p := mul_le_mul_of_nonneg_left (P.cv r a s b t c e h) (sub_nonneg.mpr hu)
    have q := mul_le_mul_of_nonneg_left (Q.cv r a s b t c e h) hw
    linarith only [p,q]
  mir := by
    intro r a b v l u al lo hi br vb va
    have p := mul_le_mul_of_nonneg_left (P.mir r a b v l u al lo hi br vb va)
      (sub_nonneg.mpr hu)
    have q := mul_le_mul_of_nonneg_left (Q.mir r a b v l u al lo hi br vb va) hw
    linarith only [p,q]

def between (t a b : ℝ) (P Q : Panel) :=
  blend P Q (max 0 (min 1 ((1000000*t-a)/(b-a))))
    (le_max_left _ _) (max_le zero_le_one (min_le_left _ _))

def panel (t : ℝ) : Panel :=
  let A : Panel := ⟨_,convexRoof _,mirror0⟩
  let B : Panel := ⟨_,convexRoof _,mirror209000⟩
  let C : Panel := ⟨_,convexRoof _,mirror269000⟩
  let D : Panel := ⟨_,convexRoof _,mirror304000⟩
  let E : Panel := ⟨_,convexRoof _,mirror340000⟩
  let F : Panel := ⟨_,convexRoof _,mirror380000⟩
  let G : Panel := ⟨_,convexRoof _,mirror440000⟩
  let H : Panel := ⟨_,convexRoof _,mirror500000⟩
  if 1000000*t ≤ 209000 then between t 0 209000 A B else
  if 1000000*t ≤ 269000 then between t 209000 269000 B C else
  if 1000000*t ≤ 304000 then between t 269000 304000 C D else
  if 1000000*t ≤ 340000 then between t 304000 340000 D E else
  if 1000000*t ≤ 380000 then between t 340000 380000 E F else
  if 1000000*t ≤ 440000 then between t 380000 440000 F G else
  between t 440000 500000 G H

def knots : List (ℝ × ℝ) :=
  [(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
   (565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
def slope (t : ℝ) := max 0 (knots.foldl (fun v k => max v ((1000*t-k.2)/k.1)) 0)

def concrete : Chart where
  E t := (panel t).f
  κ := slope
  kn _ := le_max_left _ _
  conv t := (panel t).cv
  mirror t r a b v _ _ := (panel t).mir r a b v

theorem concreteScore (d : ℕ) : Scorable (massRegion concrete d) := by
  intro P h
  exact score concrete d P (fun x hx => interior_subset (h x hx))

theorem conditionalTarget (mass : Mass concrete) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123 / 1000000 : ℝ) * m)^n ≤ A.card :=
  result mass m hm

#print axioms concrete
#print axioms concreteScore
#print axioms conditionalTarget
end
end Signed
