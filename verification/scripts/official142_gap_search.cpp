// Exhaust the irredundant, progression-free lists with bounded consecutive gaps.
// Build with c++ -std=c++17 -O3. Arguments: k, maximum gap, certified threshold H.
// A smaller input H exposes a witness via a nonzero exit instead of truncation.
#include <bitset>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

template <std::size_t Width>
class GapSearch {
    using Mask = std::bitset<Width>;
    const int k;
    const int gap_limit;
    const int candidate_span;
    int longest = 0;
    std::uint64_t nodes = 0;
    Mask witness;

    void visit(int last, Mask occupied, Mask forbidden, int previous_gap) {
        if (nodes == std::numeric_limits<std::uint64_t>::max())
            throw std::overflow_error("node counter exceeded its representation");
        ++nodes;
        if (last > longest) {
            longest = last;
            witness = occupied;
        }
        // Removing the middle point of two gaps summing to at most gap_limit
        // preserves the endpoints and the bounded-gap property.
        for (int gap = gap_limit - previous_gap + 1; gap <= gap_limit; ++gap) {
            if (forbidden[gap]) continue;
            const int next = last + gap;
            if (next > candidate_span)
                throw std::runtime_error("an admissible prefix exceeds the claimed span");
            Mask points = occupied << gap;
            points.set(0);
            Mask banned = forbidden >> gap;
            if (k == 3) {
                // Every earlier point completes a two-term suffix at this distance.
                banned |= points;
                banned.reset(0);
            } else {
                for (int step = 1; step <= next / (k-2); ++step) {
                    bool suffix = true;
                    for (int j = 1; j < k-1; ++j) {
                        const auto offset = static_cast<std::size_t>(j) * static_cast<std::size_t>(step);
                        if (!points[offset]) { suffix = false; break; }
                    }
                    if (suffix) banned.set(step);
                }
            }
            visit(next, points, banned, gap);
        }
    }

public:
    GapSearch(int progression, int gaps, int span)
        : k(progression), gap_limit(gaps), candidate_span(span) {}

    void run() {
        Mask root;
        root.set(0);
        witness = root;
        visit(0, root, Mask{}, gap_limit);
        std::cout << longest + 2*gap_limit << " " << nodes << "\n";
        for (int i = 0; i <= longest; ++i)
            if (witness[longest-i]) std::cout << i << " ";
        std::cout << "\n";
    }
};

int main(int argc, char** argv) {
    try {
        if (argc != 4) throw std::invalid_argument("usage: gap_search k q H");
        const int k = std::stoi(argv[1]), q = std::stoi(argv[2]), H = std::stoi(argv[3]);
        if (k < 3 || q < 1 || H < 2 || H > 4096 || q > H / 2)
            throw std::invalid_argument("need k >= 3 and 1 <= q <= H/2 <= 2048");
        // A legitimate point is at most span. Only bits indexed by <=max(q,span)
        // are inspected; discarded upper forbidden bits cannot become relevant:
        // when created at x their indices are at most x/(k-2) <= span.
        const int span = H-2*q;
        if (q < 512 && span < 512) GapSearch<512>(k,q,span).run();
        else GapSearch<4096>(k,q,span).run();
    } catch (const std::exception& ex) {
        std::cerr << ex.what() << "\n";
        return EXIT_FAILURE;
    }
}
