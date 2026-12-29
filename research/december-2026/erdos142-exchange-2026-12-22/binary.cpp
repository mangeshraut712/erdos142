// Verify every binary cut, up to complements. Independent recounts
// of both ordinary triple totals versus Gray-code cut updates.
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <cstdint>
using U=unsigned long long;
using Z=__int128_t;
int n,m,e;
U A,B,p,q;
int count(U a){
 int c=0;
 for(int t=1;2*t<n;t++)c+=__builtin_popcountll(a&(a>>t)&(a>>(2*t)));
 return c;
}
U total,powered,checks,pairs;
int main(){
 int last=0;
 while(scanf("%d%d%d%llu%llu%llu%llu",&n,&m,&e,&A,&B,&p,&q)==7){
    assert(3<=n&&n<=54&&A<B&&(B>>n)==0&&count(A)==e&&count(B)==e);
    assert(__builtin_popcountll(A)==m&&__builtin_popcountll(B)==m);
    int ix[55],ord[55],s[55],w[55][55]={},d=0;
    for(int i=0;i<n;i++){
       U bit=1ULL<<i;
       if((A^B)&bit){
          ord[d]=i;s[d]=(A&bit)?1:-1;ix[i]=d++;
       }else ix[i]=-1;
    }
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
        int a=ix[i],b=ix[j];
        if(a<0||b<0)continue;
        for(int k:{2*i-j,2*j-i,(i+j)%2?-1:(i+j)/2}){
           if(k<0||k>=n)continue;
           int val=int((A>>k)&1)+int((B>>k)&1);
           w[a][b]-=s[a]*s[b]*val;
        }
        w[b][a]=w[a][b];
    }
    int sg[55],delta[55]={},minimum[55];
    for(int i=0;i<d;i++){
       sg[i]=1;minimum[i]=99999999;
       for(int j=0;j<d;j++)delta[i]+=w[i][j];
    }
    int t=0,cost=0;
    U z=0,end=1ULL<<(d-1);
    for(U r=0;r<end;r++){
       if(r){
          int i=__builtin_ctzll(r);z^=1ULL<<ord[i];
          t+=s[i]*sg[i];cost+=delta[i];
          for(int j=0;j<d;j++)delta[j]-=2*w[i][j]*sg[i]*sg[j];
          delta[i]=-delta[i];sg[i]=-sg[i];
       }
       int u=t<0?-t:t;
       int x=count(A^z),y=count(B^z);
       assert(cost==2*(x+y-2*e)&&cost>=0);
       minimum[u]=std::min(minimum[u],cost);
       if(p&&u*p<=2*e*q)checks++;
    }

    if(p){
        powered+=end;
        for(int u=0;u<=d/2;u++)if(u*p<=2*e*q){
           assert(minimum[u]!=99999999);
           assert(Z(e)*q*q*minimum[u]>=Z(p)*p*u*u);
        }
    }
    if(last!=n){last=n;fprintf(stderr,"start %d after %llu\n",n,total);}
    total+=end;pairs++;
 }
 printf("pairs %llu binary %llu power %llu quadratic %llu\n",pairs,total,powered,checks);
}
