// Independent rank verification by increasing-index search. Endpoints
// are forced on each possible rank increase. The table is local to
// 20-site masks, and is independent of the count-by-size algorithm.
#include <cassert>
#include <cstdlib>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <ctime>
using namespace std;
using W=__uint128_t;
int pop(W x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
int lead(W x){return x>>64?__builtin_clzll(uint64_t(x>>64)):64+__builtin_clzll(uint64_t(x));}
int tail(W x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}
constexpr int S=20;
int ranks[201];W best[201]; unsigned char cap[1<<S];
inline W bit(int i){return W(1)<<i;}
inline W low(int i){return i==128 ? ~W(0) : (bit(i)-1);}
using Mask=unsigned;
W triple(W m){
 for(int d=1;d<=63;d++){
   W w=m&(m>>d)&(m>>(2*d));
   if(w)return (1|bit(d)|bit(2*d))<<tail(w);
 }
 return 0;
}
void init(){
 for(int i=1;i<1<<S;i++){
   auto f=triple(i);
   if(!f)cap[i]=__builtin_popcount(i);
   else for(W r=f;r;r&=r-1)cap[i]=max(cap[i],cap[i^(r&-r)]);
 }
}
int n,off,precount; W ans,visits,neg,winPrefix;time_t deadline;
W reverseB(W x){
#if defined(__clang__)
 return (W(__builtin_bitreverse64(uint64_t(x)))<<64)|__builtin_bitreverse64(uint64_t(x>>64));
#else
 W a=0;for(;x;x&=x-1)a|=bit(127-tail(x));return a;
#endif
}
bool searchFree(W chosen,W left,int need){
 if((++visits&((1<<21)-1))==0 && deadline && time(nullptr)>=deadline){
   fprintf(stderr,"interrupted n=%d after %llu\n",n,(unsigned long long)visits);exit(0);
 }
 if(need<=0){ans=chosen;winPrefix=neg;return true;}
 while(left){
  if(pop(left)<need)return false;
  int i=tail(left),j=127-lead(left);
  int len=j-i+1;
  if(len<=S && cap[left>>i]<need)return false;
  if(ranks[len]<need || ranks[n-i-off]<need+1 || ranks[j+1+off]+1<pop(chosen)+need+precount)return false;
  W a=left>>i;
  if(len>S){
    if(len>2*S){
     int ac=0;W pool=a;
     while(pool){
       ac+=cap[pool&low(S)];
       pool>>=S;
     }
     if(ac<need)return false;
    }
    if(cap[a&low(S)]+ranks[len-S]<need)return false;
    if(cap[a>>(len-S)]+ranks[len-S]<need)return false;
    if(len>2*S && cap[a&low(S)]+cap[a>>(len-S)]+ranks[len-2*S]<need)return false;
    if(len<=2*S && cap[a&low(S)]+cap[a>>S]<need)return false;
  }
  left&=left-1;
  W past=chosen&low(i);
  W reversed=reverseB(past);
  W future=(2*i<=127)?reversed>>(127-2*i):reversed<<(2*i-127);
  if(2*i<128)future|=neg<<(2*i);
  if((i+n-off-1)%2==0)future|=bit((i+n-off-1)/2);
  if(searchFree(chosen|bit(i),left&~future,need-1))return true;
 }
 return false;
}
// The last 128 positions are a single word. The earlier ones
// use ordinary integer loops. Bit d of neg records position -d.
bool mark[201],used[201];
bool prefix(int i,int need){
 if(need<=0){ans=bit(127);winPrefix=neg;return true;}
 if(ranks[n-i]<need+1||ranks[n-i-1]<need)return false;
 if(i==off){
    W left=low(127);
    for(int j=i;j<n-1;j++)if(mark[j])left&=~bit(j-i);
    precount=pop(neg);
    return searchFree(bit(127),left,need);
 }
 if(!mark[i]){
   int z[201],cnt=0;
   auto ban=[&](int j){if(j<n-1 && !mark[j]){mark[j]=true;z[cnt++]=j;}};
   for(int j=0;j<i;j++)if(used[j])ban(2*i-j);
   if(((i+n-1)&1)==0)ban((i+n-1)/2);
   used[i]=true;neg|=bit(off-i);
   if(prefix(i+1,need-1))return true;
   used[i]=false;neg^=bit(off-i);
   while(cnt)mark[z[--cnt]]=false;
 }
 return prefix(i+1,need);
}
int main(int argc,char**argv){
 int limit=atoi(argv[1]);assert(limit<=200);
 if(argc>2)deadline=atoll(argv[2]);init();
 bool out[201]={true};
 ranks[1]=1;puts("1 1 0 0");
 for(n=2;n<=limit;n++){
   visits=0;int want=ranks[n-1]+1;off=max(0,n-128);
   neg=precount=0;
   bool ok;
   if(!off){
     W left=low(n-1)&~W(1);
     if(n%2==1)left&=~bit((n-1)/2);
     ok=searchFree(bit(n-1)|1,left,want-2);
   }else{
     fill(mark,mark+201,false);fill(used,used+201,false);
     used[0]=true;neg=bit(off);
     if(n%2)mark[(n-1)/2]=true;
     ok=prefix(1,want-2);
   }
   ranks[n]=want-!ok;
   if(ok)for(int i=0;i<n;i++)out[i]=i<off?bool(winPrefix&bit(off-i)):bool(ans&bit(i-off));
   int z=0;
   for(int i=0;i<n;i++)if(out[i]){
     z++;
     for(int d=1;i+2*d<n;d++)assert(!out[i+d]||!out[i+2*d]);
   }
   assert(z==ranks[n]);
   printf("%d %d %llu",n,ranks[n],(unsigned long long)visits);
   for(int i=0;i<n;i++)if(out[i])printf(" %d",i);
   puts("");fflush(stdout);
 }
}
