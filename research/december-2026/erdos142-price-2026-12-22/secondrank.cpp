// Separate rank algorithm. History bit t records a site t positions
// before the current site. Appending a site blocks exactly those
// forward distances. No bit reversal or future endpoint is used.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <ctime>
#include <algorithm>
using namespace std;
using W=__uint128_t;
constexpr int w=19;
int dp[129];uint8_t lim[1<<w];time_t stop;
uint64_t calls;
W sol;
W ones(int l){return l==128?~W(0):((W(1)<<l)-1);}
int head(W b){return uint64_t(b)?__builtin_ctzll(uint64_t(b)):64+__builtin_ctzll(uint64_t(b>>64));}
void fillTable(){
 for(int i=1;i<(1<<w);i++){
   bool free=true;
   for(int d=1;2*d<w;d++)if(i&(i>>d)&(i>>(2*d))){free=false;break;}
   if(free)lim[i]=__builtin_popcount(i);
   else for(int j=i;j;j&=j-1)lim[i]=max(lim[i],lim[i-(j&-j)]);
 }
}
bool go(int n,int rem,int want,W ban,W hist,W mask){
    if(!want){sol=mask;return true;}
    if(rem<=0 || dp[rem]<want)return false;
    if((++calls&((1<<21)-1))==0 && stop && time(nullptr)>stop){
        fprintf(stderr,"interrupted %d after %llu\n",n,(unsigned long long)calls);exit(0);}
    W live=(~ban)&ones(rem);
    if(!live)return false;
    int skip=head(live);
    if(dp[rem-skip]<want)return false;
    int bound=0;
    for(int j=0;j<rem;j+=w){
        bound+=lim[(live>>j)&((1<<w)-1)];
        if(bound+dp[max(0,rem-j-w)]<want)return false;
    }
    int left=rem-skip;
    ban>>=skip;hist<<=skip;
    if(go(n,left-1,want-1,(ban|hist)>>1,(hist|1)<<1,mask|(W(1)<<(n-left))))return true;
    return go(n,left-1,want,ban>>1,hist<<1,mask);
}
int main(int argc,char**argv){
  fillTable();
  int cap=atoi(argv[1]);assert(cap<=128);if(argc>2)stop=atoll(argv[2]);
  for(int n=1;n<=cap;n++){
    calls=0;
    // Translate a nonempty solution so that the least point is zero.
    dp[n]=dp[n-1]+int(go(n,n-1,dp[n-1],0,2,1));
    for(int a=0;a<n;a++)for(int d=1;a+2*d<n;d++)
      assert(!((sol>>a)&(sol>>(a+d))&(sol>>(a+2*d))&1));
    assert(__builtin_popcountll(uint64_t(sol))+__builtin_popcountll(uint64_t(sol>>64))==dp[n]);
    printf("%d %d %llu %llu %llu\n",n,dp[n],(unsigned long long)(sol>>64),(unsigned long long)sol,(unsigned long long)calls);
    fflush(stdout);
  }
}

