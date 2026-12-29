### A cubic bound in every window around a triple matching

For a common source $A\subset[0,n)$ suppose just **one** odd absolute defect $h$ has $b$ disjoint three-site witnesses $|x+z-2y|=h$. Take an integer $1\le w\le n$ with $bw\ge48n$, and set
$$
 d=\lfloor bw/(24n)\rfloor,\qquad
 I=\{t>0:t\text{ odd},\ |t-h|\le8(w-1)\}.
$$
At each $t\in I$ forbid arbitrary sites $C_t$. Write $N_t$ for the number of distinct three-site supports of defect $t$ avoiding these sites. Then
$$
 \boxed{\displaystyle
 \sum_{t\in I} N_t \ \ge\ \frac{3bd^2}{4}-2d\sum_{t\in I}|C_t|.}
$$
In particular an aggregate budget $bd/8$ still leaves at least $bd^2/2\gg b^3w^2/n^2$ supports. For $J\asymp w$ the two-exchange estimate on a list gives order $w^2 b^4/n^3$ instead. The gain here requires counting the entire window, including output heights outside any sparse list.

**Proof.** Fix the ordered slots of each input triple. In each slot separately, partition sites by parity and intervals of length $2w$. Within each class make disjoint packets of exactly $d$ sites and set aside the remainder. Across three slots there are at most $6\lceil n/(2w)\rceil\le 6n/w$ classes (for $w\le n$). Thus fewer than or equal to $6nd/w\le b/4$ input rows touch a remainder.

For every other input row generate the Cartesian product of its three packets, retaining multiplicities. Each slot moves by at most $2(w-1)$ and preserves parity. Thus every output has odd absolute defect in $I$. The three slot pools are disjoint, so each unordered output determines its ordering and has distinct sites. Any output occurs at most $d$ times since its first packet occurs in at most $d$ input rows. Initially there are at least $3bd^3/4$ outputs with multiplicity.

A fixed site belongs to one packet in one slot and hence occurs in at most $d$ generating rows. For a fixed target height each such row offers at most $d$ choices in a second slot and at most two completions in the last slot. Thus one height-specific deletion destroys at most $2d^2$ outputs with multiplicity. Subtract and divide by $d$ to prove the claim.

**Consequence for B1.** On the common trimmed source the lists of DV give $b=\lfloor\delta g/4\rfloor$ at each good input height. Use windows staying within the clipping range of that trim. The estimate allows a different mask of size $\lfloor b^2/(4000n)\rfloor$ at every output height since $|I|\le8w$ and $d\ge bw/(48n)$. Hence some output height has $\gg b^3w/n^2$ surviving supports. Taking $w=n^{1-o(1)}$ gives the quadratic exponent locally. Alternatively a single common mask of size at most $b/2$ can be removed before starting, replacing $b$ by the number of remaining input rows and checking the window-size condition anew.

**Keeping a prescribed index.** For odd $l$ and input $h=lq$, instead group each slot by residue modulo $2l$ in intervals of length $2lw$. If $lw\le n$, there are at most $6l\lceil n/(2lw)\rceil\le6n/w$ classes. Each displacement is divisible by $2l$ and at most $2l(w-1)$ in magnitude. The same proof gives the identical estimate for $\sum_{t\in I(q)}N_{lt}$ with masks $C_{lt}$, where $I(q)$ is the odd window centered on $q$. Thus one can remain at a fixed BF index while varying the modulus. This does not synchronize the different indices at a single modulus.

The conclusion concerns actual odd defects before modulus-dependent separation. Output heights need not be multiples of the input modulus. Neither the adaptive budget nor the direction of the bound proves (259).

[Check](../erdos142-binary-join/window_count.py) · [Output](../erdos142-binary-join/window_count.log) tests packet multiplicities, height ranges and site loads on 342,812 generated outputs from 60 systems. It uses larger test packet sizes to exercise collisions, independently of the remainder estimate.
