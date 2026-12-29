// Stage stress test. Every nonempty edge subfamily, every target.
// Deliberately low thresholds so that keeps actually occur.
// Check charges retrospectively against the complete order, without
// using the mark bound to decide eligibility or to prune paths.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using namespace std;
using U=uint64_t;
constexpr int N=18,K=7;
int arity(U a){return __builtin_popcountll(a);}
unsigned idx(U a){return __builtin_ctzll(a);}
int main(int argc,char **argv){
 assert(argc==3);
 int n=atoi(argv[1]),k=atoi(argv[2]),L=0;
 assert(n<=N&&3<=k&&k<=K);
 U E[64]={},I[N]={},univ=(1ULL<<n)-1;
 for(int x=0;x<n;x++)for(int d=1;x+(k-1)*d<n;d++){
    assert(L<60);
    for(int j=0;j<k;j++){
       E[L]|=1ULL<<(x+j*d);
       I[x+j*d]|=1ULL<<L;
    }
    L++;
 }
 int P=k*(k-1)/2;
 for(int x=0;x<n;x++)for(int y=0;y<x;y++)assert(arity(I[x]&I[y])<=P);
 U rounds=0,charges=0,repeat=0,delayed=0,discarded=0,kept=0,inside=0;
 U lim=(1ULL<<L);
 for(U H=1;H<lim;H++){
    for(U Y=0;Y<=univ;Y++){
       rounds++;
       int a[K+1]={},cap[K+1]={},tot=0;
       for(int i=1;i<=k;i++){
          a[i]=1+int((H+Y+3*i)%4);
          cap[i]=P+tot;tot+=a[i];
       }
       U unknown=univ,live=H,paid[K+1]={},previous=0;
       U byTurn[N]={};int step[K+1][N]={},r=0;
       while(unknown){
          U bucket[K+1]={};
          for(U b=live;b;b&=b-1){
             int j=idx(b);bucket[arity(E[j]&unknown)]|=1ULL<<j;
          }
          int site=-1,i=0;
          for(int t=1;t<=k&&site<0;t++)if(arity(bucket[t])>=a[t])
             for(U b=unknown;b;b&=b-1){
                int j=idx(b);
                if(arity(I[j]&bucket[t])>=a[t]){site=j;i=t;break;}
             }
          // Complete the order if no site is eligible. Fallback
          // decisions are uncharged and never use a fabricated threshold.
          if(site<0)site=idx(unknown);
          if(Y>>site&1){
             if(i){
                kept++;
                U z=I[site]&bucket[i];
                assert(arity(z)>=a[i]&&!(paid[i]&z));
                repeat+=arity(z&previous);
                previous|=z;paid[i]|=z;charges+=arity(z);
                for(U b=unknown;b;b&=b-1)if(I[idx(b)]&z)step[i][idx(b)]=r;
             }
          }else{
             discarded++;byTurn[r]=I[site]&live;live&=~I[site];
             for(int t=1;t<=k;t++){
                int hits=arity(byTurn[r]&paid[t]);assert(hits<=cap[t]);
                if(hits&&step[t][site]+1<r)delayed+=hits;
             }
          }
          unknown^=1ULL<<site;r++;
       }
       U clean=0;
       for(int i=0;i<L;i++)if((H>>i&1)&&!(E[i]&~Y))clean|=1ULL<<i;
       assert(clean==live);
       for(int i=1;i<=k;i++){
           U q=clean&paid[i];inside+=arity(q);
           for(int t=0;t<n;t++){
              U z=byTurn[t]&paid[i];
              assert(!(z&q));q|=z;
           }
           assert(q==paid[i]);
           assert(arity(q)<=arity(clean)+(n-arity(Y))*cap[i]);
       }
    }
 }
 printf("N %d k %d families %llu paths %llu charged-keeps %llu discards %llu charges %llu inside %llu repeated-arity-changes %llu delayed %llu\n",
 n,k,(unsigned long long)lim-1,(unsigned long long)rounds,(unsigned long long)kept,(unsigned long long)discarded,(unsigned long long)charges,(unsigned long long)inside,(unsigned long long)repeat,(unsigned long long)delayed);
}
