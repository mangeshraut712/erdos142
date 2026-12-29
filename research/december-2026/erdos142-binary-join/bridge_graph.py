from collections import Counter
total=0
for H in range(2,12):
 for k in range(3,8):
  for mask in range(1<<H):
   Y={x for x in range(H) if mask>>x&1}
   X=Y|{x+H for x in Y}
   actual=Counter()
   free=True
   for x in Y:
    for D in range(1,(2*H-1-x)//(k-1)+1):
     word=[x+i*D for i in range(k)]
     if all(v in X for v in word):
      if word[-1]<H:
       free=False
       break
      i=next(i for i,v in enumerate(word) if v>=H)
      actual[word[i-1],word[i]-H]+=1
    if not free:break
   if not free:continue
   predicted=Counter()
   for x in Y:
    for y in Y:
     D=H+y-x
     a=b=1
     while x-a*D in Y:a+=1
     while y+b*D in Y:b+=1
     if a+b>=k:predicted[x,y]=a+b-k+1
   assert actual==predicted
   total+=1
print(total,'free sets and lengths checked')
