#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <map>
#include <vector>
#include <set>
using namespace std;
using U=uint64_t;
int k,n,r[64],limit,qbase;
time_t stop;
long long ticks=0;
void pulse(){if((++ticks&65535)==0 && time(nullptr)>=stop){fflush(stdout);exit(0);}}
U bit(int x){return U(1)<<x;}
int first(U x){return __builtin_ctzll(x);}
int countbits(U x){return __builtin_popcountll(x);}
struct Row{int h;U mask;bool inside;};
using Rows=vector<Row>;
Rows words(U A,int q,int N){
 Rows all;
 for(int j=0;j<3;j++){
  int h=q*(2*j+1);
  int source[128];fill(source,source+128,-1);
  for(U B=A;B;B&=B-1){
   int i=first(B);source[2*i]=i;
   if(2*i+h<N)source[2*i+h]=i;
  }
  set<U>seen;
  for(int x=0;x<N;x++)if(source[x]>=0)
   for(int d=1;x+(k-1)*d<N;d+=2){
    U W=0;bool ok=true,inside=true;
    for(int i=0;i<k;i++){
     int a=source[x+i*d];if(a<0){ok=false;break;}
     W|=bit(a);if(a%q!=source[x]%q)inside=false;
    }
    if(ok && seen.insert(W).second)all.push_back({j,W,inside});
   }
 }
 return all;
}
// Minimum hitting cost. Same-height pairs can always be replaced by a site.
// Delete options dominated by a single other resource on the residual rows.
int solve(const Rows& rows,int lim){
 pulse();
 if(lim<=0||rows.empty())return 0;
 if(lim==1)return 1;
 int num=rows.size();
 vector<int>deg(3*64+4096);
 vector<vector<int>> edges(num);
 for(int i=0;i<num;i++){
  auto& w=rows[i];
  for(U b=w.mask;b;b&=b-1){
   int x=first(b),a=w.h*64+x;edges[i].push_back(a);deg[a]++;
   for(U c=b&(b-1);c;c&=c-1){
    int p=192+x*64+first(c);edges[i].push_back(p);deg[p]++;
   }
  }
 }
 vector<vector<int>> use(deg.size());
 for(int i=0;i<num;i++)for(int x:edges[i])use[x].push_back(i);
 vector<char>seen(deg.size());
 int lo=0,j=-1,best=1000;
 for(int i=0;i<num;i++){
  bool free=true;int maxdeg=0;
  for(int a:edges[i]){if(seen[a])free=false;maxdeg=max(maxdeg,deg[a]);}
  if(free){
   ++lo;for(int a:edges[i])seen[a]=1;
   if(lo>=lim)return lim;
  }
  if(maxdeg<best)best=maxdeg,j=i;
 }
 auto options=edges[j];
 sort(options.begin(),options.end(),[&](int a,int b){return deg[a]>deg[b];});
 vector<int>tried;
 for(int a:options){
  bool dominated=false;
  for(int b:tried)if(includes(use[b].begin(),use[b].end(),use[a].begin(),use[a].end())){dominated=true;break;}
  if(dominated)continue;
  tried.push_back(a);
  Rows next;
  for(int i=0;i<num;i++)if(!binary_search(use[a].begin(),use[a].end(),i))next.push_back(rows[i]);
  lim=min(lim,1+solve(next,lim-1));
  if(lim==lo)break;
 }
 return lim;
}
int price(const Rows& R){return solve(R,int(R.size()));}
int g;long long winners;
void audit(U A){
 int q=qbase;
 if(5*q>=n)return;
 auto R=words(A,q,2*n);
 Rows I,X,H[3];
 for(auto w:R){
  (w.inside?I:X).push_back(w);H[w.h].push_back(w);
 }
 int internal=price(I),cross=price(X);
 int local0=price(H[0]),local1=price(H[1]),local2=price(H[2]);
 int joint=solve(R,min(internal+cross,local0+local1+local2));
 assert(max(internal,cross)<=joint&&joint<=internal+cross);
 printf("A %d %d %d %llu %zu %zu %d %d %d %d %d %d\n",k,n,q,(unsigned long long)A,I.size(),X.size(),internal,cross,joint,local0,local1,local2);
}
void extend(U A,int z,int size,bool emit){
 pulse();
 if(z==n){
  if(emit){if(size==g){++winners;audit(A);}}
  else g=max(g,size);
  return;
 }
 if(z && size+r[n-z] < g+(!emit))return;
 if(!emit && g==r[n-1]+1)return;
 bool allowed=true;
 for(int d=1;(k-1)*d<=z;d++){
  bool ok=true;
  for(int j=1;j<k;j++)if(!(A&bit(z-j*d))){ok=false;break;}
  if(ok){allowed=false;break;}
 }
 if(allowed)extend(A|bit(z),z+1,size+1,emit);
 extend(A,z+1,size,emit);
}
int main(int argc,char**argv){
 assert(argc==5);
 k=atoi(argv[1]);qbase=atoi(argv[2]);stop=atoll(argv[3]);limit=atoi(argv[4]);
 assert(limit<64 && k>=3 && qbase%2==1 && qbase>1);
 for(n=1;n<=limit;n++){
  g=r[n-1];extend(0,0,0,false);r[n]=g;
  winners=0;extend(0,0,0,true);
  printf("N %d %d %d %lld\n",k,n,g,winners);fflush(stdout);
 }
}
