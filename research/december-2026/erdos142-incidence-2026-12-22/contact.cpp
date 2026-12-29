#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
int main(int argc, char **argv){
 for(int n=4;n<=atoi(argv[1]);n++)for(int k=3;k<=min(n,7);k++){
   vector<vector<int>> links(n);
   for(int a=0;a<n;a++) for(int d=1;a+(k-1)*d<n;d++){
     int f=0;for(int j=1;j<k;j++)f|=1<<(a+j*d);
     links[a].push_back(f);
   }
   int N=1<<n,r=0;
   vector<unsigned char> rank(N); vector<unsigned short> e(N);
   vector<int> minE(n+1,1000),maxR(n+1,-1),count(n+1),arg(n+1);
   minE[0]=0;
   for(int b=1;b<N;b++){
    int x=__builtin_ctz(b);
    int c=e[b&(b-1)];
    for(auto f:links[x])c+=((b&f)==f);
    e[b]=c;
    int m=__builtin_popcount(b),a=m;
    if(c){
     a=0;for(int y=b;y;y&=y-1)a=max(a,(int)rank[b^(y&-y)]);
    }
    r=max(r,a);rank[b]=a;
    if(c<minE[m]){minE[m]=c;maxR[m]=a;arg[m]=b;count[m]=1;}
    else if(c==minE[m]){maxR[m]=max(maxR[m],a);count[m]++;}
   }
   int h=r+1;
   for(int j=r+1;j<=n;j++)if(minE[j]*(h-r)<=minE[h]*(j-r))h=j;
   if(maxR[h]<r){
    printf("n=%d k=%d r=%d m=%d e=%d best_internal=%d opts=%d first=%d min_by_size:",n,k,r,h,minE[h],maxR[h],count[h],arg[h]);
    for(int j=0;j<=n;j++)printf(" %d",minE[j]);printf("\n");fflush(stdout);
   }
 }
}
