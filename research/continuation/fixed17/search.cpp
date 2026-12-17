#include <vector>
#include <iostream>
#include <cstdint>
#include <algorithm>
using namespace std;
using Mask=uint64_t;
int k,n,goal;
vector<Mask>E,path;
Mask forbid[64][64];
vector<Mask> pairsAt[64];
bool dfs(Mask U, Mask blocked, const vector<int>& viable){
 if((int)path.size()>=goal)return true;
 int need=goal-path.size();
 Mask all=0;
 for(auto i:viable)all|=E[i];
 if(__builtin_popcountll(all)<k*need)return false;
 for(int a=0;a+need<=(int)viable.size();a++){
    Mask V=E[viable[a]],W=U|V,F=blocked|V;
    if(k==3){
      for(Mask r=V;r;r&=r-1){
        int x=__builtin_ctzll(r);
        for(Mask b=W^(1ULL<<x);b;b&=b-1)F|=forbid[x][__builtin_ctzll(b)];
      }
    }
    vector<int> next;
    if(need>1)for(int b=a+1;b<(int)viable.size();b++){
       Mask Y=E[viable[b]];
       if(F&Y)continue;
       bool bad=false;
       for(Mask r=Y;r&&!bad;r&=r-1){
         int x=__builtin_ctzll(r);
         if(k==3){
           for(Mask z=Y^(1ULL<<x);z;z&=z-1)if(forbid[x][__builtin_ctzll(z)]&W){bad=true;break;}
         }else for(Mask H:pairsAt[x])if(H!=Y&&(H&(Y|W))==H){bad=true;break;}
       }
       if(!bad)next.push_back(viable[b]);
    }
    path.push_back(V);
    if(dfs(W,F,next))return true;
    path.pop_back();
 }
 return false;
}
int main(){
 int Q,m,r;
 while(cin>>k>>Q>>m>>r){
    n=Q*m;goal=Q*r/k+1;
    if(n>63)return 1;
    E.clear();path.clear();
    for(auto &v:pairsAt)v.clear();
    for(auto &row:forbid)for(auto &v:row)v=0;
    vector<int> viable;
    for(int d=1;d*(k-1)<n;d++)for(int x=0;x+d*(k-1)<n;x++){
       Mask U=0;
       for(int j=0;j<k;j++)U|=1ULL<<(x+d*j);
       for(int a=0;a<n;a++)if(U>>a&1){
          pairsAt[a].push_back(U);
          if(k==3)for(int b=0;b<n;b++)if(a!=b&&(U>>b&1))forbid[a][b]|=U^(1ULL<<a)^(1ULL<<b);
       }
       viable.push_back(E.size());E.push_back(U);
    }
    bool ok=dfs(0,0,viable);
    cout<<k<<" "<<Q<<" "<<m<<" "<<r<<" "<<goal<<" "<<ok;
    for(auto v:path)cout<<" "<<v;
    cout<<endl;
    if(ok)return 0;
 }
}
