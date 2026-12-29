#include <bitset>
#include <iostream>
#include <algorithm>
using namespace std;
constexpr int W=512;
using Bits=bitset<W>;
int d,n,M,a[64],S[64];
Bits forbidden[W][W];
bool extend(int i,Bits bad){
 if(i==n-1) return true;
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
 for(d=1;d<=3;d+=2){
  for(int x=0;x<W;x++)for(int y=x+1;y<W;y++){
   auto &f=forbidden[x][y];f.reset();
   for(int r=1-d;r<d;r++){
    for(int z:{2*x-y+r,2*y-x+r})if(z>=0&&z<W)f.set(z);
    if((x+y+r)%2==0)f.set((x+y+r)/2);
   }
  }
  S[1]=0;S[2]=d;
  for(n=3;n<=20;n++){
   for(M=S[n-1]+d;M<W;M++){
    a[n-1]=M;
    if(extend(1,forbidden[0][M]))break;
   }
   if(M==W)return 1;
   S[n]=M;
   cout<<d<<" "<<n<<" "<<M;
   for(int i=0;i<n;i++)cout<<" "<<a[i];
   cout<<endl;
  }
 }
}
