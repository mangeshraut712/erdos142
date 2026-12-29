// Independent lists of maximal-cardinality free sets (exact span).
// Alternate left and right extremes and explicitly exclude every third
// site for each accepted pair. Short upper bounds by fixing one vertex.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cstdint>
using W=__uint128_t;
using L=unsigned long long;
constexpr int T=21;
int rankN[129],n;
unsigned char tab[1<<T];
W conflict[128][128];
L count,visits;time_t deadline;
W bit(int i){return W(1)<<i;}
int lo(W a){return L(a)?__builtin_ctzll(L(a)):64+__builtin_ctzll(L(a>>64));}
int hi(W a){return L(a>>64)?127-__builtin_clzll(L(a>>64)):63-__builtin_clzll(L(a));}
int pop(W a){return __builtin_popcountll(L(a))+__builtin_popcountll(L(a>>64));}
int cap(W a){return tab[unsigned(a)&((1<<T)-1)];}
void init(){
 for(int a=1;a<(1<<T);a++){
    int v=__builtin_ctz(a),rest=a&(a-1),blocked=0;
    for(int y=v+1;2*y-v<T;y++)if((rest>>y&1)&&(rest>>(2*y-v)&1)){
       blocked=1<<y;
       tab[a]=std::max({tab[rest],tab[a^blocked],tab[a^(1<<(2*y-v))]});break;
    }
    if(!blocked)tab[a]=1+tab[rest];
 }
 for(int x=0;x<128;x++)for(int y=x+1;2*y-x<128;y++){
    int z=2*y-x;
    conflict[x][y]|=bit(z);conflict[y][x]|=bit(z);
    conflict[x][z]|=bit(y);conflict[z][x]|=bit(y);
    conflict[z][y]|=bit(x);conflict[y][z]|=bit(x);
 }
}
void visit(W A,W B,int k){
 if((++visits&((1<<20)-1))==0&&deadline&&time(nullptr)>=deadline){
    fprintf(stderr,"partial %d %llu\n",n,visits);exit(0);
 }
 if(k==0){
   count++;
   printf("%d %llu %llu\n",n,L(A>>64),L(A));return;
 }
 while(B){
    int x=lo(B),y=hi(B),s=y-x+1;
    if(rankN[s]<k||pop(B)<k)return;
    W q=B>>x;
    if(s<=T){if(cap(q)<k)return;}
    else{
       int u=cap(q),v=cap(q>>(s-T));
       if(std::min(u,v)+rankN[s-T]<k)return;
       if(s>2*T&&u+v+rankN[s-2*T]<k)return;
       int h=0;
       for(W m=q;m;m>>=T)h+=cap(m);
       if(h<k)return;
    }
    int j=x<n-1-y?x:y;B^=bit(j);
    W keep=B;
    for(W z=A;z;z&=z-1)keep&=~conflict[j][lo(z)];
    visit(A|bit(j),keep,k-1);
 }
}
int main(int argc,char**argv){
 assert(argc>=3);
 int a=atoi(argv[1]),b=atoi(argv[2]);assert(a>=1&&b<=128);
 if(argc>3)deadline=atoll(argv[3]);
 int i,j;L h,l,t;
 while(scanf("%d%d%llu%llu%llu",&i,&j,&h,&l,&t)==5)rankN[i]=j;
 init();
 for(n=a;n<=b;n++){
   auto start=time(nullptr);
   visits=count=0;
   W required=1|bit(n-1),free=(bit(n-1)-1)&~required&~conflict[0][n-1];
   visit(required,free,rankN[n]-pop(required));
   fflush(stdout);fprintf(stderr,"%d %d %llu %llu %ld\n",n,rankN[n],count,visits,long(time(nullptr)-start));
 }
}
