# Private checkpoint batch17

Base 61362eb1fac09d59f0da5765848fceede614be73. This extends bridge17 and uses the same score normalization as product17. No release or solution claim.

Read note.pdf or note.tex. Pages 1 and 2 give the exchange exclusions. Pages 3 and 4 derive the uniform comparison, survival statement and the unresolved obligation. The comparison uses the classical prime number theorem only for one example family. Its proof for a specified family needs no distribution theorem.

Run `sh verify.sh` here with the saved local Lean toolchain. The six Lean lemmas cover arithmetic of cut tightness, tie accounting, crowding, the local deletion estimate, its recurrence and final scalar bound. The combinatorial, probabilistic, integral and limiting arguments are written proofs. No end-to-end formalization or novelty claim.

The Python checks enumerate all subsets at each tested length for 3 <= k <= min(5,N). For N through 14 and t in {2,3,4} they select every smallest maximizer minimizing Phi at M=2, then check disjoint pairs of individual ties and the crowding inequality for pairs. Through N=10 they also check all competing subsets for these choices. The marked pre-count threshold at M=2 is vacuous for nonempty insertions. The example at N=13 is rechecked by direct triple enumeration.

For N through 10 and every prime <= N the tests integrate finite envelopes exactly at x=1/t for t in {1,2,3,4,8,H}, with an additional full integral at zero. They check the prime-specific bound at x and x/2 for all score optimizers. For N through 9, t in {2,3,4,8}, every optimizer and prime with internal edges, the script checks all deletion outcomes with multiplicity, their expected score and individual edge damage. Counts across overlapping tests are diagnostics. They do not establish asymptotics.

The five maximizers at N=13 disprove eliminating repeated steps by arbitrary tied moves at fixed small parameters. Nothing here forces a tie in the large parameter regime. A uniform o(r) bound on the averaged integral above 1/H is still needed for the score route. No inference from mean control across lengths is used.
