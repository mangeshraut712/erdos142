// Integer certificate generator. Send stdout to a private temporary file.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using I=int64_t;
using Value=int32_t;
using Vec=vector<Value>;
using Rows=vector<Vec>;
constexpr int B=479,A=702,N=32;
vector<int> E;
constexpr I Q=I(B)*B;
inline I up(I n,I d){return (n+d-1)/d;}
inline void check(bool ok){if(!ok) throw runtime_error("failed");}
struct Range{
  int start,span;
};
vector<Range> entries;
void prep(){
    entries.resize((2*B-A)*B);
    for(int h=A;h<2*B;h++)for(int i=0;i<B;i++){
        int lo=(i*h)/B, hi=up((i+1)*(h+1),B);
        entries[(h-A)*B+i]={lo%B,hi-lo};
        check(hi-lo<=4);
    }
}
Value starmax(const Vec &star,I lo,I hi,I den){
    check(hi>lo&&lo>=0);
    int u=lo/den, v=up(hi,den);
    return *max_element(star.begin()+u,star.begin()+v);
}

Rows advance_rows(const Rows &G) {
    Vec star(5*B+5,0);
    for(const auto &g:G)for(int i=0;i<B;i++)star[i]=max(star[i],g[i]);
    for(int i=B;i<(int)star.size();i++)star[i]=star[i%B];
    Rows answers(N*N,Vec(B,0));
    for(int y=0;y<N;y++)for(int z=0;z<N;z++) {
        const Vec& g=G[y*N+z];
        I c=I(E[y])*E[z], d=I(E[y+1])*E[z+1];
        Vec low(B), P(B,0),U(B+4);
        if(d*(A+1)<=4*B*Q)for(int i=0;i<B;i++)
            low[i]=starmax(star,c*i,d*(i+1),Q);
        I extra=0;
        for(int e=0;e<N;e++){
            Vec &a=answers[e*N+y];
            for(int h=E[e];h<E[e+1];h++){
                int l=h/2;
                copy(g.begin(),g.end(),U.begin());
                // Using a good point p just below half the preceding length
                I hpair=up(g[h-B],2), X=0,Y=0;
                bool fits=d*(h+1)<=4*B*Q;
                if(fits){
                    I L=c*(h-B),R=d*(h+1-B);
                    L=max(L,B*Q);
                    X=starmax(star,L,R,Q);
                    Y=starmax(star,4*B*Q-d*(h+1),4*B*Q-c*h,2*Q);
                    extra=max(extra,X+2*Y);
                    hpair=min(hpair,up(B*((h+1)*X+2*(h+1-B)*Y),2*c));
                    for(int i=0;i<B;i++)
                        U[i]=min<I>(U[i],up(B*(I(B)*low[i]+(i+1)*extra),c));
                }
                for(int i=l+1;i<B;i++){
                    I now=hpair+max(g[i-l-1],g[i-l]);
                    if(fits) now=min(now,up(B*(I(B)*max(low[i-l-1],low[i-l])+(i+1)*X+(2*i+2-B)*Y),c));
                    P[i]=max<I>(P[i],now);
                    U[i]=min(U[i],P[i]);
                }
                for(int i=0;i<4;i++)U[B+i]=U[i];
                I w=U[2*B-1-h];
                const auto row=entries.data()+(h-A)*B;
                for(int i=0;i<B;i++){
                    int j=row[i].start, k=row[i].span;
                    I v=max(max(U[j],U[j+k-1]),max(U[j+k/2],U[j+(k-1)/2]));
                    a[i]=max<I>(a[i],up(B*v+(i+1)*w,h));
                }
            }
        }
    }
    return answers;
}

int main() {
    for(int j=0;j<N;j++)E.push_back(A+5*j);
    E.push_back(2*B);
    prep();
    Rows G(N*N, Vec(B,1000000));
    for(int step=0;step<33;step++){
        G=advance_rows(G);
        for(const auto &g:G)for(Value t:g)check(t>=1 && t<=10000000);
    }
    const auto next=advance_rows(G);
    I minimum=10000000,maximum=0,sum=0,margin=1000000000;
    for(int j=0;j<N*N;j++){
        for(int i=0;i<B;i++){
            I w=G[j][i];
            sum+=w;
            minimum=min(minimum,w);
            maximum=max(maximum,w);
            margin=min(margin,99*w-100*next[j][i]);
            cout<<(i?" ":"")<<w;
        }
        cout<<"\n";
    }
    cerr<<N*N*B<<" weights, sum "<<sum<<", min "<<minimum<<", max "<<maximum<<", margin "<<margin<<"\n";
    check(N*N*B==490496 && sum==286540840617LL);
    check(minimum==22680 && maximum==1113615 && margin==697);
}
