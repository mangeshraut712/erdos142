// Integer certificate for a sampled doubling in every [s,4s/3].
// Build with c++ -O3 -std=c++17 generate.cpp -o generate. Run ./generate > weights.txt
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
using I=int64_t;
constexpr int B=360, N=11, Q=B*B;
constexpr int E[]={540,546,552,558,564,570,576,582,588,594,600,720};
using Row=array<I,B>;
using Matrix=array<array<Row,N>,N>;
I up(I a,I b){return (a+b-1)/b;}
Matrix step(const Matrix& G) {
    Row star{};
    for(auto& X:G)for(auto& g:X)for(int i=0;i<B;i++)star[i]=max(star[i],g[i]);
    auto W=[&](I lo,I hi,I denominator) {
        assert(0<=lo && lo<hi);
        I result=0;
        for(I j=lo/denominator;j<up(hi,denominator);j++)
            result=max(result,star[j%B]);
        return result;
    };
    Matrix T{};
    for(int b=0;b<N;b++)for(int f=0;f<N;f++){
        const Row& g=G[b][f];
        // c=C/Q, d=D/Q. Arguments of W below include the factor B.
        I C=E[b]*E[f], D=E[b+1]*E[f+1];
        Row A{},P{};
        for(int i=0;i<3*B/4;i++)A[i]=W(C*i,D*(i+1),Q);
        I cost=0;
        for(int a=0;a<N;a++)for(int h=E[a];h<E[a+1];h++){
            Row U=g;
            int l=h/2;
            for(int i=l+1;i<B;i++){
                I paircost=up(max(g[(2*l)%B],g[(2*l+1)%B]),2)
                     +max(g[i-l-1],g[i-l]);
                P[i]=max(P[i],paircost);
                U[i]=min(U[i],P[i]);
            }
            if(D*(h+1)<=4*B*Q){
                I x=W(C*(h-B),D*(h+1-B),Q);
                I y=W(4*B*Q-D*(h+1),4*B*Q-C*h,2*Q);
                cost=max(cost,x+2*y);
                for(int i=0;i<3*B/4;i++)
                    U[i]=min(U[i],up(B*(B*A[i]+(i+1)*cost),C));
            }
            for(int i=0;i<B;i++){
                I v=0;
                const I first=I{i}*h/B;
                const I end=up((I{i}+1)*(h+1),B);
                for(I j=first;j<end;j++)v=max(v,U[j%B]);
                T[a][b][i]=max(T[a][b][i],up(B*v+(i+1)*U[2*B-1-h],h));
            }
        }
    }
    return T;
}
int main(){
    Matrix G{};
    for(auto& X:G)for(auto& g:X)g.fill(1000000);
    for(int r=0;r<25;r++)G=step(G);
    Matrix T=step(G);
    I sum=0,mn=1000000000,mx=0,gap=1000000000;
    for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int i=0;i<B;i++){
        I v=G[a][b][i];
        sum+=v;mn=min(mn,v);mx=max(mx,v);
        gap=min(gap,1991*v-2000*T[a][b][i]);
    }
    cerr<<"entries="<<N*N*B<<" sum="<<sum<<" min="<<mn<<" max="<<mx<<" margin="<<gap<<endl;
    if(mn <= 0 || gap <= 0) return 1;
    for(const auto& group : G) for(const auto& row : group) {
        for(int i=0;i<B;i++) cout << (i?" ":"") << row[i];
        cout << "\n";
    }
}
