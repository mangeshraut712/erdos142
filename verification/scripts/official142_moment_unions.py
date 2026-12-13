"""Finite arithmetic and construction checks for (S7)--(S10)."""
import json
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from random import Random


def sq(x):
    return sum(t*t for t in x)


def product(x, y):
    a, b, c, d = x
    p, q, r, s = y
    z = (a*p+b*q+c*r+d*s, a*q-b*p+c*s-d*r,
         a*r-c*p+d*q-b*s, a*s-d*p+b*r-c*q)
    assert sq(z) == sq(x)*sq(y)
    return z


def descend(p):
    # Start at a four-square representation of a small multiple of p.
    root = {i*i % p: i for i in range((p+1)//2)}
    a = next(i for i in range((p+1)//2) if (-1-i*i) % p in root)
    x = (a,root[(-1-a*a) % p],1,0)
    k = sq(x)//p
    assert 1 <= k < p and k*p == sq(x)
    halves = odds = 0
    while k > 1:
        if k%2 == 0:
            a,b,c,d = sorted(x, key=lambda t:t%2)
            assert (a+b)%2 == (c+d)%2 == 0
            x = ((a+b)//2,(a-b)//2,(c+d)//2,(c-d)//2)
            k //= 2
            halves += 1
        else:
            y = [(u+k//2)%k-k//2 for u in x]
            z = product(x,y)
            assert all(t%k == 0 for t in z)
            assert 0 < sq(y) < k*k and sq(y)%k == 0
            x = tuple(t//k for t in z)
            k = sq(y)//k
            odds += 1
        assert sq(x) == k*p
    return halves, odds


def four(t):
    """Independent elementary search for the moderate values used below."""
    for a in range(isqrt(t), -1, -1):
        u = t-a*a
        for b in range(isqrt(u), -1, -1):
            v = u-b*b
            for c in range(isqrt(v), -1, -1):
                d = isqrt(v-c*c)
                if d*d == v-c*c:
                    return a,b,c,d
    raise AssertionError(t)


def unpack(b, u):
    return [t for y,h in zip(b,u) for t in (y-h,y+h)]


def make_block(m,R,digits,h,counts):
    assert len(digits)==17 and R*R>=64*m
    assert min(digits)>=R and max(digits)<=m-1-R
    assert len({x%2 for x in digits})==1
    assert 4*(max(digits)-min(digits))<=m-1
    assert 0 <= 16*h <= R*R
    reflected = 2*min(digits)>=m-1
    y = sorted(m-1-x if reflected else x for x in digits)
    counts['reflections'] += int(reflected)
    A,U,b = sum(y),sq(y),y[-1]
    assert 2*b<=m-1
    r_floor=(A+isqrt(16*(17*U-A*A)))//17
    assert b<=r_floor<=m-1
    if r_floor-b<4:
        counts['short_root'] += 1
        B=b
        pairs=[(y[i]+y[i+1])//2 for i in range(0,16,2)]
    else:
        counts['long_root'] += 1
        B=r_floor-2-(r_floor-A)%2
        assert b<=B and B%2==A%2
        mu,s=divmod((A-B)//2,8)
        pairs=[mu]*(8-s)+[mu+1]*s
        assert 16*(U-B*B)-16*2*sq(pairs)>=0
        assert 16*2*sq(pairs)-(A-B)**2<=64
    assert A-B>=8*R and A==B+2*sum(pairs)
    V16=16*(U-B*B)-(A-B)**2
    assert 0<=V16<=128*m
    D=(U-B*B-2*sq(pairs))//2
    assert 0<=D<=4*m and U==B*B+2*sq(pairs)+2*D
    assert min(pairs)*4>=R and 4*(m-1-max(pairs))>=R
    first=four(D)
    step=four(h)
    words=[]
    for d in (-1,0,1):
        x=[B]+unpack(pairs,first+tuple(d*z for z in step))
        words.append([m-1-t for t in x] if reflected else x)
    assert all(0<=t<m for x in words for t in x)
    assert [sum(x) for x in words]==[sum(digits)]*3
    assert [sq(x)-sq(digits) for x in words]==[2*h,0,2*h]
    assert all(a+c==2*b for a,b,c in zip(*words))
    return words


def verify_blocks(counts):
    rng=Random(142)
    for m,R in ((1025,260),(4097,520),(10001,808)):
        q=2*m-1
        K=R*R//16
        for j in range(180):
            groups=1+j%4
            gain=rng.choice([1,K,rng.randint(1,groups*K),groups*K])
            remain=gain
            triple=[[],[],[]]
            original=[]
            for i in range(groups):
                a,b=rng.choice([(R,(m-1)//4),((m-1)//4,(m-1)//2)])
                if a>b:
                    a,b=(m-1)//4,(m-1)//2
                a=max(a,R)
                parity=rng.randrange(2)
                bucket=range(a+(parity-a)%2,b+1,2)
                digits=[rng.choice(bucket) for _ in range(17)]
                if (i+j)%5==0:
                    digits=[digits[0]]*17
                if rng.randrange(2):
                    digits=[m-1-t for t in digits]
                original.extend(digits)
                h=min(remain,K)
                remain-=h
                words=make_block(m,R,digits,h,counts)
                for row,word in zip(triple,words):
                    row.extend(word)
            assert remain==0
            assert [sq(row)-sq(original) for row in triple]==[2*gain,0,2*gain]
            a,b,c=[sum(y*q**i for i,y in enumerate(row)) for row in triple]
            assert a+c==2*b and a!=b
            counts['progressions']+=1


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without optimization')
    counts=Counter()
    for p in range(3,4096,2):
        if all(p%d for d in range(2,isqrt(p)+1)):
            a,b=descend(p)
            counts['prime_descents']+=1
            counts['even_steps']+=a
            counts['odd_steps']+=b
    verify_blocks(counts)
    assert F(4,45)-F(1,12)**2/F(1,12)==F(1,180)
    for d in range(256,4097):
        guaranteed = (d//2+1-8*16+16)//17
        assert guaranteed*512>=d and (d<512 or guaranteed*68>=d)
        counts['dimension_checks']+=1
    assert 512*16==8192
    assert (F(3,2))**8>16 and 3**2>8
    assert all(counts[key]>0 for key in ['short_root','long_root','even_steps','odd_steps'])
    print(json.dumps(counts,sort_keys=True))
