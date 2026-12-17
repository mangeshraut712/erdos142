// Secondary implementation of the final integer comparison in the clipped
// terminal cut with a restricted free set. Inputs are the 49 rows, the g knots, and independently
// checked scalar charges and bonuses. The crossing of the lower panel graph
// with v+2-2p computes the highest admissible CE (10a) cell directly.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>

using i64 = std::int64_t;
using wide = __int128_t;
constexpr i64 U = 1000000;
constexpr i64 S = 1000000000;
constexpr i64 rate = 561390;
constexpr int n = 1000, width = 3002;
constexpr i64 m = 10000;
using Map = std::vector<i64>;

static i64 pos(wide x, wide d) {
    assert(x>=0 && d>0 && x/d<INT64_MAX);
    return static_cast<i64>(x/d);
}
static i64 ceil_ratio(i64 x, i64 d) {
    assert(d>0);
    return x/d + (x%d>0);
}

struct Node { i64 r, gap; };
struct Plane { i64 a,b,c; };
struct Band {
    i64 p;
    std::vector<Plane> rows;
    i64 panel(i64 r,i64 i) const {
        i64 best=std::max<i64>(0,1414000*i-436000*m);
        for(auto row:rows){
            i64 raw=row.a*m+row.b*r+row.c*i;
            raw+=std::min<i64>(row.b,0)+std::min<i64>(row.c,0);
            best=std::max(best,raw);
        }
        return best/m-1;
    }
};
std::array<Node,12> nodes;
std::array<Band,8> panels;

// Exact one-sided widths W, with r having denominator d.
static std::pair<i64,i64> chosen(i64 r,i64 d) {
    i64 l=1,h=1;
    for(auto a:nodes) {
        i64 num=a.r*d-r*1000+2*r*a.gap,den=a.r*d+r*1000;
        if(num*h<l*den) { l=num; h=den; }
    }
    return {l,h};
}

struct Moments {
    i64 c=0,a=0,b=0,ab=0;
    void record(i64 i,i64 j,i64 qty) {
        i64 x=2*(i%100)+1,y=2*(j%10)+1;
        c+=qty;
        a+=qty*x;
        b+=qty*y;
        ab+=qty*x*y;
    }
    wide weighted(i64 ll,i64 hl,i64 lh,i64 hh) const {
        return wide(4000)*ll*c+wide(20)*(hl-ll)*a+wide(200)*(lh-ll)*b
             +wide(ll+hh-hl-lh)*ab;
    }
};
static Moments moment[50][570];
static int index(int r,int w){ return (r+100)*width+w; }
static i64 credit(const Map& x){
    wide mass=0;
    for(int i=0;i<50;i++)for(int j=0;j<570;j++) {
        int k=index(i,j);
        mass+=moment[i][j].weighted(x[k],x[k+width],x[k+1],x[k+width+1]);
    }
    return pos(mass*U,wide(4000)*64*m*m*m*rate);
}

static void weights() {
    std::array<i64,5000> aq;
    for(int r=0;r<m/2;r++){
        auto [l,h]=chosen(r,m);
        aq[r]=ceil_ratio((1169*(r+1LL)-324*m)*h+1000*m*l,1000*h);
    }
    i64 nc=0,ne=0,slack=INT64_MAX;
    for(i64 i=0;i<m/2;i++){
        std::array<i64,5701> diff{};
        const i64 top=564000+ceil_ratio(1414000*(i+1),m);
        const i64 lo=std::max<i64>(0,ceil_ratio(top-U+2,100));
        for(i64 r=0;r<m/2 && 1169*(r+1)<=1000*i+324*m;r++){
            i64 best=0,prior=-1,last=-1,base=-1;
            for(const auto& p:panels) {
                const i64 l=p.panel(r,i),res=l+2*p.p-top-2;
                if(p.p==0)base=l;
                else {
                    assert(res>last);
                    slack=std::min(slack,res-last);
                    if(last<0 && res>=0)best=std::max(best,(prior*res-l*last)/(res-last));
                }
                if(res>=0)best=std::max(best,l);
                prior=l;
                last=res;
            }
            auto record=[&](i64 hi,i64 count) {
                if(hi<=lo)return i64(0);
                assert(hi<5700);
                diff[lo]+=count;
                diff[hi]-=count;
                return hi-lo;
            };
            nc+=record(best/100,1);
            if(i>=aq[r])ne+=record(base/100,2);
        }
        i64 count=0;
        for(int j=0;j<5700;j++){
            count+=diff[j];
            assert(count>=0 && count<=3*m/2);
            if(count)moment[i/100][j/10].record(i,j,count);
        }
        assert(count==0);
    }
    assert(slack>0);
    std::cout<<"extra_cell_count "<<nc<<"\nextension_cells "<<ne
             <<'\n';
}

struct Prim {
    const Map& grid;
    Map pref;
    explicit Prim(const Map& y):grid(y),pref(y.size()){
        for(int r=-100;r<=100;r++)for(int w=1;w<width;w++){
            int k=index(r,w);
            pref[k]=pref[k-1]+(w==1001?0:grid[k-1]+grid[k]);
        }
    }
    // The two terms approximate nothing. All arithmetic is exact to the
    // final floor. pref[k] is 2000 times the primitive at the left corner.
    i64 integral(i64 r,i64 x) const {
        assert(-1000<=r && r<=1000 && 0<=x && x<=3*U);
        int j=(r+1000)/10-100;
        int h=r-10*j;
        i64 i=x/1000+(x>=U),z=x%1000;
        auto at=[&](int p)->wide {
            int k=index(p,i);
            wide val=wide(pref[k])*U;
            if(z>0)val+=wide(z)*((2000-z)*grid[k]+z*grid[k+1]);
            return val;
        };
        wide val=(10-h)*at(j);
        if(h)val+=h*at(j+1);
        return pos(val,wide(2000)*10*U);
    }
    i64 segment(i64 r,i64 lo,i64 hi) const {
        assert(lo<=hi);
        return integral(r,hi)-integral(r,lo)-1;
    }
    i64 ordinary(i64 j,i64 w,i64 M,int cut,i64 g=0) const {
        i64 r=(w<=1000?w:w-2001);
        i64 raw=(cut==0?500000+1500*r-1000*j:cut==1?564000+1414*r:676000+1169*r);
        if(w>1000)return segment(r,std::max<i64>(0,raw),3*U);
        i64 lo=std::clamp<i64>(raw-U,0,U),hi=std::min(raw,U);
        return 2*(segment(r,lo+g,hi)+M*lo/U);
    }
    i64 scalar(i64 M,bool restricted=false) const {
        // Combine the four one-sided trapezoids in the same denominator.
        auto edge=[](int i)->i64 {
            assert(500<=i && i<=1000);
            if(i>=645)return 0;
            for(int j=1;j<12;j++){
                auto a=nodes[j-1],b=nodes[j];
                if(i<b.r)return ceil_ratio(n*(a.gap*(b.r-i)+b.gap*(i-a.r)),b.r-a.r);
            }
            std::abort();
        };
        auto trap=[](auto f,int left,int right){
            i64 sum=f(left)+f(right);
            for(int j=left+1;j<right;j++)sum+=2*f(j);
            return sum;
        };
        i64 out=trap([&](i64 w){return ordinary(0,w,M,2);},0,500);
        out+=trap([&](i64 w){return ordinary(0,w,M,2,edge(w));},500,1000);
        out+=trap([&](i64 w){return ordinary(0,w,M,2);},1001,3001);
        if(!restricted)out+=trap([&](i64 w){
            auto [l,h]=chosen(w,n);
            i64 d=1169*w-324000;
            return segment(w,std::max<i64>(d,0),std::min<i64>(U,d+l*U/h));
        },0,500);
        return out/(32*n);
    }
};

static i64 strip(i64 w,i64 h){
    assert(h>=22000 && h<240000);
    i64 x=391970000-1100*h-100000*w;
    i64 y=x-216000000+800*h;
    auto G=[&](wide t){
        wide a=284000000+35*h;
        return pos(t*t*(wide(600)*S*a+t*(wide(264)*S+55*t)),wide(1200)*S*S*U);
    };
    return pos(wide(G(x)-G(y)-1)*(h-20)*U,wide(8)*rate*(784000000-700*h));
}

// Integrate the negative strip by its trapezoidal sections. With z
// as vertical height and divisor 1.5, the total has an affine density.
// Measure z in 1e-6 and use the two endpoint heights. For a segment
// [l,h] the mean z^2 equals (l^2+l*h+h^2)/3.
#include "plane_integral.hpp"
static i64 negative(i64 w,i64 raw) {
    if(raw>=0)return 0;
    i64 height=144000-100*(w-1001);
    assert(height>0 && raw%2==0);
    i64 left=std::max<i64>(0,height+raw+raw/2);
    wide b=height,l=left;
    wide span=b-l;
    wide mass=span*(wide(60)*963200*(b+l)+19*(b*b+b*l+l*l));
    return pos(mass,wide(12000)*1500*562*20);
}

// Compare the ideal untrimmed exchange by the exact value of its
// affine integrand at the interval midpoint.
static i64 exchange(i64 j,i64 w,i64 M){
    if(w>1000)return 0;
    i64 h=1500000-1500*w+1000*j;
    if(h>=88000)return 0;
    i64 lo=824000+h,hi=U-std::max<i64>(0,h);
    i64 bound=1256000000-212*(2*U-lo-hi);
    assert(724000<=lo && lo<hi && hi<=U);
    return ceil_ratio((hi-lo)*(M-bound),U);
}

static void report(const Map& x, i64 M, const char* name){
    i64 total=0,small=INT64_MAX,large=0,dw=0,dv=0;
    for(int j=-100;j<=100;j++){
        int s=index(j,0);
        assert(x[s+1000]<=x[s+1001] && x[s+1000]<=M && M<=x[s]+x[s+1000]);
        for(int w=0;w<width;w++){
            int k=s+w;
            total+=x[k];
            large=std::max(large,x[k]);small=std::min(small,x[k]);
            if(j>-100)dv=std::max(dv,std::abs(x[k]-x[k-width])*100);
            if(w>0 && w!=1001)dw=std::max(dw,std::abs(x[k]-x[k-1])*1000);
        }
    }
    assert(small>0 && large<=2*S && dv<=12*S/100 && dw<=17*S/10);
    std::cout<<name<<' '<<small<<' '<<large<<' '<<total<<' '<<dw<<' '<<dv<<'\n';
}

// Independent lower integral for the fourth-coordinate supplement.
// For each plane take a minimum over eight corners, then bisect.
i64 fourth_cost() {
    constexpr i64 m=200, q=1000/m;
    constexpr std::array<std::array<i64,5>,2> planes = {{
        {-19340,573763,647914,-2182716,467300},
        {334950,566590,-564680,-7687500,460000}
    }};
    wide sum=0;
    i64 count=0, top=0;
    for(i64 i=0;i<500;i+=q) for(i64 j=0;j<500;j+=q) {
        if(1000*j<1169*(i+q)-324000)continue;
        for(i64 k=0;k<250;k+=q) {
            if(1000*k<1414*(j+q)-436000)continue;
            i64 z=0;
            for(auto [a,b,c,d,g]:planes) {
                i64 lo=2*S, ve=0;
                for(i64 r:{i,i+q})for(i64 t:{j,j+q})for(i64 s:{k,k+q}) {
                    lo=std::min(lo,1000*a+b*r+c*t+d*s);
                    ve=std::max(ve,500000+1500*s-100*t);
                }
                assert(ve+4<2*g);
                if(lo<=0) continue;
                i64 p=lo/n;
                assert(p<2*g);
                i64 L=0,R=U;
                while(L+1<R) {
                    i64 c=(L+R)/2;
                    if (p*(2*g-ve+c-4)>=2*g*(c+2)) L=c;
                    else R=c;
                }
                z=std::max(z,L);
            }
            assert(z<=500000);
            if(z==0)continue;
            top=std::max(z,top);
            ++count;
            // Trapezoid, affine at each upper s corner.
            const i64 base=27600000-8100*(k+q);
            sum+=wide(z)*(base+base+146*z)/2;
        }
    }
    assert(count==131215 && top==421072 && sum==wide(372753777786585298LL));
    const i64 mu=1000*rate+1;
    const i64 floor=pos(sum*10000000000000LL,wide(256)*m*m*m*mu*mu);
    assert(floor>=5750);
    return floor;
}

int main(){
    for(auto& a:nodes)std::cin>>a.r>>a.gap;
    for(auto& g:panels){
        int len;std::cin>>g.p>>len;
        assert(len>=1 && len<=9);
        g.rows.resize(len);
        for(auto& l:g.rows)std::cin>>l.a>>l.b>>l.c;
    }
    i64 low,high,hat,deep;
    std::cin>>low>>high>>hat>>deep;
    assert(std::cin && low>0 && high>0 && hat>0 && deep>0);
    weights();
    Partial::setup();
    Map bonus(201*width),x(bonus.size(),1003000000),z=x,nextX=x,nextZ=x;
    i64 sx=0,sz=0,tx=0,tz=0,cx=0,cz=0;
    Map zbonus(bonus.size());
    for(int j=-100;j<=100;j++)for(int w=1001;w<width;w++){
        int k=index(j,w);
        i64 r=w-2001;
        i64 a=500000+1500*r-1000*j,b=564000+1414*r;
        i64 p=Partial::addition(w,a),q=Partial::addition(w,b);
        i64 c=Partial::charge(w,a),d=Partial::charge(w,b);
        cx+=c; if(!j)cz+=d;
        bonus[k]=negative(w,a)+p-c;
        zbonus[k]=negative(w,b)+q-d;
        sx+=bonus[k]; tx+=p;
        if(!j){sz+=zbonus[k];tz+=q;}
    }
    {
        auto strip1=[](int i){return strip(i,1436000-1414*i)-40;};
        i64 chord=0;
        for(int i=880;i<1000;i++){
            assert(strip1(i)>0 && strip1(i+1)>0);
            chord+=(i+493)*(strip1(i)+strip1(i+1));
        }
        assert(pos(wide(chord)*S,wide(32000)*1169*(1000*rate+1))>=hat);
        std::cout<<"chord_floor "<<pos(wide(chord)*S,wide(32000)*1169*(1000*rate+1))<<'\n';
    }
    std::cout<<"cost_x_sum "<<cx<<"\ncost_z_row "<<cz<<'\n';
    std::cout<<"nested_x_sum "<<tx<<"\nnested_z_row "<<tz<<'\n';
    std::cout<<"negative_x_sum "<<sx<<"\nnegative_z_row "<<sz<<"\nfourth_floor "<<fourth_cost()<<'\n';
    i64 R=1003000000;
    for(int step=0;step<=40;step++){
        Prim X(x),Z(z);
        i64 M=R*U/rate;
        assert(M>0 && M<=4*S);
        i64 add=credit(x);
        i64 out=Z.scalar(M)+add-low-high+hat+deep;
        i64 mx=INT64_MAX,mz=INT64_MAX,cost=0;
        for(int j=-100;j<=100;j++)for(int w=0;w<width;w++){
            int k=index(j,w);
            i64 bill=exchange(j,w,M);
            cost+=bill;
            i64 t=X.ordinary(j,w,M,0)+bonus[k]-bill;
            i64 u=X.ordinary(j,w,M,1)+zbonus[k];
            mx=std::min(mx,t*U-4*rate*x[k]);
            mz=std::min(mz,u*U-4*rate*z[k]);
            assert(t>1800 && u>1800);
            nextX[k]=(t-1800)*U/(4*rate);
            nextZ[k]=(u-1800)*U/(4*rate);
        }
        if(step<40){
            x.swap(nextX); z.swap(nextZ);
            R=(out-320)*U/rate;
        } else {
            assert(0<R && R<=2*S && M<=2*S);
            std::cout<<"R "<<R<<"\nM "<<M<<"\nextra_margin_term "<<add
                     <<"\nnode_margins "<<mx/(4*U)<<' '<<mz/(4*U)<<' '<<(out*U-R*rate)/U<<'\n';
            std::cout<<"exchange_sum "<<cost<<'\n';
            i64 qcap=Z.scalar(M)-Z.scalar(M,true);
            i64 qmax=0;
            for(int j=-100;j<=100;j++)for(int w=0;w<=676;w++)qmax=std::max(qmax,z[index(j,w)]);
            assert(qcap<=8550000 && qmax<=1300000000 && *std::max_element(z.begin(),z.end())<=1429000000);
            assert(add+deep+hat<=610000);
            std::cout<<"qcap "<<qcap<<"\nqmax "<<qmax<<'\n';
            report(x,M,"X"); report(z,M,"Z");
            auto minimum=[&](int l,int h,int p,int q,auto f){
                i64 ret=INT64_MAX;
                for(i64 j=l;j<=h;j++)for(i64 w=p;w<=q;w++)ret=std::min(ret,f(j,w,x[index(j,w)]));
                return ret;
            };
            auto gap=minimum(9,37,0,85,[](i64 j,i64 w,i64 value){
                return 41*(290000000-700000*j+1560000*w)/40-value;
            });
            auto rect=minimum(-10,0,456,600,[](i64,i64 w,i64 value){
                return value-1005000000-950000*(w-500);
            });
            auto tail=minimum(87,100,720,1000,[](i64,i64 w,i64 value){
                return value-1256000000-424000*(w-1000);
            });
            auto low_end=-minimum(87,100,1000,1000,[](i64,i64,i64 a){return -a;});
            auto at_zero=minimum(-100,100,0,0,[](i64,i64,i64 a){return a;});
            auto crossing=minimum(-40,-26,0,0,[](i64,i64,i64 a){return a;});
            assert(crossing>=300000000);
            std::cout<<"crossing_zero "<<crossing<<'\n';
            assert(low_end<=1270000000 && at_zero>=200000000 && M>=1400000000);
            std::cout<<"maximum_low_end "<<low_end<<"\nminimum_zero "<<at_zero<<"\ntail_gap "<<tail<<'\n';
            auto fourth=minimum(0,25,0,500,[](i64 j,i64 w,i64 value){
                return value-276000000+810000*j-1460000*w;
            });
            auto poly=minimum(40,60,120,450,[](i64 j,i64 w,i64 value){
                i64 a=10*j;
                return 203*(278692*U+1404124000*w-75628000*a+396183*w*w-50737*a*w+1743*a*a)/200-1000*value;
            });
            auto cut0=minimum(-27,0,0,330,[](i64 j,i64 w,i64 value){
                return value-284000000+700000*j-1320000*w-550*w*w;
            });
            assert(gap>0 && rect>0 && tail>0 && fourth>0 && poly>U && cut0>=0);
            std::cout<<"gate_gap "<<gap<<"\nnegative_gap "<<rect
                     <<"\nfourth_profile_gap "<<fourth<<"\nquadratic_gap "<<poly
                     <<"\ncut0_gap "<<cut0<<'\n';
            auto nested_gap=minimum(0,100,0,1000,Partial::gap);
            assert(nested_gap>0 && R*S>=1000*Partial::free_floor*(1000*rate+1));
            std::cout<<"nested_gap "<<nested_gap<<'\n';
        }
    }
}
