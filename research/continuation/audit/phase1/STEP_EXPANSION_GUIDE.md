# Translation cuts and pointwise lower counts

The two additions MINORANT.tex and STEP_EXPANSION.tex follow SHANNON.tex. They may be used independently of one another. The first uses the block estimate in total variation. The second uses only the single-summand entropy comparison.

## Uniform lower counts

Two probability masses whose total variation distances from uniform are r and s have convolution at least (1−r−s) times uniform at every residue. The proof clips both masses at the uniform height before convolution. The entropy-based estimates therefore give a uniform lower count much earlier than the pointwise upper estimate. This controls the number of ordered representations with repeated entries allowed. No conclusion about a forbidden progression or a uniformly small positive error is implicit.

Use PYTHONDONTWRITEBYTECODE=1 python3 minorant_check.py to repeat 2,400 site inequalities including exact equality cases, and 1,000 block comparisons. The two formal declarations in LowerMix.lean, checked with sh lean_check.sh LowerMix.lean, use only the three standard axioms.

## Step expansion

The cut test needs an edge count only, allowing a weaker hypothesis than the matching requirement of AFFINE_CUTS.tex. Vertex degrees may be unbounded. By comparing both orientations of a fixed small set B, one obtains a constant fraction of the incidence mass in cuts whose smaller part has size at most λ n. A crossing arithmetic edge has some adjacent crossing pair. The total number of translates separating that pair is exactly twice the size of one directed boundary of B under its step. Reflection of B does not alter this boundary. These facts give the claimed growth for every allowed B, with room to discard a small number of edges.

The proof works on composite cyclic groups in the stated range. The ambient Fourier gap is unnecessary. The additive support lower bound for subsets of Y is the only arithmetic input beyond the crossing assumption. In particular, for a bounded edge density near the extremal size the scale is a fixed small fraction of the ambient group. This is a necessary consequence of having the crossing edges. It does not establish their existence or yield a contradiction.

Use PYTHONDONTWRITEBYTECODE=1 python3 step_expansion_check.py for nine small weighted cut tests. There were 40,926 systems of translated cuts, including different incidence masses under reflection, and 19,301 instances in which the resulting lower bound applied. The script checks the finite double counting and assumes only its immediate incidence-mass hypothesis. It does not assume a numerical value for the implicit asymptotic constants. The three scalar and algebraic declarations in StepExpansion.lean passed with only the three standard axioms. The five-page combined preview cutdoc.tex compiled without warnings and the two affected pages were inspected.
