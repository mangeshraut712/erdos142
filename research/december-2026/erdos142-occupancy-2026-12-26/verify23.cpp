// Independent enumeration and direct occupancy checks, C++17.
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using U = uint32_t;
int main() {
    constexpr int n=23;
    U target=0;
    for(int x:{0,5,15,20})target|=U(7)<<x;
    int R[n+1]={},best=0,wins=0,contacts=0,minv=100;
    int minE[n+1]; std::fill(minE,minE+n+1,1000);
    long long steps=0;
    for(U X=0;X<(U(1)<<n);++X){
        int m=__builtin_popcount(X),e=0;
        for(int d=1;d<=11;++d){
            int a=__builtin_popcount(X&(X>>d)&(X>>(2*d)));
            if(X==target)assert(a==(d==1?4:0));
            e+=a;
            ++steps;
        }
        if(!e){
            int l=X?32-__builtin_clz(X):0;
            R[l]=std::max(R[l],m);
        }
        minE[m]=std::min(minE[m],e);
        if(X==target)assert(m==12&&e==4);
        if(4*m-e>best){best=4*m-e;wins=0;}
        if(4*m-e==best)wins++;
        if(X!=target)continue;
        for(int x=0;x<n;++x)if(!(X&(U(1)<<x))){
            int d=0;
            for(int step=1;step<=11;++step)
                for(int pos=0;pos<3;++pos){
                    int a=x-pos*step;
                    if(a<0 || a+2*step>=n)continue;
                    U T=(U(1)<<a)|(U(1)<<(a+step))|(U(1)<<(a+2*step));
                    if((X&T)==(T^(U(1)<<x)))++d;
                }
            minv=std::min(minv,d);contacts+=d;
        }
    }
    assert(best==44 && minv>=4);
    for(int l=1;l<=n;++l)R[l]=std::max(R[l],R[l-1]);
    assert(R[n]==9);
    auto pow5=[](int64_t x){return x*x*x*x*x;};
    std::cout<<"ranks";
    for(int l=1;l<=n;++l){
        std::cout<<" "<<R[l];
        if(l<n)assert(pow5(n*R[l])*l>pow5(l*R[n])*n);
    }
    std::cout<<"\nminima";for(int e:minE)std::cout<<" "<<e;
    std::cout<<"\n";
    for(int q=2;q<=n;++q){
        int total=0;
        for(int i=0;i<q;++i){
            int c=0,l=0;
            for(int x=i;x<n;x+=q){
                c+=(target>>x)&1;
                l++;
            }
            assert(c<=R[l]);
            total+=R[l];
        }
        assert(total>=12);
    }
    std::cout<<"subsets "<<(U(1)<<n)<<" step counts "<<steps
             <<" price-four winners "<<wins<<" minimum exterior degree "<<minv
             <<" total exterior degree "<<contacts<<"\n";
}
