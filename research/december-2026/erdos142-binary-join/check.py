"""Check all normalized monotone subadditive unit-step profiles through 16."""
profiles = cases = 0
for bits in range(1<<15):
    r = [0,1]
    for i in range(15):
        r.append(r[-1]+((bits>>i)&1))
    if any(r[x+y]>r[x]+r[y] for x in range(1,17) for y in range(1,17-x)):
        continue
    profiles+=1
    for N in range(1,16):
        j=N.bit_length()-1
        n=(N+1)//2
        rem=2**(j+1)-N
        lengths=(n,n,rem)
        total=sum(r[2**i] for x in lengths for i in range(j+1) if (x>>i)&1)
        bound=N%2
        for i in range(j+1):
            z=2**(i+1)
            carry=sum(x%z for x in lengths)//z
            assert 0<=carry<=2 and (i<j or carry==1)
            bound+=carry*(2*r[z//2]-r[z])
        assert bound==total-r[2**(j+1)]
        assert 0<=2*r[n]-r[N]<=bound
        cases+=1
print(profiles, "profiles,", cases, "length checks")
