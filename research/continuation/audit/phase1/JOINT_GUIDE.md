# Joint representation tests at a first contact

The ordered inputs from the main private directory are

~~~tex
\input{audit/phase1/sign_joint}
\input{audit/phase1/zero_sum}
\input{audit/phase1/near_joint}
~~~

Use these together after CRITICAL_SCORE and the geometry exchange theorem in audit/geometry/profile_exchange.tex. The first two sections are independent of the geometry input. The optional pressure_profile.tex contains a related degree argument, but is unnecessary for these inclusions. All labels begin with ph:. A standalone proof preview of these three sections is built from neodoc.tex.

The signed results concern long sums of the actual site tuples. The zero-sum result uses transposed roles on the weighted plane (a,−2b,c). None of these operations asserts closure of B. The exchange version uses four ordinary permutations with all coefficients positive, but its inputs are distinct nonprogressions admitting one binary correction. In particular it is not a proof of a lower bound at the original zero defect.

JointDifference.lean proves the full entropy inequality on every finite abelian group directly, along with the role inversion, deficit recurrence and finite lower-bound implication. For a coupling indexed by i=(r,b) with variables X=r+b and Y=b, and independent copies i,j, the function mix is the law of W+X_i+Y_j. The function R is the law of X−Y. The proof compares two copies with i and j exchanged, uses log u ≤ u−1 and sums the translated density products. The zero-probability rows in that calculation are handled separately. The remaining combinatorics, spectral inputs, asymptotics and conditioning arguments are written proofs.

The theorem on positive sums also uses the finite group contraction twice. NearJoint.lean verifies the two integer role identities, basis inversion, binary defect and affine shift. The finite tests are independent rational checks of the listed components. All Lean source proof checks completed without warnings with only propext, Classical.choice and Quot.sound or subsets. To repeat them here use

~~~sh
umask 077
sh lean_check.sh JointDifference.lean > tmp/jr_repeat.log 2>&1
cmp tmp/jr_repeat.log jr.log
sh lean_check.sh NearJoint.lean > tmp/near_joint_repeat.log 2>&1
cmp tmp/near_joint_repeat.log near_joint_lean.log
python3 -B joint_check.py > tmp/joint_repeat.json
cmp tmp/joint_repeat.json joint_checks.json
python3 -B near_joint_check.py > tmp/near_repeat.json
cmp tmp/near_repeat.json near_joint_checks.json
tectonic --untrusted --only-cached --keep-logs -o tmp neodoc.tex
~~~
