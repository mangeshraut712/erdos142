### Forcing all k−2 independent second differences

Under the hypotheses of the independent-offset lemma below, strengthen the size condition to $m^{k-2}=o(\Delta)$ and allow a larger fixed $C_k$ in $r_k(C_k m q)=o(\Delta)$. Then **another $m^{k-2}$ requirements** can be imposed simultaneously with all the earlier ones at the same per-family size $W$, without any pair repeated. They have nonzero second differences throughout. The exponent is the full dimension of a length-$k$ word modulo its starting point and linear trend. This applies even when $k-1$ is composite.

**Rows.** Fix a prime $P>k$ independent of $n$, and choose $P\ne q$ (in the intended range $q>P$). For $z=(z_2,\ldots,z_{k-1})\in\{0,\ldots,m-1\}^{k-2}$ put
$$
 F_z(i)=\sum_{j=2}^{k-1}z_j i^j,\qquad
 b_i=i+P(Tm\,8^i+F_z(i)),\quad 0\le i<P .
$$
Write $C$ for an integer such that all earlier normalized gap ranges are at most $Cm$. Put $B=\sum_{j=2}^{k-1}P^j$ and take $T=16(B+C+2)$. Use the rows $Px+qb_i$ for $x\in Y$, enlarging $C_k$ beyond $P(2+T8^P+B)$. They are disjoint modulo $P$. The same rank comparison forces at least $\lfloor P/2\rfloor\Delta-o(\Delta)$ deletions. A progression cannot stay in one row, and hence its row labels $i_s$ progress modulo $P$ with nonzero step and are distinct.

For a source word $x_s$, use $\nabla^2 u_s=u_s-2u_{s+1}+u_{s+2}$. Then
$$
 -\nabla^2 x_s/q
 =Tm\,\nabla^2(8^{i_s})+\nabla^2 F_z(i_s)+(\nabla^2 i_s)/P .
$$
The last two terms together have absolute value below $Tm/2$, since $0\le F_z(i)<Bm$ and $|\nabla^2 i_s|<2P$. The leading integer $\nabla^2(8^{i_s})$ is nonzero and determines the middle label and unordered endpoint labels. Indeed distinct labels give coefficients $1,-2,1$, and the difference between two coefficient arrays has entries of magnitude at most four, so reduction modulo eight and division successively give uniqueness. Thus each normalized absolute second difference exceeds $Cm$, separating these words from all previous families. This also excludes constant sources. By injectivity modulo $q$ and the nonzero affine modular step all sources are distinct.

**Recovery without knowing the labels.** Round the displayed quantity divided by $Tm$ to recover each leading integer. For $k\ge4$ the successive middle labels determine the interior labels and hence both ends. For $k=3$ either endpoint order gives the same second difference of each polynomial. Subtracting the known terms leaves the system with matrix
$$
 M_{s,j}=\nabla^2(i_s^j),\qquad 0\le s<k-2,\quad 2\le j<k .
$$
This square integer matrix is nonsingular even modulo $P$. In that field the labels are $u+vs$ with $v\ne0$. Column $j$ evaluates a polynomial of degree $j-2$ with leading coefficient $j(j-1)v^j\ne0$. Evaluation on $k-2$ distinct arguments is invertible. Consequently the integer vector $z$ is uniquely recovered over the rationals, even when $m>P$. Reversing the source word only reverses the row sequence and still gives the same vector.

**Packing.** Removing all $P$ copies per used site in a maximal source matching gives at least $(\lfloor P/2\rfloor\Delta-o(\Delta))/(Pk)$ witnesses, again enough for $b=\lfloor3\Delta/(10k)\rfloor$. With the old and new families together each oriented position pair still specifies at most one requirement by interpolation and recovery. The degree and priority argument below therefore gives the stated simultaneous selection. In particular at least $Wm^{k-2}$ different modular windows are needed just for these new tests. A fixed bound on normalized second differences of order $m$ permits only $O_k(m^{k-2})$ integer vectors, so increasing the exponent by encoding more parameters in these same differences is impossible. This counts distinct tests, not the number of possible windows per test. The latter remains uncontrolled for (259).

[Finite recovery check](../erdos142-binary-join/full_dimension.py) · [Results](../erdos142-binary-join/full_dimension.log) cover 41,000 label and vector cases, including parameters larger than the label prime.
