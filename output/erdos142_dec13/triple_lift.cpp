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
constexpr I rate = 560650, steps = 40, rows = 2*J+1, cols = 3*N+2;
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

I strip(I r) {
    // Ceiling of the broken line on [500,558] and [558,642].
    require(r >= 500);
    if (r >= 642) return 0;
    const I width = r < 558 ? 58 : 84;
    const I top = r < 558 ? 154*width-73*(r-500) : 81*(642-r);
    return quotient(Wide(N)*top+width-1,width);
}

I extra_width(I r) {
    require(0 <= r && r <= 500);
    const auto bound = [r](I y, I z) {
        return quotient(Wide(U)*(y-r) + Wide(2*N)*z*r,y+r);
    };
    return std::min({U,bound(500,154),bound(558,81),bound(642,0)});
}

template<class Function>
I endpoints(I first, I last, Function value) {
    I sum = 0;
    for (I i = first; i < last; ++i) sum += value(i) + value(i+1);
    return sum;
}

I final_mass(const Primitive& F, I M) {
    const auto line = [](I r) { return 678*N+1164*r; };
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
    struct Line { I g,a,b,c; };
    static constexpr std::array<Line,9> data={{
        {0,307150,903015,-1725584}, {403938,54471,356229,-306039},
        {500000,-25219,297046,-29318},
        {0,559996,-11000,-3146067}, {500000,59996,-11000,-337079},
        {0,377613,648298,-1506755}, {154806,272654,468104,-987946},
        {415202,96106,165002,-141755}, {500000,18368,139481,83400}
    }};
    // The C++ division operator rounds towards zero.
    static I floor_ratio(I x) {
        return x/n-(x%n<0);
    }
    Region() : count((J/2+1)*(N+1)) {
        static_assert(n%N==0 && U%n==0);
        Grid spectrum(n+1);
        for (I t=0;t<n/2;++t) {
            std::fill(spectrum.begin(),spectrum.end(),0);
            for (I r=0;r<n/2;++r) {
                if (1000*(n+t)<678*n+1164*(r+1) ||
                    1411*(t+1)>478*n+160*r) continue;
                const I top=-floor_ratio(-1000*(560*n+1411*(t+1)-11*r));
                const I lo=std::max(I(0),(top+2-U+U/n-1)/(U/n));
                I values[data.size()];
                for (I k=0;k<I(data.size());++k) {
                    const auto [g,a,b,c]=data[k];
                    const I start=a*n+b*r+c*t;
                    const I low=std::min({start,start+b,start+c,start+b+c});
                    values[k]=floor_ratio(low);
                }
                const auto accepts=[&](I end) {
                    const I s=end*(U/n), p=top+2-s;
                    for (I k : {0,1,3,5,6,7}) {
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
        require(sum==size*scale);
        return quotient(total*U,Wide(64)*n*n*n*rate*scale);
    }
};

// Exhaust the third region one fourth-coordinate cell at a time.
// The grid is coarser here. Count the accepted (first,second) pairs
// for every fixed third/fourth cell. Arithmetic in the test is integral.
struct Third {
    static constexpr I n=1000, stride=N/n;
    I size=0;
    Grid count;
    Third() : count(n*n/8) {
        for (I t=0;t<n/2;++t) for (I r=0;r<n/2;++r) {
            if (1000*(n+t) < 678*n+1164*(r+1)) continue;
            for (I s=0;s<n/8;++s) {
                if (1000*(n+s)<560*n+1411*(t+1)-11*r) continue;
                const I a=90250*n+569200*r+290650*t-4044000*(s+1);
                if (a<=0) continue;
                const I first=a/n;
                require(first<470000);
                const I high=492*n+1497*s-80*(t+1);
                const I top=1000*(492*n+1497*(s+1)-80*t)/n;
                for (I x=1;x<=n;++x) {
                    if (x*1000>=high) break;
                    const I u=x*(U/n);
                    const I cost=top-u+2;
                    if (Wide(first)*(933400-cost) >= Wide(u+1)*933400) {
                        ++size;
                        ++count[s*n+x-1];
                    }
                }
            }
        }
    }
    I lower(const Grid& X) const {
        const auto corner=[&](I t,I s) {
            const I row=J+(t*stride)/D, k=(t*stride)%D;
            const I idx=row*cols+s;
            return quotient(Wide(D-k)*X[idx]+Wide(k)*X[idx+cols],D);
        };
        Wide total=0;
        for (I t=0;t<n/8;++t) for (I s=0;s<n;++s) {
            I v=4*B;
            for(I j=0;j<=stride;++j) {
                v=std::min({v,corner(t,s*stride+j),corner(t+1,s*stride+j)});
            }
            total+=Wide(count[t*n+s])*v;
        }
        const Wide divisor = Wide(256)*n*n*n*n*rate*rate;
        require(divisor>0);
        const Wide res=total*U*U/divisor;
        require(res>=0 && res<=B);
        return I(res);
    }
};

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

int main() {
    const Region region;
    const Third third;
    Supplement a0(492,1497,-80), a1(560,1411,-11);
    Grid credit(rows*cols,0);
    for (I i=0;i<rows*cols;++i) credit[i]=quotient(Wide(a0.shift[i])*U+rate-1,rate);
    const Primitive deduct(credit,false);
    a0.account(deduct,492,1497,-80);
    a1.account(deduct,560,1411,-11);
    Grid X(rows*cols,B), Z(rows*cols,B);
    I R = B;
    for (I step = 0; step <= steps; ++step) {
        const I M = quotient(Wide(R)*U,rate);
        require(0 < M && M <= 4*B);
        const Primitive FX(X), FZ(Z);
        auto x = transform(FX,M,492,1497,-80);
        auto z = transform(FX,M,560,1411,-11);
        for (I i=0;i<rows*cols;++i) {
            x[i]+=a0.shift[i];
            z[i]+=a1.shift[i];
        }
        const I diff=region.lower(X);
        const I add3=third.lower(X);
        const I r = final_mass(FZ,M)+diff+add3;
        if (step == steps) {
            const std::array<I,3> margins = {
                gap(x,X),gap(z,Z),quotient(Wide(r)*U-Wide(R)*rate,U)
            };
            require(M <= 2*B && R <= 2*B);
            require(margins[0]>=420 && margins[1]>=420 && margins[2]>=320);
            strip_tests(X);
            Grid core=X;
            for (I i=0;i<rows*cols;++i) core[i]-=credit[i];
            const auto sx = measure(X,M), sz = measure(Z,M);
            std::cout << "{\n  \"M\": " << M << ",\n  \"R\": " << R << ",\n";
            std::cout << "  \"extra_cell_count\": " << region.size << ",\n";
            std::cout << "  \"extra_margin_term\": " << diff << ",\n";
            std::cout << "  \"third_cell_count\": " << third.size << ",\n";
            std::cout << "  \"third_term\": " << add3 << ",\n";
            print_list("core",measure(core,M));
            print_list("removal",std::array<I,2>{a0.removed,a1.removed});
            print_list("strip_sums",std::array<I,2>{a0.sum,a1.sum});
            print_list("X",sx);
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
