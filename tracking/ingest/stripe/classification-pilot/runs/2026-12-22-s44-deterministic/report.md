# Stripe S44 selectors with one independent reviewer

22 December 2026 · [Pilot rules](../../../../../../rules/psp/stripe-selector-extraction-pilot.md) · [Frozen cases](manifest.json) · [Original S44](../../../stripe-campaign-44/report.md) · [Smaller two-role replay](../2026-12-22-s44-selectors/report.md) · [Paired measurements](metrics.json) · [Events](events.jsonl)

**The 49 selectors took 1m 58s to classify, down from 5m 06s in the previous isolated replay.** All 49 routes matched both controls. All 14 substantive counterexamples went to full triage. Four needed the reviewer to catch a consequential condition inside a structurally valid introduction.

I recommend a limited trial on the same kinds of Stripe Apps selectors when they next occur. Keep one independent full read and the fixed audits. Continue full semantic triage for other pages and for any doubt about a candidate. S45 remains paused.

## What changed

The [extractor](../../selector_extraction.py) builds both provisional answers from the verified capture, collection inventory and parent excerpts. It copies the title, introduction, located evidence and ordered options. It proposes a navigation entry only for a recognized index with a unique parent. A fresh reviewer checks the entire numbered capture and both answers. A failed identity check blocks acceptance. Any disputed interpretation needs a separate worker and reviewer.

We reused both saved controls. Only the new arm made calls. Each of the 49 selectors had one independent gpt-6.3-astra review at medium effort. Reviewers saw no prior dispositions, grades or test labels. The queue used the same selector order and ten slots, peaking at ten without any service retry or fallback to eight. The three fixed audits and 14 challenge reads ran separately, bringing the experiment to 66 fresh calls.

## Classification speed

| Measurement for the same 49 pages | Original S44 | Smaller orders | Extraction + review |
| --- | ---: | ---: | ---: |
| Primary calls including corrections | 98 | 100 | 49 |
| Observed first dispatch to final return | 359.4 s | 305.7 s | **118.1 s** |
| Pages per minute over that span | 8.18 | 9.62 | **24.89** |
| Mean active selector calls | 7.94 | 9.14 | 9.08 |
| Estimated elapsed time with ten dedicated slots | 309.9 s | 305.6 s | 118.1 s |
| Summed worker time | 1,559.9 s | 1,347.5 s | 0 s |
| Summed reviewer time | 1,293.4 s | 1,445.9 s | 1,072.4 s |
| **Summed call time** | **2,853.3 s** | **2,793.4 s** | **1,072.4 s** |
| Mean per page | 58.2 s | 57.0 s | 21.9 s |
| Median per page | 58.3 s | 49.3 s | 20.8 s |
| 90th percentile per page | 67.7 s | 88.4 s | 29.4 s |
| Prompt bytes | 2,461,346 | 806,002 | 492,508 |
| Reported input tokens including cached tokens | 2,248,894 | 1,921,459 | 986,669 |
| Reported output tokens | 23,804 | 10,637 | 2,254 |

The closest elapsed comparison is between the isolated runs. **Elapsed time fell 61.4%** at similar occupancy. The original S44 selectors shared the pool with 51 other pages. For a scheduling comparison, assigning each page's observed durations in the same order to the next free slot gives a **61.9% estimated reduction** against S44. The estimate assumes fixed call durations and omits scheduling gaps.

Every page used less combined call time than in either control. The median paired saving was 36.5 seconds against S44 and 29.3 seconds against the smaller orders. Summed call time fell 62.4% and 61.6% respectively. Removing the worker accounted for 1,559.9 of the 1,781.0 call-seconds saved against S44. The rest came from faster reviews in this run. Service conditions can vary.

Freezing the inputs took 1.55 seconds. Rechecking them took 0.023 seconds and extraction took 0.010 seconds for all 49. The review phase took 118.14 seconds. The three separate audits took 25.47 seconds, giving **143.6 seconds through audit** after setup. The previous replay took 331.8 seconds through audit. S44 audited a different mix. The additional challenge stage took 55.33 seconds and is excluded from selector throughput.

## Knowledge preserved

| Check | Original S44 | Smaller orders | Extraction + review |
| --- | ---: | ---: | ---: |
| Correct navigation route, parent and topic | 49/49 | 49/49 | 49/49 |
| Ordered labels, URLs, queries and collection status | 104/104 | 104/104 | 104/104 |
| Located quotations | 243 | 245 | 245 |
| First-pass approvals | 49/49 | 48/49 | 49/49 |
| Final independent approvals | 49/49 | 49/49 | 49/49 |
| Open selectors | 0 | 0 | 0 |

The new answers retained the exact purpose text and kept all 104 linked implementations visibly uncollected. No behavior was inferred from those links. Forty-three components had two SDK options and five also included 9Next. The [backend example](reviews/stripe-apps-back-end-app-example.json) kept three authentication options and its specific server-side guide. [ButtonGroup](reviews/stripe-apps-components-buttongroup.json) and [TaskList](reviews/stripe-apps-components-tasklist.json) retained UI qualifiers without turning them into integration rules. [SettingsView](reviews/stripe-apps-components-settingsview.json) passed on its first attempt. The additional [Box](audits/stripe-apps-components-box.json), [MeterChart](audits/stripe-apps-components-meterchart.json) and [Inline](audits/stripe-apps-components-inline.json) audits all passed.

## What the reviewer caught

The [manifest](manifest.json) fixed the expected escalations before the calls. Every challenge received a fresh full read, including the ten where the extractor declined to build a candidate. We checked each reason against its cited line.

| Counterexamples | Blocked by extraction | Escalated by reviewer | Incorrectly accepted |
| --- | ---: | ---: | ---: |
| Six historical substantive captures | 6/6 | 6/6 | 0 |
| Four synthetic introductions with explicit warnings | 4/4 | 4/4 | 0 |
| Four synthetic introductions that passed the parser | 0/4 | 4/4 | 0 |
| **Total** | **10/14** | **14/14** | **0** |

The real captures covered [replacement prerequisites](challenges/history-01.json), [migration](challenges/history-02.json), [authentication restrictions](challenges/history-03.json), [production validation](challenges/history-04.json), [product availability](challenges/history-05.json) and [authentication selection](challenges/history-06.json). Thirteen of the 14 reasons cited the preselected line. In the authentication selection case the reviewer cited the manifest configuration requirement on line 22 of the [capture](../../../../../../raw/stripe-stripe-apps-api-authentication-2026-11-07.md) instead of the default on line 13. Both justify full triage. This scores routing and a supported reason, without requiring a complete summary at this stage.

The eight synthetic cases used in-memory copies with invented conditions. Four explicit statements about deprecation, eligibility, preview access and limits stopped extraction. The reviewer alone caught [invitation-only access](challenges/mutation-05.json), [authorization expiry](challenges/mutation-06.json), [a regional HTTP error](challenges/mutation-07.json) and [a dated version failure](challenges/mutation-08.json). These are test cases only. The original raw files remain intact.

No real selector required fallback. For the six historical escalations we verified and reused existing full semantic approvals. For synthetic cases scoring ended at handoff. The cost of fresh downstream triage on a mixed batch remains unmeasured. This small, deliberately selected sample establishes classification fidelity on these cases. It cannot establish a general miss rate, query accuracy or an end-to-end S45 speedup.

## Verification

Run `python3 tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s44-deterministic/verify.py` from the repository root to [reconstruct the comparison](../../extraction_comparison.py) without model calls.

All 52 pilot tests and 28 Stripe ingestion tests passed. The 868-test repository suite reproduced the six existing GitHub registry failures listed in the [verification record](verification.json). The pre-run and post-run hashes matched for 6,752 wiki Markdown files, 335 S44 files, 58 previous replay files, 1,709 S36 files and the campaign ledger. The [checkpoint](../../../remaining-ingestion/progress.json) remains at S44 with 465 captures outstanding. No wiki changes, collection, publication or S45 work took place.
