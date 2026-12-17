# Ordered inputs and the combined private supplement

`phase1_complete.tex` is the master source for the 153-page `phase1_complete.pdf`. `phase1_list.tex` is its ordered list. `section_manifest.json` gives each source in that order with SHA-256 and the name of a parent counterpart where appropriate. The five frozen copies were byte-identical to the parent sources at this build. Nothing in this supplement is a complete formal verification of its analytic inputs.

To include selected bundles from the main private directory, use these lines as appropriate. The first thirteen lines of `phase1_complete.tex` give the standalone preamble. The six lines were tested together from the parent directory.

```tex
\input{audit/phase1/parent_public}
\input{audit/phase1/parent_grid}
\input{audit/phase1/parent_finite}
\input{audit/phase1/parent_gauss}
\input{audit/phase1/parent_shannon}
\input{audit/phase1/parent_fourier}
```

The Gaussian bundle already includes `PREDICTIVE_LAWS`, `GAUSSIAN_TRANSFER`, `HEAT_TRANSFER`, `GAUSSIAN_ITERATION`, and `ARITHMETIC_SHELL`. When these have already been included elsewhere, use `parent_gauss_own` in their presence, or use the interleaving in `parent_gauss` in place of separate includes. The other five bundles have internal references only. The `ph:` labels are unique across all inputs. The label `ph:digit` in `PRODUCT_OBSTRUCTION` was renamed to `ph:productdigit` to avoid collision with `SMOOTH_STEPS`. This changed no mathematical content. The original is archived under `history/1027`.

For a shorter selection, use the public and grid bundles for the reconstruction and alternative proof of the 13 December working-paper result. Add the Shannon and Fourier bundles for the independent entropy and spectral arguments. `MIXED_ANCHORS` and `ASYMMETRY` can each be included alone. The numerical comparison in the grid bundle is with `output/erdos142_dec13/powers.tex`. It makes no claim of an improved upper rate.

To rebuild in this folder, run

```sh
umask 077
python3 -B build_sections.py
tectonic --untrusted --only-cached --keep-logs -o tmp phase1_complete.tex
```

The generator checks that all declared source sections occur exactly once and verifies their labels and references. If a named parent file has changed, the cross-check reports the mismatch, while the combined master still uses the frozen version. Tectonic timestamps can differ between builds. For the combined copy I inspected the title page, both contents pages, initial page, and selected transitions and checked the log for unresolved references and overfull boxes.
