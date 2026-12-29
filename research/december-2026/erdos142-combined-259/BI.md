### BI. Which crossing words can share a pair?

Work on the injective source of BF. Take $\gcd(q,((k-1)^2)!)=1$ for the three-site statement below. This still leaves $\gg_k Q$ choices in BF.1 by restricting to $q\equiv1$ modulo that fixed factorial. The other statements need only $\gcd(q,(k-1)!)=1$.

#### BI.1 · Coprime index distances

Suppose two words at **different** heights contain $x,z$ at respective index distances $d,e$. Then
$$
                            \gcd(d,e)=1.                         \tag{275}
$$
Orient both words from $x$ towards $z$. For any common divisor $a\ge2$, take the sites subdividing those two segments into $a$ equal parts in index space. At part $j$ both words have residue $x+j(z-x)a^{-1}$ modulo $q$. Hence these sites coincide by injectivity. Take $a=\gcd(d,e)$ if this exceeds one. The index strides $d/a,e/a$ are coprime, so at least one is odd. In a mixed word the absolute second difference on three equally spaced indices is zero at even stride and is exactly the height at odd stride. This follows by restoring the target progression, where the row label is constant at even stride and alternates at odd stride. The first three common subdivision sites therefore force both strides odd and the two heights equal, a contradiction.

In particular at most one height uses an even distance. An odd distance $d$ with $3d\le k$ can be extended either to the left or to the right by the same index stride. Indeed, if its first index is $i$ and neither extension fits, then $i<d$ and $i+2d\ge k$, which is impossible. The extending site must have residue $2x-z$ or $2z-x$, so there are at most two heights from all these short odd distances together. Define $p_k$ as the largest cardinality of a set of pairwise coprime odd integers in $(k/3,k-1]$. We have
$$
              D_{\{x,z\}}\le D_k:=\min(k,3+p_k).                \tag{276}
$$
Indeed choose one witnessing distance for each active height and apply (275) to all the remaining long odd distances. In (268) and (269) one can replace the factor $k$ multiplying a cost or demand by $D_k$. For instance at $k=10$ the only long odd distances are $5,7,9$, giving $D_k=6$. The bound does not claim these distances are simultaneously attainable.

#### BI.2 · Three common sites force the same height

Suppose that three sites occur in both words. In the first word put them in index order with successive offsets $0<u<v$ from the first of the three. In the second word use the same site labels, with signed offsets $u',v'$ from the corresponding site. The two modular progressions imply
$$
                         q\mid (uv'-vu')a',
$$
where $a'$ is the modular step of the second word. Indeed both $u'a'$ and $v'a'$ give the same residue differences as $u a$ and $v a$ in the first word. The determinant has absolute value at most $(k-1)^2$. To see this even for signed offsets, write it as $u(v'-u')-(v-u)u'$ and use $|v'-u'|,|u'|\le k-1$. A nonzero determinant would be a unit modulo $q$ by the stronger coprimality assumption, contradicting the nonzero step. Thus $u/v=u'/v'$. The reduced denominator is at least two and divides both $v$ and $|v'|$, contradicting (275) if the heights differ. Consequently
$$
 h\ne h'\quad\Longrightarrow\quad |W\cap W'|\le2.              \tag{277}
$$
The proof works for composite moduli and never divides by a possibly noninvertible modular step.

#### BI.3 · Counting residual words after site deletions

Put $K=\binom{k}{2}$. Every pair occurs in at most $K$ distinct **labelled supports** $(h,W)$ over the whole family. Orient a word from the first fixed site to the second. Their two indices determine all residues, hence all coordinates, and the first absolute second difference determines the height. There are $K$ choices of indices. Unlike (276), this argument limits the number of words as well as the number of heights.

For each $h$ and set of sites $C$ let $v_h(C)$ be the number of supports left at that height after deleting $C$. Define
$$
      \psi_h=\min_C\{|C|+v_h(C)/K\}.
$$
Then the exact capped cost satisfies
$$
 \sum_h\min(s,\psi_h)\le U_s\le
 \sum_h\min(s,K\psi_h).                                       \tag{278}
$$
For the lower bound fix retained heights $J$ in (260) and any combined cover there. After its site payments the remaining labelled supports must be hit by pairs, each paying for at most $K$ of them. For the upper bound use a minimizer at each height and pay one additional site per surviving support, or pay the cap instead. Thus (259) with $\epsilon=1$ on this family forces some height at which fewer than $s$ site deletions leave fewer than $K(s-|C|)$ supports. In a minimizer of $\psi_h$ the residual maximum site degree is at most $K$, since deleting a site of larger degree would strictly improve the objective.

For triples this gives a sharper sufficient test after the common deletion is enlarged. If $\psi_h<s$, covering the residual supports one at a time costs at most $3\psi_h<3s$ including $C$. As in BF.4 this fits the common budget, producing a modified instance satisfying (259). For $k=3$, $\psi_h<s$ is therefore necessary on the original tested instance and sufficient with the permitted enlargement. No equivalence at fixed deletion is asserted.

#### BI.4 · Two checks on the hypotheses

The bound three in (266) for triples is attained on the injective source $\{0,3,11,12,14\}$ modulo five. At parent length 32 the words $(0,3,11),(3,0,12),(0,14,3)$ at respective heights $5,15,25$ all use the pair $\{0,3\}$. This is a subset of a maximum source on 16 sites. The deletion is not claimed to fit a B1 budget.

For (277) one cannot simply replace the stronger coprimality by $\gcd(q,(k-1)!)=1$. Take $k=4,q=5$ and the injective four-term-free source $\{0,1,7,8\}$. At height 5 the target progression is $0,7,14,21$ with sources $(0,1,7,8)$. At height 15 the target progression is $14,15,16,17$ with sources $(7,0,8,1)$. They share all four sites. Here $5$ divides $9!$ but not $3!$. The example concerns the finite injectivity lemma. Neither example supplies a B1 sequence.
