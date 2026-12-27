# Stripe S45 live ingestion compared with S44

22 December 2026 · [Live selector rule](../../../../rules/psp/stripe.md#live-stripe-apps-selectors) · [S45 scope](dispatch-contract.md) · [S44 control](../stripe-campaign-44/report.md) · [Metrics](metrics.json) · [Route comparison](comparison.json) · [Local results](source-generation/promotion/results.json)

**S45 took 34m 12s for 100 captures, up 16m 23s from S44.** It contained 2.26 times as many bytes and required 93 factual contributions versus 47. End-to-end factual throughput rose 3.1%, while approvals per minute during drafting fell 32.5%. Only two pages qualified for extraction. Both passed on the first review. These two live batches cannot isolate the effect of the rule change.

The [checkpoint](../remaining-ingestion/progress.json) closes positions 3,801–3,900. The coordinator installed 92 new factual sources, updated one earlier migration guide and attached seven navigation entries. Nine concepts changed, including three new ones covering fee credits, Visual Studio Code and Stripebot. One earlier Secret Store page gained a corresponding warning. The four catalog and log updates bring the total to 114 affected wiki paths and 2,019 Stripe sources. Of 4,777 November captures, 4,412 are settled and 365 remain. The campaign is paused before S46. No collection, commit or push occurred.

## What the selector rule saved

The [extractor](../../../../scripts/stripe_ingest_selectors.py) checks the pinned page, collection inventory, ordered options and unique parent. For an exact Stripe Apps component or authentication selector it prepares both answers, quotes and link metadata. One independent reviewer reads the entire page and checks the proposal. Uncertain or substantive cases take the full classification path. Identity mismatches block approval.

| Live selector | Disposition | Classification calls | Summed call time | Variants |
| --- | --- | ---: | ---: | ---: |
| [Front-end app example](attempts/stripe-apps-front-end-app-example.json) | UI guide, extraction accepted | 1 | 21.2 s | 3 |
| [Full-stack app example](attempts/stripe-apps-full-stack-app-example.json) | Apps overview, extraction accepted | 1 | 34.9 s | 3 |
| [Payment Request Button](attempts/stripe-js-elements-payment-request-button.json) | Full triage and factual migration update | 2 | 52.2 s | 2 |

The two eligible pages averaged **28.0 seconds of call time per page**, 51.8% below the 58.2 seconds across 49 original S44 selectors. Each saved one classification worker call. Neither needed escalation. Calls overlap, so this difference cannot be subtracted from elapsed round time. The stronger comparison remains the [same-input S44 pilot](../classification-pilot/runs/2026-12-22-s44-deterministic/report.md), which recorded 21.9 seconds per page across all 49 with extraction.

The [S44 regression](selector_regression.py) matched all 49 approved proposals and 104 variants using the saved reviews. Extraction blocked 10 of the 14 counterexamples. The other four passed structural checks and needed the independent reviewer. The live Payment Request Button page included deprecation guidance. The [migration guide](../../../../wiki/sources/source-stripe-express-checkout-element-migration.md) retains the earlier evidence and the new dated guidance. The [approved routes](routing.approved.json) and [variant inventory](variant-gaps.json) preserve all eight labels and exact query destinations across the three selectors. All eight linked bodies were absent from the collection. Their behavior remains unverified.

## Workload and elapsed time

Times run from activation through validated local installation, including waits, retries and corrections. They exclude rule development, historical replay and reporting. The [comparison script](compare.py) checks both saved time spans, recomputes coordinator time and groups observed classification calls by final route. Differences use unrounded measurements.

| Workload and speed | S44 | S45 |
| --- | ---: | ---: |
| Captures | 100 | 100 |
| Raw bytes | 414,759 | 936,163 |
| Raw lines | 7,088 | 16,478 |
| Factual contributions / navigation only | 47 / 53 | 93 / 7 |
| Captures per minute end to end | 5.61 | 2.92 |
| Raw bytes per second end to end | 388 | 456 |
| Factual contributions per minute end to end | 2.64 | 2.72 |
| Approvals per minute during drafting | 9.80 | 6.61 |
| Mean concurrent calls during classification | 9.34 | 7.67 |
| Mean concurrent calls during drafting | 9.15 | 8.35 |

| Phase | S44 | S45 | Change |
| --- | ---: | ---: | ---: |
| Classification and review | 605.1 s | 868.5 s | +263.3 s |
| Independent classification audits | 24.0 s | 50.4 s | +26.3 s |
| Drafting, review and corrections | 287.7 s | 843.9 s | +556.2 s |
| Independent source audits | 24.9 s | 44.6 s | +19.6 s |
| Merge review including rechecks | 78.8 s | 127.5 s | +48.8 s |
| Coordinator outside these phases | 48.6 s | 117.0 s | +68.4 s |
| **Total** | **1,069.1 s** | **2,051.8 s** | **+982.7 s** |

Drafting and review account for 57% of the extra elapsed time. S45 needed 46 more contributions and processed each approval more slowly. Classification of factual pages also took longer per page, averaging 66.7 seconds of summed calls versus 53.9 seconds in S44.

Both rounds had a shared ceiling of ten and fallback to eight. S44 ran without fallback. In S45 the [local launcher](launcher-errors.json) initially failed to initialize in the read-only sandbox. No model orders started in those attempts. Classification resumed at eight. The pool returned to ten after the classification audits, then dropped to eight when source calls timed out and stayed there through close.

The [scheduler audit](scheduler-audit.json) records 444 attempts, 434 successful calls and ten recovered retries with unchanged orders. Eight attempts hit the 100-second deadline and two had other execution errors. Of the 444 attempts, 379 started under the eight-slot limit. Peak concurrency was ten and no dispatch exceeded the active limit. Failed attempts occupied 899.8 seconds across parallel slots. Their elapsed impact overlaps other work.

## Coordinator and merge review

Coordinator time is the elapsed time outside the five processing and review phases. It includes setup, gaps, validation and installation. Concurrent preparation is counted only within its phase.

| Interval | S44 | S45 | Change |
| --- | ---: | ---: | ---: |
| Activation to classification | 25.2 s | 47.8 s | +22.6 s |
| Classification to audit | 0.0 s | 0.0 s | 0.0 s |
| Classification audit to drafting | 6.4 s | 6.3 s | −0.1 s |
| Drafting to audit | 0.9 s | 0.9 s | 0.0 s |
| Source audit to merge review | 4.7 s | 50.3 s | +45.6 s |
| Final checks and installation | 11.5 s | 11.9 s | +0.4 s |
| **Coordinator alone** | **48.6 s** | **117.0 s** | **+68.4 s** |
| **Coordinator plus merge review** | **127.4 s** | **244.6 s** | **+117.2 s** |

Coordinator time rose from 4.5% to 5.7% of elapsed time. Including merge review, the share stayed at 11.9% in both rounds. Two intervals explain 68.2 of the 68.4 extra seconds. Startup included launcher recovery. After the source audit, staging detected two pre-existing whole-page links to the same invoice tax guide in the Stripe index. The [index correction](source-generation/promotion/index-anchor.json) retained the title link and directed the dated listing to the relevant section. The routing helper found one of seven navigation parents. The coordinator supplied the other six before first classification, avoiding late reroutes.

The [merge audit](source-generation/promotion/independent-merge-audit.json) covered 14 initial independent review targets. The first wave took 58.2 seconds. Corrections and dependency preparation took 42.6 seconds, followed by 26.7 seconds for four fresh reviews. All passed.

## Knowledge quality

| Measure | S44 | S45 |
| --- | ---: | ---: |
| First-pass classifications | 99/100 | 92/100 |
| First-pass drafts | 46/47 (97.9%) | 90/93 (96.8%) |
| Independent audits passed | 6/6 | 6/6 |
| Located quotations in classifications / drafts | 496 / 229 | 494 / 459 |
| Merge findings | 1 | 2 |
| Wiki paths verified | 66 | 114 |
| Open reviews / new global findings | 0 / 0 | 0 / 0 |

More classifications needed correction in S45. All 100 classifications and 93 factual contributions ultimately passed. The [classification audits](coordinator-audits.json) and [source audits](source-generation/coordinator-audits.json) each checked three samples. The [preflight checks](preflight-results.json) covered 95 rendered proposals. An additional attempt failed the quotation check before rendering. The [overlap decisions](overlap-decisions.json) document why customer tax ID validation and webhook evidence warranted separate coverage while the general invoice tax capture could be attached to an existing guide.

- The [Visual Studio Code correction](source-generation/promotion/reconciled/stripe-vscode.json) restored the sandbox-only limit on viewing API request logs.
- The [Secret Store correction](source-generation/promotion/reconciled/stripe-apps.json) attributed the access statement to the family guide. The topic and the earlier source retain the conflict with the uploaded-app wording.
- The [navigation tests](navigation-tests.json) detected all 73 single changes to ownership, links, captions, scope, labels, queries or collection status. The S41 regression still detected its four historical defects and all 324 mutations.

The scoped validator passed 112 typed pages. The Stripe index and wiki log passed separate checks. The complete wiki inventory matched the approved changes. Only S45 changed in the round ledger. All 84 targeted tests passed. The 872-test suite retained the same six GitHub registry failures as S44, and global validation retained the same 11 PayPal findings. The [promotion record](source-generation/promotion/results.json) lists the test cases and page hashes.

These checks support comparable final ingestion quality, with more rework. The 200 [classification answers](actual-query-answers.json) belong to triage. Downstream query accuracy and latency were outside this run.

## Recommendation

Keep the narrow selector rule and the independent read. Before the next round, check launcher readiness once and screen the existing index for duplicate destinations during startup. Focus the next speed test on drafting. Compare eight and ten slots on the same substantive pages and track approvals per minute, deadline hits and rework. S45 saw timeouts at both limits.

## Reproduce at the S45 checkpoint

Run from the repository root. These checks read the local evidence and make no model calls.

```sh
python3 tracking/ingest/stripe/stripe-campaign-45/verify.py
python3 tracking/ingest/stripe/stripe-campaign-45/selector_regression.py
python3 tracking/ingest/stripe/stripe-campaign-45/compare.py
```
