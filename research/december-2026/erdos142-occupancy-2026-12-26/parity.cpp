#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using word=unsigned long long;
word bit(int a){return word(1)<<a;}
int pop(word a){return __builtin_popcountll(a);}
int edges(word m,int k,bool mixed=false){
 int c=0;
 for(int d=1;d*(k-1)<40;d+=mixed?2:1){
   word a=m;
   for(int j=1;j<k;j++)a&=m>>(d*j);
   c+=pop(a);
 }
 return c;
}
int main(){
 long long pairs=0,tests=0;
 for(int k=3;k<=7;k++){
   for(int l=2;l<=14;l++){
     int n=(l+1)/2;
     int f[5]={0,0,0,0,0},g[5]={0,0,0,0,0};
     for(word X=0;X<bit(l);X++){
       int e=edges(X,k);
       for(int w=1;w<=4;w++){
         f[w]=max(f[w],w*pop(X)-e);
         if(X<bit(n))g[w]=max(g[w],w*pop(X)-e);
       }
     }
     vector<word> expand(bit(n),0);
     for(word X=0;X<bit(n);X++)
       for(int i=0;i<n;i++)if(X&bit(i))expand[X]|=bit(2*i);
     int opt[5]={};
     for(word A=0;A<bit(n);A++)for(word C=0;C<bit(n);C++){
       pairs++;
       for(int h=1;h<=11;h+=2){
         word X=expand[A]|(expand[C]<<h);
         word Y=X&(bit(l)-1);
         int m=edges(X,k,true),mc=edges(Y,k,true);
         assert(edges(X,k)==edges(A,k)+edges(C,k)+m);
         assert(pop(X)-pop(Y)<=h/2+1);
         int actual=0;
         for(int x=0;x<2*n+h;x++)if(X&bit(x)){
           for(int y=x+1;y<2*n+h;y+=2)if(X&bit(y)){
             int a[7]={};
             bool good=true;
             for(int j=0;j<k;j++){
               int t=x+(y-x)*j;
               if(t>=2*n+h||!(X&bit(t))){good=false;break;}
               a[j]=(t-(t%2)*h)/2;
               if(j>=2)assert(a[j]+a[j-2]-2*a[j-1]==(t%2?-h:h));
             }
             actual+=good;
           }
         }
         assert(actual==m);
         for(int w=1;w<=4;w++){
           int def=2*g[w]-(w*pop(A)-edges(A,k))-(w*pop(C)-edges(C,k));
           int D=2*g[w]-f[w];
           assert(0<=D&&D<=g[w]);
           assert(D<=def+w*(h/2+1)+mc);
           if(h==1&&X==Y)opt[w]=max(opt[w],2*g[w]-def-m);
           tests++;
         }
       }
     }
     for(int w=1;w<=4;w++)assert(opt[w]==f[w]);
   }
 }
 cout<<"AZ.1 pairs "<<pairs<<" height-price comparisons "<<tests<<" all passed\n";
}
