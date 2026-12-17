import GateBound
namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths Step Major
noncomputable section
set_option maxHeartbeats 2200000
set_option maxRecDepth 15000

theorem gateMajorant {b v s : ℝ} (hb : -1/2 ≤ b) (hv : U b ≤ v)
    (hs : s ∈ Ioo (D0 v) (gate b v)) :
    model v s ≤ 10^9 * (124/100) * GateCost.density v s := by
  let m := (s+gate b v)/2
  have e : s < m := by unfold m; linarith [hs.2]
  have f : m < gate b v := by unfold m; linarith [hs.2]
  obtain ⟨l,r,a,c,j⟩ := GateCost.support hb hv (hs.1.trans e).le f
  obtain ⟨q,_,_,z⟩ := GateCost.box l r a c (hs.1.trans e).le j
  have vr := r.trans_lt GateCost.cuts.2.2.2
  have sl : 0 < s := (le_max_left _ _).trans_lt hs.1
  have sr : s < 85/1000 := e.trans_le z
  obtain ⟨i,il,iu,x,hx,h⟩ := coords (x:=100*v) (l:=9) (u:=37)
    (by push_cast; linarith) (by push_cast; linarith)
  have ha : 100*(v+1) ∈ Icc (((100+i:ℕ):ℝ)) (((100+i:ℕ):ℝ)+1) := by
    push_cast
    constructor <;> linarith [hx.1,hx.2]
  have tk : ⌊1000*s⌋₊ < 85 := by
    have p := Nat.floor_le (by linarith : 0 ≤ 1000*s)
    exact_mod_cast (by linarith : (⌊1000*s⌋₊:ℝ) < 85)
  let u := ⌊1000*s⌋₊
  have hu : 1000*s-u ∈ Icc (0:ℝ) 1 := by
    have p : (u:ℝ) ≤ 1000*s := Nat.floor_le (by linarith)
    have q' : 1000*s < (u:ℝ)+1 := Nat.lt_floor_add_one _
    constructor <;> linarith
  have p := gateOnCell il iu tk hx hu
  rw [show ((i:ℝ)+x)/100 = v by linarith,
    show ((u:ℝ)+(1000*s-u))/1000 = s by ring] at p
  have se : 0 < s ∧ s < 1 := ⟨sl,by linarith⟩
  simp only [model,ite_eq_right sl.not_gt,ite_eq_left se,atParam ha]
  rw [show 100*(v+1)-((100+i:ℕ):ℝ)=x by push_cast; linarith]
  have eq : Major.blend tab (100+i) u x (1000*s-u) = Major.blend Major.X i u x (1000*s-u) := by
    unfold Major.blend tab Major.X
    rw [Nat.add_assoc 100 i 1]
  rw [eq]
  unfold Major.H at p
  linarith only [p]

def deletion (b v : ℝ) := ∫ s in D0 v..gate b v, GateCost.density v s

theorem charge {b v : ℝ} (hb : -1/2 ≤ b) (hv : U b ≤ v) (h : 0 < v ∧ v < 1) :
    -(10^9*(124/100)*deletion b v)/2 ≤ correction b v := by
  have e : Continuous (GateCost.density v) := by unfold GateCost.density; fun_prop
  have g := intervalIntegral.integral_mono_on_of_le_Ioo
    (show D0 v ≤ gate b v from le_add_of_nonneg_right (le_max_left _ _))
    (modelInt h _ _) ((e.intervalIntegrable _ _).const_mul ((10:ℝ)^9*(124/100)))
    (fun s hs => gateMajorant hb hv hs)
  rw [intervalIntegral.integral_const_mul] at g
  rw [correction,ite_eq_right (not_lt.mpr hb)]
  unfold deletion bandValue
  linarith only [g]

def B (v x : ℝ) := (v-676/1000-x)/(1169/1000)
def displaced (v x : ℝ) :=
  ∫ s in D0 v..(D0 v + GateCost.cap v - 28/100*x), GateCost.density v s

theorem changeGate {v : ℝ} (l : GateCost.start ≤ v) (r : v ≤ GateCost.finish) :
    (∫ b in B v (GateCost.width v)..B v 0, deletion b v) =
      GateCost.sectionMass v / (1169/1000) := by
  have hw := (GateCost.bounds l r).2.1
  have e : (∫ b in B v (GateCost.width v)..B v 0, deletion b v) =
      ∫ b in B v (GateCost.width v)..B v 0,
        displaced v ((-(1169/1000))*b+(v-676/1000)) := by
    apply intervalIntegral.integral_congr_Ioo_of_le (by unfold B; linarith)
    intro b h
    have t := h.1
    unfold B at t
    have j : GateCost.width v ≤ GateCost.cap v/(28/100) := min_le_right _ _
    have p : 0 ≤ GateCost.cap v-28/100*(v-U b) := by unfold U; linarith
    have q : gate b v = D0 v + GateCost.cap v - 28/100*(-(1169/1000)*b+(v-676/1000)) := by
      change D0 v + max 0 (GateCost.cap v-28/100*(v-U b)) = _
      rw [max_eq_right p]
      unfold U
      ring
    simp only [deletion,displaced,q]
  rw [e,intervalIntegral.integral_comp_mul_add (displaced v)
    (by norm_num : (-(1169/1000):ℝ) ≠ 0),smul_eq_mul]
  rw [show -(1169/1000)*B v (GateCost.width v)+(v-676/1000) = GateCost.width v by unfold B; ring,
    show -(1169/1000)*B v 0+(v-676/1000) = 0 by unfold B; ring,
    intervalIntegral.integral_symm]
  change _ * (-GateCost.sectionMass v) = _
  ring

#print axioms charge
#print axioms changeGate
end
end Signed.Flow

namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths GateCost
noncomputable section
set_option maxHeartbeats 1800000

theorem rejectedPoint {b v : ℝ} (hb : -1/2 ≤ b) (hu : U b ≤ v)
    (h : D0 v < gate b v) :
    start ≤ v ∧ v ≤ finish ∧ B v (width v) ≤ b ∧ b ≤ B v 0 := by
  obtain ⟨l,r,x,y,_⟩ := GateCost.support hb hu le_rfl h
  unfold U at x y
  unfold B
  exact ⟨l,r,by linarith,by linarith⟩

def originalGate (v : ℝ) := ∫ b in B v (width v)..B v 0, deletion b v

theorem gatePiece {a c : ℝ} (l : start ≤ a) (e : a ≤ c) (r : c ≤ finish) :
    (∫ v in a..c, originalGate v) = (∫ v in a..c, sectionMass v)/(1169/1000) := by
  rw [div_eq_mul_inv,← intervalIntegral.integral_mul_const]
  apply intervalIntegral.integral_congr_Ioo_of_le e
  intro v h
  unfold originalGate
  rw [changeGate (l.trans h.1.le) (h.2.le.trans r),div_eq_mul_inv]

def originalBill :=
  ((∫ v in start..first, originalGate v) + (∫ v in first..second, originalGate v) +
    (∫ v in second..finish, originalGate v))*10^9*(124/100)/(32*mu)

theorem gateBillExact : originalBill = GateCost.integralCost := by
  obtain ⟨a,b,c,_⟩ := cuts
  unfold originalBill GateCost.integralCost
  rw [gatePiece le_rfl a.le (b.trans c).le,gatePiece a.le b.le c.le,
    gatePiece (a.trans b).le c.le le_rfl]
  ring

theorem gateBill : originalBill ≤ 16795 := gateBillExact.trans_le GateCost.high

#print axioms rejectedPoint
#print axioms gateBill
end
end Signed.Flow

namespace Signed.Flow
open MeasureTheory Set RimInput GateCost
noncomputable section
set_option maxHeartbeats 2000000

theorem deletionInt (v a c : ℝ) : IntervalIntegrable (fun b => deletion b v) volume a c := by
  have e : density v = poly (29/100-7/100*v) (156/100) 0 0 := by
    funext s; unfold density poly; ring
  apply Continuous.intervalIntegrable
  unfold deletion
  simp_rw [e,integralPoly]
  unfold anti gate D0 V U
  fun_prop

theorem originalInt {a c : ℝ} (l : start ≤ a) (e : a ≤ c) (r : c ≤ finish) :
    IntervalIntegrable originalGate volume a c := by
  have m : Continuous (fun v => sectionMass v/(1169/1000)) := by
    simp_rw [verticalSum]
    unfold density width GateCost.cap D0 V
    fun_prop
  have h : ContinuousOn originalGate (Icc a c) := by
    apply m.continuousOn.congr
    intro v hv
    exact changeGate (l.trans hv.1) (hv.2.trans r)
  exact (show ContinuousOn originalGate (uIcc a c) by rw [uIcc_of_le e]; exact h).intervalIntegrable

#print axioms deletionInt
#print axioms originalInt
end
end Signed.Flow
