// Exact inward-rounded integral certificate. Compile with a C++17 compiler
// supporting signed __int128. Run ./replay [numerator] for lambda=numerator/1000000.
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Wide = __int128;
using Value = std::int64_t;
constexpr int N = 400000;
constexpr int cells = 3 * N;
constexpr int steps = 60;
constexpr int denominator = 1000000;
constexpr Value seed = 10000000000LL;
constexpr Wide unit = 4 * N;
static_assert(N % 1000 == 0);

struct Line { int b, m; }; // thousandths
constexpr Line lines[] = {{495, 1450}, {550, 1378}, {676, 1163}};
struct Node { int y, z; }; // thousandths
constexpr Node nodes[] = {{500, 150}, {560, 75}, {640, 0}};

std::string decimal(Wide x) {
    if (x < 0) return "-" + decimal(-x);
    std::string s;
    do {
        s.push_back(static_cast<char>('0' + x % 10));
        x /= 10;
    } while (x);
    std::reverse(s.begin(), s.end());
    return s;
}

Value checked(Wide x) {
    if (x < 0 || x > std::numeric_limits<Value>::max())
        throw std::overflow_error("cell outside nonnegative int64 range");
    return static_cast<Value>(x);
}

// Clipping before integer division means the numerator is nonnegative.
// A lower endpoint is rounded up and an exclusive upper endpoint down.
int endpoint(Wide a, Wide b, int cap, bool lower) {
    if (b <= 0) throw std::logic_error("nonpositive denominator");
    if (a <= 0) return 0;
    if (a >= b * cap) return cap;
    return static_cast<int>((a + (lower ? b-1 : 0)) / b);
}

struct Span {
    int lo, hi;
    Wide sum(const std::vector<Wide>& prefix) const {
        return hi > lo ? prefix[hi] - prefix[lo] : 0;
    }
};

struct Bin {
    Span inherited;
    int extra; // count of cells carrying M
};

struct Geometry {
    std::array<std::vector<Bin>, 3> op;
    std::vector<Span> notch;

    Geometry() {
        for (int l = 0; l < 3; ++l) {
            op[l].reserve(cells);
            const Wide b = lines[l].b, m = lines[l].m;
            for (int i = 0; i < cells; ++i) {
                // L and H represent N*U at the two endpoints, times 1000.
                const Wide L = b*N + m*i, H = L + m;
                if (i >= N) {
                    int lo = endpoint(H - 2*m*N, 1000, cells, true);
                    op[l].push_back({{lo, cells}, 0});
                    continue;
                }
                const Wide base = H - 1000*N;
                int lo = endpoint(base, 1000, N, true);
                if (l == 2 && i >= N/2) {
                    // On one segment, N*g(i/N) = (z0*(y1*N-1000*i)
                    // + z1*(1000*i-y0*N)) / (1000*(y1-y0)).
                    for (int j = 0; j < 2; ++j) {
                        const auto a = nodes[j], c = nodes[j+1];
                        const Wide dx = c.y - a.y;
                        const Wide r = Wide(1000)*i - Wide(a.y)*N;
                        if (r < 0 || r >= dx*N) continue;
                        const Wide g = a.z*(dx*N-r) + c.z*r;
                        lo = endpoint(base*dx + g, 1000*dx, N, true);
                    }
                }
                const int hi = endpoint(L, 1000, N, false);
                const int extra = endpoint(L - 1000*N, 1000, cells, false);
                op[l].push_back({{lo, hi}, extra});
                if (l == 2 && i < N/2) {
                    // Min commutes with clipping and floor. Combine both
                    // rational terms first, with no rounding of the ratio.
                    int top = N;
                    const Wide r = i+1;
                    for (const auto a : nodes) {
                        const Wide den = a.y*N + 1000*r;
                        const Wide num = a.y*N + (2*a.z-1000)*r;
                        top = std::min(top, endpoint((L-1000*N)*den + 1000*N*num,
                                                     1000*den, N, false));
                    }
                    notch.push_back({lo, top});
                }
            }
        }
    }
};

struct Stats {
    Wide sum = 0;
    Value lo = std::numeric_limits<Value>::max(), hi = 0, gain = lo;
    void record(Value x, Value next) {
        sum += x;
        lo = std::min(lo, x);
        hi = std::max(hi, x);
        gain = std::min(gain, next-x);
    }
    void print(const char* name) const {
        std::cout << "  \"" << name << "\": {\"sum\": " << decimal(sum)
                  << ", \"min\": " << lo << ", \"max\": " << hi
                  << ", \"min_delta\": " << gain << "},\n";
    }
};

int run(int numerator) {
    const Geometry geom;
    std::vector<Value> x(cells, seed), z(cells, seed);
    Value r = seed;
    std::vector<Wide> prefix(cells+1);
    const auto load = [&](const std::vector<Value>& a) {
        for (int i = 0; i < cells; ++i) prefix[i+1] = prefix[i] + a[i];
    };
    // At most 3N cells per span and 3N outer summands. Even with all
    // stored values at INT64_MAX, 4*(3N)^2*INT64_MAX*1000000 fits Wide.
    const Wide divisor = unit*numerator;
    Stats sx, sz;
    Value dr = 0;
    for (int step = 0; step <= steps; ++step) {
        const Value M = checked(Wide(r)*denominator / numerator);
        const auto scaled = [&](const Bin& bin, int i) -> Wide {
            const Wide s = bin.inherited.sum(prefix);
            return i >= N ? s : 2*(s + Wide(bin.extra)*M);
        };
        // All scaled integrals are in units of 1/(4N). The outer
        // integral for R introduces one more factor of 1/(4N).
        load(z);
        Wide total = 0;
        for (int i = 0; i < cells; ++i) total += scaled(geom.op[2][i], i);
        for (const auto& span : geom.notch) total += span.sum(prefix);
        const Value next_r = checked(total*denominator / (unit*divisor));

        // Prefix sums still contain the complete old state during each
        // update. X and Z use the same old X and the same old M.
        load(x);
        for (int i = 0; i < cells; ++i) {
            Value next_x = checked(scaled(geom.op[0][i], i)*denominator / divisor);
            Value next_z = checked(scaled(geom.op[1][i], i)*denominator / divisor);
            if (step == steps) {
                sx.record(x[i], next_x);
                sz.record(z[i], next_z);
            }
            x[i] = next_x;
            z[i] = next_z;
        }
        if (step == steps) dr = next_r - r;
        else r = next_r;
    }
    bool pass = sx.lo > 0 && sz.lo > 0 && r > 0 &&
                sx.gain >= 0 && sz.gain >= 0 && dr >= 0;
    std::cout << "{\n  \"N\": " << N << ", \"step\": " << steps
              << ", \"lambda\": \"" << numerator << "/" << denominator << "\",\n";
    sx.print("X");
    sz.print("Z");
    std::cout << "  \"R\": {\"value\": " << r << ", \"delta\": " << dr << "},\n"
              << "  \"status\": \"" << (pass ? "PASS" : "FAIL") << "\"\n}\n";
    return pass ? 0 : 1;
}
} // namespace

int main(int argc, char** argv) {
    try {
        int numerator = 560515;
        if (argc == 2) {
            std::string s = argv[1];
            const auto end = s.data()+s.size();
            auto result = std::from_chars(s.data(), end, numerator);
            if (result.ec != std::errc{} || result.ptr != end || numerator <= 0)
                throw std::invalid_argument("expected a positive integer numerator");
        } else if (argc > 2) {
            throw std::invalid_argument("usage: replay [numerator]");
        }
        return run(numerator);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 2;
    }
}
