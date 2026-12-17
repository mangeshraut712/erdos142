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
static i64 rate;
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
#include <fstream>
static i64 credit(const Map& x){
    static i64 t[51][1001]{};
    static bool ready=false;
    if(!ready){
        std::ifstream f("replay/clip_weights.bin",std::ios::binary);
        f.read(reinterpret_cast<char*>(t),sizeof(t));
        assert(f);
        ready=true;
    }
    wide mass=0;
    for(int j=0;j<=50;j++)for(int i=0;i<=1000;i++)mass+=wide(t[j][i])*x[index(j,i)];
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
        i64 raw=(cut==0?510000+1500*r-1000*j:cut==1?564000+1414*r:676000+1169*r);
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

// Integrate the negative strip by its trapezoidal sections. With z
// as vertical height and divisor 1.5, the total has an affine density.
// Measure z in 1e-6 and use the two endpoint heights. For a segment
// [l,h] the mean z^2 equals (l^2+l*h+h^2)/3.
#include "rim_integral.hpp"
static i64 negative(i64 w,i64 raw) {
    if(raw>=0)return 0;
    i64 height=167000-100*(w-1001);
    assert(height>0 && raw%2==0);
    i64 left=std::max<i64>(0,height+raw+raw/2);
    wide b=height,l=left;
    wide span=b-l;
    wide mass=span*(wide(60)*965700*(b+l)+18*(b*b+b*l+l*l));
    return pos(mass,wide(12000)*1500*563*20);
}

// Compare the ideal untrimmed exchange by the exact value of its
// affine integrand at the interval midpoint.
static i64 exchange(i64 j,i64 w,i64 M){
    if(w>1000)return 0;
    i64 h=1490000-1500*w+1000*j;
    if(h>=114000)return 0;
    i64 lo=772000+h,hi=U-std::max<i64>(0,h);
    i64 bound=1249000000-215*(2*U-lo-hi);
    assert(662000<=lo && lo<hi && hi<=U);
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
    assert(small>0 && large<=2*S && dv<=13*S/100 && dw<=17*S/10);
    std::cout<<name<<' '<<small<<' '<<large<<' '<<total<<' '<<dw<<' '<<dv<<'\n';
}

static i64 low_credit(int w,i64 bottom){
    if(bottom>=0)return 0;
    assert(w>=0 && w<=394 && bottom%2==0);
    i64 value=negative(w+2001,bottom)+Partial::addition(w+2001,bottom);
    return 2*value;
}

#include "rim_loss.hpp"
#include <fstream>
int main(int argc,char** argv){
    assert(argc>=2);
    rate=std::atoi(argv[1]);
    const i64 initial=argc>2?std::atoll(argv[2]):1003000000;
    const bool exploration=argc>3;
    for(auto& a:nodes)std::cin>>a.r>>a.gap;
    for(auto& g:panels){
        int len;std::cin>>g.p>>len;
        assert(len>=1 && len<=9);
        g.rows.resize(len);
        for(auto& l:g.rows)std::cin>>l.a>>l.b>>l.c;
    }
    i64 low,high,boost;
    std::cin>>low>>high>>boost;
    assert(std::cin && low>0 && high>0  && boost>0);
    if(argc<0) weights();
    Partial::setup();
    CellCharge loss;
    Map bonus(201*width),x(bonus.size(),initial),z=x,nextX=x,nextZ=x;
    i64 sx=0,sz=0,tx=0,tz=0,cx=0,cz=0;
    Map zbonus(bonus.size()),base_x(bonus.size()),base_z(bonus.size());
    for(int j=-100;j<=100;j++)for(int w=1001;w<width;w++){
        int k=index(j,w);
        i64 r=w-2001;
        i64 a=510000+1500*r-1000*j,b=564000+1414*r;
        i64 p=Partial::addition(w,a),q=Partial::addition(w,b);
        base_x[k]=negative(w,a)+p;
        base_z[k]=negative(w,b)+q;
        sx+=base_x[k]; tx+=p;
        if(!j){sz+=base_z[k];tz+=q;}
    }
    i64 total=0,corners=0,zsum=0;
    for(int j=-100;j<=100;j++)for(int w=0;w<=1000;w++) {
        int k=index(j,w);
        i64 bottom=1500*w-490000-1000*j;
        bonus[k]=low_credit(w,bottom);
        if(std::abs(bottom)<=2500) {bonus[k]-=460000; ++corners;}
        total+=bonus[k];
    }
    for(int t=1;t<=308;t++)zsum+=std::min(1169,2*(t+492))*(1000*low_credit(t,1414*t-436000)/563);
    assert(zsum/(128000*1169)>=boost);
    wide joint=0;
    for(int j=1;j<=308;j++){
        i64 lo=std::max(-218000,1414*j-435998);
        i64 b=(low_credit(j,lo)-low_credit(j,-2))/2-3;
        assert(b>0);
        joint+=wide(b)*std::min(1169,2*(j+323));
    }
    i64 single=pos(joint,wide(128)*1169*563);
    assert(single>=88045);
    std::cout<<"single_floor "<<single<<'\n';
    std::cout<<"corner_count "<<corners<<"\nsigned_sum "<<total<<"\nzstrip_floor "<<zsum/(128000*1169)<<'\n';

    std::cout<<"nested_x_sum "<<tx<<"\nnested_z_row "<<tz<<'\n';
    std::cout<<"gross_x_sum "<<sx<<"\ngross_z_row "<<sz<<'\n';
    i64 R=initial;
    for(int step=0;step<=40;step++){
        Prim X(x),Z(z);
        cx=0;cz=0;
        loss.assign(z);
        for(int j=-100;j<=100;j++)for(int w=1001;w<width;w++){
            int k=index(j,w);
            i64 r=w-2001;
            i64 c=loss.charge(r,510000+1500*r-1000*j);
            i64 d=loss.charge(r,564000+1414*r);
            cx+=c; if(!j)cz+=d;
            bonus[k]=base_x[k]-c;
            zbonus[k]=base_z[k]-d;
        }
        i64 M=R*U/rate;
        assert(M>0 && M<=4*S);
        i64 add=credit(x);
        i64 out=Z.scalar(M)+add-low-high+boost+7*88045;
        i64 mx=INT64_MAX,mz=INT64_MAX,cost=0;
        for(int j=-100;j<=100;j++)for(int w=0;w<width;w++){
            int k=index(j,w);
            i64 bill=exchange(j,w,M);
            cost+=bill;
            i64 t=X.ordinary(j,w,M,0)+bonus[k]-bill;
            i64 u=X.ordinary(j,w,M,1)+zbonus[k];
            mx=std::min(mx,t*U-4*rate*x[k]);
            mz=std::min(mz,u*U-4*rate*z[k]);
            assert(t>2400 && u>2400);
            nextX[k]=(t-2400)*U/(4*rate);
            nextZ[k]=(u-2400)*U/(4*rate);
        }
        if(step<40){
            x.swap(nextX); z.swap(nextZ);
            R=(out-400)*U/rate;
        } else {
            std::cout<<"cost_x_sum "<<cx<<"\ncost_z_row "<<cz<<'\n';
            loss.report();
            assert(0<R && R<=2*S && M<=2*S);
            std::cout<<"R "<<R<<"\nM "<<M<<"\nextra_margin_term "<<add
                     <<"\nnode_margins "<<mx/(4*U)<<' '<<mz/(4*U)<<' '<<(out*U-R*rate)/U<<'\n';
            std::cout<<"exchange_sum "<<cost<<'\n';
            i64 qcap=Z.scalar(M)-Z.scalar(M,true);
            i64 qmax=0;
            for(int j=-100;j<=100;j++)for(int w=0;w<=676;w++)qmax=std::max(qmax,z[index(j,w)]);

            assert(add+boost+3*88045<=1200000);
            std::cout<<"qcap "<<qcap<<"\nqmax "<<qmax<<'\n';
            report(x,M,"X"); report(z,M,"Z");
            auto minimum=[&](int l,int h,int p,int q,auto f){
                i64 ret=INT64_MAX;
                for(i64 j=l;j<=h;j++)for(i64 w=p;w<=q;w++)ret=std::min(ret,f(j,w,x[index(j,w)]));
                return ret;
            };
            auto gap=minimum(9,37,0,85,[](i64 j,i64 w,i64 value){
                return 124*(290000000-700000*j+1560000*w)/100-value;
            });
            auto rect=minimum(-12,0,443,610,[](i64,i64 w,i64 value){
                return value-1017000000-900000*(w-500);
            });
            auto tail=minimum(85,100,660,1000,[](i64,i64 w,i64 value){
                return value-1249000000-430000*(w-1000);
            });
            auto low_end=-minimum(85,100,1000,1000,[](i64,i64,i64 a){return -a;});
            auto at_zero=minimum(-100,100,0,0,[](i64,i64,i64 a){return a;});
            auto crossing=minimum(-41,-26,0,0,[](i64,i64,i64 a){return a;});
            assert(crossing>=300000000);
            std::cout<<"crossing_zero "<<crossing<<'\n';
            assert(low_end<=1270000000 && at_zero>=200000000 && M>=1400000000);
            std::cout<<"maximum_low_end "<<low_end<<"\nminimum_zero "<<at_zero<<"\ntail_gap "<<tail<<'\n';
            auto poly=minimum(40,60,120,450,[](i64 j,i64 w,i64 value){
                i64 a=10*j;
                return 116*(278692*U+1404124000*w-75628000*a+396183*w*w-50737*a*w+1743*a*a)/100-1000*value;
            });
            std::cout<<"gate_gap "<<gap<<"\nnegative_gap "<<rect
                     <<"\nquadratic_gap "<<poly
                     <<'\n';
            auto nested_gap=minimum(0,100,0,1000,Partial::gap);
            if(exploration){
                std::ofstream stream("replay/rim.bin",std::ios::binary);
                stream.write(reinterpret_cast<char*>(x.data()),x.size()*8);
                stream.write(reinterpret_cast<char*>(z.data()),z.size()*8);
            } else {
                assert(nested_gap>0 && R*S>=1000*Partial::free_floor*(1000*rate+1));
                assert(gap>0 && rect>0 && tail>0 && poly>U);
            }
            std::cout<<"nested_gap "<<nested_gap<<'\n';
        }
    }
}
