// Exact cutoff for a finite interval: the least D whose forbidden steps
// 1,...,D already certify the unrestricted maximum. C++17, no dependencies.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = unsigned __int128;
constexpr int block = 12;
Mask bit(int i) { return Mask(1) << i; }
int first(Mask m) {
    auto low = static_cast<std::uint64_t>(m);
    return low ? __builtin_ctzll(low) : 64 + __builtin_ctzll(static_cast<std::uint64_t>(m >> 64));
}
int size(Mask m) {
    return __builtin_popcountll(static_cast<std::uint64_t>(m))
         + __builtin_popcountll(static_cast<std::uint64_t>(m >> 64));
}
std::string positions(Mask m) {
    std::string out = "[";
    while (m) {
        if (out.size() > 1) out += ",";
        out += std::to_string(first(m));
        m &= m-1;
    }
    return out + "]";
}

struct Search {
    int n, k, d;
    std::vector<std::vector<Mask>> incident;
    std::vector<int> tail;
    std::vector<unsigned char> local;
    std::uint64_t nodes = 0;
    Mask witness = 0;

    Search(int length, int order, int cutoff, const std::vector<int>& known)
      : n(length), k(order), d(cutoff), incident(n), tail(n+1), local(1<<block) {
        std::vector<int> small_edges;
        for (int step=1; step<=d; ++step) {
            for (int x=0; x+(k-1)*step<n; ++x) {
                Mask edge = 0;
                for (int j=0; j<k; ++j) edge |= bit(x+j*step);
                for (int j=0; j<k; ++j) incident[x+j*step].push_back(edge);
                if (x+(k-1)*step < block) small_edges.push_back(static_cast<int>(edge));
            }
        }
        // A missing member of any violated edge covers it. Taking the best
        // of those deletions computes the true maximum on the available mask.
        for (int mask=1; mask<(1<<block); ++mask) {
            local[mask] = __builtin_popcount(static_cast<unsigned>(mask));
            for (int edge : small_edges) {
                if ((mask & edge) != edge) continue;
                unsigned char best = 0;
                for (int left=edge; left; left &= left-1)
                    best = std::max(best,local[mask ^ (left & -left)]);
                local[mask] = best;
                break;
            }
        }
        // Partitions of a suffix use already certified full-step extrema.
        for (int len=1; len<=n; ++len) {
            tail[len] = len;
            int longest = std::min({len, (k-1)*(d+1), int(known.size())-1});
            for (int m=1; m<=longest; ++m)
                tail[len] = std::min(tail[len], known[m]+tail[len-m]);
        }
    }

    bool find(Mask chosen, Mask available, int need) {
        ++nodes;
        if (!need) { witness=chosen; return true; }
        if (size(available)<need) return false;
        int x=first(available);
        if (tail[n-x]<need) return false;
        // Refine the suffix bound by accounting for holes in its first blocks.
        int capacity=0;
        for (int j=x; j<n; j+=block) {
            int mask=static_cast<int>((available >> j) & ((1<<block)-1));
            capacity += local[mask];
            if (capacity+tail[std::max(0,n-j-block)]<need) return false;
        }
        Mask next=available ^ bit(x);
        Mask extended=chosen | bit(x);
        Mask room=next;
        for (Mask edge : incident[x]) {
            Mask missing=edge & ~extended;
            if (!missing) throw std::logic_error("invalid propagation");
            if ((missing & (missing-1))==0) room &= ~missing;
        }
        return find(extended,room,need-1) || find(chosen,next,need);
    }
    bool has(int target) { return find(0,bit(n)-1,target); }
};

int main(int argc, char** argv) {
    if (argc!=3) { std::cerr << "Usage: cutoff K N_MAX\n"; return 2; }
    const int k=std::stoi(argv[1]), last=std::stoi(argv[2]);
    if (k<3 || k>last || last>126) return 2;
    std::vector<int> known{0};
    Mask previous=0;
    for (int n=1; n<=last; ++n) {
        int full=(n-1)/(k-1);
        int target=known.back()+1;
        Search exact(n,k,full,known);
        int r=known.back();
        if (exact.has(target)) { r=target; previous=exact.witness; }
        known.push_back(r);
        int lo=-1, hi=full;
        Mask obstruction=0;
        std::uint64_t nodes=exact.nodes;
        while (hi-lo>1) {
            int mid=(hi+lo)/2;
            Search test(n,k,mid,known);
            if (test.has(r+1)) { lo=mid; obstruction=test.witness; }
            else hi=mid;
            nodes+=test.nodes;
        }
        std::cout << "{\"k\":" << k << ",\"n\":" << n << ",\"r\":" << r
             << ",\"D\":" << hi << ",\"extremizer\":" << positions(previous)
             << ",\"obstruction\":" << positions(obstruction) << ",\"nodes\":" << nodes << "}\n" << std::flush;
    }
}
