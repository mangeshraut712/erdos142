// Independent checks for profile_obstruction and profile_lift. All arithmetic exact.
// The trace uses integer Gram characteristic coefficients, not field elimination.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <tuple>
#include <vector>

using I=std::int64_t;
using Four=std::array<int,4>;
using Matrix=std::array<Four,4>;
using Row=std::array<int,12>;
using Pattern=std::array<Row,4>;
using Edge=std::array<I,3>;
std::map<std::pair<int,int>,int> frequencies;

int rank_gram(const Pattern &R) {
    Matrix gram{},power{};
    for(int i=0;i<4;++i) for(int j=0;j<4;++j)
        for(int h=0;h<12;++h) gram[i][j]+=R[i][h]*R[j][h];
    power=gram;
    I e[5]={1,0,0,0,0},s[5]={0,0,0,0,0};
    int r=0;
    for(int k=1;k<=4;++k) {
        for(int i=0;i<4;++i) s[k]+=power[i][i];
        for(int a=1;a<=k;++a) e[k]+=(a%2?1:-1)*e[k-a]*s[a];
        assert(e[k]>=0 && e[k]%k==0);
        e[k]/=k;
        if(e[k]) r=k;
        Matrix next{};
        for(int i=0;i<4;++i) for(int j=0;j<4;++j)
            for(int a=0;a<4;++a) next[i][j]+=power[i][a]*gram[a][j];
        power=next;
    }
    return r;
}

// Add whole incidences in reverse order around the cycle.
void patterns(const Four &sites, int step, int w, Pattern &R) {
    if(step<0){
        int r=rank_gram(R);
        ++frequencies[{r,w}];
        assert((w==12 && r==4) || (r>0 && w-2*r<=3));
        return;
    }
    const int left=sites[step],right=sites[(step+1)%4];
    R[step][left]=1;
    R[step][right]=-1;
    for(int u=0;u<=w;++u) if(u!=left && u!=right) {
        R[step][u]=1;
        int w1=std::max(w,u+1);
        for(int v=0;v<=w1;++v) if(v!=left && v!=right && v!=u) {
            R[step][v]=-1;
            patterns(sites,step-1,std::max(w1,v+1),R);
            R[step][v]=0;
        }
        R[step][u]=0;
    }
    R[step].fill(0);
}

struct Atom {
    int x,y,a,b;
    I code;
};

int norm(int x,int y,int p){return (x*x+y*y)%p;}
int mid(int x,int y,int p){return ((x+y)*((p+1)/2))%p;}
int aff(int u,int tag,int p){return (u*(1+tag%(p-1))+tag*tag+5*tag+3)%p;}
int lift(int a,int p,int mask,int b){return (2*a)%p+((mask>>b)&1)*p;}

void check_lift(int p,int q,int Q) {
    constexpr int P=23;
    const std::array<int,6> rad={5,4*p,4*p,4*p,4*q,4*Q};
    I max=2*P;
    for(int t:rad) max*=t;
    std::vector<I> A;
    auto insert=[&](int k,int type,int x,int y,int z,int a,int b) {
        I ix=k;int col=0;
        for(int c:{type,x,y,z,a,b}){
            assert(0<=c && 2*c<rad[col]);
            ix=ix*rad[col++]+c;
        }
        assert(ix>=0 && ix<max);
        A.push_back(ix+1);
        return ix+1;
    };
    const std::array<int,3> F={0,1,3};
    std::map<int,std::vector<Atom>> low;
    std::set<Four> high;
    std::set<std::array<int,3>> small;
    for(int x=0;x<p;++x) for(int y=0;y<p;++y) for(int t:{0,1}) {
        int tag=x*p+y;
        int a=aff(t,tag,q),h=aff(t,tag+5,q);
        small.insert({x,y,h});
        for(int f:F){
            for(int k:{0,6,14,20}){
                int b=k==14 ? aff(f,3,Q) : f;
                I val=insert(k,k==14?2:0,2*x,2*y,2*norm(x,y,p),2*a,2*b);
                low[k].push_back({x,y,a,b,val});
            }
            int w=aff(f,tag*q+h+1,Q);
            high.insert({x,y,h,w});
            for(int mask=0;mask<32;++mask){
                int u=lift(x,p,mask,0),v=lift(y,p,mask,1);
                int z=lift(norm(x,y,p)+1,p,mask,2),r=lift(h,q,mask,3);
                if(mask<16) insert(10,0,u,v,z,r,2*f);
                insert(10,1,u,v,z,r,lift(w,Q,mask,4));
            }
        }
    }
    std::sort(A.begin(),A.end());
    assert(A.size()==static_cast<std::size_t>((4+48)*p*p*2*3));
    assert(std::adjacent_find(A.begin(),A.end())==A.end());
    std::set<Edge> formula,integer;
    int classes[2]={};
    for(int k:{0,6}) for(auto u:low[k]) for(auto v:low[20-k]){
        int x=mid(u.x,v.x,p),y=mid(u.y,v.y,p),h=mid(u.a,v.a,q);
        if(norm(u.x-v.x,u.y-v.y,p)!=4%p || !small.count({x,y,h})) continue;
        if(k==0 ? (u.b!=v.b) : !high.count({x,y,h,mid(u.b,v.b,Q)})) continue;
        assert((u.code+v.code)%2==0);
        ++classes[k!=0];
        formula.insert({u.code,(u.code+v.code)/2,v.code});
    }
    // Scan all integer midpoints by merging the two sorted sides.
    for(std::size_t h=1;h+1<A.size();++h) {
        std::size_t i=0,k=A.size()-1;
        while(i<h && k>h) {
            I t=A[i]+A[k]-2*A[h];
            if(t<0) ++i;
            else if(t>0) --k;
            else {integer.insert({A[i],A[h],A[k]});++i;--k;}
        }
    }
    assert(formula==integer && classes[0]>0 && classes[1]>0);
    std::cout<<"    ["<<p<<","<<q<<","<<Q<<","<<A.size()<<","<<classes[0]<<","<<classes[1]<<"]";
}

int main(){
    for(auto sites:std::array<Four,4>{{{0,1,0,1},{0,1,0,2},{0,1,2,1},{0,1,2,3}}}) {
        Pattern R{};
        patterns(sites,3,1+*std::max_element(sites.begin(),sites.end()),R);
    }
    std::cout<<"{\n  \"rank_frequencies\": {\n";
    int total=0;
    for(auto &f:frequencies) {
        if(total) std::cout<<",\n";
        total+=f.second;
        std::cout<<"    \"rank_"<<f.first.first<<"_sites_"<<f.first.second<<"\": "<<f.second;
    }
    std::cout<<"\n  },\n  \"identification_patterns\": "<<total<<",\n  \"lifts_p_q_Q_sites_within_cross\": [\n";
    check_lift(3,11,13);std::cout<<",\n";
    check_lift(7,13,17);std::cout<<",\n";
    check_lift(11,17,23);
    std::cout<<"\n  ]\n}\n";
}
