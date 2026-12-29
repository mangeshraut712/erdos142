// Minimize the joint cost by branch and bound. An uncovered edge pays
// its listed cost. The dual assigns weight limited by both that cost
// and each eligible incident site's remaining price.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using L=long long;
using M=unsigned long long;
int k,n,t,e,m;
M B,winner;
L fee,D,best,nodes;
struct Edge{M sites;L cost;};
std::vector<Edge> E;
void solve(M erased,M fixed,L paid){
    if(paid>=best)return;
    ++nodes;
    L deg[64]={},cap[64];
    std::fill(cap,cap+64,fee);
    L bound=paid,total=paid;
    for(auto const& a:E)if(!(a.sites&erased)){
        M r=a.sites&~fixed;
        total+=a.cost;
        L w=a.cost;
        for(M z=r;z;z&=z-1){
            int i=__builtin_ctzll(z);
            deg[i]+=a.cost; w=std::min(w,cap[i]);
        }
        bound+=w;
        if(bound>=best)return;
        if(w)for(M z=r;z;z&=z-1)cap[__builtin_ctzll(z)]-=w;
    }
    if(total<best){best=total;winner=erased;}
    if(bound>=best)return;
    int i=std::max_element(deg,deg+n)-deg;
    if(deg[i]<=fee)return;
    M x=M(1)<<i;
    solve(erased|x,fixed,paid+fee);
    solve(erased,fixed|x,paid);
}
int main(){
 while(scanf("%d%d%d%llu%d%lld%lld%d",&k,&n,&t,&B,&e,&fee,&D,&m)==8){
   assert(n<63&&fee>0&&D>0&&m>=e);
   L cut;assert(scanf("%lld",&cut)==1);E.resize(m);nodes=0;best=cut;winner=0;L raw=0;
   for(auto &a:E){
      assert(scanf("%llu%lld",&a.sites,&a.cost)==2);
      assert(!(a.sites&~B)&&a.cost>0);
      raw+=a.cost;
   }
   assert(raw<(1LL<<62));
   solve(0,0,0);
   L value=fee*__builtin_popcountll(winner);
   for(auto const& a:E)if(!(a.sites&winner))value+=a.cost;
   assert((value==best || (best==cut && value>=best)) && value>=e*D);
   printf("%d %d %d %llu %d %lld %lld %lld %lld %llu %lld\n",k,n,t,B,e,fee,D,raw-e*D,best-e*D,winner,nodes);
   if(t==n-1)fflush(stdout);
 }
}
