// Independent row-by-row evaluation of the extra negative region.
// The series is integrated by positive-part squares on a half-milliperiod
// mesh. All original profile integrals are separate from this computation.
namespace Partial {

constexpr int K=2000, A=1500, B=1375, Steps=934;
constexpr i64 free_floor=1425000;
constexpr i64 p[21]={
    209,270,336,406,480,556,634,714,795,867,933,
    992,1044,1089,1127,1158,1185,1207,1226,1242,1250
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
    return std::max<i64>(0,(1000*sum)/(1122*K)-1);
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
    std::vector<Prefix> basic(K),middle(A);
    for(int r=0;r<K;r++){
        auto &c=basic[r].c;
        for(int i=0;i<K;i++)c[i+1]=c[i]+profile(r,i);
    }
    i64 csum=0,esum=0;
    // Recompute a single phi prefix for each eta and immediately fold it
    // into all sigma rows. No eta-by-phi matrix is stored.
    for(int eta=0;eta<K;eta++){
        Prefix local{};
        const Prefix* src=&basic[eta];
        if(eta<A){
            for(int phi=0;phi<K;phi++){
                i64 q;
                if(phi<B){
                    Limits w(eta,phi);
                    q=step(basic[phi].integral(w.bottom,w.top-K/2));
                } else q=profile(eta,phi);
                local.c[phi+1]=local.c[phi]+q;
                csum+=local.c[phi+1];
            }
            src=&local;
        }
        for(int s=0;s<A;s++){
            Limits w(s,eta);
            w.restrict(eta,eta<A?-39500:439000);
            i64 z=step(src->integral(w.bottom,w.top));
            auto &c=middle[s].c;
            c[eta+1]=c[eta]+z;
            esum+=c[eta+1];
        }
    }
    i64 total=0,small=INT64_MAX,large=0;
    for(int t=0;t<Steps;t++){
        i64 h=0;
        for(int s=0;s<K;s++){
            if(30*s<43*(t+1)-138*K/10 || (s+1)*1000000LL>1500000LL*t+249500LL*K)continue;
            Limits w(t,s);
            w.restrict(s,s<A?-44750:372500);
            h+=step((s<A?middle[s]:basic[s]).integral(w.bottom,w.top));
        }
        G[t]=step(h);
        small=std::min(small,G[t]);
        large=std::max(large,G[t]);
        total+=G[t];
    }
    assert(small>0 && large<300000 && total<60000000);
    std::cout<<"nested_stats "<<csum<<' '<<esum<<' '<<small<<' '<<large<<' '<<total<<'\n';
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
    return (val(base)-val(other))/(6LL*561*1000000);
}
}
