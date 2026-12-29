// Exhaustive tests of (72) on actual progression systems.
// Checks every nonempty B and every inclusion-maximal edge set for
// every integer cap up to induced maximum degree. Larger caps are
// trivial: all edges are selected and the score inequality applies.
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
int bits(int x){return __builtin_popcount(unsigned(x));}
int main(){
 long long tests=0,strict=0,optim=0,extreme=0,seen=0;
 for(int n=3;n<=10;n++)for(int k=3;k<=min(7,n);k++){
    vector<int> edges;
    int inc[10]={},E[1024]={},F[64]={},r=0;
    for(int a=0;a<n;a++)for(int d=1;a+(k-1)*d<n;d++){
       int g=0;
       for(int j=a;j<=a+(k-1)*d;j+=d){
          g|=1<<j;
          inc[j]|=1<<edges.size();
       }
       edges.push_back(g);
    }
    assert(edges.size()<=20);
    for(int B=1;B<(1<<n);B++){
       for(int i=0;i<int(edges.size());i++)if((B&edges[i])==edges[i])E[B]|=1<<i;
       if(!E[B])r=max(r,bits(B));
       for(int T=1;T<=32;T++)
          F[T]=max(F[T],bits(B)*T-bits(E[B])*k);
    }
    for(int B=1;B<(1<<n);B++)if(E[B]){
       int h=0;
       for(int i=0;i<n;i++)h=max(h,bits(inc[i]&E[B]));
       for(int G=E[B];G;G=(G-1)&E[B]){
           seen++;
           int d=0,S=0;
           for(int i=0;i<n;i++){
              int c=bits(inc[i]&G);
              if(c>d){d=c;S=0;}
              if(c==d)S|=inc[i];
           }
           if((E[B]&~(G|S))!=0)continue;
           // Below d infeasible. Above d no site is saturated,
           // so a proper G cannot be maximal.
           for(int T=d;T<=(G==E[B]?h:d);T++){
              int diff=T*bits(B)-F[T];
              assert(k*bits(G)>=diff);
              tests++;
              strict+=diff>0;
              optim+=B==(1<<n)-1;
              if((k-1)*bits(G)<diff){
                  if(!extreme)printf("stronger factor fails: n=%d k=%d B=%d T=%d G=%d edges=%d gapNumerator=%d\n",n,k,B,T,G,bits(G),diff);
                  extreme++;
              }
           }
       }
    }
 }
 printf("nonempty edge subsets %lld, maximal cases %lld, positive gaps %lld, full B %lld, stronger factor failures %lld\n",seen,tests,strict,optim,extreme);
}
