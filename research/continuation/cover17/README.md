# Private covering checkpoint

Read proof.md, especially (1), (9) and (10). At fixed Q, if near equality occurs, then an optimized loose cover of a fixed fraction of the sites eventually costs exactly the trivial rounded number of length-m rows. There is a stronger obstruction if the total length is small. For Q=60 and near equality, every stride needs at least 1653 runs for a sparse region with joint error below 1/20. The conditional isolated-cutoff version also holds directly at the original length for most prime strides in the stated bands.

A missing independent upper bound on the number of runs or the cost of a cover is essential. Neither near-equality sequences nor their impossibility have been established. The small examples do not settle the asymptotic question.

Run sh verify.sh. check.py enumerates induced matchings for k=3 through 6 and n through 18 with Q>=2 dividing n, checks progression occupancies, enumerates cover optima for n<=13 and also n<=16 with Q<=4, and tests arbitrary target masks for n<=10. The output counts each factorization separately. audit.py computes small ranks by a separate enumeration, checks (8), integer versions of the power bound, constants and a counterexample to dropping all rounding costs. Both scripts are local checks written in this session. The replay does not formally verify the asymptotics.
