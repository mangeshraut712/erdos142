from itertools import product
count=0
for D in (2,4,8,16,32,64):
    # Singleton colors with a ternary palette.
    b=[i+4*D*int(bin(i)[2:],3) for i in range(D)]
    for k in range(3,9):
        for u,v in product(range(D),range(1,D)):
            y=[b[(u+i*v)%D] for i in range(k)]
            for a,c,e in zip(y,y[1:],y[2:]):
                d=a-2*c+e
                assert abs(d)>=3*D and (d//D)%4!=2 and d%D==0 and abs(d)<2*D*(4*(D**3+1)+1)
                count+=1
print(count,'nonzero divisible second differences checked')
