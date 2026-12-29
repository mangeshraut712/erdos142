// Verifies all ranks up to a chosen length <= 200. At a potential
// increase both endpoints must be present. The current word records
// blocks from earlier choices and midpoint conflicts with the far end.
#include <cstdint>
#include <ctime>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cassert>
using namespace std;
using W=__uint128_t;
constexpr int S=22,lim=200;
constexpr unsigned mask=(1u<<S)-1;
unsigned char small[1<<S],rankN[lim+1];
int n;uint64_t countNodes;time_t stop;
bool witness[lim+1]={},chosen[lim+1]={};
int low(W x){return uint64_t(x)?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
int length(W x){return (x>>64)?128-__builtin_clzll(uint64_t(x>>64)):64-__builtin_clzll(uint64_t(x));}
void setup(){
 for(int x=1;x<=int(mask);x++){
    int d=1,p;
    for(;2*d<S;d++)if((p=x&(x>>d)&(x>>(2*d))))break;
    if(2*d>=S)small[x]=__builtin_popcount(x);
    else {
      int a=p&-p;
      small[x]=max({small[x-a],small[x-(a<<d)],small[x-(a<<(2*d))]});
    }
 }
}
bool possible(W live,int len,int need){
    // Combine exact ranks of separate 22-site masks with ranks of the tail.
    int left=need;
    W x=live;
    for(int step=0;step<128 && step<len;step+=S){
       if(step+S>128 && len>128)break;
       left-=small[x&mask];
       if(left<=0)break;
       if(left>rankN[max(0,len-step-S)])return false;
       x>>=S;
    }
    if(len<=128 && len>S){
      int b=len-S;
      if(small[(live>>b)&mask]+rankN[b]<need)return false;
    }
    return true;
}
bool dfs(int len,int need,W hist,W ban){
    if(!need)return true;
    if((++countNodes&((1<<22)-1))==0 && stop && time(nullptr)>=stop){
       fprintf(stderr,"incomplete %d nodes %llu\n",n,(unsigned long long)countNodes);exit(0);
    }
    while(len>=need && rankN[len]>=need && rankN[len+1]>need){
       W live=~ban;
       if(len<128)live&=(W(1)<<len)-1;
       if(!live){if(len<=128)return false;len-=128;hist=ban=0;continue;}
       int skip=low(live);
       if(skip){hist<<=skip;ban>>=skip;len-=skip;live=~ban;if(len<128)live&=(W(1)<<len)-1;}
       if(rankN[len]<need||rankN[len+1]<=need)return false;
       int big=len;
       if(len<=128){
         big=length(live);
         if(rankN[big]<need || rankN[n-1-(len-big)]+1<rankN[n-1]+1)return false;
       }
       if(!possible(live,big,need))return false;
       W extra=hist;
       if(!(len&1))extra|=W(1)<<(len/2);
       int here=n-len-1;
       chosen[here]=true;
       if(dfs(len-1,need-1,(hist|1)<<1,(ban|extra)>>1))return true;
       chosen[here]=false;
       ban>>=1;hist<<=1;len--;
    }
    return false;
}
void writeAnswer(){
    int z=0;
    for(int i=0;i<n;i++)if(witness[i]){
       z++;
       for(int d=1;i+2*d<n;d++)assert(!(witness[i+d]&&witness[i+2*d]));
    }
    assert(z==rankN[n]);
    printf("%d %d %llu",n,z,(unsigned long long)countNodes);
    for(int i=0;i<n;i++)if(witness[i])printf(" %d",i);
    printf("\n");fflush(stdout);
}
int main(int argc,char**argv){
 int end=atoi(argv[1]);assert(end<=lim);if(argc>2)stop=atoll(argv[2]);
 setup();
 rankN[1]=1;witness[0]=true;n=1;writeAnswer();
 for(n=2;n<=end;n++){
    countNodes=0;fill(chosen,chosen+lim,false);
    chosen[0]=chosen[n-1]=true;
    W ban=(n%2)?W(1)<<((n-3)/2):0;
    bool increase=dfs(n-2,rankN[n-1]-1,2,ban);
    rankN[n]=rankN[n-1]+int(increase);
    if(increase)copy(chosen,chosen+n,witness);
    writeAnswer();
 }
}

