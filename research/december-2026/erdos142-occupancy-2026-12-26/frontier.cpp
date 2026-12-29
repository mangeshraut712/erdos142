// Exact minimum ordinary progressions by cardinality. A witness for every cell.
// g++ -std=c++17 -O3 frontier.cpp -o frontier && ./frontier 3 38 [UTC stop epoch]
#include <algorithm>
#include <array>
#include <chrono>
#include <iostream>
#include <vector>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using namespace std;
using word=uint64_t;
inline word bit(int i){return word(1)<<i;}
const int N=62;
struct Cell {int e;word B;};
Cell E[N+1][N+1];
int n,k,r;
unsigned long long nodes;
time_t deadline;
vector<word> edges;
int weight[N];
vector<pair<word,int>> cause[N];
int countE(word b){int e=0;for(auto f:edges)e+=((b&f)==f);return e;}
void update(word b,int e){auto &c=E[n][__builtin_popcountll(b)]; if(e<c.e)c={e,b};}
// Search in the interior with both endpoints present. If an endpoint is missing,
// translate the set into [n-1], so it cannot improve the initial table.
void dfs(int i,int size,word b,int e){
 if((++nodes & ((1<<20)-1))==0 && deadline && time(nullptr)>=deadline){
   cerr<<"interrupted n="<<n<<" k="<<k<<" nodes="<<nodes<<'\n';exit(0);
 }
 int len=n-1-i;
 if(!len){update(b,e);return;}
 // For j remaining selections, internal suffix edges cost E[len][j].
 // Edges with just one unassigned vertex cost at least the j smallest weights.
 int hist[N*3+1]={};
 for(int v=i;v<n-1;v++)++hist[weight[v]];
 int price=e,level=0;
 int lo=-1,hi=-1;
 for(int j=0;j<=len;j++){
    if(size+j>r && price+E[len][j].e<E[n][size+j].e){
       if(lo<0)lo=j; hi=j;
    }
    if(j<len){while(hist[level]==0)level++;price+=level;hist[level]--;}
 }
 if(lo<0)return;
 if(hi==0){update(b,e);return;}
 if(lo==len){word f=b|(bit(n-1)-bit(i));update(f,countE(f));return;}
 // Choosing i can add new unary costs on later vertices.
 int changes[N*3+1],cnt=0;
 for(auto [g,x]:cause[i]) if((b&g)==g){weight[x]++;changes[cnt++]=x;}
 dfs(i+1,size+1,b|bit(i),e+weight[i]);
 while(cnt)weight[changes[--cnt]]--;
 if(lo<len)dfs(i+1,size,b,e);
}
void run(){
 for(int i=0;i<n;i++){weight[i]=0;cause[i].clear();}
 edges.clear();
 for(int d=1;d*(k-1)<n;d++)for(int a=0;a+d*(k-1)<n;a++){
   word f=0;for(int i=0;i<k;i++)f|=bit(a+i*d);
   edges.push_back(f);
   word g=f&~(bit(0)|bit(n-1));assert(g);
   int x=63-__builtin_clzll(g);g^=bit(x);
   if(!g)weight[x]++;
   else {int i=63-__builtin_clzll(g);cause[i].push_back({g^bit(i),x});}
 }
 nodes=0;
 for(int j=0;j<n;j++)E[n][j]=E[n-1][j];
 E[n][n]={int(edges.size()),bit(n)-1};
 if(n>=k){
  for(int j=r;j<n;j++){
    word b=E[n-1][j].B;
    for(auto a:{(b|bit(n-1)),(b<<1|1)})update(a,countE(a));
  }
  // exchanges only improve upper bounds, all lower bounds come from the recursion
  for(int j=r+1;j<n;j++){
    bool changed=true;
    while(changed){
     auto [old,b]=E[n][j];
     for(int a=0;a<n;a++)if(b&bit(a))for(int d=0;d<n;d++)if(!(b&bit(d))){
       word y=b^bit(a)^bit(d);update(y,countE(y));
     }
     changed=old>E[n][j].e;
    }
  }
  dfs(1,2,1|bit(n-1),0);
 }
 while(r<n && !E[n][r+1].e)r++;
 for(int j=0;j<=n;j++){
   auto [e,b]=E[n][j];
   assert(__builtin_popcountll(b)==j && countE(b)==e);
   assert(j==0 || E[n][j-1].e<=e);
   cout<<k<<" "<<n<<" "<<j<<" "<<e<<" "<<b<<"\n";
 }
 cout.flush();
}
int main(int argc,char**argv){
 assert(argc>=3);k=atoi(argv[1]);int lim=atoi(argv[2]);
 if(argc>3)deadline=atoll(argv[3]);
 assert(lim<=N && k>=3 && k<=10);
 int start=argc>4?atoi(argv[4]):0;
 for(n=1;n<=start;n++){
   for(int j=0;j<=n;j++){
     int kk,nn,jj;
     if(!(cin>>kk>>nn>>jj>>E[n][j].e>>E[n][j].B))return 2;
     assert(kk==k&&nn==n&&jj==j);
   }
   while(r<n && !E[n][r+1].e)r++;
 }
 for(n=start+1;n<=lim;n++){
   auto t=chrono::steady_clock::now();run();
   cerr<<k<<" "<<n<<" "<<r<<" "<<nodes<<" "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;
 }
}

