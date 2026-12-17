# What the session records can tell us

The project ran from September 6 to December 18, 2026. Only December 11 through 00:20:46 IST on December 18 has attributable local usage. Earlier months are missing, not zero. [Monthly ledger](monthly.csv) · [Daily gross totals](daily.json) · [Research directions](directions.csv)

A scan of 266 indexed sessions found 63 in the project, including 60 delegated sessions. Counting usage records once by owning thread and response gave 25,144 responses and 3,644,711,385 gross tokens. The attribution estimate is 3,212,270,865 for research, 408,050,007 for tooling, unrelated tasks and later reporting, and 24,390,513 unresolved. After the original December 17 cutoff, the reporting thread added 60,685,103 tokens. I excluded that entire increment, including 8,756,973 tokens the automated session fallback had assigned to mathematics.

Of the research estimate, 3,166,447,489 were cached input, 31,429,579 uncached input and 14,393,797 generated output including reasoning. These are usage units. Billing and lifetime cost cannot be reconstructed from these records.

## Progress detection

The [aggregate classification](progress.json) covers an earlier frozen scope of 364 completed turns. Of these, 125 stayed uncertain. The original evaluation subset had 123 uncertain out of 317. The 47 development turns contributed the remaining two. Classifying 99 reviews and four unsuccessful searches improved activity coverage on the evaluation subset. This did not resolve whether each effort produced new mathematics.

No repeated mathematical dead end was independently confirmed in the evaluation. Recall is undefined. The absence of alerts cannot show that no work was wasted. The [prospective protocol](PROTOCOL.md) records a proposed test design. No collection is scheduled. No fresh blind result is claimed.

The release includes a [source patch](https://github.com/mangeshraut712/erdos142/releases/download/open-notebook-2026-12-18/codex-insights.patch) for [Codex Insights revision 138f6c7](https://github.com/mangeshraut712/codex-insights/tree/138f6c732b8bca7d2f6341980411619615563ec0). Apply the patch in that separate repository with git apply. The [MIT license](INSIGHTS-LICENSE) applies to this tooling. The saved local suite passed 227 tests, including seven controlled benchmark tests. These tests establish software behavior within the tested cases. They cannot validate detection of real research failures.
