### AV. The initial price range supplies no primes

#### AV.1 · A uniform obstruction at the original B1 minimizers

Return to B1's original $N,M_0,T,B,\sigma,K$ with starting excess $a>1$. Write $r=r_k(N)$ and $R_q$ for the sum of the free ranks of the actual rows. Uniformly for **all** $2\le q\le N$,
$$
              R_q\ge r\min(q,T)^\sigma-O_a(T).                  \tag{213}
$$
For $q\le2T$, put $n=\lceil N/q\rceil$. Every row has rank at least $r_k(n)-1$ by unit increments. The B1 bound on the rounded subdivision gives
$$
 R_q\ge q r_k(n)-q
 \ge r\frac{qn}N \min(N/n,T)^\sigma-q
 \ge r\min(q,T)^\sigma-q .
$$
For the last step use $qn/N\ge1$ and $\sigma\le1$. If $q>2T$, every row length is at most $N/T$ eventually since $N/T\to\infty$. Each is covered by the small-length part of B1 since $T>K$. Sum the density bound on the actual lengths. This proves (213).

For every fixed
$$
        0<c_0<\frac{\log a\,\log2}{2(4k-3)}
$$
one has $R_q>r+c_0 r/\log\log N$ simultaneously for all $q$ eventually. Indeed $2^\sigma-1\ge\sigma\log2$, $\log T\sim(4k-3)\log\log N$, $B\to a$, and $T=o(r/\log\log N)$ by the digit lower bound. Thus for every $t\ge1$ no price $v$ satisfying
$$
       C_v(N)\le r+\eta\Delta+c_0 r/\log\log N
$$
can witness (166) even at a single prime. This is a deduction under the failure hypothesis itself.

There is also an upper cutoff on the moduli. If at a witnessing price
$C_v(N)-\eta\Delta\le u r$ for a fixed $1<u<\sqrt a$, then (213) implies
$$
             p\le(\log N)^{2(4k-3)\log u/\log a+o(1)}.           \tag{214}
$$
Indeed $T^\sigma=\sqrt B\to\sqrt a$, so the cutoff $T$ cannot be active. Take logarithms of $p^\sigma\le u+O_a(T/r)$. In particular if $u<a^{1/(2(4k-3))}$, all such prices together can supply only $o(\log N)$ prime weight. One price for each prime is allowed. A proof of the required lower bound has to reach outside that range.

#### AV.2 · A genuine interval example with zero weight

For $k=3,N=23$ take
$$
                   B=\{0,5,15,20\}+\{0,1,2\}.
$$
The four starts satisfy (208) with $L=3$. The only progressions are the four blocks themselves. At price 4 the set is a genuine full-interval optimizer of score $12-4/4=11$, and $r_3(23)=9$. For any modulus $q\ge2$ every row is free, giving $R_q\ge12$. Thus **none** of the prices $1\le v\le4$ and **none** of the reduction factors $t\ge1$ gives a strict gap. Moreover every shorter free density satisfies
$$
               \rho_3(l)/\rho_3(23)>(23/l)^{1/5}
                          \qquad(1\le l<23).
$$
This example has positive excess and strong density gains. It uses the finite cap 4, not $H(23)$, and gives no unbounded sequence.

**Exhaustive proof.** For an indicator mask $X$ of 23 bits, sum the numbers of set bits in $X\mathbin{\&}(X\gg d)\mathbin{\&}(X\gg2d)$ for $1\le d\le11$. Each set bit counts one increasing progression by its first position. Iterate over $0\le X<2^{23}$, keeping the minimum at each population count. The minima through size nine are zero. For sizes 10 through 23 they are
$$
       1,2,4,8,12,17,23,31,40,51,64,81,100,121.
$$
The largest $4|X|-e_3(X)$ is 44. Among masks of zero count keep the largest size by last occupied position and then take prefix maxima. For lengths 1 through 23 the ranks are
$$
         1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8,8,8,8,9,9,9,9.
$$
For each $l<23$ the integer inequality $l(23r_3(l))^5>23(9l)^5$ verifies the density assertion. The [independent program](../erdos142-occupancy-2026-12-26/verify23.cpp) checks all $8,388,608$ masks and the bound on every exterior one-site addition. Here the common spacing of the starts is exactly $2L-1$. Hence replacing $2L$ by $2L-1$ in AU.1's exclusion would fail even on a full optimizer.
