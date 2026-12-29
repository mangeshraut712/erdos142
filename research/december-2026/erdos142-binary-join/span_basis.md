### A short signed sum at every prime, without a list size restriction

Use the rank jump, boundary offsets and selected labels of the modular relation below, for any $k\ge3$. Let $q\ge5$ be prime with $H=jq<b/2$ and $q\nmid j$. Let $U$ contain the boundary offsets and **both** the center residue and increment of each selected label. Choose any maximal dissociated subset $P\subset U$, meaning that no nonzero combination with coefficients in $\{-1,0,1\}$ vanishes. Write $p=|P|$. Then
$$
 b\equiv\sum_{t\in P} h_t t\pmod q,\qquad
 |h_t|<1024\max(1,p),\qquad p\le\log_2 q.
$$
Thus at most $1024(\log_2 q)^2$ signed summands from $U$ suffice counting repetitions, even for arbitrarily many labels. This version enlarges the allowed residues compared with the increment-only label rule below.

**Proof.** The subset sums of $P$ are distinct. Maximality expresses every member of $U$ as a signed sum from $P$ with each coefficient of magnitude at most one. Suppose the conclusion fails. Apply the sine weight calculation below to $P$ with $M=1024\max(1,p)$, retaining all multipliers. That calculation up to the exclusion step needs no size hypothesis on $q$. It gives an $a$ with
$$
 \theta=\{ab/q\}\in[1/8,1/2],\qquad
 S=\sum_{t\in P}\|at/q\|<1/64.
$$
If $a=j^{-1}$, replace it by $2a$ when $\theta\le3/8$ and by $3a$ otherwise. Either replacement avoids the forbidden residue. The resulting multiplier $a'$ (unchanged if already allowed) has
$$
 \theta'=\{a'b/q\}\in[1/8,3/4],\qquad
 \|a'u/q\|<3/64\quad(u\in U).
$$
Indeed doubling in the first case gives a phase in $[1/4,3/4]$ and tripling in the second gives a fractional part in $(1/8,1/2]$.

Fix $c=1/8$. Under the phase map below, left boundary phases are within $3/64$ of $c$ and right ones within $3/64$ of $c+\theta'$, with no wrap. The groups are strictly ordered since $6/64<1/8$. Every selected center phase lies within $3/64$ of $c$, so its distance from zero exceeds $5/64$. Each selected increment has norm below $3/64$, ruling out either nonzero carry simultaneously on every label. Tuples discarded for equal residues already have zero carry on their chosen triple. The map therefore shortens the span and preserves freeness and cardinality, contradicting the rank jump.

**When does this force a label?** Let $V$ consist only of boundary offsets and $D=\lfloor1024(\log_2 q)^2\rfloor$. If $b$ is outside the sums of at most $D$ signed members of $V$, every admissible selection must contribute a label to the representation. Conversely if $V$ already contains a basis of signed binary digits $1,2,4,\ldots,2^{\lfloor\log_2 q\rfloor}$, even the boundary alone represents every residue in at most $1+\lfloor\log_2 q\rfloor$ terms. This is a sufficient arithmetic example, not a claim about actual maxima. No lower bound on the number of disjoint labels or upper bound in (259) follows.
