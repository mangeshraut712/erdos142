<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Mangesh Raut -->

# Official Erdős problem 142

This note records the **official** problem, as numbered and stated on
[erdosproblems.com/142](https://www.erdosproblems.com/142)
([LaTeX page](https://www.erdosproblems.com/latex/142)).
It is not a solution, a new bound, or a claim that anyone can collect a
bounty from this repository.

The live site is the source of truth. Recheck wording, status, citations,
and any prize display there (and in the literature) before relying on
the paraphrase below.

## Statement

Let \(r_k(N)\) be the largest possible size of a subset of
\(\{1,\ldots,N\}\) that does not contain any nontrivial \(k\)-term
arithmetic progression. Prove an asymptotic formula for \(r_k(N)\).

Site labels: `[Er81]`, `[Er97c]`. Additional thanks recorded on the page:
Zach Hunter.

## Status

**OPEN.**

Erdős remarked that the problem is “probably unattackable at present.”
The site commentary also records that an asymptotic formula is still far
out of reach, even for \(k=3\).

## The published offer and award conditions

Erdős offered $10,000 in Section II.1 of his 1981 paper for an asymptotic formula, discussing first the case of three terms and then the general case. His notation counts the smallest set size forcing a progression, one more than the extremal size used in this notebook. The problem register also records a later $1,000 offer. [Original paper, Section II.1, page 4 of the archived PDF](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4) · [Problem register](https://www.erdosproblems.com/latex/142)

As checked on 11 December 2026, the Combinatorics Foundation asks for a published offer by Erdős and a first solution accepted by the mathematical community. Its minimum standard includes publication in a reputable peer-reviewed mathematics journal and priority over earlier solutions in comparable venues. The Foundation directs eligible claimants to Steve Butler with documentation of the offer and publication. It retains discretion over payment and allocation. Its policy on AI assistance ties the human share to the human contribution and says that minimal human involvement earns only a small portion if an award is made. [Foundation policy and claim contact](https://www.combinatoricsfoundation.org/erd%C5%91s-problems)

The December 11–12 offline investigation produced partial results. Mangesh Raut directed the investigation. Codex and its model workers developed and locally checked the arguments in the new manuscript. The historical offers above were taken from the prior local archive. The new checkpoint records the mathematical scope, exact interval data, manuscript and verifier hashes. Priority and peer-reviewed publication remain separate requirements for a prize. [Official-problem checkpoint](../../checkpoints/AUTONOMOUS_CHECKPOINT_20261212.json) · [Earlier interval-bound checkpoint](../../checkpoints/AUTONOMOUS_CHECKPOINT_20261211.json)

The supplied screenshot also mentions $5,000 in connection with problem 3 and the logarithmic bound for each fixed length. The archive gives no evidence of a partial payment for problem 142. [Evidence, distinction and proof status](../audits/RECIPROCAL_REWARD_20261212.md)

## Earlier bounds cited in the archived problem commentary

The earlier commentary credited the following authors for upper bounds on \(r_k(N)\).

- Kelley–Meka `[KeMe23]` for \(k=3\);
- Green–Tao `[GrTa17]` for \(k=4\);
- Leng–Sah–Sawhney `[LSS24]` for \(k\ge 5\).

Those citations are orientation from the site, not reproductions of the
theorems in this pack.

## Relation to this repository

The **local target** of the increment program here is

\[
r_4(N)=o(N/\log N).
\]

That is a weaker / related \(k=4\) little-o goal, closer in shape to the
[#3](https://www.erdosproblems.com/3)-style bound
\(r_k(N)=o_k(N/\log N)\) than to an asymptotic formula for every
\(r_k(N)\). Even if the local target were proved, it would **not**
settle official #142.

As checked on 11 December 2026, Theorem 1.1 of OpenAI's *Quasipolynomial Bounds for Arithmetic Progressions* implies the local target. Its reciprocal-sum theorem also suffices via separated intervals. The independent mixed-host iteration remains incomplete. [Proof and pinned sources](../audits/LOCAL_TARGET_20261211.md)

## Other public work

Some other public projects treat official #142 as a **WALL** (an open
asymptotic problem), for example
[techno-optimist/erdos-frontier-atlas](https://github.com/techno-optimist/erdos-frontier-atlas)
`certificates/erdos-142`. This pack **does not endorse** those
certificates, their scope, or their verification claims; the link is
only a pointer that independent work exists.
