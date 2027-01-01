# Adyen C71 · December 27, 2026

**Complete in the local wiki.** All 41 priority revisions have independent approval. All three fixed audit pages passed. The 41 older summaries remain dated history on the same pages. The round ended after validation, with no further ingestion or Git publication.

[Reviewed changes by source](reviewed-changes.csv) · [82 answers](queries.csv) · [Selection](manifest.json) · [Scope](dispatch-contract.md) · [Validation](validation.json) · [Remaining queue](../refresh-2026-12-27/remaining.csv)

## What changed in the captured documentation

| Area | Pages | Difference that matters for retrieval |
|---|---:|---|
| [SEPA Direct Debit](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-sepa-direct-debit-api-only.md) | 10 | The revised Advanced capture instructions give authorizations a 60-day lifetime. September described no expiry. Keep initial bank details and later stored-token payments separate. |
| [Clearpay](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-clearpay-api-only.md) | 9 | Test authorizations expire after 13 days. Merchants using manual capture must capture test payments within 13 days of authorization. September’s test window was one day. |
| [Alipay+](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-alipay-plus-api-only.md) and [Boost Wallet](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-boost-api-only.md) | 14 | The guides distinguish simulation through Adyen after test setup from direct live penny tests. The simulator cannot establish live acceptance. |
| [Managed payout schedules](../../../../wiki/concepts/adyen-platforms.md#december-2026-documentation-changes) | 2 | The two Balance Platform GET references mark `userSettlementTimeZone` optional in the 200 response. November’s tables marked it required. `userSettlementTime` remains required. No default time zone is established. |
| [MB WAY](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-mb-way.md) | 1 | The adjustable daily cumulative ceiling increased from EUR 5,000 to EUR 10,000 in the documentation. December leaves the default unspecified. |
| [Klarna disputes](../../../../wiki/sources/adyen/source-adyen-docs-risk-management-understanding-disputes-dispute-timeframes.md) | 1 | The consumer RFI window in the table changed from 14 to 21 calendar days. The seven-day and 96-hour reason-code exceptions remain separate. |
| [AusPayNet](../../../../wiki/sources/adyen/source-adyen-docs-online-payments-auspaynet-compliance-guide.md) | 1 | The quarterly fraud calculation moved from merchant account to company account in the guide’s wording. |
| [ACH verification](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-ach-direct-debit-verification-with-giact.md) | 1 | The zero-amount row omits the earlier API-only label. This omission alone cannot establish eligibility for other integrations. |
| [Terminal input](../../../../wiki/sources/adyen/source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-amount.md) | 1 | The GetAmount instructions now use `TextInput` where September used `DigitInput`. The guide specifies an empty field when the user selects Cancel. |
| [Cegid Retail Y2](../../../../wiki/sources/adyen/source-adyen-docs-plugins-cegid-retail-y2-set-up-the-plugin.md) | 1 | The setup download moved from v2.1.33 to v2.1.41. The uninstall and reboot instructions concern upgrades to an existing integration. |

These comparisons describe the selected website captures. They do not establish real-world rollout dates, account eligibility or production outcomes. The example links above lead to individual editions. The [complete ledger](reviewed-changes.csv) identifies each exact integration, URL owner, date pair and reviewer.

## Review and validation

- All 39 guides and both API Explorer responses already had a unique wiki owner. The two response pages were refreshed because their prior summaries made specific claims about required fields. No new API summary was created.
- Of 41 sources, 24 passed on the first attempt, 16 on the second and one on the third. Of 18 correction requests, one came from a duplicate quote and 17 from independent reviewers. Common issues included distinguishing an initial bank-detail payment from a later token payment and retaining the manual-capture condition. Every final candidate received full independent review.
- All **82 fixed answers** were reviewed with their sources. This measures ingestion checks. A fresh, blind query benchmark would require separate questions and sessions.
- [Three full audit checks](source-audit.json) covered MB WAY, SEPA Android Component and Boost Wallet API-only. All passed. No expansion was needed.
- The nine concepts required 11 [combined reviews](merge-review/). Two corrections restored the manual-capture condition and narrowed the empty-field statement to the user's Cancel action. Both passed re-review before installation.
- The coordinator checked 82 raw hashes, 205 current quotations, 52 [typed pages](validator-scoped.txt) and two additional catalog/log files. The two exhaustive catalogs each have 3,206 distinct source entries, including 3,190 website sources and 16 GitHub sources. The [54 installed files](promotion/installed.json) matched their [approved plan](promotion/plan.json). The controls, reviewer sessions and recorded answers passed [reconciliation](verification.json).

## Timing

| Measure | Observed |
|---|---:|
| Start of shortlist preflight to installed validation | 11m 34s |
| First dispatch to installed validation | 9m 58s |
| First draft dispatch through final source review | 7m 56s |
| Elapsed time with at least one active call | 8m 09s |
| Elapsed time without an active call after dispatch | 1m 49s |
| Final assembly and checks before installation | 3.63 s |
| Install and post-install validation | 2.56 s |

The run used 59 worker calls, 58 review calls, three audits and 11 combined reviews. Peak concurrency was 10 shared slots. The fallback to eight did not trigger. Source, audit and combined reviews overlapped. The 109.4 seconds without a model call include coordination, scheduling gaps and checks. They exclude preparation before dispatch and final reporting after validation. They cannot measure all coordinator effort because some work ran alongside the calls.

[Measured timing](metrics.json) · [Events](events.jsonl) · [Prior-claim checks](historical-checks.json) · [Source and concept routes](reciprocal-routes.json)

## Remaining work

The [verified shortlist](../refresh-2026-12-27/shortlist.csv) contains 631 first-pass recommendations. The [590 remaining](../refresh-2026-12-27/remaining.csv) comprise 429 revised guides, 107 revised API references and 54 new guides. No subsequent round was launched.

Two additional September guides explicitly describe a one-day manual test capture limit for [Flutter Component](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-clearpay-flutter-component.md#L20) and [React Native Component](../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-clearpay-react-native-component.md#L20). The prior assessment had classified these as related follow-ups without a direct match. [Rows 1054 and 1059](../refresh-2026-12-27/outside-c71.csv) warrant separate full review of their own December captures. Neither was edited or counted in C71.

Before the next round, check whether a condition can be lost when shortening the source for a caption or concept. Test the resulting instruction against both the initial and subsequent payment, manual and automatic capture, and user cancel and timeout cases where applicable.
