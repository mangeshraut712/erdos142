#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
using word=uint64_t;
word bit(int a){return word(1)<<a;}
int pop(word x){return __builtin_popcountll(x);}
int n,r[56],best,maxima,least,most,zero;
word witness;
long long visited;
int rankIndependent[33]={},symIndependent[33]={};
long long many[33]={};
void independent(word X,int size,int cutoff){
 int num=pop(X);
 many[size]++;
 rankIndependent[size]=max(rankIndependent[size],num);
 bool good=true;
 for(int i=0;i<size;i++)if(((X>>i)^(X>>(size-1-i)))&1){good=false;break;}
 if(good)symIndependent[size]=max(symIndependent[size],num);
 if(size==cutoff)return;
 independent(X,size+1,cutoff);
 bool allowed=true;
 for(int d=1;2*d<=size;d++)if((X&bit(size-d))&&(X&bit(size-2*d))){allowed=false;break;}
 if(allowed)independent(X|bit(size),size+1,cutoff);
}
int coverDirect(word X){
 int best=pop(X);
 for(word E=X;E;E=(E-1)&X){
   if(pop(X)-pop(E)>=best)continue;
   word Z=0;
   for(int i=0;i<n;i++)if(E&bit(i)) Z|=bit(2*i)|bit(2*n-1-2*i);
   bool ok=true;
   for(int d=1;d<n;d++)if(Z&(Z>>d)&(Z>>(2*d))){ok=false;break;}
   if(ok)best=pop(X)-pop(E);
 }
 return best;
}
int cover(word X,int cost,int lim){
 if(cost>=lim)return lim;
 for(int y=0;y<n;y++)if(X&bit(y)){
    int s=2*n-1-2*y;
    for(int x=max(0,s-n+1);x<s-x;x++)if((X&bit(x))&&(X&bit(s-x))){
      word F=bit(x)|bit(s-x)|bit(y);
      while(F){
        word u=F&(-F);F^=u;
        lim=cover(X^u,cost+1,lim);
      }
      return lim;
    }
 }
 return cost;
}
void freeMasks(word X,int j){
 visited++;
 int m=pop(X);
 if(m>=best/2||m==r[n]){
    int c=cover(X,0,n+1);
    if(2*(m-c)>best){best=2*(m-c);witness=X;}
    if(m==r[n]){
       assert(c==coverDirect(X));maxima++;
       least=min(least,c);most=max(most,c);
       zero+=c==0;
    }
 }
 for(int z=j;z<n;z++){
   bool ok=true;
   for(int d=1;2*d<=z;d++)if((X&bit(z-d))&&(X&bit(z-2*d))){ok=false;break;}
   if(ok)freeMasks(X|bit(z),z+1);
 }
}
int main(){
 int k,l,m,e;word x;
 while(cin>>k>>l>>m>>e>>x)if(!e){assert(k==3&&l<=55); r[l]=max(r[l],m);}
 independent(0,0,32);
 for(int i=1;i<=32;i++)assert(rankIndependent[i]==r[i]);
 cout<<"n halfRank rank2n symmetricRank deficit maxima minCover maxCover zeroCover masks hostMask\n";
 for(n=1;n<=27;n++){
    best=maxima=most=zero=0;least=n;visited=0;witness=0;
    freeMasks(0,0);
    assert(visited==many[n]);if(n<=16)assert(best==symIndependent[2*n]); assert(maxima>0&&best<=r[2*n]&&best<=2*r[n]);
    assert(2*(r[n]-least)<=best);
    cout<<n<<" "<<r[n]<<" "<<r[2*n]<<" "<<best<<" "<<r[2*n]-best<<" "<<maxima<<" "<<least<<" "<<most<<" "<<zero<<" "<<visited<<" "<<witness<<endl;
 }
}
