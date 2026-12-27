# Braintree B48 compared with the original B47 run

**B48 installed 80 new sources and four direct raw references.** The wiki now has 860 Braintree website sources and 17 GitHub sources. All 168 assisted retrieval checks passed. Throughput rose 28.0% by approved sources per minute and 34.4% by input pages per minute. Total elapsed time rose 38.9% for the larger round.

| Live measurement | [B47](../braintree-campaign-47/retrospective.md) | [B48](metrics.json) |
| --- | ---: | ---: |
| Inputs | 45 refreshed | 44 new + 40 recovered |
| Current raw words | 48,403 | 76,901 |
| Previous raw words for the same URLs | 46,127 | 0 |
| Activation through source approvals | 8m 56s | 17m 12s |
| Activation through wiki installation | 18m 02s | 23m 46s |
| Activation through close | 21m 17s | 29m 34s |
| Sources per minute through close | 2.11 | 2.71 |
| All inputs per minute through close | 2.11 | 2.84 |
| Time without an active model call | 7m 32s | 6m 06s |
| Grouped review through installation | 8m 22s | 5m 48s |
| Follow-up group reviews | 9 | 5 |
| Passed first full review | 34/45 (75.6%) | 64/80 (80.0%) |
| Final source approvals | 45/45 | 80/80 |
| Fixed source audit | 3/3 | 3/3 |
| Navigation and detail checks | 45 + 45 | 84 + 84 |

The timing uses the original [B47 metrics](../braintree-campaign-47/metrics.json) and B48 [events](events.jsonl). Both exclude pre-activation preparation and reporting after close. The two live runs have different raw pages, evidence volumes and questions. B47 compared every changed page with its prior capture. B48 spent 3m 39s on semantic classification for all 84 incoming pages. These measurements cannot isolate either rule or establish a general change in answer accuracy.

## Where the time went

| Consecutive B48 windows | Elapsed | No call active |
| --- | ---: | ---: |
| Full classification | 219.4 s | 0.3 s |
| Queue setup | 1.9 s | 1.9 s |
| Drafting and review | 810.7 s | 0.0 s |
| Fixed audit and preparation | 45.6 s | 5.8 s |
| Combined review, corrections, recheck and installation | 348.2 s | 189.6 s |
| Retrieval, validation and reconciliation | 348.7 s | 168.3 s |

The [time without a model call](comparison.json) before installation fell from 339.4 to 197.7 seconds (41.7% less). Including validation and final checks, it changed from 452.4 to 366.0 seconds. This measure includes inspection, edits, launcher waits, checks and idle time. It excludes coordinator work done alongside other calls. Coordinator CPU and human labor were not timed.

| Median over regular submissions | B47 (58) | B48 (96) |
| --- | ---: | ---: |
| Worker call | 28.6 s | 32.2 s |
| Independent review call | 26.4 s | 31.2 s |
| Worker result to review dispatch | 12.5 ms | 7.7 ms |
| Reviewer result to decision | 2.3 ms | 1.4 ms |

Ten concurrent calls were observed in each run. B48 averaged 8.12 active roles during drafting and review, including retries on the last few pages. B47 averaged 8.88 in its regular source phase. Both reduced the ceiling to eight. In B48, two local launcher diagnostics led to two identical transport retries. The last approval arrived 98.3 seconds after the previous one. The [slot audit](verification.json) found no violations.

## What the changes achieved

**Inherited text.** Every B48 source was new to the wiki, including the recovered captures. There were no inherited passages to route. B47 had two inherited findings. This run supplies no fresh estimate for that optimization.

**Evidence in the first combined review.** The first pass took 108.2 seconds, up from 76.0. Four groups requested changes in both rounds. B48 needed five more reviews, down from nine. Nine approvals stayed valid because all inputs were identical. The changed groups and one dependent iOS group ran together in 50.7 seconds. The whole merge and installation window shrank by 30.6%. There were no separate rounds just to fetch missing proof. Two resubmissions also included mobile README evidence already available to other groups. Of the 189.6 seconds in this window without an active call, 153.2 elapsed between the initial findings and starting the correction pass.

## What changed in the wiki

Sixteen drafts needed one revision. The reviewers corrected the scope of PayPal Order capture limits, the production credentials warning, Visa monitoring criteria and other claims. All three fixed audits passed. Seventeen assembled sources received additional reviewed changes, including warnings prepared before the first grouped review. The initial groups made nine requests covering eight distinct issues.

- Android SDK and Web Drop-in reviewers independently identified the same ambiguity. The [Android overview](../../../../wiki/sources/braintree/source-braintree-docs-guides-drop-in-overview-android-v5.md) now distinguishes the documentation path from SDK support and points to the v4 setup guidance.
- The [3DS guide](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5.md) separates the earlier July Drop-in notice, September repository schedule and October website schedule. Readers can see which document gave each date. Live processing status remains unverified.
- The [PayPal review](merge-review/paypal-braintree-integration/feedback.json) identified conflicting Pay Later flow advice, JavaScript App Switch availability, iOS App Switch configuration and the first Android PayPal Order version. It also narrowed immediate settlement to the named mutation and distinguished client-side Vault eligibility from server-side customer association.

## Retrieval and checks

The [query audit](query-audit.md) took 180.5 seconds for 168 questions (55.9 per minute). B47 took 83.0 seconds for 90 (65.1 per minute). Both use assigned evidence in groups of three, including the installed routes and full raw captures. All 84 routes and 84 details passed, including eight direct-reference answers. Conflicting evidence remains visible. This is a scoped check of retrievability and qualifications. It does not establish blind search quality or confirm current provider behavior.

Six audit answers included explanatory notes while passing both checks. I reviewed the [notes](query-notes.json) for positions 6, 40, 44, 57, 74 and 81 before close. They describe explicit qualifications, including conflicting tokenization inputs and VAMP thresholds. The conflicting details themselves remain unresolved in the captured documentation. No grades were changed.

The [before and after checks](validation.json) show zero issues on 96 typed pages. All 392 approved source quotations matched their raw lines. The 11 pre-existing global PayPal findings and six GitHub registry failures across 938 tests remained identical. A temporary Git fixture read stalled during the post-install suite. The coordinator ended that blocked child alone and the reader's built-in retry completed. The suite took 340.5 seconds compared with 135.1 seconds before B48. The 341.7-second validation window overlapped the query audit. All elapsed results include that wait once. For comparison before those checks, installed sources per minute rose from 2.50 to 3.37.

## Next improvement

Keep the shared ten-call limit and fallback to eight. Start preparing the specific corrections as soon as the first reviewer reports them, then check the settled dependencies together. Preload the dated notices wherever they recur, including 3DS and PayPal overview pages. The median dispatch gap is under 10 ms. Moving the correction work earlier offers more room to save time than increasing the slot limit. Test it against these eight distinct issues before adopting it.

[Operational record](monitor.md) · [Verification](verification.json) · [Query audit](query-audit.md) · [Braintree index](../../../../wiki/braintree-index.md)
