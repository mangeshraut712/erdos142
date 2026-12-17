from pathlib import Path
src=Path('adaptive_cover.tex').read_text()
def part(a,b):
 return src[src.index(a):src.index(b)]
head=src[:src.index(r'\begin{theorem}')]
head+=r'''Put
\[
 \eta=\frac{k-2}{k-1},\quad h=1+\log H,\quad
 J=m^{1-2/k}h^{1/k}.
\]
The letter $H$ denotes the number of maps.
The size $J$ is where $n^2(J/m)^k$ equals $(n/m)^2 h$.

\begin{theorem}\label{geom:menusharp}
There are constants $K,C_0\ge1$ and $c_0,c_1,c_2>0$, depending
only on $k,\delta,C$, with the following property for all
sufficiently large $m$. Suppose $h\le c_0 m^\eta$ and choose
a prime $q$ in the indicated range. Define $L$ and $S_0$ by
\begin{equation}\label{geom:menuprime}
 K h^{1/\eta}\le q\le8K h^{1/\eta},\qquad
 L=\lfloor m/q\rfloor,\qquad
 S_0=\frac{m\,\rho(L)}{h^{1/(k-2)}} .
\end{equation}
Given any list $\mathcal L$ of $H$ balanced maps and any integer
\begin{equation}\label{geom:menurange}
                 C_0 J\le j\le c_1 S_0,
\end{equation}
there is a free set $B\subseteq[m]$ of size $s\asymp S_0$,
$s\ge j$, such that a uniform $j$-subset $A$ of $B$ satisfies
\begin{equation}\label{geom:menudirect}
 \Pr\!\left(\min_{f\in\mathcal L} e_k(f^{-1}(A))
             < c_2 n^2(j/m)^k\right)\le e^{-h}.
\end{equation}
If $h\ge\log m$, one $B$ works for every $j$ in
\eqref{geom:menurange}. One may count only progressions with
$k$ distinct labels.
\end{theorem}

The constants can be chosen to make the range nonempty.
The power of $m$ and the dependence on $h$ at the lower endpoint
are sharp up to constants when $\log H\ge 2\log m$, by
Proposition~\ref{geom:menuconverse} below.
We also record a version normalized entirely at $m$.

'''
sub=part(r'\begin{theorem}',r'\paragraph{Outline of the proof.}')
sub=sub.replace(r'\sigma<(k-2)/(k-1)^2',r'\sigma<\eta')
head+=sub
head+=r'''\paragraph{Outline of the proof.}
Reduction modulo $q$ gives many progressions whose labels have
cyclically free supports, either of size $k$ or of size one.
In each residue choose a random free set of labels. Retain a
random cyclically free collection of residues. An auxiliary
independent coin for each progression lets us estimate the lower
tail even when many progressions share a support. We control the
dependence separately for shared residues and shared labels.

'''
head+=part(r'\subsection{Finding the progressions}',r'Choose a prime')
head+=r'''Choose $K$ large, then $c_0$ small. In \eqref{geom:menuprime},
$q$ and $L$ can be made larger than any required fixed thresholds.
'''
head+=part(r'For example',r'By the restriction on $\sigma$')
head+=r'''For any fixed $K$, $S_0/J\asymp_K L^{2/k}\rho(L)$
tends to infinity as $L$ grows, by the elementary bound
$\rho(L)=L^{-o(1)}$.

For a domain progression $e$, let $S_e$ be the set of residues
modulo $q$ of its labels under a fixed map $f\in\mathcal L$.
We select a family $\mathcal E$ of progressions, each using $k$
distinct labels forming a free set in $[m]$. All $S_e$ will be
cyclically free, of a common size $d$. We obtain one of
\begin{align}
 d=k,&\qquad |\mathcal E|\gg n^2,
 \label{geom:menutype1}\\
 d=1,&\qquad |\mathcal E|\gg n^2/q .
 \label{geom:menutype2}
\end{align}

'''
mid=part(r'Here is the construction.',r'\subsection{Random marks inside a residue}')
mid=mid.replace(r'''keep these, discarding groups
of weight below $\epsilon n^2/(2q^k)$. There are at most
$q^k$ groups. This gives''',r'''keep these.
This gives''')
mid=mid.replace(r'O_{k,C}(L n/m)=o(L^2)',r'O_{k,C}(L n/m)=O_{k,C}(L^2/q)')
mid=mid.replace('The two lengths are $L=n/q+O(1)$ and $M=m/q+O(1)$,\nwith $L\\ge(1+\\delta/2)M$ for large $m$.',r'''The lengths are $L'=n/q+O(1)$ and $M'=m/q+O(1)$,
with $L'\ge(1+\delta/2)M'$ for large $L$.''')
mid=mid.replace('[M]',"[M']").replace('L^2',"(L')^2").replace('(L n/m)',"(L' n/m)")
mid=mid.replace(r'Choose $\kappa$ so that',r'First take $\kappa$ so that')
mid=mid.replace(r'))$. This gives',r'))$, then take $K$ sufficiently large. This gives')
head+=mid
head+=r'''\subsection{Independent choices inside each residue}

Let $P$ be a prime between $2(L+1)$ and $16(L+1)$. A free
set $A_0\subseteq[L]$ of size $r_k(L)$ is cyclically free in
$\mathbb F_P$ since its integer second differences have magnitude
below $P$. Write $\nu_0=|A_0|/P\asymp\rho(L)$.
For the moment choose any
\begin{equation}\label{geom:menualpha}
             L^{-2/k}\le \nu\le\nu_0 .
\end{equation}
Take $L$ sufficiently large for this interval to be nonempty.

Each residue gets its own independent random mark. In a residue
index the labels in increasing order and use the random phases
of Lemma~\ref{geom:distribution} on these indices. Choose uniformly
an admissible digit set of size between one and $k$, with the same
fixed digit count as there. Omit the spare digit and size check.
In each chosen digit use an independent uniform pair
$(a,b)\in\mathbb F_P^*\times\mathbb F_P$. An index $x$ in that
digit receives a full mark if $ax+b\in A_0$ modulo $P$. Thin full
marks independently, one coin per label of probability $\nu/\nu_0$.
All full marks in one residue form a free set by digit admissibility
and cyclic freeness. The indices in one residue range through
$[L]$ or $[L+1]$, so distinct indices stay distinct modulo $P$.

Call $e\in\mathcal E$ marked if all its labels survive this
thinning and within each residue use pairwise distinct digits.
By the difference test of Lemma~\ref{geom:distribution} and
the independent affine choices, its probability of being marked
is between $b_0\nu^k$ and $\nu^k$ for a fixed $b_0>0$. Indeed
the labels in each residue form a free set after reindexing.
If $e,f$ share exactly $t$ labels, the probability both are
marked is at most $\nu^{2k-t}$. Condition on all digits and
choices of admissible sets. Provided both distinctness tests
pass, each affine map is tested on at most two distinct indices.
Their ordered images are uniform distinct points. The chance of
two full marks there is
$|A_0|(|A_0|-1)/(P(P-1))\le\nu_0^2$.
Multiply over the independent maps and thinning coins.

\subsection{A lower tail by auxiliary coins}

Choose residues independently with probability
$p=\zeta q^{-1/(k-1)}$, independently of the marks.
Let $\mathcal G$ be the event that no nonconstant modular
progression is entirely chosen. For this one map count
\[
 X=\sum_{e\in\mathcal E}
   \mathbf1_{\{e\ \text{marked and all of } S_e\ \text{chosen}\}} .
\]
We claim
\begin{equation}\label{geom:menucond}
 \Pr\big(X<c_3 p^d\nu^k|\mathcal E|\mid\mathcal G\big)
          \le \exp(-c_4 q^\eta).
\end{equation}
Here and below $c_3,c_4$ are fixed positive constants independent
of $K$ and $L$. Choose a small fixed $\lambda>0$. Give every
$e\in\mathcal E$ an independent activation coin of probability
\[
      a=\lambda q^2/(n^2\nu^k)\le\lambda,
\]
where $n\ge qL$ and \eqref{geom:menualpha} give the inequality.
Let $A_e$ denote activation and the event counted in $X$.
Our test events consist of all $A_e$ and each forbidden event
on a distinct nonconstant modular progression set. Supports
are sets of residues. Events on disjoint supports use disjoint
random variables.

\paragraph{A conditioning estimate.}
A residue lies in $O_k(q)$ forbidden sets and a pair lies in
$O_k(1)$, by specifying positions. A residue has $O_C(n/q)$
preimages and a label has $O_C(n/m)$. Any two specified
positions determine a progression. Thus for $d=k$, at most
$O(n^2/q)$ candidate progressions meet a given residue and
$O(n^2/q^2)$ meet a given pair. For $d=1$ the latter bound
applies already to a single residue. The sum of probabilities
of test events at any residue is therefore
\[
 O\!\left(qp^k+\lambda(qp^k+p)\right)\le1/(8k)
\]
for $\zeta,\lambda$ small enough.

For a family $\mathcal D$ of tests let $\mathcal D^-$ mean
avoidance of all of them. For $B$ equal to a test event or
the intersection of two test events,
\begin{equation}\label{geom:cond2}
              \Pr(B\mid\mathcal D^-)\le 2\Pr(B).
\end{equation}
We induct on $|\mathcal D|$, the assertion being immediate
for the empty family. Write $\mathcal D_0$ for the tests with
support disjoint from that of $B$ and
$\mathcal D_1=\mathcal D\setminus\mathcal D_0$.
If $\mathcal D_1$ is empty use independence. Otherwise, by
induction and a union bound, conditional on $\mathcal D_0^-$
the probability of $\mathcal D_1^-$ is at least
$1-2(2k)/(8k)=1/2$. This proves \eqref{geom:cond2}.
Avoidance has positive probability by choosing no residues.

\paragraph{Counting overlaps.}
Order the candidates. For $e$ take $\mathcal D$ to consist
of the forbidden events and all earlier $A_f$.
Split it as above relative to $A_e$. By independence and
\eqref{geom:cond2},
\[
 \Pr(A_e\mid\mathcal D^-)
   \ge \Pr(A_e)-2\sum_{T\in\mathcal D_1}\Pr(A_e\cap T).
\]
We bound the sum divided by $\Pr(A_e)$.
Forbidden events meeting $S_e$ once cost $O(qp^{k-1})$.
Those meeting it at least twice cost $O(p)$ since $S_e$ is
cyclically free and each such event needs at least one new bit.

For earlier $A_f$, call the overlap weak if $d=k$ and the
supports share exactly one residue. All other nonempty
overlaps are called strong. The numbers of candidates of
each type are bounded, up to fixed factors, as follows.
\[
 \begin{array}{c|cc}
 \text{shared labels} & \text{weak}&\text{strong}\\ \hline
 0 & n^2/q & n^2/q^2\\
 1 & n^2/m & n^2/(mq)\\
 \ge2 & n^2/m^2 & n^2/m^2
 \end{array}
\]
For the middle entry on the right fix the common label and
a second position whose residue belongs to $S_e$. This second
position exists also for $d=1$. For the last row specify two
labels. Only an upper estimate is used.

For $t=0,1$ shared labels, the probability ratio for a single
candidate is at most
$b_0^{-1}a\nu^{k-t}$, with a further factor $p^{k-1}$ in
the weak case. This follows from the joint mark bound and
independence of the bits. For $t\ge2$ use simply $a$.
The three rows thus cost, respectively,
\[
         O(\lambda),\qquad
         O(\lambda/(L\nu)),\qquad
         O(\lambda/(L^2\nu^k)).
\]
Here $qp^{k-1}=\zeta^{k-1}$ and
$L\nu,L^2\nu^k\ge1$. Choose $\zeta$ first and $\lambda$
second so the entire sum of ratios, including forbidden
events, is at most $1/4$.

Each step now has conditional success probability at least
$b_0ap^d\nu^k/2$. Multiplying the successive failure
probabilities shows
\[
 \Pr(\text{no }A_e\mid\mathcal G)
       \le \exp(-b_0 ap^d\nu^k|\mathcal E|/2).
\]
Given the marks and chosen residues, the left event has
probability $(1-a)^X\ge\exp(-2aX)$ over the coins. Comparing
these bounds proves \eqref{geom:menucond} with $c_3=b_0/8$,
since $ap^d\nu^k|\mathcal E|\gg q^\eta$ in both
\eqref{geom:menutype1} and \eqref{geom:menutype2}.

'''
Path('direct_head.tmp').write_text(head)
head+=r'''\subsection{Cardinality and exact sampling}

Let $Y$ count the chosen residues. We have
\begin{equation}\label{geom:menuscount}
 \Pr(Y\notin[pq/2,2pq]\mid\mathcal G)\le2\exp(-pq/16).
\end{equation}
In fact the probability of $\mathcal G$ is at least the
product of the individual avoidance probabilities. To see this,
forcing some bits to one only decreases the probability of avoiding
earlier forbidden events. Hence the conditional probability of the
next forbidden event is at most $p^k$. This gives
$\Pr(\mathcal G)\ge\exp(-O_k(q^2p^k))\ge\exp(-pq/16)$
after reducing $\zeta$ if needed. Before conditioning, Markov's
inequality applied to $2^{-Y}$ and $2^Y$ gives a combined bound
$2\exp(-pq/8)$. Division proves \eqref{geom:menuscount}.

Let $B$ be the set of full marks in chosen residues. Conditional
on $\mathcal G$ it is free since any progression must be
constant in residue. For any choice with $pq/2\le Y\le2pq$,
the number of available labels is between $pm/4$ and $4pm$.
Each gets a full mark with probability between fixed multiples
of $\nu_0$ and any pair with probability at most $\nu_0^2$.
Consequently $\mathbb E|B|\asymp p m\nu_0$ and
$\mathbb E|B|^2\ll(p m\nu_0)^2$ by the same affine calculation.
Here $p m\nu_0\to\infty$ uniformly, since
$p m\nu_0\asymp q^\eta L\rho(L)$ and $m\to\infty$.
By Cauchy--Schwarz for the lower bound and Markov for the upper,
there are constants $0<b<1<B_1$ such that
\begin{equation}\label{geom:menufullsize}
     b p m\nu_0\le |B|\le B_1 p m\nu_0
\end{equation}
has probability bounded below by a positive constant given
$\mathcal G$. We used \eqref{geom:menuscount} for the residues.
These constants can be fixed before increasing $K$.

Take $K$ sufficiently large and $c_0$ sufficiently small.
For a prescribed $j$ in \eqref{geom:menurange} put
\[
        \nu=\frac{j}{2B_1 p m}.
\]
This satisfies \eqref{geom:menualpha} and makes $j\le |B|$
in \eqref{geom:menufullsize} upon taking $C_0$ large and
$c_1$ small. Indeed $p m L^{-2/k}\asymp_K J$ and
$p m \nu_0\asymp_K S_0$. The threshold on $L$ may be
increased once more by reducing $c_0$.

By \eqref{geom:menucond}, outside an event of conditional
probability $H\exp(-c_4 q^\eta)$, all maps simultaneously
have at least
\[
       c_3 p^d\nu^k|\mathcal E|
                 \gg n^2(p\nu)^k\gg n^2(j/m)^k
\]
progressions in the inverse image of the thinned set, with
distinct labels. For $d=1$ we used $qp^{k-1}=\zeta^{k-1}$.
The probability estimate is over the residues, full marks and
thinning coins, given $\mathcal G$.

Conditional on the residues and full marks let $F_j$ be the
failure probability over the thinning coins. By Markov's
inequality, $\Pr(F_j>e^{-h}/2\mid\mathcal G)$ is at most
$2e^h H\exp(-c_4 q^\eta)$. Since $q^\eta\ge K^\eta h$,
we can ensure this is smaller than half the fixed probability
of \eqref{geom:menufullsize}. When $h\ge\log m$ we can do
so even after summing over all $j\le m$ in the range. Thus
choose full marks and residues achieving \eqref{geom:menufullsize}
and $F_j\le e^{-h}/2$ for the required sizes.

For this choice the thinning is a Bernoulli subset of $B$
of expected size at most $j/2$. Condition on having at most
$j$ sites, which costs a factor at most two in the failure
probability. Fill to size $j$ uniformly from the remainder.
The result is a uniform $j$-subset by symmetry, and edge counts
only increase. This proves Theorem~\ref{geom:menusharp}.

\begin{proof}[Proof of Theorem~\ref{geom:menusmain}]
For $\log H\le m^\sigma$ and $\sigma<\eta$ we have
$L\gg m^{1-\sigma/\eta}$ and $\rho(m)\le 2\rho(L)$ by
partitioning $[m]$ into intervals of length at most $L$.
Consequently an integer $s$ comparable to
$r_k(m)h^{-1/(k-2)}$, with a sufficiently small fixed
factor, belongs to the range \eqref{geom:menurange}.
For the lower endpoint use $\rho(m)=m^{-o(1)}$ and
$L^{2/k}\gg m^{2(1-\sigma/\eta)/k}$. Choose a successful
$s$-set from \eqref{geom:menudirect} and rename it $B$.
This proves \eqref{geom:menusbase} and \eqref{geom:menussize}.

'''
head+=src[src.index('Finally sample'):]
head+=r'''\end{proof}

\subsection{Sharpness at the smaller sizes}

\begin{proposition}\label{geom:menuconverse}
Let $2\log m\le\log H\le m^\eta$ and $m$ be sufficiently large.
For $n=2m$ some list of $H$ maps with exactly two preimages
per label has the following property. For every set $A\subseteq[m]$
of size at most $c J$, some map on the list has free inverse
image of $A$. The constant $c>0$ depends only on $k$.
\end{proposition}
\begin{proof}
Take $j=\lfloor cJ\rfloor$. It suffices to handle sets of
size exactly $j$ since each smaller set extends to one of
that size. A uniform balanced assignment with two preimages
per label sends the inverse image of any prescribed $j$-set
to a uniform $2j$-subset of $[2m]$.

For a lower bound on its probability of being free, take
independent bits on $[2m]$ of rate $2j/m$, so their expected
sum is $4j$. The same successive avoidance argument as for
\eqref{geom:menuscount} gives probability at least
\[
 (1-(2j/m)^k)^{4m^2}\ge\exp(-C_k j^k/m^{k-2})
\]
of choosing a free set. The chance of fewer than $2j$
points is at most $\exp(-j/2)$ by Markov applied to two
raised to the negative count. Here
$j^{k-1}/m^{k-2}\ll_k c^{k-1}$ by the upper bound on $H$,
so for $c$ small and $m$ large the latter probability is
at most half the former. Conditional on the size, the
chosen set is uniform. The probability of freeness decreases
with size by nesting. Thus the exact $2j$-set is free with
probability at least
$\tfrac12\exp(-C_k j^k/m^{k-2})\ge H^{-1/3}$ after reducing
$c$ if necessary.

For $H$ independent assignments the chance that at least one
size-$j$ set has no free inverse image is at most
$2^m\exp(-H^{2/3})<1$ by the lower bound on $H$.
\end{proof}

This sharpness statement concerns small witnesses for adaptive
maps. It gives neither a size bound on arbitrary free sets nor
a resolution of uniform supersaturation.
'''
Path('adaptive_direct.tex').write_text(head)
