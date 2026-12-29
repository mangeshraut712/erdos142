from verify import *
A=[0,1,4,5,11,12,15,16]
assert not any(x+z==2*y for x,y,z in combinations(A,3))
assert not any(all(x+z!=2*y for x,y,z in combinations(B,3)) for B in combinations(range(19),9))
I,X,F,*_=families(A,19,3,3)
def table(L):
    rows=resources(L)
    R=sorted(set().union(*rows))
    mask={r:sum(1<<i for i,f in enumerate(rows) if r in f) for r in R}
    @lru_cache(None)
    def cover(m):
        if m==0:return ()
        j=(m&-m).bit_length()-1
        return min(((r,)+cover(m&~mask[r]) for r in sorted(rows[j])),key=len)
    def residual(S):
        m=(1<<len(rows))-1
        for r in S:m&=~mask[r]
        return cover(m)
    return set(R),residual
R,a=table(I);T,b=table(X);_,c=table(F)
D=sorted(R&T)
print('site set',A,'rows',len(I),len(X),'common resources',D)
print('separate',len(a(())),len(b(())),'direct',len(c(())),c(()))
out=[]
for j in range(len(D)+1):
    for S in combinations(D,j):
        aa,bb=a(S),b(S)
        out.append((len(aa)+len(bb)+j,len(aa)+j,len(bb)+j,S,aa,bb))
for tag,filtered in [('all',out),('I optimal',[o for o in out if o[1]==4]),('X optimal',[o for o in out if o[2]==5]),('both',[o for o in out if o[1:3]==(4,5)])]:
    print(tag,len(filtered),min(filtered))
print('breakdown')
for j in range(len(D)+1):
    print(j,min(o[0] for o in out if len(o[3])==j))
assert min(out)[0]==len(c(()))==8 and (len(a(())),len(b(())))==(4,5)
assert all(o[0]>=9 for o in out if o[1]==4 or o[2]==5)
for j in [1,2,3]:
    for J in combinations([1,3,5],j):
        _,sub=table([e for e in F if e[0] in J])
        print('subset',J,len(sub(())))
        assert len(sub(()))>=3*j if j<3 else len(sub(()))==8
