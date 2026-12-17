# Private prior-art search for the all-moduli bound

15 December 2026 · Literature review only · No proof replay or public submission

**Verdict.** I found no public source establishing the proposed common rate or a stronger one for all fixed moduli. This is a plausible numerical improvement. Priority remains open. The main comparison risk is an implicit consequence of an existing geometric construction.

## The claim being compared

Let \(r_3(G)\) denote the largest subset containing no three distinct elements with \(x+z=2y\). The target is
\[
\inf_{m\in\mathbb Z,\ m\ge2}\ \liminf_{n\to\infty}
\frac{r_3((\mathbb Z/m\mathbb Z)^n)^{1/n}}{m}\ \ge\ 0.562123.
\]
The starting dimension may depend on \(m\). No claim is made about a common starting dimension, an exact prefactor, or a record for every individual modulus. The [private derivation](NOVELTY.md) and [previous audit](AUDIT.md) were left unchanged.

I included results with subexponential losses and results for every rate below an endpoint. I also looked for results providing the needed sets indirectly. In particular, if \(m\mid M\), averaging a set over cosets of the subgroup \((\mathbb Z/m\mathbb Z)^n\) inside \((\mathbb Z/M\mathbb Z)^n\) preserves its relative density on at least one coset. Thus a result for a family containing some multiple of each \(m\) could suffice. The odd moduli miss all multiples of four. For \(m=2u\) with odd \(u>1\), the full binary factor can accompany a progression-free set modulo \(u\). The two endpoints of any progression must agree on the binary factor and therefore differ on the odd factor if distinct. For \(m=2\) no such progression exists. The priority question is concentrated on \(4\mid m\).

## Direct comparisons and possible implied bounds

| Source | Reported rate | What counted in this search |
|---|---:|---|
| [Elsholtz–Proske–Sauermann](https://arxiv.org/abs/2401.12802) and [Elsholtz–Roth, Theorem 1.1](https://arxiv.org/abs/2611.40206) | \(\sqrt{7/24}\), then 0.554993 | All fixed \(m\). The general lifting idea is prior art. |
| [Strijker, manuscript lines 148–164](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L148-L164) | 0.559340 | Strongest explicit all-moduli statement I found. The manuscript separates this part from its Lean results. It [asks about the gap for multiples of four](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L473). |
| [LaVerdi](https://github.com/alexanderlvdi/verified-results/blob/main/17-behrend-apex-notch-25857/PROOF_COMPLETE.md), [Kawane](https://zenodo.org/records/25133048), [depth five](https://github.com/l4rp7/behrend-4c-depth5-dp1), [Donahue](https://github.com/0thernes/erdos-142-atlas/blob/main/ATLAS.md) | 0.56029258 to 0.5603029834 | Integer or operator results. Even crediting all these inputs with a successful transfer leaves them below the target. The [depth-limit study](https://zenodo.org/records/25120437) gives an error bound for a particular family, not a ceiling for all constructions. |
| [Pokulevskii, research step 55, 9 December](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7555766521) | \(28017/50000=0.560340\) | Closest plausible transferable lower rate found. The stated potential controls ordinary endpoint distance. The post reports even block dimensions and lists outstanding proof and reproducibility tasks. The exploratory 0.560341808… is separate. This is an indirect comparison, not a verified all-moduli theorem. |

The difference from the last reported rational rate is 0.001783. A fixed block of sufficiently large even dimension is enough for the product-and-padding argument in the private note. A restriction to even **block dimensions** is distinct from a restriction to odd **moduli**.

## Higher numbers checked

* [Strijker](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L118-L164) gives 0.58002 and reports 0.580036 for odd moduli. The reflected branch doubles coordinates.
* [Deldor14](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/README.md), [Pokulevskii's later package](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367), and [Donahue's comparison](https://github.com/0thernes/erdos-142-atlas/blob/main/lab/tower_update/README.md) concern reflection-doubling and interval bounds. [Lewis, Lemma 4](https://github.com/ZachL111/erdos-142/blob/dc667f61a2e989ef78614d9cdd39870755c26dce/signed-tower/manuscript.md#L202-L211) controls distance after multiplication by \(2^d\). This can identify distinct endpoints on an even grid. I found no all-moduli deduction at their higher rates.
* [Gu's 15 December submission](https://github.com/teorth/optimizationproblems/pull/840) reports 0.58051804. The [14 December manuscript, sections 6–7](https://github.com/FireflySentinel/optimization-constants-llm-experiment/blob/313f0c257094b1c48ebd01b0a9d8598ae73de5a9/behrend-constant/PROOF.md#L404-L463) uses a bound on Haar measure of small-defect steps and transfers to integers. A finite grid can lie inside a measure-zero exceptional set. A further argument would be needed to control that grid. This observation does not rule out another transfer.
* [Elsholtz–Pach](https://arxiv.org/abs/1903.08266), [recent work on modulus four](https://github.com/DasPechCodeWeg/z4-progression-free), [small-group reducibility](https://zenodo.org/records/25118662), and [powers-of-two upper bounds](https://zenodo.org/records/25165957) cover individual cases, different parameters or upper bounds. A better rate for one modulus does not settle the common rate.

## Search scope and limits

I searched GitHub repositories, file contents, commits, branches, issue discussions and pull requests. I followed the references from [catalogue 4c](https://teorth.github.io/optimizationproblems/constants/4c.html), [Erdős Problem a Day](https://www.erdosproblemaday.com/day/142-white-whale), [Atlas issue 6](https://github.com/0thernes/erdos-142-atlas/issues/6) and [Pokulevskii's thread](https://github.com/555tery/quandle-orbit-series/issues/78). I inspected the recent arXiv feed via the API, searched arXiv papers and the wider web, and checked OpenAlex citations to the main predecessors, DataCite and Zenodo. The recent arXiv query combined Behrend, progression free, reducible sets, arithmetic progressions and cap sets from 1 November through the search date. Earlier work was searched without that time filter. See the [query log](SEARCH_TERMS.md).

Coverage is limited by indexing delays, search ranking and caps, branch visibility, missing public scripts and unpublished work. No private draft, target decimal or private geometric parameter was sent as a search query. This search did not independently certify any construction, establish universal priority, or initiate a new proof run. The plausible contribution is the numerical improvement across all fixed moduli. Originality of the method is a separate question.

