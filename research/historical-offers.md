# What the two Erdős offers cover

13 December 2026 · Private evidence review

## Amounts, wording and eligibility

| Offer | Original source | Mathematical requirement |
| --- | --- | --- |
| $5,000 | Paul Erdős, [Some of My Favorite Problems and Results](https://link.springer.com/chapter/10.1007/978-3-642-60408-9_3), 1997, pp. 47–67, [printed p. 51, equation (2.5) and following paragraph](https://rexresearch1.com/ErdosMath/The%20Mathematics%20of%20Paul%20Erd%C3%B6s%20Algorithms%20and%20Combinatorics.pdf#page=69) | [Problem 3](https://www.erdosproblems.com/3). An increasing infinite sequence of positive integers whose reciprocals sum to infinity contains arithmetic progressions of every finite length. The stronger uniform tail question appears separately in the next paragraph. |
| $10,000 | Paul Erdős, [On the Combinatorial Problems Which I Would Most Like to See Solved](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4), 1981, Section II.1, printed p. 4 | [Problem 142](https://www.erdosproblems.com/142). An asymptotic formula for the extremal size. The text first discusses length three, then the general case. We use an equivalent for every fixed length as the target. |

The same 1981 paper offered $3,000 for the reciprocal-sum question. The same 1997 chapter offered $1,000 for the asymptotic formula. The [problem register FAQ](https://www.erdosproblems.com/faq) explains why the largest historical figure is shown. The offers do not describe an installment plan. The notation for the smallest forcing size in 1981 differs by one from the largest avoiding size, an asymptotically negligible difference for each fixed length at least three.

The [Combinatorics Foundation](https://www.combinatoricsfoundation.org/erd%C5%91s-problems) requires a documented offer in Erdős's publications, mathematical acceptance and publication in a reputable peer-reviewed mathematics journal with no earlier solution in a comparable venue. Awards and their division are discretionary. AI-assisted work is considered in light of the actual contributions. Minimal human involvement can mean a small share. After meeting the conditions a claimant would supply the source and journal evidence to Steve Butler, using the Foundation's published contact. A preprint, a repository update, a social-media post or an automated proof check alone cannot meet those conditions.

## What is already public

OpenAI's [23 September 2026 manuscript](https://mathcommunity.github.io/oai-math-revised/papers/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf) states the reciprocal-sum assertion as Corollary 1.2. Its Theorem 1.1 states a stronger quantitative bound. The [scope note](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) selects the reciprocal-sum theorem. The [Lean definitions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean) and [conclusion declarations](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean) additionally specify a weaker quantitative result. For each fixed $k\ge3$, some positive $C,c,\eta$ give

$$
 r_k(N)\le CN\exp[-c(\log\log N)^{1+\eta}]\qquad(N\ge3).
$$

This suffices for all fixed powers of the logarithm. Writing $x=\log\log N$, the logarithm of the ratio to $N/(\log N)^B$ is at most $\log C+(B-cx^\eta)x$. It tends to $-\infty$ for every fixed real $B$. The Lean target here never requires the paper's stronger exponent.

[Formal Conjectures #3](https://github.com/google-deepmind/formal-conjectures/blob/eef6dee9d889a551dba1d506a43599ff56dd5291/FormalConjectures/ErdosProblems/3.lean) attributes the solution to the earlier OpenAI work. The [#142 file](https://github.com/google-deepmind/formal-conjectures/blob/eef6dee9d889a551dba1d506a43599ff56dd5291/FormalConjectures/ErdosProblems/142.lean) includes a separate logarithmic variant labelled open when inspected. A metadata label does not establish priority. These files specify statements. The proof belongs to the linked solution source. I retrieved both problem pages and their [source for 3](https://www.erdosproblems.com/latex/3) and [source for 142](https://www.erdosproblems.com/latex/142) directly on 13 December 2026. The [problem 3 page](https://www.erdosproblems.com/3) records a formal solution. Its [linked challenge file](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/ComparatorChallenges/ErdosReciprocal.lean) is a target with a placeholder. The [proof declarations](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L35-L39) live in a different tree. The [local audit](lean/README.md) identifies the exact declarations, imports and limitations of the kernel check.

[Page 92 of the 1980 survey](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4) distinguishes the asymptotic question from Szemerédi's observation about the ratio for successive lengths. The [catalogue entry for 142](https://www.erdosproblems.com/142) includes that ratio among its remarks. Specifying that question in Lean or proving an equivalent formulation does not establish its answer or decide the asymptotic problem.

We have no evidence of a first solution by this project to problem 3. A verification, translation or new consequence of the earlier proof cannot establish that priority. We did not establish whether the earlier authors have received an award. We also have no evidence of a separate OpenAI payout for use of its model. No private result was released. No award claim was filed. A separate open-source contribution concerns the publicly stated ratio question only.

