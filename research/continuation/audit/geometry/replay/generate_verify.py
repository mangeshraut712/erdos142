from pathlib import Path
s=Path('verify_third.py').read_text()
s=s.replace('the third lift and its interaction with all other branches','the revised terminal signs, the two lifts and the enlarged negative input')
s=s.replace("F('.492')+F('1.497')*s-F('.08')*t","F('.5')+F('1.5')*s-F('.1')*t")
s=s.replace("O(s==v,s==v+2),O(l==h,l==h+2),t!=1,", """s>-F(1)/12,l>-F(1)/12,
          O(s==v-2,s==v,s==v+2),O(l==h-2,l==h,l==h+2),t!=1,
          O(t>F('.88'),A(s>=0,O(v>=F('.75'),l>=0))),""")
s=s.replace("for d in (-4,0,4)","for d in (-8,-4,0,4,8)")
s=s.replace("A(2*y.q<=x.q,z.Not(y.active))","A(2*y.q<=x.q,z.Not(y.active),j.s+x.v==2*y.v,j.t>F('1.5'))")
s=s.replace('j.s>1,y.v', "j.s>F('1.625'),y.v")
s=s.split('print(json.dumps(dict(out)')[0]
s+=r'''
# Keep the terminal variables separate from the one-floor model.
def impossible(tag, *parts):
    S=z.Solver()
    S.add(*parts)
    verdict=S.check()
    if verdict!=z.unsat:raise AssertionError((tag,verdict,S.model()))
    out[tag]+=1

def implies(tag,hyp,targets):
    S=z.Solver()
    S.add(*hyp)
    assert S.check()==z.sat,tag
    for goal in targets:impossible(tag,*hyp,z.Not(goal))

vx,vy,vz,wx,wy,wz,tx,ty,tz,hx,hy,hz=z.Reals('ix iy iz wx0 wy0 wz0 tx0 ty0 tz0 hx hy hz')
iw,it,k=z.Ints('iw it k')
eps=F(1)/10**9
tiny=F(1)/10**18
a0=F(1)/12
all_indices=[p>=-1 for p in (vx,vy,vz)]+[p<=1 for p in (vx,vy,vz)]+[vx+vz==2*vy]
Y=[wy<0,ty>=F('.475'),ty<W(vy,wy)]
implies('negative support',all_indices+Y,[
  wy>-a0,ty<F('.6'),2-W(vy,wy)>F('1.4'),ty>=W(vy,wy)-1])
Wmid=wx+wz==2*wy+4*iw
high=[wz>=1+tiny,wz<3,tz>=W(vz,wz-2),tz<3]
low=[wx>-a0,wx<1,tx>=0,tx<F('1.95')]
for b in range(2):
    bound=1 if b else F('1.3')
    conds=all_indices+low+high+Y+[Wmid,tx>=W(vx,wx)-bound]
    implies('mixed sandwich',conds,[iw==1,tx+2*b+tz>2*ty+4*b,tx+2*b+tz<2*ty+4*(b+1)])
    for c in range(2):
        impossible('signed mixed congruence',*conds,tx+2*b+tz==2*(ty+2*c)+4*it)
    implies('point of shifted floor',all_indices+[
        wx>=0,wx<1,hx==2-W(vx,wx),hx<F('.05'),
        tx>=(1-hx if b else F('.90')+hx+eps),tx<F('1.95')],
        [wx>=F('.9'),tx>=F('.8'),tx<W(vx,wx),tx>=W(vx,wx)-bound])
implies('mixed ordinary',low+high+[Wmid,wy>=0,wy<1],
        [iw==0,wy-wx>=tiny/2])
for mode in ('old','new'):
    center=Y if mode=='new' else [wy>=0,wy<1,ty>=0,ty<W(vy,wy)]
    inputs=all_indices+center+high+[Wmid,wx>=1+tiny,wx<3,tx>=W(vx,wx-2),tx<3,
                                 tx+tz==2*ty+4*it]
    implies('two high '+mode,inputs,[iw==1,it==1,tx>1,tz>1,ty<1])
for bx,by,bz in product((0,1),repeat=3):
    conds=[hx+hz==2*hy,hx-hz<eps,hz-hx<eps,
           tx+2*bx+tz+2*bz==2*(ty+2*by)+4*it]
    for d,t,b in [(hx,tx,bx),(hy,ty,by),(hz,tz,bz)]:
        conds+=[d>=F('-.1'),d<F('.05'),t<F('1.95'),
                t>=(1-d if b else F('.9')+d+eps)]
    impossible('asymmetric sign',*conds,tx+tz<2*ty)
    impossible('asymmetric large defect',*conds,tx+tz>2*ty+2)
    if bx!=bz:impossible('equal midpoint bits',*conds,tx+tz==2*ty)
    if bx==bz:
        implies('same-lift midpoint',conds,[tx+tz==2*ty])
sx,sy,sz,r0,h0,gap=z.Reals('sx0 sy0 sz0 radius h0 gap')
for j0 in (0,1):
    cut=(lambda u,r:W(u,r)) if j0==0 else (lambda u,r:V(r))
    hfloor=F('.1') if j0==0 else F('.022')
    hceil=F('.2424') if j0==0 else F('.19168')
    conds=all_indices+[wy>=0,wy<1,h0==2-cut(vy,wy),h0>=hfloor,h0<hceil,
                       gap>=tiny,gap<=F('.48')*h0,ty==2-h0+gap,
                       r0>0,sy==W(wy,ty-2)-r0,sy>=0]
    implies('upper-strip support',conds,[wy>F('.77'),ty>F('1.75'),
                 ty<(F('1.95') if j0==0 else F('2')),r0<F('.5')])
    conds+=[wx>1,wx<3,wz>1,wz<3,Wmid,tx>=cut(vx,wx-2),tz>=cut(vz,wz-2),
            tx<3,tz<3,tx+tz==2*ty+4*it]
    implies('high pair at upper strip',conds,[iw==1,it==0,tx>1,tz>1])
    conds+=[sx>=W(wx-2,tx-2),sz>=W(wz-2,tz-2),sx<3,sz<3,sx+sz==2*sy+4*k]
    implies('inner signed high pair',conds,[k==1,sx>1,sz>1])
implies('ordinary core used', [wx>F('.77'),wx<1,tx>=0,tx<1],
        [W(wx,tx)<F('1.95')])
implies('third ordinary', [wx>=0,wx<1,tx>=0,tx<F('.75')],
        [W(wx,tx)<F('1.7576')])
implies('negative rectangle',[wx<0,wx> -a0,tx>=F('.475'),tx<W(vx,wx),
                                 vx>=-1,vx<=1],
        [tx<=F('.6'),W(wx,tx)<F('1.7576')])
print(json.dumps(dict(out),sort_keys=True,indent=2))
'''
Path('verify_ceiling.py').write_text(s)
