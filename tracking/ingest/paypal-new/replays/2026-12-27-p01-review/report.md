# PayPal P01 replay before P02

**The replay retained all 21 known issues.** The model projects a 95-second reduction from 23m 41s to 22m 06s. Almost all the elapsed saving comes from avoiding duplicate calls after a local launcher warning. The narrower review scopes reduce the amount of work in parallel.

The [original local P01 run](../../paypal-new-campaign-01/retrospective.md) covered 53 PayPal guides, including 52 curated sources and one direct directory. This replay reused the archived results, promotion edits and dated evidence. No fresh drafting, model review, query run, installation, collection or P02 work took place.

## Speed and coordinator time

| Measure | Observed P01 | Scoped reviews only | Launcher check only | Both, estimated |
| --- | ---: | ---: | ---: | ---: |
| Activation through installation | 20m 53s | 20m 53s | 19m 18s | 19m 18s |
| Activation through close | 23m 41s | 23m 41s | 22m 07s | 22m 06s |
| Inputs per minute through close | 2.24 | 2.24 | 2.40 | 2.40 |
| Grouped review through installation | 8m 31s | 8m 31s | 6m 56s | 6m 56s |
| Initial grouped reviews | 12 | 12 | 12 | 12 |
| Follow-up reviews | 19 | 15 | 19 | 15 |
| Time across occupied merge slots | 1,788s | 1,631s | 1,526s | 1,370s |
| Time without a model call before installation | 228s | 228s | 228s | 228s |
| Time without a model call through close | 237s | 237s | 237s | 237s |

The estimates use the original start with ten shared slots and the observed fallback to eight. All merge passes used eight. The [schedule replay](results.json) reconstructs all 31 admissions, preserving the ready queue, measured service durations, launch gaps by rank, stage barriers and largest-ready-first priority. The unmodified schedule reproduces all three original pass durations within one millisecond. Source work, audits, repair preparation, validation and query clocks are held fixed. The original 106 questions ran concurrently with the validation suite.

**Coordinator overhead.** Time without an active call includes local work and waiting. The main estimate gives no credit for shortening those gaps. The 32.854 seconds from the last failed transport release to the first manual recovery are a separate sensitivity. Removing that entire interval would reduce pre-installation time without a call to 195.3 seconds and project 21m 34s overall. Actual overlap with other coordinator work is unknown. The original gap is retained in the table.

The [local timings](local.json) measured 1.17 seconds for complete offline reconciliation. Across 11 samples the median for comparing the 24 transitions went from 6.44 to 8.75 milliseconds. Checking the eight diagnostic fixtures took 2.72 milliseconds. These local measurements are separate from projected service latency.

## What the rules changed

1. **Review scope.** Keep all raw evidence, source text, receipts, direct claims, routes, rule pins, feedback and unpartitioned partner content bound to their exact versions. [Four consumer cases](control/partitions.json) retain the same relevant material under the proposed scope. The login guide uses browser support, independent of a package import edit. Web SDK, platforms and embedded integration use the Fastlane reference, setup or enablement details, independent of two corrected direct-capture examples. The owners and the Expanded Checkout reviewer still inspect the examples. Android still reopens on vault changes and catches the unversioned interface. Changed evidence, an unresolved issue or an ambiguous partition forces full review.
2. **Launcher diagnostics.** Two exact startup failures from a local marketplace update can be logged separately after successful completion, cleanup, identity checks, and role validation. The original run retried five calls. The replay recognized eight diagnostic records across six orders. The main model removes only the three duplicate merge calls. The other two source-stage retries receive no elapsed credit. Guide 12 produced a different draft which would require its own independent review. Guide 18 returned the same approval with different reasoning. All original receipts remain in place.

Four fewer rechecks free 156.6 occupied slot-seconds but shorten the schedule by only 0.07 seconds. The slowest remaining reviews still determine the finish. The launcher change alone accounts for 94.74 seconds on that path. Combined, the estimate is 6.7% less elapsed time, 7.2% more inputs per minute and 23.4% less occupied merge time. No increase in the job ceiling was assumed.

## Knowledge quality

| Check | Saved control | Replay |
| --- | ---: | ---: |
| Distinct first-pass issues | 18 | 18 |
| Later issues | 3 | 3 |
| Individual reports including the duplicate | 22 | 22 |
| Fixed independent audits | 3/3 | 3/3 retained |
| Verified quotes | 260 | 260 |
| Assisted route and detail questions | 106/106 | 106/106 retained |
| Installed file hashes matched | 68 | 68 |

[Regression records](results.json) bind each defect to the affected guide, exact evidence lines, changed text, reporting group and saved review. Each test identifies the defective version, checks the corrected version and separately restores one defect in memory. All 21 restored defects invalidated reuse. Both reports on the embedded app type survived. The three follow-ups cover the obsolete Fastlane comparison, capture intent and Android SDK interface. The [dispositions](../../paypal-new-campaign-01/merge-review/reconciliation.json) link to the approved fixes.

The three original merge responses with warnings covered all 11 corresponding first-pass issues. They raised three additional observations about token submission, pending vault IDs and optional React components. The final approved pages already address each. The replay checks these separately from the 21 original cases. The [diagnostic fixtures](control/diagnostics.json) contain minimized saved turns with session IDs replaced by their digests and local paths redacted. Their ticket hashes and prompt identities remain bound to the archive.

This is a retrospective regression check with known defects and proposed partitions. It does not establish fresh model accuracy or a guaranteed speedup. No original whole-page approval was converted into a live scoped approval. Future reuse requires an independently confirmed scope and complete owner review under the [new profile](../../../../../rules/psp/paypal-new-ingest.md).

## Reproduction and decision

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p01-review/replay.py` from the repository root at the P01 checkpoint. The default invocation compares results without writing. The replay checks the original 1,436-file archive before and after, verifies the original installed checkpoint and rebuilds the two earlier versions. Changed live pages or policy pins require the corresponding historical checkpoint.

The [test comparison](validation.json) records 943 tests before and 948 after, with the same six existing GitHub registry failures. All five new tests pass. The original P01 archive and live wiki remained unchanged. For the next separately approved round, retain the ten-job ceiling with fallback to eight and log scope reuse, launcher warnings and actual elapsed time separately.
