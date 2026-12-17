import Roofs
namespace Signed.Lower
open Set OrdinaryCells Error RimInput
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 9000

def tally (v l0 l1 l2 l3 l4 l5 l6 l7 : ℕ) : ℕ × ℕ × ℕ := Id.run do
  let mut best := (max (max (max (max (max (max (max 0 (endpoint (v+3) l0 l1 0 209000)) (endpoint (v+3) l1 l2 209000 269000)) (endpoint (v+3) l2 l3 269000 304000)) (endpoint (v+3) l3 l4 304000 340000)) (endpoint (v+3) l4 l5 340000 380000)) (endpoint (v+3) l5 l6 380000 440000)) (endpoint (v+3) l6 l7 440000 500000))
  if v+3 ≤ l7+2*500000 then best := max best l7
  return ((best-1)/100,(l0-1)/100,(min (min (min (min (min (min (min 1000000 ((2*209000+l1)-(2*0+l0))) ((2*269000+l2)-(2*209000+l1))) ((2*304000+l3)-(2*269000+l2))) ((2*340000+l4)-(2*304000+l3))) ((2*380000+l5)-(2*340000+l4))) ((2*440000+l6)-(2*380000+l5))) ((2*500000+l7)-(2*440000+l6))))

theorem reproduce (i j v : ℕ) :
    tops j i v = tally v (lev0 i j) (lev1 i j) (lev2 i j) (lev3 i j) (lev4 i j) (lev5 i j) (lev6 i j) (lev7 i j) := by rfl

theorem failStep {E : ℝ → ℝ} {p q l r v : ℕ} {s : ℝ}
    (hi : q ≤ 500000) (lt : p < q) (rise : l+2*p ≤ r+2*q)
    (c : Covers E p q l r) (z : 0 ≤ s) (miss : ¬ Hit E v s) (endp : ¬ Pending v s q r) :
    ¬ Pending v s p l ∧ (endpoint (v+3) l r p q:ℝ) ≤ s := by
  have h := mt (advance hi lt rise c z (v:=v)) (not_or.mpr ⟨miss,endp⟩)
  exact ⟨(not_or.mp h).1,le_of_not_gt (not_or.mp h).2⟩

theorem lastValue {E : ℝ → ℝ} {l r : ℕ}
    (h : Covers E 440000 500000 l r) : (r:ℝ) ≤ E 500000 := by
  simpa [line] using h 1 (by simp)

theorem tallyHit {E : ℝ → ℝ} {s : ℝ} {v l0 l1 l2 l3 l4 l5 l6 l7 : ℕ}
    (z : 0 ≤ s) (bot : (v:ℝ) < s+1000000)
    (pos : 0 < (tally v l0 l1 l2 l3 l4 l5 l6 l7).2.2)
    (pay : s < 100*((tally v l0 l1 l2 l3 l4 l5 l6 l7).1:ℝ))
    (c0 : Covers E 0 209000 l0 l1)
    (c1 : Covers E 209000 269000 l1 l2)
    (c2 : Covers E 269000 304000 l2 l3)
    (c3 : Covers E 304000 340000 l3 l4)
    (c4 : Covers E 340000 380000 l4 l5)
    (c5 : Covers E 380000 440000 l5 l6)
    (c6 : Covers E 440000 500000 l6 l7)

    : Hit E v s := by
  by_contra miss
  have last : ¬ Pending v s ((500000:ℕ):ℝ) l7 := by
    intro h
    have a := h.1
    push_cast at a
    linarith
  have tip : (l7:ℝ) ≤ s := le_of_not_gt (fun e => miss
    ⟨500000,by norm_num,by linarith,e.trans_le (lastValue c6)⟩)
  unfold tally at pos pay
  simp only [Id.run,pure] at pos pay
  split at pos <;> rename_i branch
  all_goals
    simp only [lt_min_iff,Nat.sub_pos_iff_lt] at pos
    have cv6 : Covers E ((440000:ℕ):ℝ) ((500000:ℕ):ℝ) l6 l7 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c6
    obtain ⟨p6,b6⟩ := failStep (by decide) (by decide)
      (by omega) cv6 z miss last
    have cv5 : Covers E ((380000:ℕ):ℝ) ((440000:ℕ):ℝ) l5 l6 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c5
    obtain ⟨p5,b5⟩ := failStep (by decide) (by decide)
      (by omega) cv5 z miss p6
    have cv4 : Covers E ((340000:ℕ):ℝ) ((380000:ℕ):ℝ) l4 l5 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c4
    obtain ⟨p4,b4⟩ := failStep (by decide) (by decide)
      (by omega) cv4 z miss p5
    have cv3 : Covers E ((304000:ℕ):ℝ) ((340000:ℕ):ℝ) l3 l4 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c3
    obtain ⟨p3,b3⟩ := failStep (by decide) (by decide)
      (by omega) cv3 z miss p4
    have cv2 : Covers E ((269000:ℕ):ℝ) ((304000:ℕ):ℝ) l2 l3 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c2
    obtain ⟨p2,b2⟩ := failStep (by decide) (by decide)
      (by omega) cv2 z miss p3
    have cv1 : Covers E ((209000:ℕ):ℝ) ((269000:ℕ):ℝ) l1 l2 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c1
    obtain ⟨p1,b1⟩ := failStep (by decide) (by decide)
      (by omega) cv1 z miss p2
    have cv0 : Covers E ((0:ℕ):ℝ) ((209000:ℕ):ℝ) l0 l1 := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c0
    obtain ⟨p0,b0⟩ := failStep (by decide) (by decide)
      (by omega) cv0 z miss p1

    split at pay
    all_goals
      have h (b : ℕ) (h : (b:ℝ) ≤ s) : 100*(((b-1)/100:ℕ):ℝ) ≤ s := by
        have m := (Nat.mul_div_le (b-1) 100).trans (Nat.sub_le _ _)
        exact le_trans (by exact_mod_cast m : 100*(((b-1)/100:ℕ):ℝ) ≤ b) h
      apply pay.not_ge
      apply h
      simp only [Nat.cast_max,Nat.cast_zero,max_le_iff]
      exact by repeat' first | assumption | constructor

theorem certifiedHit {i j v : ℕ} {r a s : ℝ} (hr : r ∈ tile i) (ha : a ∈ tile j)
    (z : 0 ≤ s) (bot : (v:ℝ) < s+1000000) (pos : 0 < (tops j i v).2.2)
    (pay : s < 100*((tops j i v).1:ℝ)) : Hit (scaled r a) v s := by
  rw [reproduce] at pos pay
  exact tallyHit z bot pos pay
    (part0 hr ha) (part1 hr ha) (part2 hr ha) (part3 hr ha) (part4 hr ha) (part5 hr ha) (part6 hr ha)
theorem leftHit {i j v : ℕ} {r a s : ℝ} (hr : r ∈ tile i) (ha : a ∈ tile j)
    (pay : s < 100*((tops j i v).2.1:ℝ)) : s < scaled r a 0 := by
  have b : (lev0 i j:ℝ) ≤ scaled r a 0 := by
    simpa [line] using part0 hr ha 0 (by simp)
  apply lt_of_lt_of_le pay
  apply le_trans _ b
  have h := (Nat.mul_div_le (lev0 i j-1) 100).trans (Nat.sub_le _ _)
  rw [reproduce]
  unfold tally
  simp only [Id.run,pure]
  split <;> exact_mod_cast h
#print axioms leftHit
#print axioms reproduce
#print axioms certifiedHit
end
end Signed.Lower
