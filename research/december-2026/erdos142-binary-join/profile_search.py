for k in range(3,7):
 def free_sets(n):
    rows=[0]
    for z in range(n):
        es=[sum(1<<(z-i*d) for i in range(1,k)) for d in range(1,z//(k-1)+1)]
        rows += [x|1<<z for x in rows if not any(x&e==e for e in es)]
    return rows
 for n in range(k,17):
    A=free_sets(n)
    g=max(x.bit_count() for x in A)
    rows=[sum(1<<(2*i) for i in range(n) if x>>i&1) for x in A if x.bit_count()==g]
    edges=[sum(1<<(x+i*d) for i in range(k)) for d in range(1,2*n,2) for x in range(2*n-(k-1)*d)]
    E=min(sum((a|b*2)&e==e for e in edges) for a in rows for b in rows)
    print(k,n,g,E,flush=True)
