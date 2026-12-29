from itertools import combinations,product
def signature(a):
    return tuple((x+z>2*y) for x,y,z in combinations(a,3))
def valid(a,d):
    return all(y-x>=d for x,y in zip(a,a[1:])) and all(abs(x+z-2*y)>=d for x,y,z in combinations(a,3))
def check():
    for n in range(4,9):
        best={}
        for m in range(n-1,16):
            for b in combinations(range(1,m),n-2):
                a=(0,)+b+(m,)
                if valid(a,1): best.setdefault(signature(a),a)
        for m in range(3*(n-1),45):
            for b in combinations(range(1,m-2*(n-2)),n-2):
                a=(0,)+tuple(x+2*i for i,x in enumerate(b,1))+(m,)
                if not valid(a,3):continue
                u=best.get(signature(a))
                if u and u[-1]*3>m:
                    print('strict fixed-sign gap',a,u);return
if __name__=='__main__':
    a=(0,7,11,18)
    assert valid(a,3)
    for b in product(*[sorted({x//3,(x+2)//3}) for x in a]):
        print(b,valid(b,1))
    check()
