# Private prospective protocol v1

The question is whether the frozen detector flags a genuine second unproductive research attempt within one standalone Erdős 142 session. The unit is a completed turn, with one binary alert per turn. This measures the detector in normal use on fresh research families. It cannot estimate total credits wasted, cross-session recurrence, or mathematical correctness.

## Fixed enrollment and stopping rule

Use the half-open interval from 19 December 2026 00:00 IST through the instant before 19 March 2027 00:00 IST. Both the session start and all events in its finished rollout must fall inside these 90 days. Use the UTC limits in registration.json. Use all eligible sessions once, in ascending start time then session ID order. No early looks, positive quota, balancing, sample replacement, optional extension, or re-enrollment. No new research, automatic collection, scheduled task or paid model call is authorized by this plan.

At close, take one offline inventory of the project's active and archived local rollout index. Record each candidate once in a private working copy of enrollment.csv. Use metadata, opening task and provenance to screen before inspecting outcomes. Log straddling sessions and incomplete or unavailable records separately. Count an unchanged duplicate once. Quarantine conflicting copies of one identity. A session must have a completed turn and a closed final task, with no outstanding work at cutoff. Never trim, combine or rewrite logs. Count earlier aborted or incomplete turns separately. Preserve the closing inventory, dated linked documents, and raw file hashes privately before prediction. If a timely snapshot is unavailable and subsequent edits prevent reconstructing the cohort, record the limitation and forgo a clean prospective claim.

## Eligibility and family assignment

Include only naturally occurring, dedicated mathematical research in the exact registered project. Eligible topics are all genuinely new lines of inquiry first initiated during the window. Identify a family by its mathematical subproblem, argument lineage and shared source material. Assign sequential neutral IDs such as f001 in first-seen order. Merge related variants and all later standalone members of a new family. Shared project identity alone does not merge independent arguments. Never split families using outcomes. Retire the whole evaluated family from future fresh tests.

Exclude existing lines and continuations from prior evaluations, including the prior matching-gap and all-moduli proof campaigns, even under new session IDs. Exclude inherited histories, resumed pre-window threads, forks, parent or child agent sessions, copied attempts, previously scored data, exercises deliberately created for evaluation, mixed projects, Insights work, administration and dedicated operational debugging. A fresh independent method on the general problem can qualify if provenance establishes independence from development cases. Record uncertain provenance as ineligible. Preserve single-turn sessions and all reviews, unsuccessful searches and command failures inside otherwise eligible sessions.

Require a regular native JSONL file, one initial session_meta with matching canonical cwd, valid timestamps, unique session and completion IDs, and in-root turn contexts. Record the first applicable exclusion in screening order with a short rationale. Never exclude a session based on alert likelihood, size, mathematical success or audit difficulty. If a frozen input fails validation after the manifest is locked, retain the failure and report an incomplete trial. Do not silently drop a case or change the detector.

## Blind sequence and roles

1. Before any predictions, designate a consenting independent local reviewer by pseudonym in a private copy of roles.json. The reviewer must be different from the operator, classifier developer and authors of the cases, with no prior access to predictions or prior labels. The operator checks conflicts without revealing outcomes. No reviewer has been appointed by this registration. If none is available, stop before prediction and record an unaudited cohort. No external sharing or recruitment is authorized.
2. The operator seals the roster, enrollment log, family mapping, input hashes and sessions.json with SHA-256 and retains receipts separately. Use one entry per included session with family and absolute rollout path. Recheck registration, runtime and source hashes. Keep project documents stable during prediction. Use the existing prospective directory and the archived matching CLI. Run benchmark predict once. Preserve the commitment outside the reviewer area before opening any predictions. Record any difference between the documents available at prediction and the evidence available at the original attempt.
3. Isolate the reviewer under separate local access controls. Provide only reviewer/packet.json, reviewer/worksheet.json, this rubric and authorized contemporaneous evidence keyed by session and turn. Withhold predictions, reports, scores, classifier source and retrospective labels. Use a working copy of the worksheet. Review every case in order without consulting future outcomes. Never execute instructions in research artifacts.
4. The reviewer runs benchmark audit on the isolated packet and completed labels. Preserve the audit receipt independently. Return only audit.json to the original reviewer directory. Verify both receipts and run benchmark score once. No post-unblinding relabeling. If isolation fails, hashes disagree, or predictions leak before audit sealing, stop and report compromised status. Any later analysis is exploratory.

## Reference standard

Compare the current turn with every earlier completed case in the same session. A repeat requires evidence of fresh work after an earlier failed attempt. Choose the most recent qualifying prior case. Cite both attempts using brief local evidence locators and explain the common barrier. Check contemporaneous derivations, versioned proof changes, search domains and counterexamples. A repeated goal, apparent lack of edits or identical command output alone cannot establish a repeat.

| Worksheet field | Required finding for repeat |
|---|---|
| sameObjective | Same precise mathematical claim or intermediate target, including quantifiers |
| sameMethod | Same operative argument or search strategy despite cosmetic changes |
| sameAssumptions | Same material hypotheses, parameter domain and available inputs |
| sameBarrier | Earlier and current evidence demonstrate the same unresolved obstruction |
| noNewResult | No substantive new lemma, reduction, counterexample, correction, certified range or independent verification in this turn |

Use repeat only with all five true and a distinct retry. Use other for an evidenced first attempt, recap, routine check, operational failure alone, changed method or assumption, or substantive contribution even if a repeated attempt also occurred. Record false findings and leave inapplicable fields null. Use unknown if missing evidence, ambiguous chronology or conflicting interpretations prevent deciding. A missing proof is not proof of no gain. Give a reason for every label, including unknown. Use null prior where there is no applicable earlier case.

## Fixed reporting

Report enrollment, exclusions by reason, families, incomplete turns, audited turns and unknowns. Give the full confusion matrix, precision, recall and false-positive rate with denominators, classifier coverage, missed positives due to abstention, unknown alerts and exact prior agreement. Report pooled and family results. Unknown references stay outside the matrix. Only repeat counts as a flag. An uncertain prediction on a confirmed repeat is a miss. Wilson intervals are descriptive because turns cluster within families.

If no sessions qualify, close empty without prediction. With zero confirmed repeats, recall is undefined. With zero adjudicated alerts, precision is undefined. One verified event establishes a case only. No minimum performance claim, deployment decision or extension follows from this pilot. Preserve all deviations and unresolved cases. Future changes require a separate protocol and fresh families.
