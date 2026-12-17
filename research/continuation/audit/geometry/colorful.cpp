#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <random>
#include <chrono>
using namespace std;
using U=uint64_t;
struct S {
 int n; U full; mt19937_64 gen;
 int f[64], perm[64]; U dom[64], mask[64][64]; unsigned char pos[64][64][3];
 uint64_t nodes=0;
 S(int n,int seed):n(n),full((1ULL<<n)-1),gen(seed){
   for(int a=0;a<n;a++)for(int b=0;b<n;b++){
    int c=(((a+b)+(a+b)%2*n)/2)%n,d=(2*a-b+n)%n,e=(2*b-a+n)%n;
    mask[a][b]= ~((1ULL<<c)|(1ULL<<d)|(1ULL<<e));
    pos[a][b][0]=c;pos[a][b][1]=d;pos[a][b][2]=e;
   }
 }
 int pick(U a){
   int r=gen()%n; U b=a & (~0ULL<<r); return __builtin_ctzll(b?b:a);
 }
 bool run(U rem,U avail,int i,U *curr){
   if(!rem)return true;
   if(!nodes--)return false;
   int j=-1,best=n+1; U candidates=rem;
   if(i<2 && curr[0]==1) candidates=1;
   while(candidates){
    int a=__builtin_ctzll(candidates);candidates&=candidates-1;
    int k=__builtin_popcountll(curr[a]);
    if(!k)return false;
    if(k<best){j=a;best=k;}
   }
   U r=rem^(1ULL<<j), choices=curr[j], dom2[64];
   perm[i]=j;
   while(choices){
    int x=pick(choices);choices^=1ULL<<x;
    U av=avail^(1ULL<<x);
    f[j]=x;
    for(int a=0;a<n;a++)dom2[a]=curr[a]&av;
    bool ok=true;
    for(int h=0;h<i;h++){
     int a=perm[h]; U m=mask[x][f[a]];
     for(int g=0;g<3;g++){
      int b=pos[j][a][g];
      if((r>>b&1)&&!(dom2[b]&=m)){ok=false;break;}
     }
     if(!ok)break;
    }
    if(ok){
     if(run(r,av,i+1,dom2))return true;
     if(nodes==~0ULL)return false;
    }
   }
   return false;
 }
 void prep_first(){
  fill(dom,dom+n,full);dom[0]=1;dom[1]=2;
 }
 bool counter(int *g, int mode){
  fill(dom,dom+n,full);
  for(int z=0;z<n;z++)for(int t=0;t<=(n-1)/2;t++){
   int a=g[(z+t)%n], b=g[(z-t+n)%n];
   dom[z]&=mode?mask[a][b]:~(1ULL<<pos[a][b][0]);
  }
  return run(full,full,0,dom);
 }
 void report(int *g){
  printf("%d\n",n);for(int i=0;i<n;i++)printf("%d ",g[i]);puts("");
  for(int i=0;i<n;i++)printf("%d ",f[i]);puts("");fflush(stdout);
 }
 void go(int mode,double timeout){
  auto start=chrono::steady_clock::now();
  auto dur=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
  int successes=0, rounds=0, g[64];
  uint64_t cap=200000;
  while(dur()<timeout){
   rounds++;prep_first();nodes=cap;
   if(!run(full,full,0,dom))continue;
   successes++;copy(f,f+n,g);
   nodes=mode?200000:2500000;
   if(counter(g,mode)){
    fprintf(stderr,"pass n=%d rounds=%d plain=%d %.2f seconds\n",n,rounds,successes,dur());
    report(g);return;
   }
  }
  fprintf(stderr,"fail n=%d rounds=%d plain=%d %.2f seconds\n",n,rounds,successes,dur());
 }
};
int main(int argc,char **argv){
 for(int i=4;i<argc;i++){int p=atoi(argv[i]); S(p,atoi(argv[1])+p).go(atoi(argv[2]),atof(argv[3]));}
}
