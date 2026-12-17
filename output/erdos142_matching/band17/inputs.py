import ast
cases=[]
for line in open("tests.log"):
    if ' M ' not in line:continue
    k=int(line[0]);r=ast.literal_eval(line.split(' r ')[1].split(' M ')[0])
    for m in range(1,len(r)):
        for q in range(2,64//m+1):
            n=m*q
            if 22<n<=(55 if k==3 else 44) and q*r[m]<n:cases.append((n,k,q,m,r[m]))
for n,*t in sorted(cases):print(*t)
