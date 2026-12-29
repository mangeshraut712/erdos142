### AY. A prime-weight test on one actual shorter optimizer

This gives a lower bound in the requested direction using the **same occupied sites** for an entire union of prime intervals. It also proves a necessary condition on every exceptional B1 sequence. A single cheap repair would now suffice. The proof does not show such a repair exists.

#### AY.1 · A lift with recoverable residue labels

Take any prime $P>3$, $n=\lceil N/P\rceil$ and a positive integer $h$ coprime to $P$. For a residue $0\le i<P$ use least nonnegative representatives and set
$$
       a_i=(i^2\bmod P)+4P(i^3\bmod P),\qquad
       b_i=i+3P a_i,\qquad B_h=P+h\max_i b_i .
$$
In particular $B_h\le P+13hP^3$. Consider the $P(P-1)$ residue sequences $i_j=i_0+jd\bmod P$ with $d\ne0$, $0\le j<k$. Put
$$
 L_j=\frac{b_{i_j}+b_{i_{j+2}}-2b_{i_{j+1}}}{P}
               \qquad(0\le j<k-2).
$$
These integers are bounded in absolute value by $26P^2$. Each $L_j$ is nonzero. More precisely $L_0$ alone recovers the first midpoint label and the unordered pair of its neighbor labels. If $k\ge4$, the first two values recover the whole oriented label sequence.

**Proof.** Let $c=(i_0+i_2-2i_1)/P\in\{-1,0,1\}$. In $L_0=c+3(a_{i_0}+a_{i_2}-2a_{i_1})$ reduction modulo three determines the signed carry, after which $(L_0-c)/3$ determines the integer second difference of $a$. Its square-digit part lies between $-2(P-1)$ and $2(P-1)$, hence is uniquely recoverable modulo $4P$. Subtraction then gives the cube-digit part. Modulo $P$ these two second differences are $2d^2$ and $6i_1d^2$. The former is nonzero, and division of the latter by three times the former recovers $i_1$. This proves nonvanishing and leaves only the two directions for $d$. Applying the same argument to $L_1$ recovers $i_2$ and then $d$ when $k\ge4$.

For $Y\subseteq[n]$ let $D_h(Y)$ count the **ordered** words $(y_0,\ldots,y_{k-1})\in Y^k$ satisfying
$$
         y_j+y_{j+2}-2y_{j+1}=-hL_j\quad(0\le j<k-2)            \tag{225}
$$
for some single sequence of labels as above. Count each word just once even when more than one label sequence works. Repeated sites are allowed. For triples this is a union of signed second differences.

Place the $P$ copies of $Y$ at the integer positions
$$
                      Py+h b_i\quad(y\in Y,\ 0\le i<P).
$$
They are disjoint since reduction modulo $P$ recovers $i$. Every progression with constant label comes from an ordinary one in $Y$, for a total $P e_k(Y)$. Every other progression gives (225) in either orientation. Each ordered word admits at most two label sequences by recovery from $L_0$, and the labels and word together determine every target site. Each actual mixed progression has two distinct oriented descriptions even when its source word is palindromic. Hence the number of mixed progressions is at most $D_h(Y)$, with no multiplicity factor depending on $P$. At most $B_h$ sites are outside $[N]$ since $Pn-N<P$ and all coordinates are nonnegative. Discarding these sites cannot create edges.

#### AY.2 · A sufficient lower bound and its exact quantifiers

Fix $1\le v\le H$, $t\ge1$, $w=v/t$, $F=C_v(N)$, $c=\eta\Delta>0$. Take **any one** genuine optimizer $Y$ of $C_w(n)$. Define the cost of deleting common sites from its copies by
$$
    K_h(Y)=\min_{S\subseteq Y}
                   \left(P|S|+\frac{D_h(Y\setminus S)}w\right).
$$
The lift yields
$$
          P C_w(n)\le C_w(N)+B_h+K_h(Y).                         \tag{226}
$$
Indeed keep $Y\setminus S$ in every copy, count the lost sites and use $P e_k(Y\setminus S)\le P e_k(Y)$. Compare the clipped set with the unrestricted score at $N$ and minimize. One could subtract the ordinary-edge saving from the cost for a stronger test.

Fix $0<\epsilon<1$ and assume $(1+\epsilon)P\le N$. Put
$$
 \mathcal I=\{p\text{ prime}:p\lceil P/p\rceil\le(1+\epsilon)P\}.
$$
Then
$$
 \boxed{\displaystyle
 B_h+K_h(Y)<\frac{F-c}{1+\epsilon}-C_w(N)
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\in\mathcal I}\log p .}                     \tag{227}
$$
In fact all these primes qualify at $v$. Split the rows modulo $p$ into at most $p\lceil P/p\rceil$ pieces of length at most $n$. The optimized row sum is at most $(1+\epsilon)P C_w(n)$ by subadditivity. Use (226). The interval calculation of AN.1 gives the lower bound $(K_\epsilon+o(1))P$ on the right as $P\to\infty$, where $K_\epsilon=\epsilon(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}1/j)$.

The common price yields the sharper sufficient contradiction threshold
$$
          \sum_{p\in\mathcal I}\log p\ \ge\
                    \frac{t d_v}{d_v+c}\log N,\qquad
                    d_v=e_k(B)/v,\quad B\text{ optimal at }v .   \tag{228}
$$
Here assume $F>r_k(N)$ so $d_v>0$. Indeed each certified prime would require $t e_p(B)/v>d_v+c$ by restricting $B$. Sum with weights $\log p$ and count divisors on the same steps. Thus when (228) holds the strict premise of (227) is impossible, for **every** optimizer $Y$ and **every** allowed $h$. This argument does not require a single $Y$ to optimize unrelated lengths or a row of $B$ to be optimal.

#### AY.3 · What B1 failure forces in actual shorter sets

At any of the original B1 lengths write $F=C_H(N)$ and choose a fixed $0<\tau<1$ with $r_k(N)\le(1-\tau)F$ eventually. Such a $\tau$ exists by B1. Let $1\le w\le H$ satisfy $C_w(N)\le(1-\tau)F$, for example $w=1$, and put $t=H/w$. Take $\eta=\tau F/(4\Delta)$ and $\epsilon=\tau/4$. For **every** prime $P>3$ with
$$
       2t\log N/K_\epsilon\le P\le(\log N)^A
$$
where $A$ is any fixed constant, (228) holds for large $N$ by AN.1. A sufficiently large $A$ makes this range nonempty. For every optimizer $Y$ of $C_w(\lceil N/P\rceil)$ and every $h$ coprime to $P$ with $B_h\le\tau F/4$ one has
$$
         K_h(Y)\ge\tau F/4,\qquad
 |S|\le\frac{\tau F}{8P}\quad\Longrightarrow\quad
         D_h(Y\setminus S)\ge\frac{\tau w F}{8}
                      \quad(S\subseteq Y).                       \tag{229}
$$
Indeed $(1-\tau/4)/(1+\tau/4)\ge 1-\tau/2$. Take the contrapositive of (227) with (228) and subtract the clipping allowance. The available height interval grows as $N^{1-o(1)}$ since $F\ge r_k(N)=N^{1-o(1)}$ and $P$ is polylogarithmic. At $w=1$ this covers **every maximum progression-free set** on the shorter interval.

There is a joint incidence consequence for each height. Take any inclusion-maximal collection of distinct words (225) in $Y$ in which a site belongs to at most $\lceil wP\rceil$ words, counting it once in a word even when repeated. Its size is at least $\tau w F/(8k)$. Otherwise fewer than $\tau F/(8P)$ sites are saturated since each word uses at most $k$ sites. Remove exactly those sites. Every remaining word was already chosen by maximality, contradicting (229). With cap one the same argument gives at least $\tau F/(8kP)$ disjoint words. The collections for different heights need not be disjoint.

#### AY.4 · Distinct sources for triples and simultaneous tests of many heights

For triples the repeated-site allowance can be removed at almost all heights in **each sufficiently long arithmetic progression of admissible heights**. The exceptional set may depend on that progression and on $Y$. Keep AY.3 and take any arithmetic progression $\mathcal A$ of $M\ge\exp((\log\log N)^{10})$ positive heights satisfying $B_h\le\tau F/4$. Assume they are all coprime to $P$, or the stride is coprime to $P$ and we discard heights divisible by $P$. In the latter case at most $M/P+1=o(M)$ heights are discarded.

For all but $o(M)$ heights there is $Z_h\subseteq Y$ of size $o(F/P)$ such that every word (225) in $Y\setminus Z_h$ has **three distinct sites**. The deletion bound in (229) still holds there for every further deletion of at most $\tau F/(16P)$ sites. In particular any maximal collection of these distinct-site words with site capacity $\lceil wP\rceil$ has size at least $\tau wF/48$, by the saturation argument. This last estimate is uniform for the indicated $w$.

**Proof.** A repeated-site word has two distinct entries $x,y$ since $L_0\ne0$. They satisfy $2(y-x)=jh$ with $0<|j|\le52P^2$. Delete both sites of every such pair for the chosen $h$. Fix $x$ and $j$ and vary $h$ in $\mathcal A$. The integral positions $x+jh/2$ lie in a progression of at most $M$ terms by taking the allowed parity, with each position used once. Its intersection with $Y$ has degree at most $w$ in the triple hypergraph by single-site deletion optimality. A greedy free subset has size at least the intersection size divided by $1+2w$, since one chosen site and all its partners remove at most $1+2w$ sites per round. Rescale the progression and use the [Bloom–Sisask bound for triples](https://arxiv.org/abs/2309.02353) to bound the intersection by
$$
        (1+2w)r_3(M)\le (1+2w) M\exp(-c_1(\log M)^{1/9}).
$$
The same greedy argument gives $|Y|\le(1+2w)r_3(n)\le(1+2w)F$. Consequently the mean number of deleted sites divided by $F/P$ is
$$
 O\!\left(P^3(1+2w)^2 \exp(-c_1(\log M)^{1/9})\right)=o(1).
$$
The exponent dominates $\log\log N$ and $P,w$ are at most polylogarithmic. Markov's inequality gives the asserted simultaneous deletion for each good height. Apply (229) with $Z_h$ included in the deletion. The upper bound here controls repeated sites only. It leaves the main distinct-site count open.

**Many heights without double counting.** For all $k$ let $X=\lfloor\tau F/(128P^3)\rfloor$. Every prime $h\in[X,2X]$ satisfies the clipping condition eventually and exceeds $26P^2$. The word lists for two different such primes are disjoint, since equality of their first defects would imply $h L_0=h' L'_0$ with $0<|L'_0|<h$. Hence for every common deletion $|S|\le\tau F/(8P)$ there are at least
$$
                (1-o(1))\frac{X}{\log X}\frac{\tau w F}{8}
$$
distinct ordered words in $Y\setminus S$ over these primes. For triples the estimate also holds with distinct entries and deletion limit $\tau F/(16P)$. Indeed the displayed exponential error above, applied to the whole integer interval, is $o((\log N)^{-B})$ for every fixed $B$. Markov's inequality with a threshold tending to zero as $1/\log N$ loses only $o(X/\log X)$ heights. At the remaining primes apply (229) to $S\cup Z_h$. This conclusion counts distinct words. It does not require packings at different heights to avoid using the same vertices.

**What remains.** Finding just one admissible height, shorter optimizer and deletion with a cost strictly below (227) at the weight (228) would settle the contradiction on that sequence. Equation (229) quantifies what has to go wrong with such a construction. A progression-free set excludes zero second differences for triples, whereas (225) has prescribed nonzero differences. No upper bound violating (229) for all failure sequences has been established.
