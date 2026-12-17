from pathlib import Path
from collections import Counter
s=Path('CellsInput.lean').read_text().replace('CellsInput','RimInput').replace('geometry_main','geometry_rim').replace('32/100\nnoncomputable def level','41/100\nnoncomputable def level').replace('30535/10000','29185/10000')
s=s.replace('(hσ : 16/100≤σ ∧ σ<4505/10000+3*τ/2)','''(hσ : 7/100≤σ ∧ σ<4955/10000+3*τ/2)
    (hr : sx < 1-rim tx ∨ 1 < sx ∧ sx < 3-rim tx)''')
s=s.replace('(hw : wz<3) (ht : tx<1886/1000 ∧ tx+tz=4+2*τ)','(hw : wz<3) (ht : tx<1886/1000 ∧ tx+tz=4+2*τ ∧ tz<3)')
s=s.replace('/-- Move the translation', '''noncomputable def rim (x : ℝ) := max 0 (shear x - 14/100)
noncomputable def cap (x : ℝ) := max (444/1000+3*x/2) ((1423+4300*x)/3000)

theorem rimBounds (x t : ℝ) (hx : x≤1886/1000) (ht : x≤t) :
    0 ≤ rim x ∧ rim x ≤ 27/100 ∧ rim x ≤ rim t ∧ level x+3/4 < 2 := by
  unfold rim shear level
  refine ⟨le_max_left _ _,max_le (by norm_num) (by linarith),
      max_le (le_max_left _ _) (le_trans ?_ (le_max_right _ _)),by linarith⟩
  linarith

/-- Move the translation''')
s=s.replace('obtain ⟨tx0,te⟩ := ht','obtain ⟨tx0,te,tz0⟩ := ht')
s=s.replace('  have q0 : 0 ≤ q := by unfold q shear; linarith','''  have d0 : 0 ≤ rim tx ∧ rim tx ≤ 27/100 := by
    obtain ⟨h1,h2,_,_⟩ := rimBounds tx tx tx0.le le_rfl
    exact ⟨h1,h2⟩
  have q0 : -(rim tx) ≤ 2*q := by
    have bound : shear tx - 14/100 ≤ rim tx := le_max_right _ _
    unfold q
    linarith [hσ.1]''')
i=s.index('  obtain ⟨se,_,sx1,sz1⟩')
k=s.index('/-- The rising plane',i)
s=s[:i]+'''  obtain ⟨j,hj⟩ := eq
  have h1 : 0 < (j : ℝ) := by linarith
  have h2 : (j : ℝ) < 2 := by linarith [d0.2]
  have h1' : 0 < j := by exact_mod_cast h1
  have h2' : j < 2 := by exact_mod_cast h2
  have h3 : j=1 := by omega
  subst j
  norm_num at hj
  rcases hr with hsx | ⟨hsx,hsu⟩
  · linarith
  · refine ⟨hsx,by linarith,?_⟩
    unfold q at hj
    linarith

'''+s[k:]
s=s.replace('theorem excluded (wz','''theorem capSum (ax az bx bz sz tz η : ℝ)
    (ha : ax<3 ∧ ax+az=4+2*η) (ht : sz<3 ∧ tz<3)
    (hz : cut (tz-2) (sz-2) ≤ az)
    (hx : V (ax-2) ≤ bx) (hb : cut (sz-2) (az-2) ≤ bz) :
    cap η*2 ≤ bx+bz := by
  unfold V at hx
  unfold cut at hb hz
  unfold cap
  rw [max_mul_of_nonneg _ _ (by norm_num : (0:ℝ) ≤ 2)]
  refine max_le ?_ ?_ <;> linarith [ha.1,ha.2,ht.1,ht.2]

theorem excluded (wz''')
s=s.replace('(hφ : η<1 → 0≤φ ∧ φ<444/1000+3*η/2)','(hφ : η<1 → 0≤φ ∧ φ<cap η)')
s=s.replace('σ hw ht hs hσ ms','σ hw ht hs hσ hr ms').replace('ht.2 se ha','ht.2.1 se ha')
i=s.index('  unfold V at bx0')
k=s.index('  obtain ⟨be,φh',i)
s=s[:i]+'''  have bound := capSum ax az bx bz sz tz η ⟨ha.1,ae⟩ ⟨hs.2.2.1,ht.2.2⟩ ha.2.2.2 bx0 bz0
  have liftB : 2*φ < bx+bz := by linarith only [φ1,bound]
'''+s[k:]
s=s.replace('438076127','497981927').replace('(ha : 3/10 ≤ a)','(ha : 36/100 ≤ a)').replace('*(13/100)','*(18/100)')
s=s.replace('    (hf : a < t+3*r/2) (ht : t ≤ A)', '    (hf : a < t+3*r/2 ∨ 1-d ≤ r) (ht : t ≤ A)',1)
s=s.replace('theorem cellHigh (r a A t l u b c : ℝ)', 'theorem cellHigh (r a A t l u b c d : ℝ)')
s=s.replace('    max (-1) b ≤ r','    max (-1) (min b (1-d)) ≤ r')
s=s.replace('  exact ⟨max_le hr.1 (by linarith [ha.1]),le_min hr.2 (by linarith [ha.2.1,ha.2.2])⟩','''  refine ⟨max_le hr.1 ?_,le_min hr.2 (by linarith [ha.2.1,ha.2.2])⟩
  rcases hf with he|he
  · exact le_trans (min_le_left _ _) (by linarith [ha.1])
  · exact le_trans (min_le_right _ _) he''')
s=s.replace('#print axioms shiftCarry','#print axioms rimBounds\n#print axioms capSum\n#print axioms shiftCarry')
Path('RimInput.lean').write_text(s)
s=Path('verify_cells.py').read_text().replace("F('.320')","F('.410')").replace("F('.160')","F('.070')").replace("F('.4505')","F('.4955')").replace("F('3.0535')","F('2.9185')").replace("F('1.0014')","F('1.1364')")
s=s.replace('q=s-shift/2','''q=s-shift/2
rim=z.If(shift>F('.14'),shift-F('.14'),0)''')
s=s.replace('0<=s1,s1<3,s3>=W','''0<=s1,O(s1<1-rim,A(s1>1,s1<3-rim)),
      s3>=W''')
s=s.replace('[q>=0,s3>2*q','[2*q>=-rim,0<=rim,rim<F(.27),s3>2*q')
s=s.replace("projections=[a>=0,a<C,a<W(t,s),b>=0,b<F('.444')+F('1.5')*a]",'''cap1=F('.444')+F('1.5')*a
cap2=(1423+4300*a)/3000
projections=[a>=0,a<C,a<W(t,s),b>=0,O(b<cap1,b<cap2)]''')
s=s.replace("[b1+b3>=2*(F('.444')+F('1.5')*a),ir==1","[b1+b3>=2*cap1,b1+b3>=2*cap2,ir==1")
s=s.replace("[s>=F('.16'),s<F('1'),a>=0,a<1,h<F('.114')]","[s>=F('.07'),s<F('1'),a>=0,a<1,h<F('.114'),t>=0,a<W(t,s)]")
s=s.replace('print(json.dumps(dict(out)', '''implies('rim high losses',[r>=-1,r<1,a>=U(r),a<=u,a>=l,
           O(a<cut+F('1.5')*r,r>=1-rim)],[
    r<=(u-F('.676'))/F('1.169'),O(r>=(l-cut)/F('1.5'),r>=1-rim)])
implies('rim low range',[tx>1,tx<C,r>=1-rim,r<1],[r>F('.73'),U(r)>1,U(r)<2])
implies('rim first dimensions',[tx>1,tx<C,s1>=2,s1<F('2.5'),a1>=2,a1<3],
    [s1<3-rim,a1>=A0+F('1.5')*(s1-2)])
implies('reached cuts',extra+[s>=F('.07'),s<1,s<F('.4955')+F('1.5')*t,
    a>=0,a<1,a<W(t,s)],[W(t,s)<2,W(s,a)<2])
implies('reached small sigma',[t>=0,s>=F('.07'),s<F('.1'),a>=0,a<W(t,s)],[a<F('.66')])
print(json.dumps(dict(out)''')
Path('verify_rim.py').write_text(s)
