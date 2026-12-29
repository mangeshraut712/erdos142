# Combined covering cost for Erdős 142

Read the [proof summary](../erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md#a-combined-cover-after-switching-optimizers) and the [full argument](../erdos142-offline/ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion). Sections BF–BM extend the working record by equations (265)–(288). The uniform strict inequality (259) at B1 demand remains open.

## Reproduce the checks

The sample contains all completed lengths in the stated ranges. A row beginning with N reports progression length, interval length, rank and number of maximizers. A row beginning with A gives progression length, interval length, odd modulus, bit mask of the maximum source, number of internal and crossing rows, separate internal and crossing prices, combined uncapped price, then the three single-height prices in order. Bit zero denotes site zero. The tested parent has length twice the source length.

Run the following from this directory with Python 3.11 or newer, NumPy, SciPy and NetworkX. The numerical comparisons are secondary. The concrete 18-, 19- and 35-site proofs and the saturation check use integer arithmetic and can be run with the standard library.

~~~sh
python3 switches.py
python3 swap.py
python3 witness.py
python3 exact.py
python3 saturation.py
sh replay.sh
~~~

The replay uses temporary files and checks saved logs. The [packing check](saturation.log) treats all 2,863 maximum sources. The [secondary solver log](fullcheck.log) records cumulative counts of sets, numerical comparisons and exact subset comparisons within each progression length. To regenerate the frozen sample independently, use a C++17 compiler. This can take hours. No deadline should interrupt the run, so choose a future Unix epoch with adequate headroom. Compare only completed lengths.

~~~sh
work=$(mktemp -d)
c++ -std=c++17 -O3 joint.cpp -o "$work/joint"
"$work/joint" 3 3 4102444800 47 > "$work/triple.log"
"$work/joint" 4 5 4102444800 38 > "$work/four.log"
cmp "$work/triple.log" sample/triple.log
cmp "$work/four.log" sample/four.log
~~~

The original timed runs used a deadline. The raw logs outside sample may contain incomplete lengths. The exploratory pricing, frontier, exchange and height searches record discovery work at different times and can therefore cover different prefixes. The primary enumeration, saturation and independent solver replay refer to the frozen files inside sample. The checks in geometry.py and core.py use that same sample together with additional synthetic data.

## Editing and recovery

The before and after directories contain the three Markdown files around the update. The section sources, summaries and evidence note feed write.py. This script edits reading copies in the neighboring workspace only when they match the recorded versions. It checks the new equation tags, links and heading preservation. The audit.py script is read-only.

The [replay log](replay.log) covers the tests in replay.sh. Additional independent checks are available with the following commands.

~~~sh
python3 selection.py
sh sanitize.sh
python3 audit.py
~~~

The supporting scripts for exploratory searches may read the raw partial logs and are separate from the frozen proof checks. Neither empirical frequencies nor a numerical optimizer result is used to infer an asymptotic theorem.

Run `sh check_proofs.sh` to compare the smaller proof witnesses and arithmetic checks with their logs, including the conditional test with a bad event of probability 1/16. The final audit checks the reading copies against the saved section sources and verifies the new equation sequence. Use `shasum -a 256 -c SHA256SUMS` to check the archived sources and evidence.
