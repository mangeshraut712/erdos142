// Recheck the two positive ordinary credits directly from the final X graph.
// Units for s and p are millionths. Only integer comparisons, no solver.
#include <cstdint>
#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
#include <fstream>
using I=std::int64_t;
using W=__int128_t;
struct Form { I b,x,y; };
struct Page { I p; std::vector<Form> a; };
static I X[201][3002];
int main(){
    std::ifstream file("replay/profile.txt");
    for(auto &r:X) for(auto &x:r) {file>>x;assert(file&&0<x&&x<2000000000);}
    I knots[12][2];
    for(auto &r:knots) std::cin>>r[0]>>r[1];
    std::vector<Page> table(8);
    for(Page& q:table){
        int n; std::cin>>q.p>>n;assert(0<n&&n<12);
        q.a.resize(n); for(auto& z:q.a)std::cin>>z.b>>z.x>>z.y;
    }
    assert(std::cin&&table.front().p==0&&table.back().p==500000);
    constexpr I m=10000;
    W mass1=0,mass2=0;
    I n1=0,n2=0,rect=0;
    // For each r cell, lower bound on a for Q+ and ordinary eligibility.
    I lower[m/2];
    for(I r=0;r<m/2;r++){
        I req=5001;
        for(auto& k:knots){
            // require 1000*a >= 1169*(r+1)-324*m + 1000*m*B(r/m)
            I d=k[0]*m+1000*r, u=d-2*r*(1000-k[1]);
            I num=(1169*(r+1)-324*m)*d+1000*m*u;
            assert(num>0);
            req=std::min(req,(num+1000*d-1)/(1000*d));
        }
        lower[r]=req;
    }
    I minslope=10000000;
    for(I a=0;a<m/2;a++){
        // 4000 times exact midpoint values. Prefixes across sigma,
        // no cumulative sums across r or across coarse cells.
        I pref[5701]={};
        I i=100+a/100, u=2*(a%100)+1;
        for(I h=0;h<5700;h++){
            I j=h/10,v=2*(h%10)+1;
            auto av=[&](I k){return (200-u)*X[i][k]+u*X[i+1][k];};
            pref[h+1]=pref[h]+(20-v)*av(j)+v*av(j+1);
        }
        I ceiling=564000+(1414000*(a+1)+m-1)/m;
        I bot=std::max<I>(0,(ceiling-1000000+2+99)/100);
        for(I r=0;r<m/2;r++){
            if(1000*a<1169*(r+1)-324*m)break;
            rect++;
            // At upper cell edge s the knot requirement is
            // min( l(p), 2p - ceiling - 2 + 2s ) >= s.
            // Maximise l(p) where l(p)+2p >= ceiling+2.
            I oldp=0,oldl=0,top=0,base=0;
            for(auto& q:table){
                I z=std::max<I>(0,1414000*a-436000*m);
                for(auto& f:q.a){
                    z=std::max(z,f.b*m + f.x*(r+(f.x<0)) + f.y*(a+(f.y<0)));
                }
                I l=z/m-1;
                if(q.p==0) base=l;
                if(l+2*q.p>=ceiling+2)top=std::max(top,l);
                if(q.p>0){
                    I dp=q.p-oldp,dl=l-oldl;
                    minslope=std::min(minslope,2*dp+dl);
                    I diff=ceiling+2-2*oldp-oldl;
                    if(0<diff && diff<2*dp+dl){
                        // s = ceiling+2-2*p at the boundary
                        I pnum=oldp*(2*dp+dl)+dp*diff;
                        top=std::max(top,ceiling+2-(2*pnum+2*dp+dl-1)/(2*dp+dl));
                    }
                }
                oldp=q.p;oldl=l;
            }
            I t=std::max(bot,top/100),b=std::max(bot,base/100);
            assert(t<5700&&b<5700);
            mass1+=pref[t]-pref[bot]; n1+=t-bot;
            if(a>=lower[r]){mass2+=2*(pref[b]-pref[bot]); n2+=b-bot;}
        }
    }
    assert(minslope>0);
    std::cout<<"rectangles "<<rect<<"\nminimum_rise "<<minslope<<"\nQprime "<<n1<<"\nQplus "<<n2<<"\n";
    for(I mu:{562123000,562123040}){
        I credit=I((mass1+mass2)*1000000000/(W(4000)*64*m*m*m*mu));
        std::cout<<"credit "<<mu<<" "<<credit<<"\n";
        assert(credit>=663670);
    }
    assert(n1==39530464547LL&&n2==1746591941);
}
