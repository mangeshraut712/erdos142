// Independent exact C++17 replay of the torus family certificate.
// Build with -O3 -fsanitize=undefined -fno-sanitize-recover=all.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

namespace {
using I = std::int64_t;
using Wide = __int128;
constexpr I N = 1000, J = 100, D = N/J, U = N*N, B = 1000000000;
constexpr I rate = 560684, steps = 40, rows = 2*J+1, cols = 3*N+2;
using Grid = std::vector<I>;

void require(bool ok) {
    if (!ok) throw std::runtime_error("family certificate check failed");
}

I quotient(Wide numerator, Wide denominator) {
    require(numerator >= 0 && denominator > 0);
    const Wide result = numerator / denominator;
    require(result <= std::numeric_limits<I>::max());
    return I(result);
}

// The state index runs from -J to J. The two rows of values on either
// side of w=1 have separate endpoint columns. Keep exact numerators for
// every primitive until after interpolating between consecutive states.
class Primitive {
    const Grid& values;
    Grid sums;

    Wide area(I state, I x) const {
        const I j = state + J;
        const I full = x/N, z = x%N;
        const Wide total = Wide(U)*sums[j*(3*N+1)+full];
        if (!z) return total;
        const I k = j*cols + full + (full >= N ? 1 : 0);
        return total + Wide(z)*((2*N-z)*values[k] + z*values[k+1]);
    }
public:
    explicit Primitive(const Grid& table, bool positive=true) : values(table), sums(rows*(3*N+1)) {
        require(I(values.size()) == rows*cols);
        for (I j = 0; j < rows; ++j) {
            I sum = 0;
            for (I c = 0; c < 3*N; ++c) {
                const I k = j*cols + c + (c >= N ? 1 : 0);
                require(I(positive) <= values[k] && values[k] <= 4*B);
                require(I(positive) <= values[k+1] && values[k+1] <= 4*B);
                sum += values[k] + values[k+1];
                sums[j*(3*N+1) + c+1] = sum;
            }
        }
    }

    I operator()(I r, I x) const {
        require(-N <= r && r <= N && 0 <= x && x <= 3*U);
        const I state = (r+N)/D - J;
        const I f = r - D*state;
        const Wide left = area(state,x);
        if (!f) return quotient(left,2*N*U);
        return quotient((D-f)*left + f*area(state+1,x),2*N*U*D);
    }
};

Grid transform(const Primitive& F, I M, I intercept, I slope, I tilt) {
    Grid result;
    result.reserve(rows*cols);
    for (I v = -J; v <= J; ++v) {
        const I start = intercept*N + tilt*D*v;
        for (I r = 0; r <= N; ++r) {
            const I line = start + slope*r;
            const I x0 = std::clamp(line-U,I(0),U);
            const I x1 = std::min(line,U);
            const I value = F(r,x1) - F(r,x0) - 1 + quotient(Wide(M)*x0,U);
            result.push_back(2*value);
        }
        for (I r = -N; r <= N; ++r) {
            const I bottom = std::max(I(0),start + slope*r);
            result.push_back(F(r,3*U) - F(r,bottom) - 1);
        }
    }
    return result;
}

struct Arc { I y,z; };
constexpr std::array<Arc,12> profile={{{500,159},{505,151},{520,130},{535,111},
    {540,105},{555,88},{565,77},{580,61},{600,41},{620,22},{640,4},{645,0}}};
I strip(I r) {
    require(r>=500);
    for(std::size_t i=1;i<profile.size();++i) {
        const auto [u,a]=profile[i-1];
        const auto [v,b]=profile[i];
        if(r>=v) continue;
        const I top=(v-r)*a+(r-u)*b;
        return quotient(Wide(N)*top+v-u-1,v-u);
    }
    return 0;
}

I extra_width(I r) {
    require(0 <= r && r <= 500);
    const auto bound = [r](I y, I z) {
        return quotient(Wide(U)*(y-r) + Wide(2*N)*z*r,y+r);
    };
    I best=U; for(auto [y,z]:profile) best=std::min(best,bound(y,z)); return best;
}

template<class Function>
I endpoints(I first, I last, Function value) {
    I sum = 0;
    for (I i = first; i < last; ++i) sum += value(i) + value(i+1);
    return sum;
}

I final_mass(const Primitive& F, I M) {
    const auto line = [](I r) { return 676*N+1169*r; };
    const auto low = [&](I r, I removed) {
        const I u = line(r), base = std::max(u-U,I(0));
        require(base+removed <= std::min(u,U));
        return F(r,std::min(u,U)) - F(r,base+removed) - 1
               + quotient(Wide(base)*M,U);
    };
    // Use both one-sided heights at 500. The strip starts on the right.
    const I lower = endpoints(0,500,[&](I r) { return low(r,0); })
                  + endpoints(500,N,[&](I r) { return low(r,strip(r)); });
    const I higher = endpoints(-N,N,[&](I r) {
        return F(r,3*U) - F(r,std::max(line(r),I(0))) - 1;
    });
    const I added = endpoints(0,500,[&](I r) {
        const I a = line(r) - U;
        const I width = extra_width(r);
        const I top = std::min(U,a+width), bottom = std::max(a,I(0));
        require(width > 0 && top > 0 && top >= bottom);
        return F(r,top) - F(r,bottom) - 1;
    });
    return quotient(2*lower + higher + added,32*N);
}

// Test interpolation of affine forms by eliminating the parameter from two
// linear inequalities. Each slice of the second region can be searched by
// bisection. We accumulate multiplicities after mapping to profile cells.
struct Region {
    static constexpr I n=10000, stride=n/N, height=n/J;
    I size=0;
    Grid count;
    I extension=0;
    struct Line { I a,b,c; };
    struct Panel { I g; std::vector<Line> forms; };
    // Kept separately from the Python witness.
    const std::array<Panel,8> olddata={{
        {0,{{563995,0,-1997298},{-316741,73397,1102075},{397083,602221,-1048937},{226836,392274,-335564},{166481,370778,-161750}}},
        {209000,{{-316741,73397,1102075},{354995,0,-1041884},{241311,410173,-395954},{166481,370778,-161750},{226836,392274,-335564}}},
        {269000,{{-316741,73397,1102075},{294995,0,-826259},{189902,379176,-229143},{166481,370778,-161750}}},
        {304000,{{-214994,136013,835965},{259995,0,-717155},{157715,369028,-142469},{158578,365915,-141081}}},
        {340000,{{127005,349941,-61962},{223995,0,-606923},{127824,346988,-60646}}},
        {380000,{{93652,325958,28727},{183995,0,-484443},{92884,328732,27491}}},
        {440000,{{42395,294414,162786},{123995,0,-300722},{41701,296919,161669}}},
        {500000,{{-306415,79751,1075069},{63995,0,-117002},{-9482,265107,295847},{-8862,262870,296844}}}
    }};
    const std::array<Panel,8> data={{
        {0,{{165660,249985,-81744},{179444,344828,-161750},{242688,308189,-286681},{250193,332747,-316342},{300400,398951,-522780},{412862,545266,-999863},{414694,538657,-994557},{563988,0,-1840822}}},
        {209000,{{165660,249985,-81744},{179444,344828,-161750},{241311,410173,-395954},{242688,308189,-286681},{244829,397455,-386189},{250193,332747,-316342},{259518,344460,-353504},{266934,317700,-386189},{354988,0,-885649}}},
        {269000,{{165660,249985,-81744},{179444,344828,-161750},{189902,379176,-229143},{200365,341404,-207539},{213354,283887,-207539},{214463,290536,-213473},{294988,0,-670025}}},
        {304000,{{157715,369028,-142469},{166436,337539,-128444},{183587,261591,-128444},{185132,270081,-136313},{259988,0,-560920}}},
        {340000,{{127005,349941,-61962},{135275,320080,-48663},{153594,245242,-51887},{154555,250517,-56777},{223988,0,-450688}}},
        {380000,{{92884,328732,27491},{100651,300681,39984},{119796,231605,31926},{121262,226318,28120},{183988,0,-328206}}},
        {440000,{{41701,296919,161669},{48716,271583,172953},{66008,209192,165675},{74682,177898,135663},{123988,0,-144486}}},
        {500000,{{-9482,265107,295847},{-3219,242485,305922},{12220,186780,299424},{25874,137515,251075},{63988,0,35795}}}
    }};
    static I floor_ratio(I x) {
        return x/n-(x%n<0);
    }
    Region() : count((J/2+1)*(N+1)) {
        static_assert(n%N==0 && U%n==0);
        Grid spectrum(n+1);
        for (I t=0;t<n/2;++t) {
            std::fill(spectrum.begin(),spectrum.end(),0);
            for (I r=0;r<n/2;++r) {
                if (1000*(n+t)<676*n+1169*(r+1)) continue;
                const I top=-floor_ratio(-1000*(564*n+1414*(t+1)));
                const I lo=std::max(I(0),(top+2-U+U/n-1)/(U/n));
                std::array<I,8> values;
                for (I k=0;k<I(data.size());++k) {
                    I low=std::max<I>(0,1414000*t-436000*n);
                    for (const auto& l:data[k].forms) {
                        const auto [a,b,c]=l;
                        const I start=a*n+b*r+c*t;
                        low=std::max(low,std::min({start,start+b,start+c,start+b+c}));
                    }
                    values[k]=floor_ratio(low);
                    if (k>0)
                        require(values[k-1]-values[k]<2*(data[k].g-data[k-1].g));
                }
                const I end=(values[0]-1)/(U/n);
                if (end>lo) {
                    const auto above=[&](I y,I z) {
                        const I mn=y*n-r*N+2*r*z;
                        const I den=y*n+r*N;
                        return (N*(t+n)-676*n-1169*(r+1))*den>=N*n*mn;
                    };
                    if (std::any_of(profile.begin(),profile.end(),[&](Arc p){return above(p.y,p.z);})) {
                        require(end<n);
                        spectrum[lo]+=2;
                        spectrum[end]-=2;
                        extension+=end-lo;
                    }
                }
                const auto accepts=[&](I rightEdge) {
                    const I s=rightEdge*(U/n), p=top+2-s;
                    for (I k=0; k+1<I(data.size());++k) {
                        const I left=2*data[k].g, right=2*data[k+1].g;
                        if (right<p) continue;
                        const I a=values[k]-s-1, b=values[k+1]-s-1;
                        if (b>=0) return true;
                        const I at=std::max(left,p);
                        if (Wide(a)*(right-at)+Wide(b)*(at-left)>=0) return true;
                    }
                    return false;
                };
                if (!accepts(lo+1)) continue;
                I good=lo+1, bad=n;
                require(!accepts(bad));
                while (bad-good>1) {
                    const I mid=(good+bad)/2;
                    if (accepts(mid)) good=mid;
                    else bad=mid;
                }
                ++spectrum[lo];
                --spectrum[good];
                size+=good-lo;
            }
            I now=0;
            for (I i=0;i<n;++i) {
                now+=spectrum[i];
                require(now>=0);
                const I at=(t/height)*(N+1)+(i/stride);
                const I a=2*(t%height)+1, b=2*(i%stride)+1;
                count[at]+=(2*height-a)*(2*stride-b)*now;
                count[at+1]+=(2*height-a)*b*now;
                count[at+N+1]+=a*(2*stride-b)*now;
                count[at+N+2]+=a*b*now;
            }
            require(now+spectrum[n]==0);
        }
        require(size>0);
    }
    I lower(const Grid& X) const {
        constexpr I scale=4*height*stride;
        Wide total=0, sum=0;
        for (I t=0;t<=J/2;++t) for (I s=0;s<=N;++s) {
            const I weight=count[t*(N+1)+s];
            sum+=weight;
            total+=Wide(weight)*X[(J+t)*cols+s];
        }
        require(sum==(size+2*extension)*scale);
        return quotient(total*U,Wide(64)*n*n*n*rate*scale);
    }
};

// Included in the generated C++17 replay after the Region structure.
// Moments of each tetrahedron are accumulated independently from the
// Python computation with face vertices and the tetrahedron centroid.
struct Position {
    I t, s;
};
struct Segment {
    Position lo, hi;
};
using OGrid = std::array<Segment,57>;
constexpr I scale9=1000000000;
Wide integrated(const std::array<Position,4>& v) {
    Wide st=0,ss=0,tt=0,ts=0,uu=0;
    for (auto [t,s] : v) {
        require(400000000<=t && t<=600000000);
        require(120000000<=s && s<=450000000);
        st+=t;ss+=s;tt+=Wide(t)*t;ts+=Wide(t)*s;uu+=Wide(s)*s;
    }
    const Wide total=Wide(20)*278692*scale9*scale9
        +5*(1404124*ss-75628*st)*scale9
        +396183*(ss*ss+uu)-50737*(ss*st+ts)+1743*(st*st+tt);
    require(total>0);
    return total;
}
Wide prism(const std::array<Segment,3>& v) {
    Wide total=0;
    for (int i=0;i<3;++i) {
        const I height=v[i].hi.s-v[i].lo.s;
        require(height>=0);
        if (!height) continue;
        std::array<Position,4> tet{};
        for (int j=0;j<=i;++j) tet[j]=v[j].lo;
        for (int j=i;j<3;++j) tet[j+1]=v[j].hi;
        total+=height*integrated(tet);
    }
    return total;
}
I loss(const Region& region) {
    Wide total=0;
    I first=0,last=0,triangles=0;
    OGrid old{};
    auto row=[&](I w,I z) {
        OGrid now{};
        const I start=1169*w-324000+1000*z;
        for(I i=0;i<=56;++i) {
            const I t=start+i*2000;
            const I bottom=1414*t-436000000;
            I high=bottom;
            for(const auto& panel:region.olddata) for(auto [a,b,c]:panel.forms) {
                const I num=a*1000000+b*1000*w+c*t;
                const I top=num/1000+(num%1000>0);
                high=std::max(top,high);
            }
            if (i==56||w>=757) require(high==bottom);
            now[i]={{1000*t,bottom},{1000*t,high}};
        }
        if(last>0) {
            require(w>last);
            for(int i=1;i<=56;++i) {
                const Wide a=prism({old[i-1],old[i],now[i-1]});
                const Wide b=prism({old[i],now[i-1],now[i]});
                triangles+=2;
                // Round once per rectangular patch, strictly upwards.
                total+=(w-last)*2000*((a+b+scale9-1)/scale9);
            }
        } else first=w;
        old=now;
        last=w;
    };
    for(auto [y,z]:profile) row(y,z);
    for(I y=649;y<=757;y+=4) row(y,0);
    require(first==500 && last==757 && triangles==4368);
    const Wide den=Wide(scale9)*scale9*1920*rate;
    return quotient(total+den-1,den);
}

struct Supplement {
    Grid shift;
    I sum=0, removed=0;
    Supplement(I b,I m,I p):shift(rows*cols,0) {
        constexpr I G=1000000000;
        for (I i=-J;i<=J;++i) for (I k=0;k<=N;++k) {
            const I j=(i+J)*cols+k;
            const I cut=b*N+m*k+p*D*i;
            const I h=2*U-cut;
            if (h<=2400 || h>=240000) continue;
            const I t=216000000-800*h;
            const I edge=492000000-1497*h-80000*k;
            const I x=edge-3020000-t/2-10000, y=x-t;
            const I a=284000000+35*h;
            const I den=G-t-1497*h;
            require(y>0 && y<x && x<330000000 && den>595000000);
            const auto integrate=[&](I w){
                const Wide z=w;
                const Wide square=z*z;
                const Wide out=(Wide(600)*a*G+264*z*G+55*square)*square;
                return quotient(out,Wide(1200)*G*G*U);
            };
            const I diff=integrate(x)-integrate(y)-1;
            require(diff>0);
            shift[j]=quotient(Wide(diff)*(h-20)*U,Wide(8)*rate*den);
            sum+=shift[j];
        }
    }
    void account(const Primitive& credit,I b,I m,I p) {
        for (I i=-J;i<=J;++i) for (I k=0;k<=N;++k) {
            const I j=(i+J)*cols+k;
            const I cut=b*N+m*k+p*D*i;
            const I h=2*U-cut;
            shift[j]*=4;
            if (h< -2400 || h>244800) continue;
            const I delta=2*(credit(k,U)-credit(k,std::clamp(cut-U,I(0),U))+2);
            require(delta>=0);
            removed+=delta;
            shift[j]-=delta;
        }
    }
};

void strip_tests(const Grid& X) {
    for(I v=40;v<=60;++v) for(I s=120;s<=450;++s) {
        const I t=10*v;
        const I cap=278692*U+(1404124*s-75628*t)*N+396183*s*s-50737*s*t+1743*t*t;
        require(1000*X[(J+v)*cols+s]+U<=cap);
    }
    for (I v=-J;v<=J;++v) {
        const I j=(v+J)*cols;
        if (v< -27 || v>0) continue;
        for (I s=0;s<=330;++s)
            require(X[j+s] >= (284*B)/1000 - (7*B*v)/(100*J) +
                (132*B*s)/(100*N) + (55*B*s*s)/(100*N*N));
    }
}

using Stats = std::array<I,5>;
Stats measure(const Grid& values, I M) {
    I lo=2*B, hi=0, sum=0, dw=0, dv=0;
    for (I row = 0; row < rows; ++row) {
        const I offset = row*cols;
        const I a = values[offset], b = values[offset+N], c = values[offset+N+1];
        require(a+b >= M && b <= M && b <= c);
        for (I w = 0; w < cols; ++w) {
            const I k = offset+w, f = values[k];
            require(f > 0 && f <= 2*B);
            lo = std::min(lo,f);
            hi = std::max(hi,f);
            sum += f;
            if (row > 0) dv = std::max(dv,J*std::abs(f-values[k-cols]));
            if (w > 0 && w != N+1) dw = std::max(dw,N*std::abs(f-values[k-1]));
        }
    }
    require(10*dw <= 17*B && 10*dv <= B);
    return {lo,hi,sum,dw,dv};
}

I gap(const Grid& fresh, const Grid& old) {
    Wide least = Wide(100)*B*U;
    for (I i = 0; i < rows*cols; ++i) {
        const Wide num = Wide(U)*fresh[i] - Wide(4*rate)*old[i];
        least = std::min(num,least);
    }
    return quotient(least,4*U);
}

template<std::size_t count>
void print_list(const char* name, const std::array<I,count>& values) {
    std::cout << "  \"" << name << "\": [\n";
    for (std::size_t k = 0; k < count; ++k)
        std::cout << "    " << values[k] << (k+1 == count ? "\n" : ",\n");
    std::cout << "  ],\n";
}
}  // namespace

// Independent lower integral for the fourth-coordinate supplement.
// For each plane take a minimum over eight corners, then bisect.
I fourth_cost() {
    constexpr I m=200, q=1000/m;
    constexpr std::array<std::array<I,5>,2> planes = {{
        {-19340,573763,647914,-2182716,467300},
        {334950,566590,-564680,-7687500,460000}
    }};
    Wide sum=0;
    I count=0, top=0;
    for(I i=0;i<500;i+=q) for(I j=0;j<500;j+=q) {
        if(1000*j<1169*(i+q)-324000)continue;
        for(I k=0;k<250;k+=q) {
            if(1000*k<1414*(j+q)-436000)continue;
            I z=0;
            for(auto [a,b,c,d,g]:planes) {
                I lo=2*B, ve=0;
                for(I r:{i,i+q})for(I t:{j,j+q})for(I s:{k,k+q}) {
                    lo=std::min(lo,1000*a+b*r+c*t+d*s);
                    ve=std::max(ve,492000+1497*s-80*t);
                }
                require(ve+4<2*g);
                if(lo<=0) continue;
                I p=lo/N;
                require(p<2*g);
                I L=0,R=U;
                while(L+1<R) {
                    I c=(L+R)/2;
                    if (p*(2*g-ve+c-4)>=2*g*(c+2)) L=c;
                    else R=c;
                }
                z=std::max(z,L);
            }
            require(z<=500000);
            if(z==0)continue;
            top=std::max(z,top);
            ++count;
            // Trapezoid, affine at each upper s corner.
            const I base=27600000-8100*(k+q);
            sum+=Wide(z)*(base+base+146*z)/2;
        }
    }
    require(count==131215 && top==422928 && sum==Wide(377420788147453364LL));
    const I mu=1000*rate+1;
    const I floor=quotient(sum*10000000000000LL,Wide(256)*m*m*m*mu*mu);
    require(floor>=5800);
    return floor;
}
I fourth_profile(const Grid& X) {
    I gap=2*B;
    for(I i=0;i<=25;++i)for(I j=0;j<=500;++j)
        gap=std::min(gap,X[(J+i)*cols+j]-(276000000-810000*i+1460000*j));
    require(gap>0);
    return gap;
}

int main() {
    const Region region;
    const I removed = loss(region);
    Supplement a0(492,1497,-80);
    Grid credit(rows*cols,0);
    for (I i=0;i<rows*cols;++i) credit[i]=quotient(Wide(a0.shift[i])*U+rate-1,rate);

    const Supplement second(564,1414,0);
    I most=0;
    for(I j=188;j<=200;++j) {
        I full=0;
        for(I i=0;i<1000;++i) full+=credit[j*cols+i]+credit[j*cols+i+1];
        most=std::max(most,full);
    }
    require(most<=4000LL*12324);
    Wide u=0;
    for(I i=880;i<1000;++i) {
        const I b=second.shift[i]+second.shift[i+1]-2*(12324+40);
        require(b>0);
        u+=Wide(i+493)*b;
    }
    require(u*1000000000LL>=Wide(2570)*32000*1169*(rate*1000+1));
    const Primitive deduct(credit,false);
    a0.account(deduct,492,1497,-80);
    Grid X(rows*cols,B), Z(rows*cols,B);
    I R = B;
    for (I step = 0; step <= steps; ++step) {
        const I M = quotient(Wide(R)*U,rate);
        require(0 < M && M <= 4*B);
        const Primitive FX(X), FZ(Z);
        auto x = transform(FX,M,492,1497,-80);
        auto z = transform(FX,M,564,1414,0);
        for (I i=0;i<rows*cols;++i) {
            x[i]+=a0.shift[i];
            const I r=i%cols-(N+1);
            if (r>=0 && 4*r<=1725) {
                const I d=1725-4*r;
                const I delta=quotient(Wide(104000)*d*d,1497*561);
                x[i]+=delta;
                z[i]+=delta;
            }
        }
        const I diff=region.lower(X);
        const I r = final_mass(FZ,M)+diff-removed+2500+5800-13579;
        if (step == steps) {
            const std::array<I,3> margins = {
                gap(x,X),gap(z,Z),quotient(Wide(r)*U-Wide(R)*rate,U)
            };
            require(M <= 2*B && R <= 2*B);
            require(margins[0]>=420 && margins[1]>=420 && margins[2]>=320);
            strip_tests(X);
            I gate=B;
            for(I j=9;j<=37;j++)for(I t=0;t<=85;t++){
                I cap=290000000-700000*j+1560000*t;
                gate=std::min(gate,cap-X[(J+j)*cols+t]);
            }
            require(gate>=0);
            std::cout << std::flush;
            I rect=2*B;
            for(I i=J-3;i<=J;++i)for(I j=534;j<=569;++j)
                rect=std::min(rect,X[i*cols+j]);
            require(rect>=1040000000);
            const I fourth=fourth_cost(), extra_gap=fourth_profile(X);
            Grid core=X;
            for (I i=0;i<rows*cols;++i) core[i]-=credit[i];
            const auto sx = measure(X,M), sz = measure(Z,M);
            std::cout << "{\n  \"M\": " << M << ",\n  \"R\": " << R << ",\n";
            std::cout << "  \"extra_cell_count\": " << region.size << ",\n";
            std::cout << "  \"extra_margin_term\": " << diff << ",\n";
            std::cout << "  \"extension_cells\": " << region.extension << ",\n";
            std::cout << "  \"extension_cost\": " << removed << ",\n";
            print_list("core",measure(core,M));
            std::cout << "  \"removal\": " << a0.removed << ",\n";
            std::cout << "  \"strip_sum\": " << a0.sum << ",\n";
            print_list("X",sx);
            std::cout << "  \"gate_gap\": " << gate << ",\n";
            std::cout << "  \"rectangle_minimum\": " << rect << ",\n";
            std::cout << "  \"fourth_floor\": " << fourth << ",\n";
            std::cout << "  \"fourth_profile_gap\": " << extra_gap << ",\n";
            print_list("Z",sz);
            print_list("node_margins",margins);
            std::cout << "  \"rate\": " << rate << ",\n";
            print_list("shape",std::array<I,2>{rows,cols});
            std::cout << "  \"status\": \"PASS\",\n  \"steps\": " << steps << "\n}\n";
            return 0;
        }
        for (I i = 0; i < rows*cols; ++i) {
            X[i] = quotient(Wide(x[i]-1600)*U,4*rate);
            Z[i] = quotient(Wide(z[i]-1600)*U,4*rate);
        }
        R = quotient(Wide(r-320)*U,rate);
    }
    return 1;
}
