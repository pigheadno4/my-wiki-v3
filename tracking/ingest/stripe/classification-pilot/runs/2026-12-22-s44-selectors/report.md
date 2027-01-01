# Stripe S44 selector classification replay

22 December 2026 · [Pilot rules](../../../../../../rules/psp/stripe-selector-pilot.md) · [Frozen jobs](manifest.json) · [Recorded S44 control](../../../stripe-campaign-44/report.md) · [Metrics and 49 paired results](metrics.json) · [Events](events.jsonl)

**All 49 final decisions matched S44. The combined worker and review time fell 2.1%.** I would keep the live workflow unchanged for S45. The smaller orders reduced model output and improved the typical page, but the slowest pages took longer. One run gives little evidence that a live round would finish materially sooner.

## What was tested

The coordinator verified all 100 S44 raw identities, then selected exactly the 49 pages with the standard variant notice. They were the same 49 entries as the [November inventory](../../../stripe-campaign-44/variant-gaps.json). The control reuses S44’s original calls and judgments unchanged. Only the lighter arm dispatched fresh calls.

Each worker and independent reviewer received one full numbered raw, both original questions, the relevant role instructions, parent candidates with pinned excerpts and the extracted options. They saw no S44 answers, approved captions, decisions or post-ingestion summaries. The [order builder](../../selector_orders.py) removes unrelated source and topic excerpts. The [coordinator](../../selector_replay.py) expands the worker’s chosen line numbers to verbatim quotations, supplies the exact link metadata and assembles the two answers. A separate full review checks that result. A substantive rule or ambiguous owner blocks automatic navigation.

Both arms used gpt-6.3-astra, low worker effort, medium reviewer effort and a ten-call ceiling. The replay used the original selector dispatch order. It peaked at ten with no service retries or fallback to eight. The two extra calls were a semantic correction and its full review.

## Speed

| Measurement | Recorded S44 | Lighter replay | Change |
| --- | ---: | ---: | ---: |
| Worker and reviewer calls | 98 | 100 | +2 |
| Worker time, summed | 1,559.9 s | 1,347.5 s | −13.6% |
| Reviewer time, summed | 1,293.4 s | 1,445.9 s | +11.8% |
| **Combined time, summed** | **2,853.3 s** | **2,793.4 s** | **−2.1%** |
| Mean per page | 58.2 s | 57.0 s | −2.1% |
| Median per page | 58.3 s | 49.3 s | −15.5% |
| 90th percentile per page | 67.7 s | 88.4 s | +30.7% |
| Mean active selector calls | 7.94 | 9.14 | +1.20 |
| First selector dispatch to final review | 359.4 s | 305.7 s | −15.0% |
| Observed pages per minute over that span | 8.18 | 9.62 | +17.6% |
| Estimated elapsed time with ten dedicated slots | 309.9 s | 305.6 s | −1.4% |
| Prompt bytes sent by the coordinator | 2,461,346 | 806,002 | −67.3% |
| Reported input tokens, including cached tokens | 2,248,894 | 1,921,459 | −14.6% |
| Reported output tokens | 23,804 | 10,637 | −55.3% |

**How to interpret the times.** Per-page time sums the recorded dispatch-to-return durations for the worker and independent reviewer, including corrections. The sum across 49 pages fell by 60.0 seconds of overlapping work. S44 shared its slots with 51 other pages, while the replay had the full pool. The 53.7-second difference in observed elapsed spans includes this scheduling advantage.

The equal-slot estimate assigns both sets of observed per-page durations in the same order to the next free one of ten slots. It assumes fixed durations and excludes gaps between calls. That model gives a 4.3-second saving. Service conditions can vary. Neither figure establishes a causal speedup for a whole live campaign.

The replay took 305.7 seconds through classification, then 26.1 seconds for its three fixed audits. Setup took 1.2 seconds. Audits and setup are excluded from both timing columns. The historical fixed audit covered Box and two non-selectors, so it has no equivalent three-selector duration.

**32 pages were faster and 17 slower.** The median paired change was a 5.0-second reduction. The two arms have different distributions, so this differs from subtracting their separate medians. [Button](attempts/stripe-apps-components-button.json) took 120.6 seconds versus 59.2 despite first-pass approval. [SettingsView](attempts/stripe-apps-components-settingsview.json) took 94.1 seconds versus 63.4 after a correction. Several slower pages had no correction or service error. The records do not identify a single cause for those delays.

## Knowledge quality

| Check | S44 | Lighter replay |
| --- | ---: | ---: |
| Navigation-only outcomes | 49/49 | 49/49 |
| Correct source parent and concept | 49/49 | 49/49 |
| Ordered labels, URLs, queries and inventory status | 104/104 | 104/104 |
| Located quotations in accepted results | 243 | 245 |
| First-pass approvals | 49/49 | 48/49 |
| Final independent approvals | 49/49 | 49/49 |
| Open cases | 0 | 0 |

The coordinator compared every route with the accepted S44 record, checked the title and introduction against the raw, and verified every quotation, option, query, locator and status. All 98 fresh classification answers received independent review. The three additional audits passed for [Box](audits/stripe-apps-components-box.json), [MeterChart](audits/stripe-apps-components-meterchart.json) and [Inline](audits/stripe-apps-components-inline.json). These checks assess classification quality. They do not measure downstream query accuracy or latency.

- **Scope.** Forty-three components listed v8 and v9. Five also listed 9Next. The [backend example](attempts/stripe-apps-back-end-app-example.json) listed Platform key, OAuth 2.0 and Restricted API key. Its worker selected the specific server-side guide over the general Stripe Apps overview. Both Dashboard-specific component descriptions were retained even though the parent did not list those exact child URLs.
- **Gaps.** All 104 linked implementations were uncollected. The replay preserved the exact fetch URL and canonical URL including query, with no inferred availability, removal or implementation changes.
- **Correction.** The SettingsView reviewer flagged wording that could imply an SDK selector imposed an integration constraint. A new worker answer explicitly treated the options as navigation. A fresh full review approved it. The earlier attempt remains in the record.
- **Ambiguous language.** [ButtonGroup](attempts/stripe-apps-components-buttongroup.json) describes limited layout space. [TaskList](attempts/stripe-apps-components-tasklist.json) describes tasks users must complete. Both roles saw the flagged text. The approved answers retained the UI meaning without inventing an integration requirement.

The [input controls](../../test_selector_replay.py) checked extra content, deprecation, eligibility, preview, restrictions, altered identities, changed inventory and competing parents. The [result checks](../../selector_checks.py) caught all 863 single-field mutations on copies of accepted records, including 520 changes to individual variant fields. These synthetic tests assess specific failure modes. The 49 real pages were all navigation-only, so they cannot estimate the rate of missing substantive material on other pages.

## Verification and next step

All 42 classification-pilot tests and 28 Stripe ingestion tests passed. The full repository suite ran 868 tests with the same six GitHub registry failures as S44. Their exact names are in the [verification record](verification.json). The coordinator compared all 6,752 wiki Markdown files, 335 S44 evidence files and the active campaign ledger with their pre-run hashes. All were unchanged. S45 remains queued with 465 captures remaining. No collection, source generation, wiki publication, commit or push took place.

Run `python3 tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s44-selectors/verify.py` from the repository root to reconstruct the comparison from the preserved records without invoking a model.

**Next experiment.** Test a deterministic candidate plus one independent full reviewer on strict selectors in isolation. Escalate any substantive text, uncertain scope, changed identity or disputed parent to the full two-role workflow. Include real pages with substantive rules alongside the current 49 selectors before proposing a live change. This would test whether reducing calls saves more time than reducing prompt size.
