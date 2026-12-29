// Independent long spans. Pick the first positive gap no larger than
// the final gap by reflection. Keep absolute coordinates throughout.
#include <cstdio>
#include <cassert>
#include <cstdint>
#include <algorithm>
#include <cstdlib>
#include <ctime>
using M=__uint128_t;
using L=unsigned long long;
constexpr int W=21;
static unsigned char bound[1<<W],r[129];
static int n,first;
static time_t stop;
static L nodes,out;
M one(int a){return M(1)<<a;}
int lsb(M z){return L(z)?__builtin_ctzll(L(z)):64+__builtin_ctzll(L(z>>64));}
int msb(M z){return L(z>>64)?127-__builtin_clzll(L(z>>64)):63-__builtin_clzll(L(z));}
M rev(M z){return (M(__builtin_bitreverse64(L(z)))<<64)|__builtin_bitreverse64(L(z>>64));}
int local(M z){return bound[(unsigned)z&((1<<W)-1)];}
void build(){
 for(int z=1;z<(1<<W);z++){
   int x=31-__builtin_clz(z),S=z-(1<<x);
   int y=x-1;
   for(;2*y>=x;y--)if((S>>y)&(S>>(2*y-x))&1)break;
   if(2*y<x)bound[z]=1+bound[S];
   else bound[z]=std::max({bound[S],bound[z^(1<<y)],bound[z^(1<<(2*y-x))]});
 }
}
// The right endpoint n-1 is fixed. New exclusions to the right of x
// come from reflected past sites and from the midpoint with n-1.
M remove(M possible,M prefix,int x){
 M mirrored=rev(prefix);
 M killed=x<=63?mirrored>>(127-2*x):mirrored<<(2*x-127);
 if((x^n)&1)killed|=one((x+n-1)/2);
 return possible&~killed;
}
bool enough(M b,int length,int k){
 if(r[length]<k)return false;
 if(length>W && local(b>>(length-W))+r[length-W]<k)return false;
 for(;;){
   k-=local(b); if(k<=0)return true;
   length-=W;
   if(length<=0||r[length]<k)return false;
   b>>=W;
 }
}
void report(M a){printf("%d %llu %llu\n",n,L(a>>64),L(a));++out;}
void solve(M prefix,M live,int k){
 if(!k){
   M a=prefix|one(n-1);
   if(!(a&one(n-1-first)))report(rev(a)>>(128-n));
   report(a);return;
 }
 if(!(++nodes%2097152)&&stop&&time(nullptr)>=stop){
   fprintf(stderr,"partial %d %llu\n",n,nodes);exit(0);
 }
 if(!live)return;
 int top=msb(live);
 while(live){
    int x=lsb(live);
    if(!enough(live>>x,top+1-x,k))break;
    live&=live-1;
    solve(prefix|one(x),remove(live,prefix,x),k-1);
 }
}
int main(int argc,char **argv){
 assert(argc>=3);
 int a=atoi(argv[1]),b=atoi(argv[2]);assert(5<=a&&a<=b&&b<=128);
 if(argc>=4)stop=atoll(argv[3]);
 int i,j;L hi,lo,w;
 while(scanf("%d%d%llu%llu%llu",&i,&j,&hi,&lo,&w)==5)r[i]=j;
 build();
 for(n=a;n<=b;n++){
   nodes=out=0;auto started=time(nullptr);
   for(first=1;2*first<n-1;first++){
     if(r[n-2*first]<r[n]-2)break;
     M live=one(n-first)-one(first+1);
     if(n%2)live&=~one((n-1)/2);
     solve(1|one(first),remove(live,1,first),r[n]-3);
   }
   fprintf(stderr,"%d %d %llu %llu %ld\n",n,r[n],out,nodes,long(time(nullptr)-started));fflush(stdout);
 }
}
