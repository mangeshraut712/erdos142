from pathlib import Path
s=Path('Fibers.lean').read_text().split('#print')[0]
cases=[
 ('lift','(j-b)','(j+b)'),
 ('unique','x-y < t','x-y ≤ t'),
 ('collision',': z=x+t',': z=x'),
 ('extra','2*(j+1) ≤ q','2*j ≤ q'),
 ('defect','b+d-2*c','b+d-c'),
 ('extremes','2*i<3*t','2*i<4*t'),
 ('absorb','4*s ≤ 24','5*s ≤ 24'),
 ('labelBounds','j<q','j≤q'),
 ('distinctLabels','0<a','0≤a'),
 ('carry','+t*c := by','-t*c := by'),
 ('sumScores','cap+edges i','cap+edges i+1'),
 ('countBound','6*P*(h+L)','5*P*(h+L)')]
out=s+'\nnamespace Fibers\n'
for name,old,new in cases:
 start=s.index('theorem '+name+' ')
 end=s.find('\n\n',start)
 assert old in s[start:end],name
 out+=s[start:end].replace(old,new,1).replace('theorem '+name,'theorem bad_'+name,1)+'\n\n'
Path('Mutated.lean').write_text(out+'end Fibers\n')
