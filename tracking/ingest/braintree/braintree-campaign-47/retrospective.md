# Braintree B47 refresh compared with B46

**45 updated sources, 90 of 90 checks passed, 21m 17s to close.** The live refresh finished 9m 53s sooner than B46. The rolling worker and reviewer queue kept 8.88 calls active on average during ordinary source processing. Waiting for input from related pages was the main remaining opportunity to save time.

| Measure | [B46](../braintree-campaign-46/retrospective.md) | [B47](metrics.json) |
| --- | ---: | ---: |
| Primary pages | 45 new | 45 refreshed |
| Primary raw words | 2,344 | 48,403 |
| Earlier raw words also read for comparison | — | 46,127 |
| Activation through last wiki installation | 27m 40s | 18m 02s |
| Activation through close | 31m 10s | 21m 17s |
| Primary pages per minute through close | 1.44 | 2.11 |
| Last installation through close | 3m 30s | 3m 16s |
| Draft submissions | 46 | 58 |
| First full review passed | 44/45 (97.8%) | 34/45 (75.6%) |
| Final independent approvals | 45/45 | 45/45 |
| Fixed questions passed | 90/90 | 90/90 |
| Typed pages checked, zero scoped issues | 54 | 63 |

Elapsed time fell **31.7%** and throughput rose **46.4%**. The campaigns used different pages, tasks and questions. B46 had unusually sparse captures. B47 used an existing source as its starting point, with 20.65 times the primary word volume and a complete earlier version for each guide. The 45 refreshed entries went from 27,567 to 34,328 words, including retained history. B46 created 14,052 words of sources. Word counts include markup. These observations cannot isolate the effect of model, scheduling, concurrency or any one rule.

## Coordinator and handoffs

| Observed interval | B46 median | B47 median |
| --- | ---: | ---: |
| Worker | 63.2 s | 28.6 s |
| Full source review | 70.4 s | 26.4 s |
| Worker handoff | 76.0 s | 0.013 s to dispatch review |
| Review handoff | 63.7 s | 0.002 s to record decision |

B46 reported file-based intervals including queueing. B47 measured successful call duration and event-to-event handoffs for the 58 regular worker/reviewer pairs. The maximum gap from worker result to first review dispatch was 11.96 s. The maximum gap from review result to an approval or repair decision was 0.024 s. A repair decision can precede substantial additional work. The instrumentation differs, so a percentage saving in coordinator labor cannot be inferred. B46 has no exclusive coordinator time record.

| B47 consecutive windows | Elapsed | No child call active |
| --- | ---: | ---: |
| Regular drafting and review, through 43 approvals | 387.7 s | 0.1 s |
| Resolve the two inherited sections | 148.7 s | 92.0 s |
| Fixed source audit and shared preparation | 43.4 s | 5.0 s |
| Merged review, corrections, dependency checks and installation | 501.8 s | 242.4 s |
| After installation through close | 195.9 s | 113.0 s |
| Total from unrounded events | **1,277.5 s** | **452.4 s** |

The 7m 32s with no active child includes coordinator edits, inspection, launcher gaps, waiting, verification and reconciliation. It is a wall-clock measure, including 112.2 s after the last query for final verification. CPU time was not measured. The first merge pass took 76.0 s. Rechecking dependent groups spanned 266.7 s within the merge window. The 83.0 s query audit overlapped 4.8 s of local validation. B46 overlapped queries with incremental promotion. No overlapping windows were added. Rule editing, preflight before activation and reporting after close are excluded.

## Quality and exceptions

- Eleven first submissions required work, up from one in B46. Nine passed on attempt two. Two used all three worker attempts. The coordinator then corrected only inherited September sections outside the worker's editable template. Android 3DS had overstated what a liability shift proves and the scope of exemption fallback. Forward API configuration had overstated sandbox exclusivity. Independent reviewers reread both versions and approved the combined text after three supplemental reviews across these two sources. The third worker drafts and rejected reviews remain available in [attempts](attempts/) and the separate [history review](history-review/).
- The fixed audit on transaction declines, 3DS overview and iOS Pay Later passed 3/3. Four of 14 initial concept reviews required corrections. The final review covered all 14 groups, including two whose previous approvals became stale when shared sources changed. Nine additional merge calls include evidence follow-ups. There were no unresolved review holds.
- The [3DS concept](../../../../wiki/concepts/braintree-3d-secure.md) dates the older SRC compatibility list against the later support notice. The [Android concept](../../../../wiki/concepts/braintree-android-sdk.md) distinguishes the 5.29.0 component minimum from the 5.33.0 Compose release.
- Two disagreements remain explicitly documented. The [iOS guides](../../../../wiki/concepts/braintree-ios-sdk.md) give different messaging initializers. The [Forward API references](../../../../wiki/concepts/braintree-forward-api.md) disagree about cryptogram eligibility. The wiki preserves both accounts and their scope without choosing an unsupported runtime answer.
- The [retrieval audit](query-audit.md) passed 45 navigation and 45 detail questions in 15 independent groups. Each group received verified route matches, installed sources and both full dated captures. Results measure assisted retrieval on the assigned questions. They cannot establish open-ended search accuracy or superiority over B46.

## Before B48

Keep the ten-slot limit with fallback to eight. First, flag disputes in preserved history during the first review and send those directly for a limited coordinator edit and independent full review. Second, include the related guides, historical passages and release evidence in the first merged review, and invalidate dependent approvals together. Replay these on B47 before changing the next live campaign. Check that both historical errors, all four merge findings and all 90 answers survive. B48 has not started.

[Operational record](monitor.md) · [Verification](verification.json) · [Baseline comparisons](validation.json) · [Event log](events.jsonl) · [B46 close](../braintree-campaign-46/close-checks.md)
