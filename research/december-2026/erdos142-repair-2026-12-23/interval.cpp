// Inductively check prescribed minima using two moving endpoints.
// The remaining undecided sites always form one interval. At a split
// charge both the unary and the two-site lower bound, separately.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <vector>
#include <chrono>
using Mask = unsigned long long;
static Mask bit(int v){return 1ULL<<v;}
static int size(Mask x){return __builtin_popcountll(x);}
constexpr int limit=63,mc=320;
struct Trigger{Mask pre;int i,j;};
int k,n,idx[limit],mins[limit][limit],single[limit],pairCost[limit],np;
std::vector<Trigger> change[limit];
long long nodes=0;
int count(Mask x,int N){
 int c=0;
 for(int d=1; (k-1)*d<N;d++){
   Mask a=x;
   for(int j=1;j<k;++j)a&=(x>>(j*d));
   c+=size(a);
 }
 return c;
}
void enter(int pos,Mask chosen,int sign){
 // An older two-site contribution becomes invalid on either decision.
 for(auto &op:change[pos])if((chosen&op.pre)==op.pre){
    if(op.j<0){single[op.i]+=sign;}
    else {np+=sign;pairCost[op.i]+=sign;pairCost[op.j]+=sign;}
 }
}
void visit(int r,int have,Mask chosen,int complete,bool symmetric){
 ++nodes;
 int len=n-r;
 if(!len){assert(complete>=mins[n][have]);return;}
 int hs[mc]={},hp[mc]={};
 for(int i=r;i<n;i++){
    int u=single[i],p=u+pairCost[i];
    assert(0<=u&&u<=p&&p<mc);++hs[u];++hp[p];
 }
 int si=0,pi=0,us=complete,ps=complete-np;
 int lo=len+1,hi=-1;
 for(int j=0;j<=len;++j){
    if(std::max(us,ps)+mins[len][j]<mins[n][have+j]){
        lo=std::min(lo,j);hi=j;
    }
    if(j==len)break;
    while(!hs[si])++si;
    while(!hp[pi])++pi;
    --hs[si];--hp[pi];us+=si;ps+=pi;
 }
 if(hi<0)return;
 if(hi==0 || lo==len){
    Mask x=chosen;
    if(lo==len)for(int i=r;i<n;i++)x|=bit(i);
    Mask actual=0;for(int i=0;i<n;i++)if(x&bit(idx[i]))actual|=bit(i);
    assert(count(actual,n)>=mins[n][size(x)]);return;
 }
 // If this site is the penultimate member of an active pair,
 // the pair's other endpoint ceases to carry its extra coefficient.
 for(auto &op:change[r])if(op.j<0 && (chosen&op.pre)==op.pre){
    --np;--pairCost[op.i];
 }
 const bool right=(r&1);
 const bool leftOn=right && (chosen&bit(r-1))!=0;
 if(lo<len && !(right&&symmetric&&leftOn)){
    visit(r+1,have,chosen,complete,symmetric);
 }
 if(hi>0){
    enter(r,chosen,1);
    visit(r+1,have+1,chosen|bit(r),complete+single[r],
        symmetric&&(!right||leftOn));
    enter(r,chosen,-1);
 }
 for(auto &op:change[r])if(op.j<0 && (chosen&op.pre)==op.pre){
    ++np;++pairCost[op.i];
 }
}
int main(int argc,char **argv){
 assert(argc==3);
 k=std::atoi(argv[1]);int end=std::atoi(argv[2]);
 assert(end<limit&&k>=3&&k<=7);
 for(n=1;n<=end;n++){
   int kk,nn,jj;Mask x;
   for(int j=0;j<=n;++j){
     assert(std::scanf("%d%d%d%d%llu",&kk,&nn,&jj,&mins[n][j],&x)==5);
     assert(kk==k&&nn==n&&jj==j&&size(x)==j&&x<bit(n));
     assert(count(x,n)==mins[n][j]);
     if(j<n)assert(mins[n][j]<=mins[n-1][j]);
   }
   // Span shorter than n is settled by the preceding line and translation.
   if(n<k)continue;
   for(int j=0;j<n;++j){idx[j]=2*std::min(j,n-1-j)+(j>=(n+1)/2);change[j].clear();single[j]=pairCost[j]=0;}
   for(int a=0;a<n;a++)for(int d=1;a+(k-1)*d<n;d++){
      Mask u=0;
      for(int j=0;j<k;j++)u|=bit(idx[a+j*d]);
      auto top=[&u](){int i=63-__builtin_clzll(u);u^=bit(i);return i;};
      int y=top(),z=top(),w=top();
      change[w].push_back({u,z,y});
      change[z].push_back({u|bit(w),y,-1});
   }
   np=0;
   enter(0,0,1);enter(1,1,1);
   for(auto &op:change[1])if(op.j<0&&(1&op.pre)==op.pre){
        --np;--pairCost[op.i];
   }
   nodes=0;
   auto t=std::chrono::steady_clock::now();
   visit(2,2,3,0,true);
   std::printf("%d %d %lld %.3f\n",k,n,nodes,std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count());std::fflush(stdout);
 }
}
