# Private checkpoint multi17

See proof.md for the adaptive amplification, rank criterion and obstruction. No claim of novelty, independent review or formal verification. No solution of the fixed-Q gap or isolated exceptions.

Run sh verify.sh. The project NumPy environment is used. In the adaptive lines of results.txt the columns are n, z, number of tests, size of first positive interval preimage, final selected host count, final selected site count. FFT, split selection and affinity updates use floating point. The final error threshold uses integer counts. The explicit examples consist of 5x+[3] for x with ternary digits 0 or 1, as in force17. They are finite demonstrations, not near-saturation claims.

Two smaller examples with 6 and 7 ternary digits cannot achieve a joint error below 1/20: even the singleton partition has overlap z/n>=1/20. The initial trial stalled there. This is why the small-error theorem uses an asymptotic hypothesis. The suite retains these as negative checks. Other finite checks cover induced subsets up to length 15, the rational binary inequality, small digit constructions and joint Boolean run counts. None verifies the entire asymptotic argument.
