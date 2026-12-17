#include <iostream>
#include <cstdint>
#include <algorithm>
using namespace std;
using Mask=uint64_t;
int k,n,goal,cap[65],cnt[64];
Mask edges[64][64],witness;
bool dfs(int start, Mask U,Mask busy,int used){
 if(used>=goal){witness=U;return true;}
 for(int z=start;z<n;z++){
   if(used+cap[n-z]<goal)break;
   Mask E=0;int j=0;
   for(;j<cnt[z];j++){
     Mask m=edges[z][j];
     if((m&U)==m){
       if(E||(busy&m))break;
       E=m;
     }
   }
   if(j!=cnt[z])continue;
   if(dfs(z+1,U|(1ULL<<z),E?busy|E|(1ULL<<z):busy,used+1))return true;
 }
 return false;
}
int main(){while(cin>>k>>n>>goal){
 if(n>63)return 1;
 for(int i=1;i<=n;i++)cin>>cap[i];
 for(int z=0;z<n;z++){
   cnt[z]=0;
   for(int d=1;d*(k-1)<=z;d++){
     Mask m=0;
     for(int j=1;j<k;j++)m|=1ULL<<(z-j*d);
     edges[z][cnt[z]++]=m;
   }
 }
 witness=0;dfs(0,0,0,0);
 cout<<k<<" "<<n<<" "<<goal<<" "<<witness<<endl;
}}
