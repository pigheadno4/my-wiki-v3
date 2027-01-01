# B47 review replay

**All six known issues surfaced.** Preparing historical corrections early and supplying the missing evidence together projects a **three-minute saving** for the same 45 refreshes. Use **18m 17s** for planning if the saved service times hold. The estimate retains every recorded pause between dependency reviews.

[Updated Braintree rules](../../../../../rules/psp/braintree-ingest.md#review-changes-after-b47) · [Observed B47](../../braintree-campaign-47/retrospective.md) · [Replay results](results.json) · [Detection evidence](detection.json)

## Speed and coordination

| Same 45 pages | Elapsed | Through installation | Source approvals | Merge through installation | No child call active | Pages/min |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Live B47 | 21m 17s | 18m 02s | 8m 56s | 8m 22s | 7m 32s | 2.11 |
| Early history preparation only, estimated | 19m 37s | 16m 21s | 7m 16s | 8m 22s | 6m 27s | 2.29 |
| Complete evidence only, estimated | 19m 57s | 16m 41s | 8m 56s | 7m 01s | 7m 32s | 2.26 |
| **Both changes, estimated** | **18m 17s** | **15m 01s** | **7m 16s** | **7m 01s** | **6m 27s** | **2.46** |

The combined estimate cuts elapsed time by 180.9 seconds (14.2%) and time without an active child by 65.3 seconds (14.4%). The last measure includes coordination, verification and waiting. Coordinator CPU time was unavailable. Windows overlap. Each row counts wall time once, including the existing audit and close.

**Measured local work.** Eleven alternating paired runs after warm-up took a median 3.2 ms for direct contributor indexing and 58.4 ms with historical checks, cross-guide comparisons and dependency preparation. The paired median increase was 55.2 ms. These are in-memory operations on the same data and exclude input loading and review latency. The direct index is a local comparator. B47 did not instrument that operation in isolation.

**Forecast assumptions.** The [timing model](timing.py) uses the original [dispatch and release events](../../braintree-campaign-47/events.jsonl), ten slots falling to eight, the failed transport and retry, all 58 worker and 58 regular review results, three full history reviews, all three audits, 14 first merge decisions, four correction reviews and 15 query groups. Both schedules respect the reduced admission limit.

1. Both historical findings were known by 152.2 s. Assume the coordinator can move 57.6 s of preparation into the remaining drafting window and start the saved historical checks in free slots when both last regular decisions are available at 345.0 s. The same old text survived every worker attempt. Later drafts changed the new section, so early proposals cannot inherit their approval. The forecast retains the later attempts as a time allowance and preserves the extra review of the duplicate claim. This moves source close forward by 100.3 s. A live round must follow the updated attempt limits.
2. The two stale dependent groups requested missing evidence three times. Assume one complete recheck per group succeeds after the four original fixes. Allow the longest recorded service time for each group (59.0 and 56.4 s) in parallel and retain all 127.0 s of gaps within the 266.7 s dependency window. This removes 80.7 s. The combined forecast charges the measured local increase once. It takes no credit for faster first reviews or fewer first-pass mistakes.
3. Retaining half of those gaps gives 17m 13s. Removing all gives 16m 10s. These are sensitivity cases. If preparation cannot overlap or reviewers still request additional evidence, savings shrink. Larger inputs could also slow fresh reviews. No fresh model call, query or live promotion was timed.

## Six regression cases

The [checks](checks.py) use the original first submissions and reconstructed pre-correction documents. They test the known B47 wording and evidence. The saved decisions grade the output separately. These case-specific checks do not predict a new reviewer's recall on unseen pages.

| Case | What triggered the finding | Replay outcome |
| --- | --- | --- |
| Android 3DS, job 05 | The inherited text equated a liability shift with authentication and extended the exemption fallback beyond the verification step. | Flagged the warning, duplicated takeaway and sale-time wording. The partially corrected version still triggered the duplicate check. |
| Forward API configuration, job 17 | The locator claimed sandbox exclusivity while both guides describe a sandbox example. | Routed only the inherited wording for correction. |
| Secure Remote Commerce | The older 3DS compatibility list conflicted with the December guide's January 20 cutoff. | Included the September compatibility article, old overview and dated notice. |
| Android Card Fields | The caption treated the 5.29.0 component minimum as sufficient for Compose. | Included the SDK history and pinned 5.33.0 Compose release notes. |
| iOS PayPal messaging | Two same-day guides used different initializer arguments. | Included the migration and messaging guides. Both directions retain the warning. |
| Forward API cryptograms | The error table said Visa only. The support table also marked Mastercard and American Express eligible. | Included both dated references and preserved the disagreement. |

The 45 first reviews split into 34 approvals, six ordinary corrections, three mixed or uncertain requests (SSO, mutual TLS wording and Venmo) and two history-only cases. The three mixed cases retained worker review. The two history-only draft previews were kept unapproved. The replay matched the original full corrections and 45 final approvals. No improved first-pass rate is assumed.

**Regression controls.** Removing one supporting input at a time suppressed the affected signal and blocked incomplete orders in 19 tests. Four altered inputs invalidated the corresponding dependent groups. Replacing the initial pages with the approved corrections invalidated exactly the four original merge targets and two previously approved dependent concepts, payment methods and payment platform. All six match the recorded refreshes. All 14 final groups were approved. Two underlying documentation disagreements remain visible, as required.

## Verification and reproduction

The [manifest](manifest.json) pins the original 967 campaign files as a tree, previous and new contracts, restoration data and supporting evidence. All 58 submitted candidates yielded the matching prior source hashes. All 65 initial and final page hashes reconciled. The original verifier ran in a temporary layout with its pinned rule. It confirmed 90 capture hashes, 223 quotes, 45 navigation answers, 45 detail answers, three sample audits and 797 sources. These are [saved answers](../../braintree-campaign-47/query-audit.md) checked for integrity and routing.

[Validation](validation.json) passed on all 63 typed pages. The 938-test checkout had the same six GitHub registry failures and the same 11 global PayPal findings before and after the rule edit. No live wiki, raw evidence or B47 records were changed. B48 remains unstarted.

At this wiki checkpoint, run from the repository root. The first command compares detections. The second prints a new local benchmark and the timing scenarios. Later edits to the pinned wiki or control inputs will stop reproduction.

```sh
python3 -B tracking/ingest/braintree/replays/2026-12-27-b47-review/replay.py --detect | cmp - tracking/ingest/braintree/replays/2026-12-27-b47-review/detection.json
python3 -B tracking/ingest/braintree/replays/2026-12-27-b47-review/replay.py
```
