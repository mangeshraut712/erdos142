### CP. Paying for both step classes with ordinary source triples

CO left the even-step payment as an independent unknown. For $k\ge5$ it can be bounded together with the odd-step cost by counting specified **ordinary** progressions of the source. On the BF family one can charge the shorter-row contributions at most once per eligible progression across the entire height list. This uses a common source, not separate maxima on the shorter rows.

#### CP.1 · Two kinds of ordinary progression

Let $A$ be $k$-free, let $Q$ be a set of $M$ distinct positive odd integers, and require $2x+3\max Q<N$ on $A$. Use (446) separately for $q\in Q$. Mark a source progression in each target word as follows.

* **Even step.** Write the positive physical step as $D$. By CO it is twice an odd number. Positions $0,2,4$ give an increasing source triple $x,x+D,x+2D$ of step $2\bmod4$, all on the same copy. The source at position 1 is
$$
                          x+D/2\pm q .                           \tag{453}
$$
Indeed the offset indices alternate with difference $\pm2$. More generally the whole subsequence at even positions is a source progression of length $\lceil k/2\rceil$.
* **Odd step.** Use the signed orientation of CO. Among the first four gaps exactly one is the jump $a+2q$, the others are $a$. Either the two gaps immediately after the jump or the two immediately before it lie in this list and are ordinary. In the first case the triple starts at offset index 0, in the second at index 1. Thus the signed triple $x,x+a,x+2a$ has odd step and satisfies the test
$$
 \begin{cases}
 x-a-2q\in A & x\text{ even},\\
 x+3a+2q\in A & x\text{ odd}.
 \end{cases}                                                    \tag{454}
$$
The displayed site is the neighbor across the jump. For $k\ge7$ one may instead use the full block (448) with (449).

For a fixed increasing source triple of step $D=2\bmod4$, count the tests $q$ passing (453) for either sign. For a fixed unordered odd-step triple use both orientations of (454). Write $w(T)$ for the number of distinct passing tests. In these definitions require the extension site to belong to the source. If $Q$ is an arithmetic progression, $w(T)\le2r_k(M)$ for both types by affine rescaling, since each of the two possible extensions varies injectively.

#### CP.2 · One modulus shared by the tests

Assume now that the source is injective modulo an odd $p$ and every $q\in Q$ is divisible by $p$. Then
$$
 w(T)\le1\quad(D\equiv2\bmod4),\qquad
 w(T)\le2\quad(D\text{ odd}).                                   \tag{455}
$$
For (453) both signs prescribe the same residue, so at most one extension site is available. Its distance from $x+D/2$ recovers $q$. For (454) each orientation prescribes one residue and the actual site recovers $q$ uniquely. The even estimate still applies to the longer subsequence, using its first two entries. For a four-site block in CO the order starting at the even endpoint is unique, and each side of (449) gives at most one test. These arguments bound the number of tests, not the number of target words within a test.

For each $q$ let $\mathcal T_q$ consist of the passing triples, excluding steps divisible by four. Use $\tau$ for the least number of source sites meeting every listed triple. Deleting both copies of such a cover suffices, hence with $G=2|A|-r_k(N)$,
$$
 G\le \frac{2}{M}\sum_q\tau(\mathcal T_q)
 \le 2|P|+\frac2M\sum_{T\cap P=\varnothing}w(T)                 \tag{456}
$$
for every common site set $P\subseteq A$. In the last sum use all eligible source triples. There is a sharper second bound obtained directly on physical sites. Pay both copies of $P$, then for each remaining passing triple and test pay **one** physical copy of a site on that triple for each passing orientation or sign. The orientation fixes the three offset indices in (454). In (453) the sign fixes the first copy because the difference of offset indices determines whether the first is the higher or lower one. Thus, writing $E(P)$ and $O(P)$ for the numbers of remaining ordinary triples of steps twice odd and odd, respectively, we have
$$
             G\le 2|P|+\frac{E(P)+2O(P)}{M}.                    \tag{457}
$$
This uses (455) with the stronger sign count just proved. It does not assert that a source cover always costs only one copy per site. The same estimate holds with $E$ counting length-$\lceil k/2\rceil$ progressions of step twice odd, and for $k\ge7$ with $O$ counting odd-step four-term progressions. Use the larger blocks consistently, paying any one of their specified copies. No even-step error term remains.

#### CP.3 · A necessary condition on actual shorter progressions

Use the BF.3 modulus $p$ and height list $Q=H_p$, with $M=m$. Trim the source and make the common deletion of BF.3. The removed count is $o(\delta g)$ by AZ.4 and (267), so $G\ge(2-o(1))\delta g$. For any $|P|\le\delta g/4$, (457) requires
$$
                 E(P)+2O(P)\ge (3/2-o(1))M\delta g.             \tag{458}
$$
One may use the longer progressions above. One may also count only blocks with at least one passing extension in the full trimmed source. Each such block in the residual sum still needs to avoid $P$. For the weighted expression $2M|P|+E(P)+2O(P)$ there is a minimizing choice for which every residual site has weighted degree at most $2M$, since adding a site of greater degree lowers the expression.

This replaces the two separate estimates sought after (451) by a sufficient single test on the original source. The factor $M$ is paid for by taking the BF modulus, with its density hypothesis. The shorter progressions can be numerous in a $k$-free set, and no upper estimate contradicting (458) is established. The changed lift does not directly bound (259) and the five-position argument does not cover $k=3,4$.

The finite check decodes both step classes for lengths five through thirteen, odd shifts through 31 and positive steps through 80, with four initial residue choices. It checks the displayed candidates on 23,040 odd-step and 11,520 even-step words before imposing source membership.

A second check uses seeded random sources injective modulo 17, retaining only free sources for lengths five through seven. After a random preliminary site deletion it verifies the triple-based physical payments in (457) at shifts 17, 51 and 85. The 3,084 lifts contain 225 progressions before the final payments and none after. These samples do not test the asymptotic hypothesis.
