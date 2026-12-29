// Enumerate all tied masks by their complement. If the sum of the r
// largest surviving degrees is too small, no r holes can attain target.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using Mask=unsigned long long;
int k,n,e,m,deg[64]; long long visits,hits;
Mask bit(int i){return Mask(1)<<i;}
std::vector<Mask> G[64];
template<typename F>void bits(Mask u,F f){
 while(u){int i=__builtin_ctzll(u);u&=u-1;f(i);}
}
void rec(Mask B,int now,int r,Mask possible){
 ++visits;assert(now>=e);
 if(!r){
    if(now==e){
        std::printf("%d %d %d %d %llu\n",k,n,m,e,B);
        ++hits;
    }
    return;
 }
 int count=__builtin_popcountll(possible);
 if(count<r)return;
 int sorted[64]={};int j=0;
 bits(possible,[&](int i){sorted[j++]=i;});
 std::sort(sorted,sorted+j,[](int a,int b){return deg[a]!=deg[b]?deg[a]>deg[b]:a<b;});
 int top=0;for(j=0;j<r-1;++j)top+=deg[sorted[j]];
 if(now-e>top+deg[sorted[r-1]])return;
 for(j=0;j<=count-r;++j){
    int i=sorted[j];
    if(now-e>top+deg[i])break;
    possible^=bit(i);
    int after=now-deg[i];
    for(Mask u:G[i])if((B&u)==u)bits(u,[&](int z){--deg[z];});
    rec(B^bit(i),after,r-1,possible);
    for(Mask u:G[i])if((B&u)==u)bits(u,[&](int z){++deg[z];});
 }
}
int main(){
 while(std::scanf("%d%d%d%d",&k,&n,&m,&e)==4){
   int E=0;
   assert(3<=k&&k<=7&&k<=m&&m<n&&n<63);
   for(int i=0;i<n;++i){G[i].clear();deg[i]=0;}
   for(int d=1;d*(k-1)<n;++d)for(int x=0;x+(k-1)*d<n;++x){
      Mask u=0;
      for(int h=0;h<k;++h)u|=bit(x+h*d);
      bits(u,[&](int i){G[i].push_back(u);++deg[i];});++E;
   }
   hits=visits=0;
   rec(bit(n)-1,E,n-m,bit(n)-1);
   assert(hits>0);
   std::fflush(stdout);
   std::fprintf(stderr,"%d %d %d %d %lld %lld\n",k,n,m,e,hits,visits);
 }
}
