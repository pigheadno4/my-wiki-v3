# Adyen C73 · December 28, 2026

**C73 finished 5m 31s sooner than C72.** Both rounds updated 100 source owners. C73 needed less time between calls and fewer combined review returns. More drafts needed corrections. All 100 final source chapters and 200 fixed answers received independent approval.

C73 covered positions 142–241 of the December 27 shortlist, including 97 revised guides and three changed examples. The coordinator installed 18 concepts, 100 existing sources, two catalogs and two logs. The [queue](../refresh-2026-12-27/progress.json) has 241 of 631 entries complete. C74 has not started.

## Corrections before C73

The [SCA overview](../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-how-sca-works.md), [device registration](../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-register-sca-devices.md) and [transaction history](../../../../wiki/sources/adyen/source-adyen-docs-business-accounts-sca-for-transaction-history.md) now identify `scaWebauthn.checkAvailability()` as the Web SDK method that throws `SCA_UNAVAILABLE` for an unsupported browser. The [Capital marketing guide](../../../../wiki/sources/adyen/source-adyen-docs-capital-marketing-user-communication.md) distinguishes the required predominant font size, readability and contrast from the recommended 8-point paper and 10-point online sizes.

All four fixes passed separate independent review. The [correction records](prior-corrections/installed.json) supersede three answer texts. [All 2,478 C72 archive files](control-checks.json) still match the original replay hashes. The live round comparison excludes this repair work.

## Ingestion and coordination

| Measure | [C72](../adyen-campaign-72/results.md) | C73 |
|---|---:|---:|
| First dispatch through installed validation | 29m 36.8s | 24m 05.9s |
| Approved sources per minute | 3.38 | 4.15 |
| Preflight through installed validation | 30m 30.8s | 25m 25.1s |
| Both snapshots, decimal MB | 6.13 | 13.43 |
| Paired MB per minute | 0.207 | 0.557 |
| At least one active call | 1,576.1s | 1,411.9s |
| No active call | 200.7s (11.3%) | 33.9s (2.3%) |
| Final preparation, installation and validation | 8.1s | 12.5s |
| All dispatches, including transport retries | 350 | 350 |
| Draft / full review / audit / combined / format calls completed | 147 / 147 / 3 / 33 / 19 | 161 / 161 / 3 / 25 / 0 |
| Median successful draft / full review | 43.3s / 28.0s | 44.7s / 25.8s |
| Summed correction call time for sources | 3,570.6s | 4,795.6s |
| Transport failures | 1 | 0 |

**Elapsed time fell 18.6% and page throughput rose 22.9%.** Time with no active model call fell 83.1%, accounting for 166.8 seconds of the 330.9 seconds saved. This measure includes coordination, waits and validation. It excludes coordinator work that overlapped calls. Final preparation itself took longer. Summed call durations count parallel calls separately.

The [event log](events.jsonl) shows 351.8 seconds of overlapping source and combined review activity. C73 reached 10 concurrent jobs with no startup warning, failed transport or need to reduce admission to eight. C72 dropped to eight after 142 dispatches and included a 76.7-second host gap. C73 processed 2.19 times the paired bytes. Five large pairs were encoded with shared passages and their byte reconstruction was verified. Different content, service latency and concurrency make this a live operational comparison. The timings cannot isolate the effect of the two rule changes.

**Routing cost.** Eight review reports across five guides flagged incorrect heading metadata on 3D Secure links. Three second reviews returned only the anchor because the retry logic initially treated this as a drafting issue. The coordinator drained the pool and corrected the pending orders. The 69.3-second intervention included 18.6 seconds with no calls active. All earlier attempts were retained. [The final placement check](routing/3ds-final.json) verifies eight rows under Related and one under Sources, each appearing exactly once. Both interruptions are included in the comparison.

## Knowledge quality

| Check | C72 | C73 |
|---|---:|---:|
| Source approvals on attempts 1 / 2 / 3 | 57 / 39 / 4 | 47 / 45 / 8 |
| Full source review returns / requested changes | 47 / 86 | 61 / 120 |
| Mechanical returns before review | 0 | 0 |
| Concepts / combined review returns / requested changes | 21 / 12 / 16 | 18 / 7 / 13 |
| Evidence-only returns with unchanged wording | 2 | 0 |
| Independently approved source chapters | 100 | 100 |
| Fixed answers checked with those chapters | 200 | 200 |
| Located quotations checked | 500 | 498 |
| Extra independent audits passed | 3/3 | 3/3 |

**Completeness checks.** The [review orders](../../../../rules/psp/adyen-ingest.md) required each answer to stand on its own, both dated captures to be compared and older claims to be reconciled with new guidance. All 13 single-contributor concepts received both complete numbered captures on their first review. The draft checker raised just two specific advisories, and the combined checker raised none. Independent reviewers still returned 61 source submissions and seven combined changes. [The issue ledger](review-findings.json) preserves decisions and requested changes.

**Execution and rendering.** The coordinator verified the role options before dispatch and during recovery. All 100 installed source pages matched the independently reviewed bytes. No separate formatting sessions were needed, compared with 19 for C72.

[Review wording](review-mentions.json) points to the next opportunity. Of 61 source returns, 45 mentioned an answer and 20 mentioned historical text. C72 had 37 and seven respectively across 47 returns. These literal word counts overlap and do not classify severity.

The [200 answers](queries.csv) were checked with their source chapters. No blind query benchmark was run. The [additional audit](source-audit.json) covered marketplace account structure, Advanced flow and the ACH Direct Debit Web Component. Overall, the final review gates passed in both rounds. The lower first-pass approval rate makes it premature to claim higher factual accuracy.

### Examples checked against both capture dates

| Topic | What a reader needs to distinguish |
|---|---|
| [3D Secure](../../../../wiki/concepts/adyen-3d-secure.md) | The Web payment request and standalone authentication have different browser field requirements. Reuse across PSPs depends on the authorization failure, the refusal code and the expiry of the authentication data. |
| [Refunds](../../../../wiki/concepts/adyen-refunds.md) | Referenced and unreferenced refunds use different validation events. Successful validation can be followed by reversal or failure. |
| [Marketplace payouts](../../../../wiki/concepts/adyen-reporting.md) | An hourly report’s data availability window does not establish its file delivery time. Payout schedules and report generation are distinct. |
| [Recurring payments](../../../../wiki/concepts/recurring-payments.md) | Adyen’s recurring category includes returning shoppers who initiate one-click checkout. Buyer absence describes the merchant-initiated model. |
| [Authorization adjustment](../../../../wiki/concepts/adyen-authorization-adjustment.md) | Confirmation after an asynchronous adjustment comes through the webhook. A successful synchronous adjustment can confirm the new amount in the response. Capture remains asynchronous. |

## Verification

The coordinator verified 200 raw hashes, all approved candidate bytes and 108 existing concept backlink lines. Both catalogs have 3,206 unique entries, covering 3,190 website sources and 16 GitHub sources. There are 3,431 distinct dated website captures. Both dates resolve to the same owner for every C73 guide. All 120 typed files passed scoped validation. The two untyped files passed link and content checks. Whitespace checks passed for all 122 installed files. The local Adyen tests passed.

[Source selection](manifest.json) · [Reviewed differences](reviewed-changes.csv) · [Timing](metrics.json) · [Comparison](comparison.json) · [Checks](verification.json) · [Validation](validation.json) · [Promotion record](promotion/installed.json) · [Remaining shortlist](queue-after/remaining.csv)

## Before C74

Resolve reciprocal entries by the exact existing row and its nearest heading before sending the first review. Eight 3D Secure rows used a different heading from the default. Check each one as well as the source identity. Bind both to the review order and show the reviewer the heading itself.

Test the next change on these same 100 guides. Separate source returns about one answer from corrections to the historical chapter, proposed caption and shared prose. Use the actual return messages as a held-out check. Current automated flags were sparse. Keep full independent review, the fixed audits and the shared job limit during any subsequent live test.

The remaining queue contains 229 changed documentation pages, 107 changed API Explorer references and 54 new documentation pages. The two separately flagged comparison cases remain outside the shortlist.
