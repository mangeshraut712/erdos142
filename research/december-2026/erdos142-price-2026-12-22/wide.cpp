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
int ranks[129];W best[129]; unsigned char cap[1<<S];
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
int n; W ans,visits;time_t deadline;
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
 if(need<=0){ans=chosen;return true;}
 while(left){
  if(pop(left)<need)return false;
  int i=tail(left),j=127-lead(left);
  int len=j-i+1;
  if(len<=S && cap[left>>i]<need)return false;
  if(ranks[len]<need || ranks[n-i]<need+1 || ranks[j+1]+1<pop(chosen)+need)return false;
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
  if((i+n-1)%2==0)future|=bit((i+n-1)/2);
  if(searchFree(chosen|bit(i),left&~future,need-1))return true;
 }
 return false;
}
int main(int argc,char**argv){
 int limit=atoi(argv[1]);assert(limit<=128);
 if(argc>2)deadline=atoll(argv[2]);init();
 ranks[1]=1;best[1]=1;puts("1 1 0 1 0");
 for(n=2;n<=limit;n++){
   visits=0;int want=ranks[n-1]+1;
   W left=low(n-1)&~W(1);
   if(n%2==1)left&=~bit((n-1)/2);
   bool ok=searchFree(bit(n-1)|1,left,want-2);
   if(ok){ranks[n]=want;best[n]=ans;}
   else{ranks[n]=want-1;best[n]=best[n-1];}
   assert(!triple(best[n])&&pop(best[n])==ranks[n]);
   printf("%d %d %llu %llu %llu\n",n,ranks[n],(unsigned long long)(best[n]>>64),(unsigned long long)best[n],(unsigned long long)visits);fflush(stdout);
 }
}

