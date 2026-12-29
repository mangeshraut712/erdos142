#include <bitset>
#include <iostream>
#include <algorithm>
using namespace std;
constexpr int W=512;
using Bits=bitset<W>;
int d,n,M,a[64],S[64];
Bits forbidden[W][W];
long long countSets;
bool inspect(){
 ++countSets;
 unsigned long long edges[64]={};
 auto edge=[&](int i,int j){ edges[i]|=1ULL<<j; };
 for(int j=1;j<n;j++){
  if(a[j]-a[j-1]==1)edge(j,j-1);
  for(int i=0;i<j;i++)for(int k=j+1;k<n;k++){
   int z=a[i]+a[k]-2*a[j];
   if(z==1){edge(i,j);edge(k,j);}
   if(z==-1){edge(j,i);edge(j,k);}
  }
 }
 auto r=1ULL<<(n-1);
 for(int k=0;k<n;k++)for(int i=0;i<n;i++)if((r>>i)&1)r|=edges[i];
 if(r&1)return false;
 cout<<"SHORTER "<<n<<" "<<M;
 for(int i=0;i<n;i++)cout<<" "<<3*a[i]-int((r>>i)&1);
 cout<<endl;
 return true;
}
bool extend(int i,Bits bad){
 if(i==n-1) return inspect();
 int lo=a[i-1]+d,hi=M-S[n-i];
 for(int j=0;j<i;j++)lo=max(lo,a[j]+S[i-j+1]);
 if(i==1)hi=min(hi,(M-S[n-2])/2);
 for(int x=lo;x<=hi;x++){
  if(bad[x])continue;
  a[i]=x;
  Bits b=bad|forbidden[x][M];
  for(int j=0;j<i;j++)b|=forbidden[a[j]][x];
  if(extend(i+1,b))return true;
 }
 return false;
}
int main(){
 for(d=1;d<=1;d+=2){
  for(int x=0;x<W;x++)for(int y=x+1;y<W;y++){
   auto &f=forbidden[x][y];f.reset();
   for(int r=1-d;r<d;r++){
    for(int z:{2*x-y+r,2*y-x+r})if(z>=0&&z<W)f.set(z);
    if((x+y+r)%2==0)f.set((x+y+r)/2);
   }
  }
  S[1]=0;S[2]=d;
  for(n=3;n<=26;n++){
   for(M=S[n-1]+d;M<W;M++){
    a[n-1]=M;
    countSets=0;
    if(extend(1,forbidden[0][M]))return 0;
    if(countSets)break;
   }
   if(M==W)return 1;
   S[n]=M;
   cout<<"rigid "<<n<<" "<<M<<" "<<countSets;

   cout<<endl;
  }
 }
}
