// All strict nonfree winning masks, including ties at a single size.
// Record each at its actual span. Translate afterwards if the count
// at a longer length is unchanged. Read short minima from front3.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Mask=uint64_t;
constexpr int M=56;
int C[M][M],r[M],n,order[M],pos[M],load[M],win[M],nw;
struct Pair {int before,last;};
vector<Pair> up[M];
uint64_t visited,found;
time_t ends;
Mask bit(int i){return Mask(1)<<i;}
int count(Mask b){
 int g=0;
 for(int d=1;d*2<n;d++)g+=__builtin_popcountll(b&(b>>d)&(b>>(2*d)));
 return g;
}
void emit(Mask b,int m,int g){
 assert(__builtin_popcountll(b)==m&&count(b)==g&&g==C[n][m]);
 found++;
 printf("%d %d %d %llu\n",n,m,g,(unsigned long long)b);
}
void dfs(int depth,Mask b,int m,int g){
 if((++visited&((1<<21)-1))==0&&ends&&time(nullptr)>=ends){
    fprintf(stderr,"incomplete %d after %llu nodes\n",n,(unsigned long long)visited);
    exit(0);
 }
 int len=n-depth;
 int bucket[M+1]={},need[M+1];
 for(int i=depth;i<n;i++)bucket[load[order[i]]]++;
 int l=0,v=g;need[0]=v;
 for(int i=1;i<=len;i++){while(!bucket[l])l++;bucket[l]--;v+=l;need[i]=v+C[len][i];}
 int lo=len+1,hi=-1;
 for(int i=0;i<nw;i++){
    int t=win[i],j=t-m;
    if(j>=0&&j<=len&&need[j]<=C[n][t]){
       lo=min(lo,j);hi=max(hi,j);
    }
 }
 if(hi<0)return;
 if(!hi){emit(b,m,g);return;}
 if(lo==len){
    for(int i=depth;i<n;i++)b|=bit(order[i]);
    int cost=count(b);if(cost==C[n][m+len])emit(b,m+len,cost);
    return;
 }
 int a=order[depth],h=0,log[M];
 for(Pair p:up[a])if(b&bit(p.before)){load[p.last]++;log[h++]=p.last;}
 dfs(depth+1,b|bit(a),m+1,g+load[a]);
 while(h)load[log[--h]]--;
 dfs(depth+1,b,m,g);
}
int main(int argc,char**argv){
 int lo=atoi(argv[1]),hi=atoi(argv[2]);
 assert(lo>=3&&hi<=54);
 if(argc>3)ends=atoll(argv[3]);
 int k,x,y,g;unsigned long long b;
 while(scanf("%d%d%d%d%llu",&k,&x,&y,&g,&b)==5){
    assert(k==3&&x<M&&y<=x);
    C[x][y]=g;if(!g)r[x]=y;
 }
 for(n=lo;n<=hi;n++){
    auto t=time(nullptr);found=visited=nw=0;
    assert(C[n][n]==(n-1)*(n-1)/4);
    for(int i=0;i<n;i++){order[i]=(i&1)?n-1-i/2:i/2;pos[order[i]]=i;up[i].clear();load[i]=0;}
    for(int i=0;i<n;i++)for(int d=1;i+2*d<n;d++){
       int a[3]={i,i+d,i+2*d};
       sort(a,a+3,[](int x,int y){return pos[x]<pos[y];});
       up[a[1]].push_back({a[0],a[2]});
    }
    for(int m=r[n]+1;m<n;m++){
       bool good=true;
       for(int i=0;i<m;i++)for(int j=m+1;j<=n;j++)
         if((C[n][m]-C[n][i])*(j-m)>=(C[n][j]-C[n][m])*(m-i))good=false;
       if(good)win[nw++]=m;
    }
    if(nw){
       for(auto p:up[n-1]){assert(p.before==0);load[p.last]++;}
       dfs(2,1|bit(n-1),2,0);
    }
    fflush(stdout);fprintf(stderr,"%d %d %llu %llu %ld\n",n,nw,(unsigned long long)found,(unsigned long long)visited,long(time(nullptr)-t));
 }
}
