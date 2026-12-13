#include <algorithm>
#include <iterator>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>

#ifdef NDEBUG
#error Assertions required
#endif
using Mask=std::uint64_t;
static constexpr int N=63;
static int r[N+1];
static Mask bans[N][N];
static size_t nodes=0;

static bool can(int n,Mask used,Mask left,int need) {
  ++nodes;
  if(!need)return true;
  while(__builtin_popcountll(left)>=need){
    int x=__builtin_ctzll(left);
    if(x && r[n-x]<need)return false;
    Mask bit=Mask(1)<<x;
    left^=bit;
    Mask next=left;
    for(Mask prev=used;prev;prev&=prev-1)
      next&=~bans[__builtin_ctzll(prev)][x];
    if(can(n,used|bit,next,need-1))return true;
  }
  return false;
}
static constexpr int R=36;
static std::vector<Mask> edges[2*R+1];
static constexpr int maxlen=5;
static int indexlist[maxlen];
static size_t tested=0;
static bool cover(int stage,Mask occupied,size_t first=0){
    const int d=indexlist[stage];
    const auto& es=edges[d+R];
    bool done=stage+1==maxlen;
    bool same=(!done && d==indexlist[stage+1]);
    for(size_t j=first;j<es.size();++j){
        if(!(occupied&es[j])&&(done||cover(stage+1,occupied|es[j],same?j+1:0)))
            return true;
    }
    return false;
}
static bool lists(int stage,int low){
   if(stage==maxlen) {
      ++tested;
      if(cover(0,0))return true;
      for(int d:indexlist)std::printf("%d ",d);
      std::puts("failed");
      return false;
   }
   for(int d=low;d<=R;++d)if(d){
      indexlist[stage]=d;
      if(!lists(stage+1,d))return false;
   }
   return true;
}
// Exhaustive verification of all five-error lists on the 20 labelled sites.
// This method collects all possible last errors together.
namespace second_search {
using Bits=__uint128_t;
using Set=std::uint32_t;
constexpr Set whole=(1u<<20)-1;
static Bits last[whole+1];
static std::vector<Set> triples[72];
static size_t tested4=0;
static int offset(int d){return d<0?d+36:d+35;}

static Bits extend(int first,int second,int third,int fourth) {
   constexpr Bits full=(Bits(1)<<72)-1;
   Bits seen=0;
   for(Set a:triples[first])
     for(Set b:triples[second])if(!(a&b))
       for(Set c:triples[third])if(!((a|b)&c))
         for(Set d:triples[fourth])if(!((a|b|c)&d)){
            seen|=last[whole^(a|b|c|d)];
            if(seen==full)return seen;
         }
   return seen;
}
static void check(const int* A) {
   for(int i=0;i<20;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){
     Set w=(1u<<i)|(1u<<j)|(1u<<k);
     for(int m:{i,j,k}){
       int d=A[i]+A[j]+A[k]-3*A[m];
       assert(d && d!=37 && d!=-37);
       if(-36<=d&&d<=36){
          int v=offset(d);assert(0<=v&&v<72);
          last[w]|=Bits(1)<<v;
          triples[v].push_back(w);
       }
     }
   }
   for(Set w=1;w<=whole;++w) {
      Set t=w;
      for(int j=0;t&&j<4;j++,t&=t-1)last[w]|=last[w&~(t&-t)];
   }
   for(int i=0;i<72;i++)for(int j=0;j<=i;j++)for(int k=0;k<=j;k++)for(int l=0;l<=k;l++){
        assert(extend(i,j,k,l)==(Bits(1)<<72)-1);
        ++tested4;
   }
   std::printf("Cross-check four errors, all possible last errors %zu\n",tested4);
}
}

int main(){
   for(int x=0;x<N;x++)for(int y=x+1;y<N;y++)if(2*y-x<N)
      bans[x][y]=Mask(1)<<(2*y-x);
   for(int n=1;n<=N;n++) r[n]=r[n-1]+can(n,0,(Mask(1)<<n)-1,r[n-1]+1);
   assert(r[N]==20);
   std::printf("Optimum %d nodes %zu\n",r[N],nodes);
   const int A[]={0,1,4,6,10,15,17,18,23,25,37,38,41,43,47,52,54,55,60,62};
   assert(int(std::size(A))==r[N]);
   for(int x:A)for(int y:A)for(int z:A)if(x<z){
      const int d=x+z-2*y;
      assert(d);
      if(x!=y && z!=y && -R<=d && d<=R)
        edges[d+R].push_back((Mask(1)<<x)|(Mask(1)<<y)|(Mask(1)<<z));
   }
   assert(A[0]>=0 && A[19]<N);
   for(int i=1;i<20;i++)assert(A[i-1]<A[i]);
   assert(lists(0,-R));
   assert(tested==18474840);
   std::printf("Multisets %zu\n",tested);
   second_search::check(A);
}
