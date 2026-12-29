// All maximum sets of exact span n, including both endpoints.
// Prefix search with future bans, two-sided rank bounds on live masks.
// Use only supplied free ranks as upper bounds.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using W=__uint128_t;
using U=unsigned long long;
constexpr int S=20;
unsigned char small[1<<S],r[129];
int n;
U hits,nodes;
time_t endTime;
inline W bit(int i){return W(1)<<i;}
inline W bottom(int l){return l==128?~W(0):bit(l)-1;}
inline int low(W x){return U(x)?__builtin_ctzll(U(x)):64+__builtin_ctzll(U(x>>64));}
inline int width(W x){return U(x>>64)?128-__builtin_clzll(U(x>>64)):64-__builtin_clzll(U(x));}
void setup(){
 for(int x=1;x<(1<<S);x++){
    int d=1,p=0;
    for(;2*d<S;d++)if((p=x&(x>>d)&(x>>(2*d))))break;
    if(!p)small[x]=__builtin_popcount(x);
    else {
       int a=p&-p;
       small[x]=std::max({small[x-a],small[x-(a<<d)],small[x-(a<<(2*d))]});
    }
 }
}
inline int score(W x){return small[unsigned(x)&((1<<S)-1)];}
inline bool possible(W x,int l,int h){
 if(r[l]<h)return false;
 if(l>S && score(x>>(l-S))+r[l-S]<h)return false;
 while(h>0){
    h-=score(x);
    if(h<=0)break;
    if(l<=S)return false;
    x>>=S;l-=S;
    if(r[l]<h)return false;
 }
 return true;
}
void emit(W a){
 hits++;
 assert((a&1)&&width(a)==n);
 assert(__builtin_popcountll(U(a))+__builtin_popcountll(U(a>>64))==r[n]);
 for(int j=1;j*2<n;j++)assert(!(a&(a>>j)&(a>>(2*j))));
 printf("%d %llu %llu\n",n,U(a>>64),U(a));
}
void dfs(int len,int need,W hist,W ban,W chosen){
 if(!need){emit(chosen);return;}
 if((++nodes&((1<<21)-1))==0&&endTime&&time(nullptr)>=endTime){
   fprintf(stderr,"partial %d %llu\n",n,nodes);exit(0);
 }
 while(len&&r[len]>=need){
    W live=bottom(len)&~ban;if(!live)return;
    int skip=low(live);
    len-=skip;hist<<=skip;ban>>=skip;live>>=skip;
    int l=width(live);
    if(!possible(live,l,need))return;
    W newly=hist;
    if(!(len&1))newly|=bit(len/2);
    dfs(len-1,need-1,(hist|1)<<1,(ban|newly)>>1,chosen|bit(n-len-1));
    len--;hist<<=1;ban>>=1;
 }
}
int main(int argc,char**argv){
 assert(argc>=3);
 int start=atoi(argv[1]),stop=atoi(argv[2]);assert(start>=1&&stop<=128);
 if(argc>3)endTime=atoll(argv[3]);
 int x,y;U a,b,t;
 while(scanf("%d%d%llu%llu%llu",&x,&y,&a,&b,&t)==5)r[x]=y;
 setup();
 for(n=start;n<=stop;n++){
    auto now=time(nullptr);hits=nodes=0;
    if(n==1)emit(1);
    else dfs(n-2,r[n]-2,2,n%2?bit((n-3)/2):0,bit(n-1)|1);
    fflush(stdout);
    fprintf(stderr,"%d %d %llu %llu %ld\n",n,r[n],hits,nodes,long(time(nullptr)-now));
 }
}
