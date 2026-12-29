// Independent exact counts by parallel bit shifts. Iterate once, group by
// maximum selected site, and propagate minima forward in length.
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <cstdlib>
using namespace std;
int results[37][37];
int main(int argc,char** argv){
 const int L=atoi(argv[1]);assert(L>0 && L<=36);
 for(int k=3;k<=7;k++){
  for(int n=0;n<=L;n++){fill(results[n],results[n]+37,10000);results[n][0]=0;}
  for(uint64_t b=1;b<(uint64_t(1)<<L);b++){
   int m=__builtin_popcountll(b),n=64-__builtin_clzll(b),loss=0;
   for(int d=1;d*(k-1)<n;d++){
    uint64_t x=b;
    for(int i=1;i<k && x;i++)x=b&(x>>d);
    loss+=__builtin_popcountll(x);
    if(loss>=results[n][m])break;
   }
   results[n][m]=min(results[n][m],loss);
  }
  for(int n=1;n<=L;n++)for(int m=0;m<=n;m++){
    results[n][m]=min(results[n][m],results[n-1][m]);
    printf("%d %d %d %d\n",k,n,m,results[n][m]);
  }
  fflush(stdout);
 }
}

