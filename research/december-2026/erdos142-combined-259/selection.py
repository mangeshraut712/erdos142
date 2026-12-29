"""Check the finite progression averaging coefficients in BG without asymptotics."""
from collections import Counter
from itertools import combinations
count=0
for M in range(8,129):
    for u in range(2,M//4+1):
        freq=Counter()
        pairs=Counter()
        size=0
        for a in range(1,M//2+1):
            for step in range(1,M//(2*u)+1):
                seq=range(a,a+u*step,step)
                assert len(seq)==u and seq[-1]<=M
                freq.update(seq)
                pairs.update(combinations(seq,2))
                size+=1
        assert 16*u*size>=M*M
        assert max(freq.values())*M<=8*u*size
        assert max(pairs.values())<=u*(u-1)//2
        assert max(pairs.values())*M*M<=16*u**3*size
        count+=1
print('verified M,u choices',count)
