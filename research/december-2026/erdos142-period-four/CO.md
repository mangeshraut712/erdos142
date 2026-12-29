### CO. A period-four lift and ordinary four-term progressions

There is a nonconstant residue choice with no compulsory changes for $k\ge6$. For $k\ge7$ its odd-step cost can be tested on ordinary four-term progressions of the source. The even-step cost is retained explicitly.

#### CO.1 · An even modulus

Take an odd positive $q$ and a $k$-free source $A$. In (431) take $h=2q$, $u=2+q$, $c=0$. Although CL used odd heights, this multiplier is a unit since it is odd and coprime to $q$. Directly, the two images of $x$ are
$$
             Y(x,i)=2x+qj,\qquad j=(x\bmod2)+2i,\quad i=0,1.   \tag{446}
$$
Indeed $Y(x,i)\equiv-qj\pmod4$, so the image determines $j$ and then $x$. Assume the common source fits without clipping. A target progression of step divisible by four would have constant $j$ and give an ordinary source progression, impossible.

For step twice an odd number the indices $j$ alternate between two values differing by two. Hence the source gaps alternate between two values differing by $2q$. For odd step orient the progression so that its **signed** step $D$ satisfies $D\equiv-q\pmod4$. Then $j$ advances by one modulo four. The successive source gaps are
$$
        a=(D-q)/2\quad\text{except at }3\to0,
        \qquad a+2q\quad\text{at }3\to0.                        \tag{447}
$$
Here $a$ is odd and can be negative. Any five consecutive gaps of this periodic pattern have at least two changes. Thus for $k\ge6$ every word has both kinds of change and (441) has no compulsory term. The sign rule follows directly from the second difference of (446), since the offsets are in $[0,4q)$ and the gap change is $\pm2q$. Four gaps need not suffice. For $q=1$ the source $\{0,1,2,3,6\}$ lifts to the progression $0,3,6,9,12$ with gaps in the source $1,1,1,3$.

#### CO.2 · Separating the two costs

Write $A_r=\{z:2z+r\in A\}$ for $r=0,1$. In the parity class corresponding to $r$, subtract $(2+q)r$ and divide by two. The resulting set is $2A_r\cup(2A_r+q)$. Thus the minimum physical payments for even-step progressions are exactly the sum $e_q$ of the two individual deletion numbers on these sets. They can be computed separately. Fix such payments before testing odd steps.

For $k\ge7$ the first index with $j=0$ is among the first four positions, and at least three more positions follow it. The corresponding source block is
$$
              (x,x+a,x+2a,x+3a),\quad x\text{ even},\quad a\text{ odd}.
                                                                    \tag{448}
$$
Its copy numbers are $0,0,1,1$. It has a neighbor on at least one side, so
$$
                       x-a-2q\in A\quad\text{or}\quad
                       x+4a+2q\in A.                            \tag{449}
$$
These equations use the signed orientation and also hold when the target progression was reversed. Call a block active if it is obtained this way from a surviving odd-step progression. A weaker test can take every block (448) satisfying (449).

Cover active blocks by signed sites $(z,i)$ in the indicated copies. The minimum block cost $b_q$ equals the minimum matching number over graphs obtained by choosing one of the first two and one of the last two sites of each block. This is the projection argument of BD.1, since a cover can always supply one endpoint and the two copy classes are disjoint. Several words giving the same block require only one payment. Consequently
$$
                     2|A|-r_k(N)\le e_q+b_q .                  \tag{450}
$$
The assertion is an upper test for the deletion cost, not an assertion that optimal physical covers must pay within the four-site blocks.

#### CO.3 · A simultaneous bound with a freely chosen preliminary set

Let $Q$ be an arithmetic progression of $M$ distinct positive odd values of $q$. Use one source fitting throughout and let $\mathcal B$ be all blocks (448) in it. For any set $P$ of signed sites write $\mathcal B(P)$ for the blocks not hit in their specified copies. A fixed block satisfies (449) at at most $2r_k(M)$ values of $q$. Each of the two candidates is an injective affine function on $Q$, so the indices where it lands in $A$ are $k$-free. Paying $P$ and then one site per remaining active block gives
$$
  2|A|-r_k(N)\le \frac1M\sum_{q\in Q} e_q+
        \min_P\left(|P|+\frac{2r_k(M)}M|\mathcal B(P)|\right).   \tag{451}
$$
In the minimum one may restrict to residual families with maximum signed site degree at most $M/(2r_k(M))$. Otherwise adding that site strictly reduces the bill. This bound uses ordinary source progressions only in the second term. It does not replace $e_q$ by zero.

On a B1 maximum trim to $2x+3\max Q<N$, with $\max Q$ in (234). This costs $o(\delta g)$ by AZ.4. If the mean even-step payment is at most $(2-\epsilon)\delta g$ for a fixed $\epsilon>0$, every $P$ with $|P|\le\epsilon\delta g/2$ must satisfy
$$
       |\mathcal B(P)|\ge (\epsilon/4-o(1))\delta g\, M/r_k(M).
                                                                    \tag{452}
$$
Proving the mean estimate and a contrary sparse residual bound would exclude this branch. Neither estimate follows merely from $k$-freeness. The target is changed from (259) and the block count does not apply at $k=6$.

The finite check decodes target progressions for lengths three through twelve, odd $q$ through 21, steps one through 60 and four starting residues. It checks the nonconstant gap patterns and the arithmetic of 7,920 four-site blocks. It does not test the asymptotic sizes in (452).
