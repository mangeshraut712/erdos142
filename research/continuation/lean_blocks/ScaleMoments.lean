import Solid
namespace Signed.RightCost
open Signed.Simplex
noncomputable section
set_option maxHeartbeats 2500000
set_option maxRecDepth 4000

def vec (v : Vec) : Triple := ⟨v.x/1000000000,v.y/1000000000,v.z/1000000000⟩

theorem first (p : Vec) : (vec p).sum = (p.sum:ℝ)/10^9 := by
  unfold vec Vec.sum Triple.sum
  push_cast
  ring

theorem second (p q : Vec) :
    moment2 (vec p) (vec q) = (m2 p q:ℝ)/(12*10^18) := by
  unfold moment2
  rw [first,first]
  unfold dot vec m2 Vec.dot
  push_cast
  ring

theorem third (p q r : Vec) :
    moment3 (vec p) (vec q) (vec r) = (m3 p q r:ℝ)/(60*10^27) := by
  unfold moment3
  rw [first,first,first]
  unfold dot vec m3 Vec.dot
  push_cast
  ring

theorem natBound (p q : ℕ) : (p:ℝ)-q ≤ ((p-q : ℕ):ℝ) := by
  rw [sub_le_iff_le_add]
  exact_mod_cast (show p ≤ p-q+q by omega)

theorem scaled (h a s : Vec) :
    integrated (vec h) (vec a) (vec s) ≤ (moment h a s:ℝ)/(360*10^33) := by
  unfold integrated
  simp only [first,second,third]
  unfold moment S
  dsimp only
  refine le_trans ?_ (div_le_div_of_nonneg_right (natBound _ _) (by norm_num))
  push_cast
  exact le_of_eq (by ring)

def cost (x y z : Point) :=
  avg (fun u v =>
    verticalIntegral (aff ⟨x.H,y.H,z.H⟩ u v) (aff ⟨x.A,y.A,z.A⟩ u v)
      (aff (vec ⟨x.base,y.base,z.base⟩) u v))

theorem integrated_triangle (x y z : Point) :
    cost x y z ≤ ((triangle x y z).2:ℝ)/(360*10^33) := by
  let h := Vec.mk x.h y.h z.h
  let a := Vec.mk (1000*x.a) (1000*y.a) (1000*z.a)
  let s := Vec.mk x.base y.base z.base
  have e : (⟨x.A,y.A,z.A⟩ : Triple) = vec a := by
    unfold Point.A vec a
    push_cast
    congr 1 <;> ring
  unfold cost
  rw [e,solid]
  change integrated (vec h) (vec a) (vec s) ≤ _
  refine (scaled h a s).trans ?_
  have g : (triangle x y z).2 = moment h a s := by
    change (if h.sum = 0 then (true,0) else
      (within x && within y && within z, moment h a s)).2 = _
    split
    · next he =>
      have hh : h = ⟨0,0,0⟩ := by
        unfold Vec.sum at he
        have hx : h.x = 0 := by omega
        have hy : h.y = 0 := by omega
        have hz : h.z = 0 := by omega
        exact (show h = ⟨h.x,h.y,h.z⟩ from rfl).trans (by rw [hx,hy,hz])
      rw [hh]
      simp [moment,m2,m3,Vec.sum,Vec.dot]
    · rfl
  rw [g]

#print axioms integrated_triangle
end
end Signed.RightCost
