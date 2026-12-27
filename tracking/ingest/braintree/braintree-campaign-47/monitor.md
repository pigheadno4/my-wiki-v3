# Braintree B47 operational record

**Complete on 27 December 2026.** Local live update only. The [campaign state](campaign.json), [job receipts](jobs.json), [dispatch controls](dispatch-contract.md) and [timing comparison](retrospective.md) cover this round.

| UTC | Event |
| --- | --- |
| 02:36:53.614 | Activated 45 website refreshes with ten shared slots |
| 02:41:29.608 | Reduced the shared limit to eight after a reviewer launcher error |
| 02:43:21.310 | 43 approved and two held for inherited text |
| 02:45:49.985 | All 45 approved after independent historical checks |
| 02:46:28.474 | All three source audits passed |
| 02:46:33.404 | Started grouped merge review on 65 prepared files |
| 02:54:55.192 | Completed local installation |
| 02:56:18.951 | Received all 90 query results |
| 02:58:11.106 | Completed operational reconciliation with no pending work |

The [two preliminary holds](source-holds.json) were cleared in the final job state. No waiting, ready, held or in-flight jobs remain. The [final plan](promotion/plan.json) covers 45 refreshed entries, two related historical sources, 14 concepts, the company page, provider index and two logs. Five shared pages were rebuilt on concurrent baselines before installation, preserving the separate iOS update. The coordinator installed approved concepts before sources and aggregated the shared catalogs and logs once.

The typed validator passed all 63 typed pages. Index and root log checks were separate. All 780 website sources have exactly one row in both catalogs. With 17 GitHub sources the company total remains 797. All 90 raw hashes, 223 located quotes, approved receipts, reciprocal entries and 65 installed files reconciled. Scoped git whitespace checks passed for the live pages and rules. The original unified diffs in the history review keep their hashed blank context lines.

[Validation](validation.json) recorded the same 11 prior PayPal findings before and after. The same six GitHub registry tests failed in both runs of the 936-test suite. 930 passed in each run. No new failures appeared. The [checkpoint verifier](verify.py) runs with Python from this directory against the installed checkpoint and pinned controls. It detects later changes to these files. [Results at close](verification.json) remain available for comparison.

Raw evidence and prior campaigns were preserved. No PayPal ingestion, next round, commit or publication occurred in this campaign.
