#include<array>
#include<set>
#include<vector>
#include<cassert>
#include<iostream>
#include<algorithm>
#include<numeric>
using namespace std;
int main(){
  set<int> A,B;
  for(int x=0;x<251;x++){
    int z=x;
    while(z && z%3!=2)z/=3;
    if(!z && x<243){A.insert(x);B.insert(76*x%251);}
  }
  for(int side:{0,1}){
    assert(A.size()==32 && B.size()==32);
    int special=side?1:36;
    assert(A.count(special));
    for(int a:A)for(int b:A)if(a!=b)assert(!A.count((2*b+251-a)%251));
    for(int shift=0;shift<251;shift++){
      for(int omit:{-1,special}){
        array<int,251> id;
        iota(id.begin(),id.end(),0);
        bool loop=false;
        set<int> carry;
        for(int u:A)if(u!=omit){
          int deg=0;
          for(int v:A)if(v!=omit){
            int y=(u+v-shift+251)*126%251;
            if(!B.count(y))continue;
            int t=u+v-2*y-shift;
            assert(t%251==0);
            carry.insert((t/251+5)%5);
            deg++;loop|=(u==v);
            int old=id[u],to=id[v];
            for(int &n:id)if(n==old)n=to;
          }
          if(omit<0)assert(deg>=2);
        }
        if(omit<0)assert(carry.size()>=2);
        set<int> comps;
        for(int a:A)if(a!=omit)comps.insert(id[a]);
        assert(comps.size()==1 && loop);
      }
    }
    swap(A,B);
  }
  cout<<"Independent modular certificate passed both sides and 251 shifts each\n";
}
