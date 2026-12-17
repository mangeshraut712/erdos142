// Independent row-by-row evaluation of the extra negative region.
// The series is integrated by positive-part squares on a half-milliperiod
// mesh. All original profile integrals are separate from this computation.
namespace Partial {

constexpr int K=2000, Start=125, Steps=912;
constexpr i64 free_floor=1420000;
constexpr i64 p[21]={
    207,268,334,404,478,554,632,712,793,865,931,
    990,1042,1087,1125,1156,1183,1205,1224,1240,1248
};
inline i64 profile(int t,int x){
    // Interpolate the low piece with horizontal spacing 100 and use
    // the smaller value of each of the two monotone summands.
    assert(0<=t && t<K && 0<=x && x<K);
    int i=x/100,r=x%100;
    i64 base=p[i]*1000+10*(p[i+1]-p[i])*r;
    return base+70000LL*(K-1-x)*(K-1-t)/(K*K);
}
inline i64 gap(int t,int x,i64 value){
    // Knots with scales 100 and 1000, including the upper edge.
    int i=std::min(19,x/50);
    return value-(p[i]*1000000+20000*(p[i+1]-p[i])*(x-50*i)
                  +700LL*(100-t)*(1000-x));
}
inline i64 step(i64 sum){
    return std::max<i64>(0,(1000*sum)/(1124*K)-1);
}
struct Prefix {
    std::array<i64,K+1> c{};
    i64 integral(int L,int H) const {
        L=std::max(0,L);
        assert(L<=K && H<=2*K);
        if(H<=L)return 0;
        return c[std::min(H,K)]-c[L]+std::max(0,H-K)*free_floor;
    }
};
struct Limits {
    int bottom,top;
    Limits(int i,int j){
        // Require cell entry >=W-1 and exit <=W at *all* corners.
        int scaled=5*K+15*j-i;
        bottom=std::max(0,(scaled+15-10*K+9)/10);
        top=(scaled-1)/10;
    }
    void restrict(int x,int offset){
        // cap (3/2)*(x/K) + offset/10^6
        i64 z=1500000LL*x+i64(K)*offset;
        top=std::min(top,int(std::max<i64>(0,z)/1000000));
    }
};
static std::array<i64,Steps> G;
static std::array<i64,12001> J;

static void setup(){
    std::vector<Prefix> middle(K);
    Prefix basic;
    i64 esum=0;
    // One row at a time in the inner variable, accumulating the eta
    // prefix for all sigma values as each inner primitive becomes known.
    for(int eta=0;eta<K;eta++){
        for(int phi=0;phi<K;phi++)
            basic.c[phi+1]=basic.c[phi]+profile(eta,phi);
        for(int sigma=0;sigma<K;sigma++){
            Limits w(sigma,eta);
            w.restrict(eta,439000);
            w.top=std::min(w.top,3824);
            i64 z=step(basic.integral(w.bottom,w.top));
            auto &c=middle[sigma].c;
            c[eta+1]=c[eta]+z;
            esum+=c[eta+1];
        }
    }
    i64 total=0,small=INT64_MAX,large=0;
    for(int t=Start;t<Steps;t++){
        i64 h=0;
        for(int s=0;s<K;s++){
            if(30*s<43*(t+1)-138*K/10 || (s+1)*1000000LL>1500000LL*t+266000LL*K)continue;
            Limits w(t,s);
            // Shift the upper edge by .0819 * K, before floor.
            w.top=(4181*K+15000*s-1000*(t+1))/10000;
            h+=step(middle[s].integral(w.bottom,w.top));
        }
        G[t]=step(h);
        small=std::min(small,G[t]);
        large=std::max(large,G[t]);
        total+=G[t];
    }
    assert(small>0 && large<600000 && total<300000000);
    std::cout<<"nested_stats "<<esum<<' '<<small<<' '<<large<<' '<<total<<'\n';
    std::cout<<"nested";
    for(i64 v:G)std::cout<<' '<<v;
    std::cout<<'\n';
    for(int j=0;j<=12000;j++){
        i64 a=50*j,sum=0;
        for(int t=0;t<Steps && a>0;t++){
            i64 b=std::max<i64>(0,a-500);
            sum+=G[t]*(a-b)*(a+b);
            a=b;
        }
        J[j]=sum;
    }
}
static i64 addition(i64 w,i64 raw) {
    if(raw>=0)return 0;
    i64 base=500000-100*(w-2001);
    i64 other=std::max<i64>(0,base+3*raw/2);
    // The 1414 slope in Z makes some partial endpoints not multiples
    // of 50. Use the positive-part integral separately at such points.
    auto val=[](i64 x){
        if(x%50==0)return J[x/50];
        i64 sum=0;
        for(i64 p:G) {
            if(x<=0)break;
            i64 t=std::max<i64>(0,x-500);
            sum+=p*(x*x-t*t);
            x=t;
        }
        return sum;
    };
    return (val(base)-val(other))/(6LL*562*1000000);
}

// Integrate the cost of excluding the terminal lifts by summing the
// trapezoidal part and the horizontal part in the cut coordinate.
static i64 charge(i64 w,i64 raw){
    if(raw>=U)return 0;
    i64 x=500000-100*(w-2001);
    i64 low=x+3*std::max<i64>(0,raw)/2, high=x+1500000;
    constexpr i64 a=1125000,c=1912000;
    i64 l=std::clamp(low,a,c), h=std::clamp(high,a,c);
    i64 slope=(h-l)*(h+l-2*a);
    i64 flat=2*std::max<i64>(0,high-std::max(c,low))*(c-a);
    return ceil_ratio(13*(slope+flat),3000000);
}
}
