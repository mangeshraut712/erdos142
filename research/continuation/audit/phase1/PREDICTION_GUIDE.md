# Shift experiment extensions

14 December 2026. The independent audit and three written extensions are anchored to the
saved version [predictive_1139.tex](predictive_1139.tex), SHA-256
`1c896990d1ff10e2f1e5586cb01c55781cdc10832822449b7b55d2a41c3609e4`.
All extensions are private and local. None establishes an improved interval exponent.

## Direct application to the two shifts

1. [PREDICTIVE_AUDIT.md](PREDICTIVE_AUDIT.md) reviews the base argument, including the corrected variance estimate, common full-measure sets, fourth power in the entropy of the bins and arithmetic use of a common prior.
2. [ODD.tex](ODD.tex) proves the centered Gram improvement from the note on odd moments. Its extra step is restricting both labels to good rows before taking the odd moment while centering at the original mean. Orders proportional to \(H/u\) become available, giving a lower-tail error exponentially small in \(H/u\) beyond the exceptional rows. The proof of the linear variance loss compares \(Q(X+t)\) directly to the random averaged predictor \(Q_A(X)\).
3. [TWO_SHIFTS.tex](TWO_SHIFTS.tex) proves that the same optimizer works over a range of shift sizes and gives a posterior supported on a typical ball. It also weakens the radius hypothesis. The law after restricting to that ball need not preserve a mixture identity. The unrestricted posteriors at each scale do preserve it.

Take \(w=u/\eta,\ 0<\eta\le10^{-10}\), any \(\eta\le\zeta\le\sqrt\eta\) and
\[
 H\ \ge\ 10^8((u+\log w)/\zeta+u\log w).
\]
The original relative entropy budget for the mixture is \(6\cdot10^6 Hu\log w\), with expected integrated variance at most \(64\zeta b\). For all shift sizes \(0<\theta_-\le\theta\le\theta_+\le w^{-6}/4\), a common optimizer works on a lattice of covering radius \(R\le\sqrt{\theta_-}w^{-9}\). Relative to \(b_*\) use \(65\zeta b_*\) for the variance. The shift prior averages back exactly. The comparison center depends on the sampled history and the variance \(v'\in[\theta/2,\theta]\) depends on the chosen index \(i\). The information bound is relative to this posterior, with no additional cost relative to a fixed center claimed.

For \(w=A(u+1)^{11/10}\) with \(A\ge10^{10}\), choose \(\zeta=\eta\). For \(1\le u\le L\) one can take a common \(H=C_A L^2\). In fact the bound required here is only \(O_A((L+1)^{11/10})\). A lower choice of \(H\) could adversely affect an earlier optimization cost, which this result does not address.

## Separate extension

[PREDICTION_EXTENSION.tex](PREDICTION_EXTENSION.tex) depends only on the original prediction argument. It increases the admissible pair correlation by averaging \(D-e_i\) in the triangular sum. It allows \(\theta=1/(400w^2)\), radius \(R\le1/(1000w\sqrt{\log w})\), and decreases the arithmetic initial domination cost from \(450u^2\) to \(1.9u^2\). The stated lower bound on \(H\) there differs from the one in ODD.tex. Its smoothing argument uses total variation on the quotient and a continuous Gaussian pair followed by independent centered lattice samples.

## Reproducing checks

Use the audit directory as the working directory. The scripts use cached local inputs only.

```sh
set -eu
umask 077
for s in predictive odd extension; do
    PYTHONDONTWRITEBYTECODE=1 python3 "$s"_check.py | cmp - "$s"_check.json
done
for f in PredictiveAudit PredictionExtension OddPosterior; do
    sh lean_check.sh "$f".lean
done
for doc in twodoc predextdoc; do
    tectonic --untrusted --only-cached --keep-logs -o tmp "$doc".tex
done
for id in 1143 1147 1153 1155 1157; do
    shasum -a 256 -c checkpoint_"$id".sha256
done
```

The finite checks include rational interval bounds and factorization of the arguments of logarithms to compare exact relative entropy identities. Lean checks the arbitrary positive integer Gram moments in finite spaces, odd negative tail domination, finite log and variance certificates, weighted selection, and other finite inequalities. All 17 declarations print only the usual three axioms. The mathematical proofs outside these declarations are written arguments.

