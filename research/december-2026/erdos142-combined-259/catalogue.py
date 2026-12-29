from verify import *
for name in ['triple.log','four.log']:
    data,r=completed(name)
    print(name,'through length',max(r),'sets with combined tests',len(data))
    print('k n g count saving-over-columns saving-over-heights both-savings best-column-saving')
    for n in sorted(r):
        rows=[p for k,l,q,mask,ni,nx,p in data if l==n]
        if not rows:continue
        assert len(rows)==r[n][1]
        column=[p[0]+p[1]-p[2] for p in rows]
        height=[sum(p[3:])-p[2] for p in rows]
        assert min(column)>=0 and min(height)>=0
        print(data[0][0],n,r[n][0],len(rows),sum(x>0 for x in column),sum(x>0 for x in height),
            sum(x*y>0 for x,y in zip(column,height)),max(column))
