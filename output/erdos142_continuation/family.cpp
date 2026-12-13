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
constexpr I rate = 560583, steps = 40, rows = 2*J+1, cols = 3*N+2;
using Grid = std::vector<I>;

void require(bool ok) {
    if (!ok) throw std::runtime_error("family certificate check failed");
}

I quotient(Wide numerator, I denominator) {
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
    explicit Primitive(const Grid& table) : values(table), sums(rows*(3*N+1)) {
        require(I(values.size()) == rows*cols);
        for (I j = 0; j < rows; ++j) {
            I sum = 0;
            for (I c = 0; c < 3*N; ++c) {
                const I k = j*cols + c + (c >= N ? 1 : 0);
                require(0 < values[k] && values[k] <= 4*B);
                require(0 < values[k+1] && values[k+1] <= 4*B);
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
    // Ceiling of the broken line on [500,560] and [560,640].
    require(r >= 500);
    if (r >= 640) return 0;
    const I width = r < 560 ? 60 : 80;
    const I top = r < 560 ? 150*width-75*(r-500) : 75*(640-r);
    return quotient(Wide(N)*top+width-1,width);
}

I extra_width(I r) {
    require(0 <= r && r <= 500);
    const auto bound = [r](I y, I z) {
        return quotient(Wide(U)*(y-r) + Wide(2*N)*z*r,y+r);
    };
    return std::min({U,bound(500,150),bound(560,75),bound(640,0)});
}

template<class Function>
I endpoints(I first, I last, Function value) {
    I sum = 0;
    for (I i = first; i < last; ++i) sum += value(i) + value(i+1);
    return sum;
}

I final_mass(const Primitive& F, I M) {
    const auto line = [](I r) { return 672*N+1162*r; };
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
    require(dw <= 3*B && 4*dv <= B);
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
    Grid X(rows*cols,B), Z(rows*cols,B);
    I R = B;
    for (I step = 0; step <= steps; ++step) {
        const I M = quotient(Wide(R)*U,rate);
        require(0 < M && M <= 4*B);
        const Primitive FX(X), FZ(Z);
        auto x = transform(FX,M,491,1497,-80);
        auto z = transform(FX,M,556,1422,-11);
        const I r = final_mass(FZ,M);
        if (step == steps) {
            const std::array<I,3> margins = {
                gap(x,X),gap(z,Z),quotient(Wide(r)*U-Wide(R)*rate,U)
            };
            require(M <= 2*B && R <= 2*B);
            require(*std::min_element(margins.begin(),margins.end()) >= 1000);
            const auto sx = measure(X,M), sz = measure(Z,M);
            std::cout << "{\n  \"M\": " << M << ",\n  \"R\": " << R << ",\n";
            print_list("X",sx);
            print_list("Z",sz);
            print_list("node_margins",margins);
            std::cout << "  \"rate\": " << rate << ",\n";
            print_list("shape",std::array<I,2>{rows,cols});
            std::cout << "  \"status\": \"PASS\",\n  \"steps\": " << steps << "\n}\n";
            return 0;
        }
        for (I i = 0; i < rows*cols; ++i) {
            X[i] = quotient(Wide(x[i])*U,4*rate);
            Z[i] = quotient(Wide(z[i])*U,4*rate);
        }
        R = quotient(Wide(r)*U,rate);
    }
    return 1;
}
