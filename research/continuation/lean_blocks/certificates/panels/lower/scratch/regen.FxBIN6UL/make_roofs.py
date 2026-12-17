from pathlib import Path
knots=[0,209000,269000,304000,340000,380000,440000,500000]
head="""namespace Signed.Lower
open Set OrdinaryCells Error RimInput
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 9000
"""
tail="""end
end Signed.Lower
"""
s='import KnotFloor\nimport Reach\n'+head+"""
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
"""
for d,p in enumerate(knots):
    s+=f"""
def lev{d} (i j : ℕ) := knot i j (charts[{d}]' (by decide)).2
theorem low{d} (hr : r ∈ tile i) (ha : a ∈ tile j) :
    (lev{d} i j:ℝ) ≤ 1000000*roof table{p} r a :=
  knotFloor hr ha (charts[{d}]' (by decide)).2
"""
for d,(p,q) in enumerate(zip(knots,knots[1:])):
    s+=f"""
theorem part{d} (hr : r ∈ tile i) (ha : a ∈ tile j) :
    Covers (scaled r a) {p} {q} (lev{d} i j) (lev{d+1} i j) := by
  intro u hu
  refine (line_mono hu (low{d} hr ha) (low{d+1} hr ha)).trans_eq ?_
  symm
  change 1000000*(panel (line {p} {q} u/1000000)).f r a = _
  unfold panel
  dsimp only
  have t : {p} ≤ 1000000*(line {p} {q} u/1000000) ∧
      1000000*(line {p} {q} u/1000000) ≤ {q} := by
    unfold line
    constructor <;> linarith [hu.1,hu.2]
"""
    for e in knots[1:d]:
        s+=f"  rw [ite_eq_right (by linarith [t.1] : ¬1000000*(line {p} {q} u/1000000) ≤ {e})]\n"
    if d:
        s+=f"""  by_cases b : 1000000*(line {p} {q} u/1000000) ≤ {p}
  · have h : u = 0 := by unfold line at b; linarith [hu.1]
    rw [ite_eq_left b,h,show line ({p}:ℝ) {q} 0 = {p} by norm_num [line],
      atLast _ _ (by norm_num : ({knots[d-1]}:ℝ) < {p})]
    simp only [line,sub_zero,one_mul,zero_mul,add_zero]
  rw [ite_eq_right b]
"""
    if d < 6:
        s+="  rw [ite_eq_left t.2]\n"
    s+=f"  exact segment _ _ (by norm_num : ({p}:ℝ) < {q}) hu r a\n"
s+='\n#print axioms part0\n#print axioms part6\n'+tail
Path('Roofs.lean').write_text(s)
args = ' '.join(f'(lev{i} i j)' for i in range(8))
ys = ' '.join(f'l{i}' for i in range(8))
best='0'
slack='1000000'
for d,(p,q) in enumerate(zip(knots,knots[1:])):
    best=f'(max {best} (endpoint (v+3) l{d} l{d+1} {p} {q}))'
    slack=f'(min {slack} ((2*{q}+l{d+1})-(2*{p}+l{d})))'
t='import Roofs\n'+head+f"""
def tally (v {ys} : ℕ) : ℕ × ℕ × ℕ := Id.run do
  let mut best := {best}
  if v+3 ≤ l7+2*500000 then best := max best l7
  return ((best-1)/100,(l0-1)/100,{slack})

theorem reproduce (i j v : ℕ) :
    tops j i v = tally v {args} := by rfl

theorem failStep {{E : ℝ → ℝ}} {{p q l r v : ℕ}} {{s : ℝ}}
    (hi : q ≤ 500000) (lt : p < q) (rise : l+2*p ≤ r+2*q)
    (c : Covers E p q l r) (z : 0 ≤ s) (miss : ¬ Hit E v s) (endp : ¬ Pending v s q r) :
    ¬ Pending v s p l ∧ (endpoint (v+3) l r p q:ℝ) ≤ s := by
  have h := mt (advance hi lt rise c z (v:=v)) (not_or.mpr ⟨miss,endp⟩)
  exact ⟨(not_or.mp h).1,le_of_not_gt (not_or.mp h).2⟩

theorem lastValue {{E : ℝ → ℝ}} {{l r : ℕ}}
    (h : Covers E 440000 500000 l r) : (r:ℝ) ≤ E 500000 := by
  simpa [line] using h 1 (by simp)

theorem tallyHit {{E : ℝ → ℝ}} {{s : ℝ}} {{v {ys} : ℕ}}
    (z : 0 ≤ s) (bot : (v:ℝ) < s+1000000)
    (pos : 0 < (tally v {ys}).2.2)
    (pay : s < 100*((tally v {ys}).1:ℝ))
"""
for d,(p,q) in enumerate(zip(knots,knots[1:])):
    t+=f"    (c{d} : Covers E {p} {q} l{d} l{d+1})\n"
t+="""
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
"""
for d in reversed(range(7)):
    p,q=knots[d:d+2]
    t+=f"""    have cv{d} : Covers E (({p}:ℕ):ℝ) (({q}:ℕ):ℝ) l{d} l{d+1} := by simpa only [Nat.cast_ofNat,Nat.cast_zero] using c{d}
    obtain ⟨p{d},b{d}⟩ := failStep (by decide) (by decide)
      (by omega) cv{d} z miss {'last' if d==6 else 'p'+str(d+1)}
"""
t+="""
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
"""+tail
Path('Tally.lean').write_text(t)
