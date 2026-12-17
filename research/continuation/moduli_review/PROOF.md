# A common lower rate for three-term-progression-free sets

Private audit, 15 December 2026. This is an internal mathematical review and a second proof of the finite-group step. No priority claim or external review is implied.

For a finite abelian group \(G\), let \(r_3(G)\) be the maximum size of a set containing no \(x+z=2y\) with \(x\ne z\). This is exactly the three-distinct-elements convention, including in groups with 2-torsion.

**Conclusion supported by this audit.** For every fixed integer \(m\ge2\),
\[
\liminf_{n\to\infty}r_3((\mathbb Z/m\mathbb Z)^n)^{1/n}/m
  \ \ge\ \mu=562123001/10^9.
\]
In particular \(r_3((\mathbb Z/m\mathbb Z)^n)\ge(0.562123\,m)^n\) for every sufficiently large \(n\) depending on \(m\). No uniform threshold in \(m\) is asserted.

This proof uses the set definitions in [the source](../audit/geometry/geometry_rim.tex), lines 24–211, [the initial rule (3)](../../../output/erdos142_dec13/envelopes.tex) with the specified replacement cuts, and the printed [gate table](../GATE_TABLE.tex). The remaining inputs are the volume certificate reviewed in [VOLUME.md](VOLUME.md) and the local linear inequalities identified below. No integer Behrend theorem or claim about the best known rate is an input.

## 1. The transfer and its exact scope

For each \(d\ge11\) the sets \(F_d\) on the torus of period four have Haar probability
\[
 |F_d|\ge A\mu^d,\qquad A=802533767\cdot10^{-28}.
\]
We use the following weaker property than a quantitative quadratic distance bound. Every finite subset has a real score \(f\) for which \(f(x)+f(z)-2f(y)\ge0\) on all modular midpoints, strictly when \(x\ne z\). The proof in sections 2–4 gives it directly.

Choose \(d\) first. Translate the subgroup \(u\mapsto4u/m\bmod 4\) coordinatewise by a common torus vector. Translation preserves the affine midpoint equation and this map is injective for every \(m\). For a Haar random translation the expected number of hits is \(m^d|F_d|\), by summing the probabilities for each grid point. Some translation has at least this many hits. Let \(B\) be their preimage. Pull the finite score back to \(B\).

Write \(n=qd+s,\ 0\le s<d\). In \(B^q\), partition the words by the multiplicity of each letter. There are at most \((q+1)^{|B|}\) types. One class has at least \(|B|^q/(q+1)^{|B|}\) words. On it the sum of the letter scores is constant. In a progression with distinct endpoint words at least one coordinate defect would be strictly positive and all others nonnegative. Adding contradicts constancy. Concatenation followed by \(s\) zero coordinates is injective and reflects the equation. This argument uses neither division by two nor injectivity of doubling.

The [Lean theorem](TypeTransfer.lean) proves the finite type-class conclusion with a floored lower bound for an arbitrary block \(B\subseteq(\mathbb Z/m\mathbb Z)^d\) and both score hypotheses. The real-valued pigeonhole inequality just used follows immediately from the average size. Even the floor gives the same exponential conclusion when \(|B|>1\). The grid averaging, score construction, volume, padding and limiting steps are written mathematics.

With \(m,d,B\) fixed, \(q/n\to1/d\) and \(|B|\log(q+1)/n\to0\) along all lengths. Hence the normalized liminf is at least \(|B|^{1/d}/m\ge A^{1/d}\mu\) for each \(d\). Let \(d\to\infty\) after this limit. The strict numerical gap to 0.562123 gives the stated eventual bound. Alternatively \(d=64\cdot562123000\) already suffices for strictness since \((1+1/562123000)^{562123000}\ge2\) and \(2^{64}A>1\). This is an existence estimate only.

**Check of the original band proof.** On a fixed grid the least nonzero circular separation is \(4/m\). Under the original stronger potential the defect of a proper coordinate triple is at least \(\delta=(4/m)^2\). Within one half-open bin of width \(\delta/4\), three sums have defect less than \(\delta/2\). There are at most \(1+\lfloor4q(\max f-\min f)/\delta\rfloor\) bins if the first starts at \(q\min f\). This also works with the minimum positive defect on the finite set if there are proper triples. Otherwise the whole product is free. Thus no estimate uniform in \(d\) on the size of the potential is needed.

**An actual failure of a weakened hypothesis.** Modulo four take \(B=\{0,1,2\}\) with scores \(0,0,1\). Every proper triple has strictly positive defect. Yet \((0,2,0),(1,1,2),(2,0,0)\) form a progression with all score sums equal to one. The last column \(0,2,0\) has negative defect. This invalidates a band argument checking proper triples only. It does not apply to the scores proved here. For a stronger test of the type method itself, equal multiplicities force the full defect sum to vanish as proved above.

## 2. Positive wraps with varying parameters

For this part retain the source's real index relation \(v_x+v_z=2v_y\) even for coincident torus endpoints. All slices use the designated representatives. The dimension-one seed lies in \([0,2)\), so no positive wrap occurs. In dimensions two and three use the clipped low and raw high cuts. A wrap needs two high endpoints. Their next coordinates have sum at least twice the raw center cut, hence strictly greater than twice the projected center \(\tau\). Their sum is below six and congruent to \(2\tau\bmod4\), so it equals \(4+2\tau\) and \(\tau<1\). This contradicts the previous exclusion at the indices \(w_x-2,w_y,w_z-2\).

For the later cuts the high and low ranges imply the center is low and two low endpoints are impossible. With two high endpoints the same strict lower bound holds even in the offset window since \(\tau<C<W\) there. The upper bound is \(6<8+2\tau\) since \(\tau>-1\). A negative projected center is in \(P_{j-1}\). A nonnegative one forces both endpoint coordinates above one and itself below one. The high slices of \(P,T\) agree, so use \(T_{j-1}\) in this case. These projected triples preserve all remaining coordinates.

For a mixed positive wrap write \(x\) low, \(z\) high. Then \(w_y<0\), \(w_x>0\) and the family is \(P\). The two raw cuts add to \(2W(v_y,w_y)+3\). On the upper lift \(t_x\ge W(v_x,w_x)+1\), so the next sum lies strictly between \(4+2\tau\) and \(8+2\tau\). On the lower lift \(W(v_x,w_x)-1.45\le t_x<C\), including the extreme offset \(h=-0.110\). Thus \(t_x+t_z=4+2\tau\), \(t=t_x>1+2\tau\), and \(\tau<0.443\). This branch exists only from dimension nine. It necessarily uses the restricted translated free input at \(x\).

Set \(u=\sigma-d(t)/2\). The next sum after undoing the translation satisfies \(s_0+s_z\equiv2u\) and \(2u\ge-\delta_0(t)\). The strict cap on \(\sigma\) gives
\[
 s_z>0.581+3\tau+1.5(C-t)>2u .
\]
The first inequality uses \(w_z-2<1\) and the high cut at \(t_z\). Thus \(s_0+s_z=4+2u\) since its upper bound is six. The lower rim excludes \(L\), and the upper rim or the \(Q\) bound forces \(s_z>1\). The two remaining alternatives give
\[
 a_x+a_z\ge A(t)+1.5(s_0-2)+W(t_z-2,s_z-2)
 =2W(\tau,\sigma)>2\eta .
\]
Both terms are below three, hence the sum is \(4+2\eta\), both terms exceed one, and \(\eta<1\). This rules out \(Q\). For \(R_0=a_x-2,\ Q_0=s_z-2\), both below one, \(R_0+1.5Q_0<1.590+2\eta\). The next sum is at least
\[
 1.074+3\eta-0.086R_0-0.1Q_0\ge2\psi_*(\eta)>2\phi .
\]
The two estimates use \(R_0,Q_0<1\) and the decomposition
\((0.086-1/15)R_0+(R_0+1.5Q_0)/15\), respectively. Again the only possible sum is \(4+2\phi\), with both endpoints above one and \(\phi<1\). The endpoint inputs now lie on the high slices at \(a_x-2,a_z-2\), whose mean is \(\eta\). On the center path the projections \(\sigma,\eta,\phi\) are successive ordinary representatives. A negative projected value would have residue at least its cut plus one, contrary to the caps. The offset rule when reached still sends a projection below one to \(T\). The final positive wrap is therefore forbidden in \(T_{j-4}\). This proves the required exclusion before constructing any scores.

## 3. A separate score proof for the recurrent blocks

For the score proof it suffices to fix the index of a block. Assign finite lists of real coordinates and compare their defects lexicographically. Every midpoint must have zero or lexicographically positive defect, with strictness for distinct endpoints. On any finite subset a finite list becomes a scalar score by weighting successive entries by \(1,\epsilon,\epsilon^2,\ldots\) for small enough positive \(\epsilon\). There are only finitely many triple polynomials and each nonzero one has positive leading coefficient at zero. Zero defects stay zero. Lists from different branches are padded by zeros. A later entry matters only if all earlier defects vanish.

Use squared norm on the seed boxes. In a recurrent block start with \((1-w)_+^2\), then \(w^2\). A high center with any low endpoint has strictly positive first defect. Two high endpoints and a low center are impossible by the exclusion and ranges. A low center with just one high endpoint has a real midpoint in \(w\) by the same exclusion and the lower bound \(w>-0.41\). The first defect is strict by convexity and strict curvature below one. Three high or three low points have real midpoints since each respective interval has width below two. Equality through both entries therefore forces common \(w\). On a high slice append the input score with common index \(w-2\).

On a common low slice the cut and lift rule agree for all three. In the clipped and ordinary windows the projected coordinate lies in a common interval of width at most one, with open top, so its even defect is zero. In the offset window the only possible defects are \(0,\pm2\). A defect of \(-2\) would require opposite endpoint bits, hence sum at least \(1.772+\gamma\), while \(2\tau_y-2<1.772\). Use \(\tau\) then \(\tau^2\) as next entries on low slices. Equality forces common \(\tau\). The endpoint lift bits agree by the original congruence modulo four. The center bit need not agree.

All three inputs are then in a single earlier family at the same parameter, or in the same free set. Translated inputs have exactly the same translation, even if the restricted and unrestricted lifts differ. Undo that translation and append the parent score, using the unrestricted score on its restriction. Distinct endpoints remaining at this stage have distinct preimages. This closes the fixed-index induction. It avoids scalar coefficient choices and any dependence on the sign convention for the linear penalty at a clipped cut.

## 4. Terminal score

Use the source's coordinates \(r,a,\sigma,h_0,q\) and meshes. The first list consists of the unweighted \(\Phi\) hinges in **descending** \(p\) order. Next use the unweighted \(\Psi\) hinges in **ascending** mesh order. Both lists are zero on \(H\). Follow them by \((1-r)^2\) on \(Y\), zero on \(H\), then \(w^2\) on \(H\) or \(a^2\) on \(Y\), and finally the corresponding input score.

Here are the exact facts used from the envelope calculation. The old 31 forms define only the right deletion. The 49 new forms and \(D\) define the interpolated maxima. On their support \(r,a<1/2\) for a positive hinge, their ceiling is \(\min(0.563999,V(a)-p)\), and their parameter slopes have absolute value below two. For the support assertion on the right the old deletion and the linear segments of \(g\) are necessary. Negative \(\sigma\) implies \(a<0.309\), while \(U(r)-1+g(r)\ge0.41226\) on the right. At the mirror points the inequality for \(2R_p+2\nu\) of source lines 362–367 holds at every knot. The [independent rational queries](inputs.py) check these statements directly, in addition to the [integer dual check](../certificates/gate_duals.py). Interpolate the maxima, not their defining planes. Convexity of \(D\) gives the weak inequality on its branch.

* For three \(H\) points the real \(w\) midpoint and square force common \(w\) in the equality case. Then use \(Z\) at the common parameter. For a high center and a low endpoint every preceding hinge defect is nonnegative and the first quadratic is strict. Two high endpoints and a \(Y\) center force \(w_x+w_z=4+2r_y\), then \(t_x+t_z=4+2a_y\) by the high cuts. This violates the exclusion at the projected \(Z\) center.
* Within \(Y\), reduction modulo two gives real midpoints in \(r\) and then \(a\) by the affine width-one window. Both endpoint bits agree in the respective coordinates. If a \(\Phi\) hinge is positive at the center then \(a_x+a_z=2a_y<1\). The affine \(V\) windows give an exact real midpoint in \(\sigma\), since its even defect is strictly between \(-2\) and 2. The hinge defect is nonnegative by convexity. If zero at the center this is automatic. The \(\Psi\) hinges are convex in \(r,a\). Equality through the quadratic entries forces common \(r,a\). Append the \(Z\) score at common \(r\) on the projected point or the free score above \(a=1\).
* Let \(x,y\in Y,\ z\in H\). For \(x\in L\), \(w_z=2r_y-r_x\) forces \(r_y>1/2\), so both hinge lists vanish at \(y\). The first quadratic gives strict gain by the same argument as for a low recurrent center. Otherwise \(r_x+b=2r_y\) for \(b=w_z-2>-1/2\).
* For \(x\in Q,Q_+\), \(a_x+v=2a_y\), \(v=t_z\), by range. Thus \(2h_{0,y}\ge1+h_{0,x}\). If a \(\Phi\) hinge is positive at \(y\), then \(v<1\) and \(\sigma_x+\sigma_z=2\sigma_y\) by the \(V\) windows. The first knot gives \(B(r)\le1-1.682r\) from its convex chord, hence \(a_x+0.3r_x\le0.68\) on \(Q\), also true on \(Q_+\) by range. The gate at \(z\) and mirror inequality give \(2E_p(r_y,a_y)\le E_p(r_x,a_x)+\sigma_z\) at all parameters. Consequently every hinge defect is nonnegative. At zero parameter there is strict gain for \(Q_+\). If the center hinge is positive, it exceeds the \(D\) branch since either \(\sigma_y\ge D(a_y)\) or \(\sigma_y<0\) and the first form exceeds 0.14 while \(D=0\). The mirror has \(2\nu\) slack. If the center hinge vanishes, use the defining gain at \(x\).
* For \(Q\), put \(\theta=(1+h_{0,x})/2\). At \(u=\theta\) the \(\Psi\) hinge at \(x\) is at least \(e/2\) by the defining inequalities of \(B\), including slope zero. Move left by between \(e/8\) and \(e/4\) to a mesh point. The hinge remains positive by monotonicity of \(\kappa\). All center terms at or before this point vanish because \(h_{0,y}\ge\theta\). Thus the ascending list is strictly positive if needed.
* For \(Q'\), the alternative \(t_z=2a_y-a_x-2\) contradicts \(2a_y<2U(r_y)\) using \(a_x\ge U(r_x)-1\) and \(t_z\ge U(b)\). Hence \(t_z=2+2a_y-a_x>1,\ a_y<0.75\). The difference \(s_z+\sigma_x-2\sigma_y\) lies strictly between \(-4\) and \(4\), since its extremes are bounded by \(-0.41-0.218-2V(0.75)\) and \(3+0.563999+0.436\). Congruence forces zero. The high \(V\) cut gives \(2q_y\le q_x\). A mesh point within \(5\cdot10^{-9}\) of the witness at \(x\) still gives a positive hinge above \(q_x/2\) by the slope bound. Every contributing center parameter is below \(q_y\). The descending list is therefore strictly positive.

These cases include all equal-endpoint triples. The lexicographic route uses only finite lists, although the meshes can be enormous. One never constructs those lists numerically. The fixed-block scores are only needed on a finite grid. This suffices for section 1.

