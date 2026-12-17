from pathlib import Path
import re
def grab(file,start,end):
    s=Path(file+'.lean').read_text()
    return s[s.index(start):s.index(end)].strip()
out='''import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Local inequalities for the signed torus construction in geometry_main.tex.
   The implications assume the indicated branch memberships. The potential,
   induction and asymptotic comparisons remain written arguments. -/
namespace CellsInput
set_option maxHeartbeats 2000000

noncomputable def cut (v r : ℝ) := (51+150*r-10*v)/100
noncomputable def V (r : ℝ) := (564+1414*r)/1000
noncomputable def U (r : ℝ) := (676+1169*r)/1000
noncomputable def trim : ℝ := 1/1000000000
def Midpoint (x y z : ℝ) : Prop := ∃ j : ℤ, x+z = 2*y + 4*j

theorem negative_range (v w τ : ℝ)
    (hv : -1 ≤ v) (hw : w < 0)
    (hl : 0 ≤ τ) (hu : τ < cut v w) :
    -41/100 < w ∧ τ < 61/100 ∧ 139/100 < 2-cut v w := by
  unfold cut at *
  refine ⟨?_,?_,?_⟩ <;> linarith

'''
def add(text):
    global out
    out+=text+'\n\n'
add(grab('NestedMixed','theorem force_wrap','/-- A first'))
p=grab('PlaneInput','theorem mixed_start','/-- The first of')
for a,b in [('14/10','145/100'),('1912/1000','1886/1000'),('3912/1000','3886/1000'),('2088/1000','2114/1000'),('456/1000','443/1000'),('2+3/10','2+32/100'),('3152/1000','30535/10000'),('15/100≤σ','16/100≤σ'),('416/1000','4505/10000'),('439/1000','444/1000')]: p=p.replace(a,b)
add(p)
p=grab('Nested','structure Offset','open ThirdSupport in')
for a,b in [('-1/10 ≤ h','-110/1000 ≤ h'),('66/1000','114/1000'),('868/1000','772/1000'),('768/1000','662/1000'),('1934/1000','1886/1000')]:p=p.replace(a,b)
add(p)
add(grab('SignedInput','/-- At a low','theorem activeCore').replace('-2/5','-41/100'))
add(grab('SignedInput','theorem terminalSeparation','theorem jumps'))
add(grab('SevenInput','theorem support','theorem jumps').replace('-2/5','-41/100'))
p=grab('SevenInput','theorem jumps','noncomputable def scalarCost')
for a,b in [('84/1000','108/1000'),('44/1000','67/1000'),('9632','9657'),('95/100','90/100'),('427985759','438076127'),('12/100','13/100'),('1253','1249')]:p=p.replace(a,b)
add(p)
p=grab('PlaneInput','/-- The first','theorem jumps').replace('terminalCut','U').replace('a ≤ 676/1000','a ≤ 676/1000-513*r/1000').replace('1-1169*r','1-1682*r')
add(p)
add('''/-- Cell width estimates at fixed a, with already rounded endpoints.
    These imply the inequalities for h and q in the comparison. -/
theorem cellHigh (r a A t l u b c : ℝ)
    (hr : -1 ≤ r ∧ r ≤ 1) (ha : l ≤ a ∧ a ≤ u ∧ U r ≤ a)
    (hf : a < t+3*r/2) (ht : t ≤ A)
    (hb : b ≤ (l-A)/(3/2)) (hc : (u-676/1000)/(1169/1000) ≤ c) :
    max (-1) b ≤ r ∧ r ≤ min 1 c := by
  unfold U at ha
  exact ⟨max_le hr.1 (by linarith [ha.1]),le_min hr.2 (by linarith [ha.2.1,ha.2.2])⟩

theorem cellLow (r a A t l u b c d : ℝ)
    (hr : 0 ≤ r ∧ r ≤ 1/2)
    (ha : l ≤ a ∧ a ≤ u ∧ U r-1 ≤ a ∧ a ≤ 676/1000-513*r/1000)
    (hf : a < t+3*r/2) (ht : t ≤ A)
    (hb : b ≤ (l-A)/(3/2)) (hc : (u+324/1000)/(1169/1000) ≤ c)
    (hd : (676/1000-l)/(513/1000) ≤ d) :
    max 0 b ≤ r ∧ r ≤ min (1/2) (min c d) := by
  unfold U at ha
  refine ⟨max_le hr.1 ?_,le_min hr.2 (le_min ?_ ?_)⟩ <;>
    linarith [ha.1,ha.2.1,ha.2.2.1,ha.2.2.2]''')
roots=re.findall('^theorem (\\w+)',out,flags=re.M)
out+=''.join('#print axioms '+x+'\n' for x in roots)+'end CellsInput\n'
Path('CellsInput.lean').write_text(out)
print(roots,len(roots))
