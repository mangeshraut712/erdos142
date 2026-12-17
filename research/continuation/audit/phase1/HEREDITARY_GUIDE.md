# Coupled spectral sums

This private extension follows FINITE_PAIRED.tex. All labels begin with ph:hered. It preserves every input marginal and controls the entropy of the balanced sum at a comparable frequency threshold. The entropy deficit bound holds for an optimized dependence among inputs. Independent summands remain a separate issue.

The entry point is equation (ph:heredbase), where the paired estimate is applied directly to an arbitrary sampled subset. For equation (ph:heredstep), optimizing the difference entropy permits comparison with the greedy coupling. The rank average charges the entropy of the input law up to a logarithmic error. Lifting both subtrees conditionally on their outputs restores all leaf laws. This proves arbitrary balanced powers of two with relative entropy cost per leaf at most a constant times the number of levels times K+K^α H^(1−α). The last subsection compares with the size of small additive spans.

## Checks

Run from this directory in a private shell with umask 077. The preview uses the cached Tectonic bundle and a temporary output directory.

```
mkdir -p tmp
tectonic --untrusted --only-cached --keep-logs -o tmp hereddoc.tex
sh lean_check.sh Hereditary.lean
PYTHONDONTWRITEBYTECODE=1 python3 hereditary_check.py
```

The five Lean statements check scalar steps, including the rank loss and telescoping inequality. They use only propext, Classical.choice and Quot.sound. The Python script tests rational couplings, the greedy rank and cost bounds, symmetry and marginal conditions and exact lifted laws on cyclic groups. The finite tests use arbitrary symmetric reference laws for the greedy step and do not assume that the reference law maximizes entropy. Neither check formalizes the full analytic result.
