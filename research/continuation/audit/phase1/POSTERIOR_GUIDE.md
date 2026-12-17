# Information at adjacent shifts and spectral energy

POSTERIOR_ENERGY.tex follows FINITE_PAIRED.tex and HEREDITARY.tex. It improves the spectral additive energy exponent to every β strictly greater than 29/12 and gives the corresponding weighted restriction bound on all the specified groups, including the mixtures. The loss improves from M^(5/2) to M^2.42 in the cyclic counting example with P comparable to N. Equation (ph:postinfo) uses only one spectral variable and has a conditional entropy error. The pointwise estimate of FINITE_PAIRED.tex keeps its original exponent.

The key input is the exact preservation of the conditional marginal at every leaf in HEREDITARY.tex. For any subset of a short prefix, the signed sum given the label X has essentially the sum of the individual entropies. Shift negative leaves by −X. Each singleton then gives the same pair of informations at indices 0 and 1. Two representations of a total with adjacent shift choices allow the use of H(X) in the merger. The central coefficient and its two neighbors satisfy a scalar recurrence. Dividing by powers of three keeps the full error bounded.

## Reproduction

Run under umask 077 in this directory with the cached Tectonic and Lean inputs.

```
mkdir -p tmp
tectonic --untrusted --only-cached --keep-logs -o tmp postdoc.tex
sh lean_check.sh PosteriorEnergy.lean
PYTHONDONTWRITEBYTECODE=1 python3 postenergy_check.py
```

The Lean statements check scalar entropy, recurrence, finite horizon and rescaling implications. They depend only on propext, Classical.choice and Quot.sound. The Python script uses exact empirical entropy powers for dependent arrays with identical conditional marginals, exact weighted energy laws and cyclic grid arithmetic. It tests the inequalities for arbitrary arrays with the actual deficit of the corresponding prefix as error. The statements involving limits, analytic inequalities and existence of the optimal coupling remain mathematical proofs on paper. The exploratory scripts coefficient_search.py and coefficient_positive.py suggested recurrence choices and are not verification dependencies.
