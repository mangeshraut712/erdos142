// Each nonempty subset of [26] appears at its last selected site.
// Enumerate via a tree of increasing lists and count completions at that site.
// The subsequent prefix minima give all lengths. No external solver.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
namespace {
constexpr int M=26, INF=1<<22;
struct rec {int edges=INF; uint32_t b=0;};
array<array<rec,M+1>,M+1> rows;
array<vector<uint32_t>,M> ends;
uint64_t visits=0;
void dfs(int start,int n,int val,uint32_t b){
    for(int x=start;x<M;x++){
        int a=val;
        for(uint32_t t: ends[x]) a+=((t&b)==t);
        const uint32_t u=b|(uint32_t(1)<<x);
        rec &r=rows[x+1][n+1];
        if(a<r.edges || (a==r.edges && u<r.b)) r={a,u};
        visits++;
        dfs(x+1,n+1,a,u);
    }
}
void test(int k){
    visits=0;
    for(auto &e:ends)e.clear();
    for(auto &e:rows)for(auto &r:e)r=rec{};
    for(int x=0;x<M;x++)for(int d=1;(k-1)*d<=x;d++){
        uint32_t mask=0;
        for(int a=1;a<=k-1;a++)mask|=(uint32_t(1)<<(x-a*d));
        ends[x].push_back(mask);
    }
    dfs(0,0,0,0);
    assert(visits==(uint64_t(1)<<M)-1);
    for(int n=1;n<=M;n++){
        for(int j=1;j<=n;j++){
            const rec p=rows[n-1][j]; rec &r=rows[n][j];
            if(p.edges<=r.edges)r=p;
            assert(r.edges<INF && r.b<(uint32_t(1)<<n) && __builtin_popcount(r.b)==j);
            cout<<k<<" "<<n<<" "<<j<<" "<<r.edges<<" "<<r.b<<"\n";
        }
    }
}
}
int main(){for(int k=3;k<=5;k++)test(k);}

