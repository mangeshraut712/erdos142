#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
struct S {
 int n, m; vector<int> f, order; vector<vector<pair<int,int>>> constraints;
 uint64_t nodes=0;
 S(int n):n(n),f(n,-1),order(n),constraints(n){
   for(int a=0;a<n;a++)for(int h=1;h<=(n-1)/2;h++){
    int b=(a+h)%n,c=(a-h+n)%n;
    constraints[a].emplace_back(b,c);
    constraints[b].emplace_back(-1-a,c);
    constraints[c].emplace_back(-1-a,b);
   }
   f[0]=0; order[0]=0;
 }
 void run(int i,uint64_t avail){
   nodes++;
   if(i==n){
    printf("n %d:",n);for(int a:f)printf(" %d",a);
    printf(" nodes %llu\n",(unsigned long long)nodes);fflush(stdout);exit(0);
   }
   int besti=-1; uint64_t best=~0ULL;
   for(int j=0;j<n;j++){
    if(f[j]>=0)continue;
    uint64_t values=avail;
    for(auto [a,b]:constraints[j]){
     int x=f[a<0?-a-1:a], y=f[b];
     if(x<0||y<0)continue;
     if(x<0||y<0)abort();
     int s=x+y, l=2*x-y+n,r=2*y-x+n;
     values &= ~(1ULL<< (s+(s%2)*n)/2);
     values &= ~(1ULL<< (l%n));
     values &= ~(1ULL<< (r%n));
     if(false){
      s+=n-1;values&=~(1ULL<< ((s+(s%2)*n)/2%n));
     }else if(false){
      values&=~(1ULL<< ((l+1)%n));
     }
     if(!values)return;
    }
    if(__builtin_popcountll(values)<__builtin_popcountll(best)){ best=values; besti=j;}
   }
   while(best){
    int x=__builtin_ctzll(best);best&=best-1; f[besti]=x;
    run(i+1, avail^(1ULL<<x)); f[besti]=-1;
   }
 }
};
int main(int argc,char **argv){for(int n=argc>1?atoi(argv[1]):5;n<=61;n+=2){
 S s(n); s.run(1, (1ULL<<n)-2);fprintf(stderr,"failed n %d nodes %llu\n",n,(unsigned long long)s.nodes);
}}
