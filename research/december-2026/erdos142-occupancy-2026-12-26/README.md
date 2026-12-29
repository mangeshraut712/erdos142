# Shared occupancy and qualifying prime weight

Read the [proof summary](../erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md#exact-occupancy-and-qualifying-primes) and [full notebook](../erdos142-offline/ERDOS_142.md). Sections AO through AZ contain the new arguments. The B1 contradiction is open. The most direct tests for prime weight are AY.2 and AZ.2.

## Verification

Run from this directory with Python 3.11 or later, a C++17 compiler supporting the undefined-behavior sanitizer and Lean 4.34.1 with Std.

~~~sh
LEAN=/path/to/lean ./run.sh
python3 audit.py
shasum -a 256 -c SHA256SUMS
~~~

The replay builds the enumeration programs in a temporary directory, reruns all five Lean sources and the Python checks and compares the logs. The document audit compares the current reading copies with the saved outputs. Later user edits will intentionally trigger a mismatch.

## Search tables

The copies base3 through base7 respectively come from front3 and long4 through long7 in [the earlier price calculations](../erdos142-price-2026-12-22/). The branch-and-bound source frontier.cpp matches that directory. The completed continuation rows are additional3 and additional4. The search logs record arity, length, free rank, nodes and seconds. Interrupted searches contribute no rows. Each completed line of a table has arity, length, size, minimum edge count and witness bitmask.

The optional slower replay uses the earlier tables as input. It can take hours and excludes the interrupted work.

~~~sh
./rebuild.sh
~~~

The search fixes both endpoints because every omitted-endpoint set translates into the preceding length. At a node, internal edges on the undecided suffix cost at least the known minimum for its size. Edges with one undecided site are bounded by choosing the smallest available incident counts. These two lower bounds involve disjoint edges. Other unfinished edges have nonnegative cost. A branch can be removed when no possible suffix size beats its incumbent. The pre-search local exchanges affect upper bounds only. The longer tables depend on the accuracy of this search and its inputs. The audit recomputes every witness count and independently checks minima through length 16.

## Editing and recovery

The before and after directories hold exact copies for the three edited documents. The script update.py regenerates them from before and the section sources. It checks the current files before writing. It is unnecessary for verification.

The exploratory directory contains numerical discovery runs, including incomplete optimization attempts. None is an input to the proofs or required by the replay. The exploratory scripts use SciPy and NumPy.
