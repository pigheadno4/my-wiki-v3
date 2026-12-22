# Second Stripe pilot · 24 new pages and 48 new questions

20 December 2026 · [Sample](manifest.json) · [Questions](retrieval-checks.md) · [Paired answers](paired.csv) · [Per-page times](timings.csv)

**Ingestion used 73.1% less elapsed time and settled five more pages.** The median query was 3.9% faster. The 48 answers together took 15.4% less reader time. With eight readers the batch finished 16.4% sooner. Full passes went from **43/48 to 45/48**. With one sequential pass through the questions, ingestion plus retrieval fell from 54m 55s to 28m 00s, a 49.0% reduction.

**Keep the raw-only REST path and parallel drafting in the pilot. Hold off on broader adoption.** Both quality gains came from refreshed guides that the original workflow left open. Both copies missed the same material distinction in the disputes overview. On the 34 questions whose pages both workflows settled, scores tied and the optimized median rose by 1.45 seconds on the unrounded timings.

## Ingestion

Both clocks start at verification and stop at the validated close of the disposable wiki. Each includes classification, drafting, review, corrections, audit expansion, queue waits and the coordinator’s writes. Preparation of historical copies and question design are outside the clocks.

| Stage | Original | Optimized |
| --- | ---: | ---: |
| Verification, classification and first audit | 3m 51s | 3m 58s |
| Drafting and independent review | 26m 45s | 4m 10s |
| Final source audit, merges and validation | 1m 25s | 30s |
| Total ingestion time | 32m 01s | 8m 37s |
| Pages settled out of 24 | 18 | 23 |
| Settled pages per hour | 33.7 | 160.1 |
| Source drafts queued | 21 | 12 |
| Source drafts approved | 20 | 12 |
| Approved drafts included at close | 15 | 12 |
| Raw-only REST entries | 0 | 10 |
| Other navigation links | 3 | 1 |
| Additional worker attempts | 9 | 9 |
| Ingestion model calls | 135 | 80 |
| Peak active source jobs | 1 | 4 |
| Ingestion input tokens | 3,432,949 | 2,254,011 |
| Ingestion output tokens | 47,158 | 31,138 |

**Routing.** All ten REST references entered the original draft queue. Together they occupied 10m 58s of serial source time. The optimized run verified all ten URLs, hashes and index entries without dispatching an ingestion model for them. The Stripe.js next-action page entered the draft queue only in the optimized run. Both workflows requested a PayPal dispute update although only the optimized one classified it as substantive.

**Concurrency.** The optimized workflow used 4 source slots at peak across 12 jobs. Its draft and review model calls added up to 15m 07s over a 4m 10s window. 14 independent reviews overlapped another draft. These are measured overlaps. Routing, corrections, audit scope and service timing also differed. This experiment does not isolate the effect of parallelism.

**Open ingestion work**

- Original — **api-file-links-create** (source), **payments-pix-save-payment-details** (source audit), **payments-place-a-hold-on-a-payment-method** (source audit), **api-payouts-object** (source audit), **api-payment-intents-confirm** (source audit), **issuing-cards-virtual** (source audit)
- Optimized — **disputes** (triage)

The **original** run left six pages open. The file-link draft inherited an unrelated dispute-monitoring link from its template. The reviewer asked for its removal on all three attempts. Two refreshes triggered a wider audit of all 20 approved drafts. That audit held back five. Older authorization tables conflicted with the new text. The other four had unsupported claims in proposed concept notes for Pix, payouts, confirmation and virtual cards. See the [reviews](1A/handoffs.jsonl) and [audit findings](1A/audits/source.json).

The **optimized** run passed seven classification audits and seven source audits. It held back the disputes overview. Two attempts chose a concept outside the allowed list. On the other attempt the reviewer could not verify that the existing summary covered the full overview. That is a new open case in this group, even though open work fell overall. All 12 approved drafts had independent full review. The different final audit sample sizes limit any comparison of undetected errors.

The invoice-editing directory was verified as navigation in the optimized run. Both its Dashboard and API variants were missing from the saved collection inventory. The [directory record](parallelB/triage_done.json) retains these gaps. The directory can establish where it points. It cannot establish the instructions behind the links. Neither copy introduced a new validation finding.

### Where the time went

The initial classification stage took about 6.5 seconds **longer** under the optimized rules. Almost all the saving came during drafting and review, which fell from 26m 45s to 4m 10s. This includes skipping ten REST drafts and scheduling independent drafts together. The final audit also took less time because it did not expand.

### How much did original retries matter?

The following estimates subtract recorded intervals from the original clock only. The optimized run retains every retry. These are separate comparisons, each starting from the observed run. Classification and shared audits stay in every row.

| Original time excluded | Removed | Adjusted original | Optimized | Time saved |
| --- | ---: | ---: | ---: | ---: |
| Drop all original work drafting and reviewing the blocked file-link page | 2m 46s | 29m 15s | 8m 37s | 70.5% |
| Drop all original second and third drafting attempts and their reviews | 5m 47s | 26m 14s | 8m 37s | 67.2% |
| Drop all original REST drafting and review | 10m 58s | 21m 03s | 8m 37s | 59.0% |

Each extra source attempt occupied the only original source slot. This makes its model time removable for a [sensitivity check](sensitivity.json). These estimates give the original workflow credit for skipping work. They cannot establish the outcomes of a corrected or rerouted run.

## Query speed and quality

A pass required accuracy, preservation of relevant conditions and an exact supporting route. Each copy received the same 48 questions in a separate batch. Reviewers saw the anonymized, shuffled answers to each question and the full dated evidence. A pass can come from the original raw after a summary falls short.

| Measure | Original | Optimized |
| --- | ---: | ---: |
| Fully correct answers | 43/48 | 45/48 |
| Required qualifications preserved | 43/48 | 45/48 |
| Supported by evidence | 46/48 | 48/48 |
| Material errors | 3 | 1 |
| Incomplete answers | 2 | 2 |
| Median query | 24.04s | 23.09s |
| 95th percentile | 48.94s | 42.48s |
| Sum of 48 query times | 22m 54s | 19m 23s |
| Batch wall time with eight slots | 3m 05s | 2m 34s |
| Ingestion plus 48 sequential queries | 54m 55s | 28m 00s |
| Ingestion plus one eight-slot batch | 35m 06s | 11m 11s |
| Direct REST reads | 0 | 20 |
| Summary passes before any fallback | 28/48 | 22/28 |
| Summary lookups followed by raw | 16 | 4 |
| Answering model calls | 64 | 52 |
| Query input tokens | 1,642,970 | 1,353,899 |
| Query output tokens | 10,684 | 9,556 |

The sequential figure adds individual latencies recorded under concurrent load. It estimates the cost of asking the questions one by one. The batch clock measures elapsed time with concurrent readers. Independent grading took 2m 43s across 48 calls and is excluded. Input totals include cached tokens. The model client supplied no monetary cost.

| Topic | Questions | Original passes | Optimized passes | Median original → optimized | Raw reads |
| --- | ---: | ---: | ---: | ---: | ---: |
| REST | 20 | 19 | 19 | 23.57s → 23.58s | 6 → 20 |
| Refreshes | 8 | 6 | 8 | 21.75s → 20.30s | 2 → 0 |
| Overviews | 8 | 7 | 7 | 25.30s → 24.81s | 3 → 3 |
| Issuing | 4 | 4 | 4 | 23.07s → 22.35s | 1 → 0 |
| Stripe.js | 8 | 7 | 7 | 31.05s → 22.18s | 4 → 1 |
| Non-API | 28 | 24 | 26 | 24.30s → 22.35s | 10 → 4 |

The last row combines the four non-API groups. The overview group covers two product introductions, a verification-session guide and an invoice-editing directory. The optimized run answered 26/48 questions faster. It gained 2 passes and lost 0 against the original. 3 questions failed in both.

The typical API lookup took almost exactly the same time in both runs. The 95th percentile fell from 41.64s to 27.02s. With direct lookup, each of the 20 API questions took one reader call. The original workflow needed six extra calls, all on the three REST pages it left open. Together those API questions took 77.2s less in the optimized run. The other 28 questions saved 134.0s as the number of fallbacks there fell from ten to four. The query times include service latency.

### Questions that fell short

| Question | Original | Optimized |
| --- | --- | --- |
| Which transactions can get the longer Japan authorization window and which follow standard timing? | Material · Repeats April’s outdated seven-day rule despite November’s correction. In-person American Express transactions have only two days. The answer also leaves the Japan-based account requirement ambiguous, and its citation cannot establish the current rule. | Pass |
| What did the earlier guide require for recurring Pix payments and does the November page independently verify it? | Material · Uses the separate subscriptions page to answer the November verification question. It also treats example fields as an explicit minimum that the earlier raw guide does not establish and omits the mandate-violation warning. | Pass |
| Can I refund the same application fee in several parts, and what happens if I exceed the remaining balance? | Missing · Correctly states the recipient, repeated partial refunds and error conditions, but omits the required smallest-currency-unit convention. | Missing · Correctly states repeated partial refunds and error conditions, but omits both the original paying Stripe account as recipient and the smallest-currency-unit convention. |
| Who starts a formal card dispute and what happens to the payment and my balance? | Material · Attributes formal initiation to the cardholder without distinguishing the issuer’s formal network filing. Omits the immediate reversal and the network fees pulled from Stripe before the merchant debit. The citations support the stated balance effects and winning outcome. | Material · Conflates the cardholder’s initial challenge with the issuer’s creation of the formal network dispute. Omits the immediate payment reversal and network fees charged to Stripe. The citations support the stated merchant-side effects and outcomes. |
| When should I call handleNextAction and what happens in another status? | Missing · Direct citations establish the server-finalized flow, requires_action condition and thrown error. The answer omits the requested waiting-state and UI recovery guidance. | Missing · Correctly identifies the server-finalized flow, required status and thrown error, with supporting summary citations. Omits the requested waiting-state and UI recovery guidance. |

### What changed in the answers

Both gains came from refreshes. The original audit held back these pages, leaving older summaries searchable. Readers answered from those summaries without checking the November capture. The optimized answers preserved the [Japan authorization exceptions](../../../../../../raw/stripe-payments-place-a-hold-on-a-payment-method-2026-11-07.md#L43) and separated the earlier Pix instructions from the [November variant directory](../../../../../../raw/stripe-payments-pix-save-payment-details-2026-11-07.md#L7). The test changed both ingestion and retrieval, so the gains cannot be attributed to a query prompt alone.

**The shared material error was the formal dispute.** Both readers stopped at a summary. The [saved overview, lines 9–11](../../../../../../raw/stripe-disputes-2026-11-07.md#L9) distinguishes the cardholder's challenge from the issuer's formal network filing. The answers missed who made that filing and the immediate reversal before the merchant balance debit. The original workflow had accepted a navigation link for this overview. The optimized one had left it open. Neither outcome ensured a reader would consult it.

**Two other deductions appear to come from the scoring instructions.** The grader saw a shared evidence note for each pair of questions. It expected amount units on the first [fee refund](../../../../../../raw/stripe-api-fee-refunds-create-2026-11-07.md#L9) question and form recovery on the first [handleNextAction](../../../../../../raw/stripe-js-payment-intents-handle-next-action-2026-11-07.md#L9) question. I checked the answers and citations. Both workflows addressed the specific first questions, then answered the separate follow-ups correctly. Giving credit for these two questions would move the scores to **45/48 and 47/48** respectively. This is a sensitivity check. The report and saved comparison retain the blind grades. Use separate grading criteria for each question next time.

### Did unresolved work affect the result?

The first three rows group the same 48 questions by whether ingestion had settled their page. A raw lookup can still succeed on an open page. The last three rows provide overlapping comparisons. Each arrow runs from original to optimized. Fallbacks count a second call after a summary. A direct REST read takes one call.

| Subset | Questions | Passes | Fallbacks | Median | Sum of individual times |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both settled the page | 34 | 32 → 32 | 6 → 3 | 21.26s → 22.70s | 855.95s → 823.34s |
| Only optimized settled it | 12 | 10 → 12 | 9 → 0 | 38.84s → 22.34s | 449.41s → 272.24s |
| Only original settled it | 2 | 1 → 1 | 1 → 1 | 34.38s → 33.66s | 68.76s → 67.33s |
| REST pages both settled | 14 | 13 → 13 | 0 → 0 | 21.26s → 23.58s | 304.43s → 326.38s |
| All REST questions | 20 | 19 → 19 | 6 → 0 | 23.57s → 23.58s | 537.07s → 459.83s |
| All other questions | 28 | 24 → 26 | 10 → 4 | 24.30s → 22.35s | 837.05s → 703.08s |

Questions about pages that only one workflow settled account for 178.6 of the 211.2 seconds saved, about 85%. Across the 34 remaining questions the optimized total was 32.6 seconds lower despite a 1.45-second higher median. The shared subset is a diagnostic selected after ingestion. It cannot tell us how the two workflows would have performed if every open page had been resolved.

## Performance by page type

Times per page add its classification and source intervals, including the independent reviews and retries. Separate final audits and cross-page writes belong to the full ingestion total. Very short raw-only operations can round to zero. These medians describe per-page work and do not measure batch throughput.

| Group | Pages | Settled | Drafts requested | Median original → optimized | P95 original → optimized |
| --- | ---: | ---: | ---: | ---: | ---: |
| REST | 10 | 7 → 10 | 10 → 0 | 105.19s → <0.01s | 217.47s → <0.01s |
| Refreshes | 4 | 2 → 4 | 4 → 4 | 121.98s → 153.21s | 181.51s → 255.84s |
| Overviews | 4 | 4 → 3 | 2 → 2 | 80.85s → 107.96s | 250.21s → 120.40s |
| Issuing | 2 | 1 → 2 | 2 → 2 | 201.35s → 165.50s | 240.96s → 171.73s |
| Stripe.js | 4 | 4 → 4 | 3 → 4 | 99.51s → 138.22s | 164.54s → 268.01s |

For each group the table below adds the union of that group's active processing intervals and its individual query times. Concurrent intervals within the group count once. Groups can overlap, so these times cannot be added together. Separate audits and shared writes are included only in the full-run measure.

| Group | Median ingestion change | Original group total | Optimized group total | Total change |
| --- | ---: | ---: | ---: | ---: |
| REST | >99.9% saved | 22m 36s | 7m 40s | −66.1% |
| Refreshes | +25.6% | 11m 02s | 8m 06s | −26.5% |
| Overviews | +33.5% | 10m 41s | 8m 00s | −25.1% |
| Issuing | −17.8% | 7m 47s | 5m 01s | −35.5% |
| Stripe.js | +38.9% | 10m 09s | 8m 43s | −14.1% |

## Recommendation

Only REST met the class tests for a 20% reduction in median page time, no increase in combined time, no additional open work and at least the original answer count. Its mechanical checks were under 0.01 seconds per page after shared verification. It retained 19 of 20 passes in both runs, with one disputed scoring deduction. Issuing improved its median by 17.8% on two pages. The other three groups had higher medians per page even though the full run finished sooner. A material answer error and a new open overview fail the [broader pilot criteria](../../../../../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md#decide-from-the-results).

1. **Keep all ten REST references raw-only.** The original workflow spent almost eleven minutes on those drafts. For the seven REST pages that both workflows settled, direct lookup took 22 seconds more over 14 questions, with the same scores. Its advantage here is avoiding draft work and a second call when a summary is missing. Preserve the verified index and compare changes on recollection.
2. **Check the exact raw page when a summary cannot establish who acted or which dated policy applies.** Give priority to open items, superseded captures and overviews that contain unique lifecycle steps. Test the formal dispute question first. Use a targeted check to avoid a second read on every query.
3. **Keep independent review and fix routing before expanding.** Supply actual concept headings before dispatch. Return incompatible concept assignments to the coordinator before another full draft. If a refresh is held back, flag the affected older summary so readers know to check the newer evidence. Retest these changes separately from concurrency.

### One more way to avoid unnecessary drafts

All four Stripe.js captures exactly matched sections of a larger Stripe.js document already linked from the pre-round wiki. One section also appeared in a second document. The [five verified matches](section-matches.json) therefore cover **four pages**. The check compared the complete heading and body at line boundaries after dropping only collector headers and surrounding newlines. It ran outside the timed trials.

The [historical reviews](routes.csv) had classified all four as raw references. This replay drafted three in the original copy and all four in the optimized copy. Those four optimized drafts and reviews used eight calls totaling 225 seconds of model time. Concurrent calls overlap, so that figure cannot be subtracted from the elapsed time.

Before asking for a new draft, check the existing parent section, version, variant and summary coverage. Keep a verified route to the exact section when it answers the same questions. Escalate any changed conditions, uncovered details or stale summaries. Test this shortcut separately against the eight Stripe.js questions.

## How to interpret this run

- The 24 selected captures and the two questions per capture were fixed before timing. No URL, raw hash or question text repeats the [first pilot](../2026-12-20-before-after/report.md). Selection was deliberate to match the first sample's mix. These are previously processed captures, including reviewed navigation decisions. They are a test of new pages and questions within the same provider.
- Both runs used 7 November 2026 documentation, matching pre-round snapshots for S05, S10, S12, S34, S35, S36 and S39, and the same prior evidence for refreshes. Each job received its pinned historical context and the relevant dated captures. Other historical results and current wiki summaries were withheld.
- The control followed the [pre-change query rule](1A/query-rule.md), semantic review and serial drafting. The [optimized rule](parallelB/query-rule.md) included direct verified lookup, one-pass completeness and before-and-after comparisons. The historical pilot's classification and source limits were applied only to the new [manifest](manifest.json). No collection, canonical wiki write, campaign advancement or publication took place.
- Both used gpt-6.3-astra with low effort for writers and readers and medium effort for independent review. The optimized run began after the original classification audit. The two shared a maximum of 8 model calls at once. During serial drafting, up to seven slots remained for the optimized run. The lookup batches ran separately, original first, with the same question order and capacity.
- Readers got a public documentation title and one question. Summary search used up to three catalogued sources, with full raw fallback. The grader had a case-specific evidence hint held back from readers. A single evaluation on this sample measures documentation retrieval under these conditions. It cannot establish production behavior or predict every provider's results.
- An offline reconstruction matched all 116 reader prompts and 48 grading prompts to their [recorded hashes](retrieval/prompt-checks.jsonl). The verifier checked 197 located final citations against their text and line numbers. All submitted citations were located. Exact text checks and the evaluator's judgments serve different purposes. The same model family evaluated both outputs. There was no human evaluation.

[Run settings](protocol.json) · [Ingestion metrics](ingestion.json) · [Query metrics](query.json) · [Answers and citations](retrieval/answers.jsonl) · [Original closure](1A/closed.json) · [Optimized closure](parallelB/closed.json) · [Pilot criteria](../../../../../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md)

Verify the saved evidence offline from the project root with `python3 -B tracking/ingest/stripe/classification-pilot/verify_holdout.py`.
