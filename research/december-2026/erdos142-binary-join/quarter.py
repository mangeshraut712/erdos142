from row_switch import rows
def free(X):
    return not any(2*y-x in X for x in X for y in X if x!=y)
def test(n):
    r=rows(2*n,3)
    def pools(m):
        return [frozenset(i for i in range(m) if x>>(2*i)&1) for x in rows(m,3)]
    A,B=pools((n+1)//2),pools(n//2)
    def split(x):
        return tuple(frozenset(j for j in range(n) if x>>(2*(4*j+i))&1) for i in range(4))
    def allowed(s):
        return all(any(X<=M for M in P) for X,P in zip(s,[A,A,B,B]))
    S=[split(x) for x in r]
    good=[s for s in S if allowed(s)]
    print(n,len(S),len(good),next(iter(good),None),flush=True)
if __name__=='__main__':
    for n in range(6,19):test(n)
