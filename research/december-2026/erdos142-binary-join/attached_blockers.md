### Keeping three outward completions attached to each localized tuple

In the triple cube selection with both ends trimmed by $4QB$, suppose the localized case below holds. Restrict to the $N\gg_\eta 2^M Dg$ selected tuples $b<a<c$ with endpoint sources $a,c$ and center $b$. Here $h=a+c-2b=q_v t>0$ and $h\le4QB$. Record
$$
 z_1=2a-b,\qquad z_2=2c-b,\qquad z_3=2c-a.
$$
These are three different missing sites in the interval: the extension beyond the larger member of each pair has length less than $h$, and equality of any two would violate distinctness or single-tuple rigidity. Each is blocked by its defining pair. Write $Z$ for their union.

**Two records determine the tuple in fixed positions.** For each pair of recorded positions one has the respective identity
$$
 z_1+z_2=2b+2h,\quad
 4z_1+z_3=5a+2h,\quad
 3z_2-2z_3=b+2h .
$$
Subtract the same identity for another tuple with those two values in those positions. The common exclusions of the cube lemma force the same vertex and coefficient, since the old-site multiplier is at most five and the height coefficients are at most $4B$. They also force equality of the old site on the right. In the first and third cases recover $b$, then $c$ from $z_2$, then $a$ from $h$. In the second case recover $a$, then $b$ from $z_1$ and $c$ from $z_3$. No tuple can occur twice by pair avoidance. Thus two given holes occur together in at most six records without specifying positions.

**A family with simultaneous high multiplicities.** Fix any integer $R\ge1$. Either
$$
 |Z|\ge N/(2R)
$$
or more than $N/2$ records survive with each of their holes occurring in at least $R$ surviving records. Indeed repeatedly remove all records through a hole of positive degree below $R$. The number lost is at most $(R-1)|Z|$. At any surviving hole the designated pairs from incident records are all distinct. For fixed $z$ the pairs $u<v$ with $2v-u=z$ form disjoint paths, so at least $R/2$ of these pairs can be selected disjointly.

More quantitatively, for any $s$ surviving holes the union of their incident records has size at least $sR-6\binom{s}{2}$ by the two-position calculation, and at least $sR/3$ by incidence counting. Even if one wants to insert only these $s$ holes, one needs at least $R/2$ old deletions as soon as $s>0$. In particular no insertion of at most $R/2$ such holes can improve the rank. This conclusion uses the original selected pairs throughout, with no regrouping. It does not add the individual deletion bounds across holes or show either alternative impossible.

[Arithmetic check](../erdos142-binary-join/attached_blockers.py) · [Output](../erdos142-binary-join/attached_blockers.log) verify the three identities for every increasing triple in [0,100].
