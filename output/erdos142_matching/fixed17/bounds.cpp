#include <iostream>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
using Mask=uint64_t;
int k,N,rank0[64],rank1[64];
Mask freeWit[64],wit[64],edges[64][64];int countE[64];
void visit(int start,Mask U,Mask busy,int size){
 if(size>rank1[start]){rank1[start]=size;wit[start]=U;}
 if(!busy && rank0[start]<size){rank0[start]=size;freeWit[start]=U;}
 for(int z=start;z<N;z++){
  Mask E=0;
  int j=0;
  for(;j<countE[z];j++){
   Mask m=edges[z][j];
   if((U&m)==m){
     if(E||(busy&m))break;
     E=m;
   }
  }
  if(j==countE[z])visit(z+1,U|(1ULL<<z),E?busy|E|(1ULL<<z):busy,size+1);
 }
}
int main(){while(cin>>k>>N){
 if(N>63||k<3)return 1;
 for(int z=0;z<=N;z++){
    rank0[z]=rank1[z]=countE[z]=0;
    for(int d=1;d*(k-1)<=z;d++){
     Mask E=0;
     for(int j=1;j<k;j++)E|=1ULL<<(z-j*d);
     edges[z][countE[z]++]=E;
    }
 }
 visit(0,0,0,0);
 for(int n=1;n<=N;n++){
   if(rank0[n]<rank0[n-1]){rank0[n]=rank0[n-1];freeWit[n]=freeWit[n-1];}
   if(rank1[n]<rank1[n-1]){rank1[n]=rank1[n-1];wit[n]=wit[n-1];}
   cout<<k<<" "<<n<<" "<<rank0[n]<<" "<<rank1[n]<<" "<<wit[n]<<" "<<freeWit[n]<<"\n";
 }
 cout.flush();
}}
