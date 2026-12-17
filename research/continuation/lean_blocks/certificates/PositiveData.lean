import GridIntegral
namespace Signed.Flow
open AllLengths Step Profiles Major Error Set
noncomputable section
set_option maxRecDepth 18000
set_option maxHeartbeats 4000000

def checkEnd (j : ℕ) := decide (2*data (100+j) 1000 ≤ freeFloor+1249000000)
theorem checkEnds : (List.range 101).all checkEnd = true := by decide +kernel

theorem jumpsAt {i : ℕ} (lo : 100 ≤ i) (hi : i ≤ 200) :
    freeFloor ≤ data i 0 + data i 1000 ∧ 2*data i 1000 ≤ freeFloor+1249000000 := by
  have e := allRows i (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true] at e
  have p := List.all_eq_true.mp e.2 1000 (List.mem_range.mpr (by decide))
  simp only [accepts,ite_eq_right (by omega : i ≠ 201),Profiles.valid,
    Bool.and_eq_true,decide_eq_true_eq,ite_eq_left (by decide : 1000 < 3001),ite_true] at p
  have h := List.all_eq_true.mp checkEnds (i-100) (List.mem_range.mpr (by omega))
  unfold checkEnd at h
  rw [show 100+(i-100)=i by omega] at h
  exact ⟨by rw [Nat.add_comm]; exact p.2.1.2.2.2.2,of_decide_eq_true h⟩

theorem knotSlope {i j : ℕ} (hi : i ≤ 200) (hj : j < 1000) :
    |(data i (j+1):ℝ)-data i j| ≤ 1700000 := by
  have e := allRows i (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true] at e
  have p := List.all_eq_true.mp e.2 j (List.mem_range.mpr (by omega))
  simp only [accepts,ite_eq_right (by omega : i ≠ 201),Profiles.valid,
    Bool.and_eq_true,decide_eq_true_eq,ite_eq_left (by omega : j < 3001),
    ite_eq_right (by omega : j ≠ 1000)] at p
  obtain ⟨a,b⟩ := p.2.1.2.2
  have c := (Nat.cast_le (α:=ℝ)).mpr a
  have d := (Nat.cast_le (α:=ℝ)).mpr b
  push_cast at c d
  rw [abs_le]
  constructor <;> linarith only [c,d]

theorem knotParam {i j : ℕ} (hi : i < 200) (hj : j ≤ 1000) :
    |(data (i+1) j:ℝ)-data i j| ≤ 1300000 := by
  have e := allRows (i+1) (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true] at e
  have p := List.all_eq_true.mp e.2 j (List.mem_range.mpr (by omega))
  simp only [accepts,ite_eq_right (by omega : i+1 ≠ 201),Profiles.valid,
    Bool.and_eq_true,decide_eq_true_eq,Nat.add_sub_cancel] at p
  obtain ⟨a,b⟩ := p.2.2
  have c := (Nat.cast_le (α:=ℝ)).mpr a
  have d := (Nat.cast_le (α:=ℝ)).mpr b
  push_cast at c d
  rw [abs_le]
  constructor <;> linarith only [c,d]

def rowVal (i : ℕ) (s : ℝ) (j : ℕ) := line (data i j) (data (i+1) j) s

theorem jumpsRow {i : ℕ} {s : ℝ} (lo : 100 ≤ i) (hi : i < 200) (hs : s ∈ Icc (0:ℝ) 1) :
    (freeFloor:ℝ) ≤ rowVal i s 0 + rowVal i s 1000 ∧
      2*rowVal i s 1000 ≤ (freeFloor:ℝ)+1249000000 := by
  have atRow (a : ℕ) (l : 100 ≤ a) (u : a ≤ 200) :
      (freeFloor:ℝ) ≤ (data a 0:ℝ)+data a 1000 ∧
      2*(data a 1000:ℝ) ≤ (freeFloor:ℝ)+1249000000 := by exact_mod_cast jumpsAt l u
  have h := atRow i lo hi.le
  have g := atRow (i+1) (by omega) (by omega)
  have e := line_mono hs h.1 g.1
  have f := line_mono hs h.2 g.2
  unfold rowVal
  unfold line at e f ⊢
  constructor <;> linarith only [e,f]

#print axioms jumpsRow
#print axioms knotSlope
#print axioms knotParam
end
end Signed.Flow
