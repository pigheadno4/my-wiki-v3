# PayPal developer portal P03 compared with P02

P03 added 84 sources across 28 payment methods to the [live PayPal index](../../../../wiki/paypal-index.md). Through installation, guide throughput rose **22.3%** and time with no role active per guide fell **48.2%**. All 168 assisted retrieval checks passed. One shared caption change triggered a 92.3-second final review of all ten groups.

## Live performance and quality

| Live measure | [P02](../paypal-new-campaign-02/retrospective.md) | [P03](metrics.json) |
|---|---:|---:|
| Guides and curated sources | 48 | 84 |
| December + July words | 97,843 + 89,770 | 88,351 + 13,207 |
| Classification | 2m 55s | 4m 39s |
| Drafting and independent reviews | 6m 43s | 12m 50s |
| Fixed audit | 0m 31s | 0m 30s |
| First group review | 2m 24s | 2m 58s |
| All grouped checks through installation | 8m 32s | 8m 19s |
| Draft and review seconds per guide | 8.40 | 9.17 |
| Initial groups + rechecks | 11 + 20 | 10 + 20 |
| Merge order bytes excluding retries | 20,133,199 | 22,770,479 |
| Activation to installation | 18m 50s | 26m 56s |
| Guides per minute through installation | 2.55 | 3.12 |
| Primary and July words per minute through installation | 9,964 | 3,770 |
| No active role before installation | 193.3s | 175.1s |
| No active role per input before installation | 4.03s | 2.08s |
| No active role during grouped checks and installation | 183.9s | 136.5s |
| Median draft to review dispatch | 7.5 ms | 8.0 ms |
| First drafts approved | 40/48 (83.3%) | 75/84 (89.3%) |
| Final sources approved | 48 | 84 |
| Fixed source audits passed | 3 | 3 |
| Exact quote locations | 239 | 420 |
| Merge reports, including repeat findings | 48 | 27 |
| Source bodies amended after review | 17 | 5 |
| Assisted retrieval checks passed | 96/96 | 168/168 |
| Assisted retrieval elapsed | 1m 46s | 3m 33s |
| Validation elapsed, overlapping retrieval | 8m 05s | 2m 25s |
| Activation to verified close | 26m 56s | 30m 33s |
| Guides per minute through close | 1.78 | 2.75 |
| No active role through close | 573.9s | 179.1s |

P03 covered 75% more guides, with 45.9% fewer words across the primary and comparison captures. Only the BLIK overview has a same-URL July version. Six more guides have distinct July URLs for comparison. The other 77 have no July input. P02 had 48 same-URL pairs. The word counts exclude supporting material and repeated review context. P03's per-guide result cannot isolate the effect of the optimizations. Word throughput through installation fell 62.2%.

The measured interval starts at local campaign activation after evidence import. Installation ends with the single writer verifying the live files. Close includes the retrieval audit, validation and receipt checks. The two post-install stages overlap. P02 included a stalled Git test, so installation is the cleaner measure of ingestion speed. See the [operational record](monitor.md) and [events](events.jsonl).

## Where time went

Time with no active model job includes local work and waits. It is a proxy for coordinator overhead and excludes work done during a model call. It fell 9.4% before installation and 25.7% in grouped review through installation. Source drafting and reviews averaged 7.64 occupied slots. This stage took 9.2% longer per guide. Two timed-out drafts and one malformed response required retries with identical inputs. The coordinator recorded 20.58s in staged assembly across the run, including a repeated local preparation check.

| Merge pass | Orders | Approvals | Reports | Elapsed | Prompt bytes |
|---|---:|---:|---:|---:|---:|
| 1 | 10 | 3 | 26 | 178.3s | 6,161,434 |
| 2 | 10 | 9 | 1 | 92.9s | 8,095,463 |
| 3 | 10 | 10 | 0 | 92.3s | 8,513,582 |

The gaps between complete decisions and the following review starts were 72.4s and 52.6s. Final decision to installation took 10.6s. These are measured elapsed times. The [schedule](merge-review/schedule.json) records queue waits and service intervals separately.

## How the nine controls applied

1. Supplied the related evidence with the first order, including older guides and common disclosure and webhook references.
2. Opened provisional work for every reported issue and retained repeat findings and late reports. All 27 [dispositions](merge-review/reconciliation.json) identify their reviewing groups.
3. Admitted the largest complete order available at each lease. The verifier checked all 30 admissions. The live pool peaked at ten and reduced to eight.
4. Bound approvals to the actual reader scope. All groups depended on the same [APM topic](../../../../wiki/concepts/paypal-apm.md). A shared wording change invalidated every group. No separately scoped reader qualified for reuse.
5. Checked startup diagnostics against the permitted signatures. Accepted 6 validated responses with a harmless startup warning. All 9 failed calls were retried separately.
6. Compared all 84 approved contributions to the existing topic before the first review. Prepared dated BLIK and invoice wording while other drafts were in progress. The reviewers still found other issues.
7. Expanded the changed citations to include the source owners and their raw captures. Every final reader approval is tied to the delivered page and evidence hashes.
8. Prepared private corrections as reports arrived on both passes with findings. The measured automated work that overlapped other active reviews totaled 0.039s. This excludes manual editing and interrupted starts. No time saving is inferred from the arrival gaps.
9. Reconstructed both dated captures for all 96 pairs across the independent orders. Shared-line display reduced 66 of them. Separate copies were smaller for the other 30. This avoided 583,893 bytes, 21.2% of eligible pair bytes and 2.5% of the otherwise identical full orders. The 81 local cache hits did not remove evidence from any reviewer.

## Knowledge quality

The first-draft approval rate improved by 6.0 percentage points. Nine drafts required a second submission and none needed a third. All three [fixed audits](source-audit.json) passed. The [final review](merge-review/summary.json) covers five amended source bodies, both changed portal captions and the full shared topic. Report counts include duplicates and depend on the material under review.

- The [BLIK source](../../../../wiki/sources/paypal/source-paypal-portal-blik.md) preserves two conflicting December refund windows. The dedicated guide gives 13 months after capture. The comparison table gives 180 days. The source and topic identify the disagreement.
- The [invoice guidance](../../../../wiki/sources/paypal/source-paypal-portal-pay-upon-invoice-integrate.md) separates checkout from capture and later payment to Ratepay. The topic preserves the missed-webhook fallback and the correct dispute response period.
- The [Alfamart](../../../../wiki/sources/paypal/source-paypal-portal-alfamart-orders-v2-api.md) and [Scalapay](../../../../wiki/sources/paypal/source-paypal-portal-scalapay-orders-v2-api.md) guides preserve differing statements about who captures. The shared topic also distinguishes offline payment instructions from confirmation, qualifies the privacy link and removes an unsupported generalization about merchant eligibility.

The [retrieval audit](query-audit.md) checked 84 routes and 84 details in 28 independent sessions. Reviewers flagged context at positions 6, 9, 60, 72. The summaries retained the relevant distinctions. The tests supplied the route and dated evidence, and the answering session graded its own retrieval. They cannot establish performance on unaided queries or every claim in the wiki.

The [checkpoint verifier](verification.json) reconciled 89 live hashes, 184 portal sources and a PayPal company count of 363. All 1,338 P02 campaign files retained their hashes. [Validation](validation.json) passed on 87 typed files. All 11 prior wiki findings and six GitHub registry failures in the 963-test suite remained unchanged.

## Recommended next test

Replay the last caption correction against these saved orders. Test whether the common guidance and method-specific sections can be reviewed separately with explicit ownership and dependencies. Require the Przelewy24 comparison to reopen PayU and Verkkopankki. A shared privacy or fulfillment change must still reopen all affected readers. Compare against all 27 reports before adopting any narrower review scope. The last pass used 8,513,582 prompt bytes in 10 calls. Some rechecks would remain necessary even with narrower review scopes.
