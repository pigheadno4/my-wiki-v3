# Braintree and PayPal knowledge audit

**December 27, 2026 · B47 through P04 · Review before the next ingestion**

All **377 selected pages** resolve to the correct December 26 capture. The fresh benchmark passed **48 of 48** first submissions. The biggest risk is that a reader stops at an older summary. One PayPal Payouts page gives three misleading answers that a reviewer could correct by following its links. Repair that page first. Keep the five direct routes. There is no evidence here that all 377 pages need reingestion.

This audit uses local snapshots. Dates below refer to those snapshots. It makes no claim about live product availability, contractual terms, or changes after the collection. The content baseline is `52cf41ad276034e6ad50d9bcd5b7eab44903143a`. No source, concept, catalog, ingestion rule or query rule was changed.

## Findings in priority order

1. **High · Correct three statements in the legacy [Payouts overview](../../../../../wiki/sources/source-paypal-payouts-overview.md).** All three can change what a support team tells a merchant. G3 and H2 answered correctly by consulting the underlying sources. The [Payouts concept](../../../../../wiki/concepts/paypal-payouts.md#L42) already distinguishes the relevant cases.

   | Where | Risk | What the dated evidence supports |
   |---|---|---|
   | [Line 120](../../../../../wiki/sources/source-paypal-payouts-overview.md#L120) | Calls waiting 30 days the only remedy for an incorrect address | The [December cancellation guide](../../../../../raw/paypal-new/payouts/use-payouts/cancel-reverse-payouts-2026-12-26.md#L97) allows cancellation and reissue while the item is `UNCLAIMED`. The 30-day return is automatic if it stays unclaimed. Recovery after a claim is a separate issue. |
   | [Line 165](../../../../../wiki/sources/source-paypal-payouts-overview.md#L165) | Turns an origin restriction into a ban on sending to India and Mexico | The [April table definition](../../../../../raw/paypal-payouts-country-feature.md#L29) and rows for [India](../../../../../raw/paypal-payouts-country-feature.md#L77) and [Mexico](../../../../../raw/paypal-payouts-country-feature.md#L96) restrict originating payouts there. They allow receipt and withdrawal. Preserve the date and scope of that table. |
   | [Line 184](../../../../../wiki/sources/source-paypal-payouts-overview.md#L184) | Converts a regional USD option into a USD-only requirement | The [currency guide](../../../../../raw/paypal-payouts-currency-conversion.md#L33) permits USD and describes local bank withdrawal in listed countries. That passage does not establish exclusivity. Keep Venmo restrictions separate. |

2. **High · Scope the Braintree monitoring formula by network.** The [September summary, line 19](../../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-overview.md#L19) generalizes a same-month sales denominator. The [December FAQ](../../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions-2026-12-26.md#L60) uses same-month sales for Visa and the previous month for Mastercard. The [Mastercard program guide](../../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program-2026-12-26.md#L34) confirms the latter. Preserve the historical overview and add a link to the dated exception before a reader calculates a ratio. C4 correctly used the program-specific evidence.

3. **Medium · Update the Venmo warning in two places.** The [PayPal company page](../../../../../wiki/companies/paypal.md#L172) and the [first Vault warning](../../../../../wiki/concepts/paypal-vault.md#L105) frame saving without a purchase as an unresolved conflict between SDK types and older product documentation. The [same concept further down](../../../../../wiki/concepts/paypal-vault.md#L332) already points to December instructions. The [Platforms overview](../../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later-2026-12-26.md#L19) and [v6 guide](../../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6-2026-12-26.md#L17) establish a documented US path. Keep the merchant, platform, onboarding and runtime qualifications. D6 preserved those boundaries.

4. **Medium · Date the FXaaS count.** The [concept](../../../../../wiki/concepts/paypal-fxaas.md#L21) states exactly 25 holding currencies. The [July overview](../../../../../raw/paypal-new/v5/checkout/fx/overview-2026-07-15.md#L19) supports that wording. [December](../../../../../raw/paypal-new/v5/checkout/fx/overview-2026-12-26.md#L23) says over 20. Its [settlement table](../../../../../raw/paypal-new/v5/checkout/fx/currency-codes-2026-12-26.md#L139) contains 24 rows. These descriptions do not prove that holding support shrank by one. Keep the measures separate. The E6 reviewer found this while checking a rate-expiry answer.


5. **Medium · Improve discovery for similar guide names.** In the title search below, 34 correct guides fell outside the first five results, including one with no matching token. An offline experiment adding the first raw heading recovered 25 of those 34, but one earlier hit slipped from fifth to sixth. Keep the existing lookup available and test a combined approach on user-written prompts before changing the query rules.

6. **Low · Reconcile labels and company counts.** P02-17 has a shorter [Subscriptions caption](../../../../../wiki/concepts/paypal-subscriptions.md#L135) than the [catalog](../../../../../wiki/paypal-index.md#L184) and [company page](../../../../../wiki/companies/paypal.md#L463). All point to the same summary and both descriptions agree with the [captured overview](../../../../../raw/paypal-new/subscriptions/about-2026-12-26.md#L34). This is the single literal caption mismatch among 376 concept links. Braintree's company count and distinct source links both equal 877. PayPal's count of 426 equals the [inherited 179](../../paypal-new-campaign-01/preflight.json) plus 247 new summaries. The company lists 413 distinct source slugs, including all 247. Its provider index lists those 413 and 11 Stripe cross-links. The [schema](../../../../../CLAUDE.md#L135) counts source pages mentioning a company, which can include pages outside its list. Reconcile the inherited difference of 13 against a defined ownership list before changing this number. It does not imply 13 missing campaign pages.

7. **Separate backlog · Existing validation failures.** [All 419 scoped files passed](validator-scoped.txt). The [global wiki validator](validator-global.txt) found ten unresolved links and one missing tags field in eight older PayPal pages. Its output matches the saved preflight for every round, including B47. The separate [GitHub validator](validator-github.txt) reported 32 structural errors, including packet errors for Braintree and PayPal repositories. Some errors describe the same packets twice. The [Metronome report](validator-metronome.txt) lists 60 captures without summaries. The [numbered top-level inventory](other-unassigned.txt) lists 1,838 unassigned items outside this cohort. Those inventories are informational. None of these results authorizes a new ingestion or a GitHub packet rebuild.

## Coverage and retrieval by round

| Round | Selected | Summaries | Direct | Comparisons | Exact URL | Title first | Title top 5 | With heading first | With heading top 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B47 | 45 | 45 | 0 | 45 | 45 | 30 | 41 | 39 | 45 |
| B48 | 84 | 80 | 4 | 0 | 84 | 48 | 71 | 53 | 76 |
| P01 | 53 | 52 | 1 | 53 | 53 | 36 | 49 | 46 | 53 |
| P02 | 48 | 48 | 0 | 48 | 48 | 33 | 42 | 39 | 46 |
| P03 | 84 | 84 | 0 | 7 | 84 | 63 | 84 | 82 | 84 |
| P04 | 63 | 63 | 0 | 16 | 63 | 42 | 56 | 56 | 63 |
| **Total** | **377** | **372** | **5** | **169** | **377** | **252** | **343** | **315** | **367** |

- **Population.** The [original selection](shortlist.csv) covers 129 Braintree and 248 PayPal entries, including 190 new, 147 updated and 40 recovered. The six manifests match the original file hash, positions, URLs, normalized paths and selected raw hashes. All 377 canonical URLs are distinct. See [coverage by page](coverage.csv) and [inventory](inventory.json).
- **History.** The 169 comparisons use 168 earlier files. Of the assignments, 147 compare the same URL and 22 use a related July path. The two Venmo jobs P01-08 and P04-16 intentionally share a July reference. P01-08 owns it. The v5 page links to it for comparison. B47-01 has a declared second Forward API reference. All 545 distinct captures matched the expected hashes.
- **Approvals and routes.** All 372 summaries have hashed approval receipts and separate draft and review session identifiers. All 1,849 stored quotations were present on the cited lines. The four Braintree routes are Amex, SEPA and US bank account response dictionaries plus a PINless debit search example. The PayPal route is a Platforms customization directory. Each has an explicit raw-reference decision, a verified locator and an index entry. All five worked in both the exact search and the model test.
- **Graph and files.** The scoped validator covered 372 owners, two Braintree companion summaries, 43 concepts and two company pages. Both provider catalogs resolve through the root. All 376 declared concept routes link in both directions. No missing source frontmatter, duplicate primary owner, unindexed selected entry or orphan destination was found. The shared log had later entries and the PayPal index included an unrelated analysis link relative to the commit. No campaign source or concept had drifted.
- **Consistency checks.** [Source checks](consistency.csv) screened 124 numeric expressions with units and 339 structured identifiers across 372 summaries. [Concept checks](concepts.csv) screened 94 numeric expressions in 43 concepts and traced their declared source links. [Topic checks](topics.csv) grouped 51 provider and tag combinations occurring on three or more summaries. All substantive pages had a concept route. Broad technology tags such as Node and JavaScript span several concepts. No uncovered recurring topic was established.
- **Depth.** Exact wording, data types, units, timing and applicability require judgment. The numeric scan checks for the number anywhere in supporting text, so a wrong unit or scope can pass. The identifier scan looks for formatted tokens. The deeper semantic checks were targeted at flagged cases and the 48 questions. The audit does not certify every sentence or example.

### Resolving the consistency flags

The three unmatched source checks were supported by explicitly linked guides. P04-05 uses the [Commerce Cart API reference](../../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26.md#L53) for a 72-hour idempotency window. P04-36 distinguishes [July](../../../../../raw/paypal-new/pay-later/overview-2026-07-15.md#L149) and [December](../../../../../raw/paypal-new/pay-later/overview-2026-12-26.md#L154) French Pay Later overview ranges from Magento-specific guidance. P02-28 attributes automatic capture to the [separate Przelewy24 Orders API guide](../../../../../raw/paypal-apm-przelewy24-orders-api.md#L395).

Four prior-only identifier matches were explicitly historical. P01-08 labels the July vault webhook, P02-03 labels the July tracking statuses, and P03-03 and P03-52 distinguish older capture event names. Two concept pages required implementation evidence beyond the website Markdown scan. Braintree's [1,500 ms reveal](../../../../../wiki/sources/braintree/github/source-github-braintree-android.md#L203) supports 1.5 seconds. PayPal's [30-second](../../../../../wiki/sources/paypal/github/source-github-paypal-js.md#L634) and [60-second](../../../../../wiki/sources/paypal/github/source-github-paypal-js.md#L72) timeouts refer to different SDK versions.


## Fresh query benchmark

### Independent answers

Eight parallel subjects answered six new questions each. A different reviewer graded each batch against the local source files. The subjects had query rules, the wiki and dated captures. They received no expected routes, grades, old responses or answer keys. They could follow links or search again before submitting. Each reviewer had also answered another batch. This is cross-review by the same model family, with the resulting risk of shared blind spots. No answer was revised for credit.

| Measure | Result |
|---|---:|
| First submissions | 48 pass, 0 partial, 0 fail |
| Questions identical after normalization to any of 754 earlier prompts | 0 |
| Different primary pages cited | 107 of 377 |
| Primary pages by round, B47 through P04 | 9, 22, 14, 17, 16, 29 |
| Questions citing multiple primary pages | 34 |
| Direct routes exercised | 5 of 5 |
| Different raw files cited by subjects, including related and historical evidence | 144 |
| In-bounds citation ranges in submissions and reviews | 506 of 506 and 455 of 455 |
| First recorded start to last submission | 7 min 8.8 s |
| Median six-question batch | 2 min 55.6 s |
| Sum of eight answer batch durations | 27 min 13.7 s |

Timing covers recorded answer work, including reading rules, finding evidence and writing. Grading and coordinator setup are excluded. The window is measured across overlapping batches. It cannot estimate one interactive question's latency or speedup over the earlier evidence-supplied campaign checks. The 48 prompts deliberately emphasize difficult cases and do not yield a population accuracy estimate. A passage can be in bounds and still be misinterpreted. The independent grades supply the semantic check.

- B6 distinguished the Android setup route from the version in the navigation and preserved the website versus README milestone discrepancy.
- F5 retained the Wero settlement timing disagreement. G2 separated Venmo identifiers, notifications and different channel instructions. H6 distinguished subscription approval from a payment event and kept historical retry guidance separate.
- The reviewers flagged C4, D6, E6, G3 and H2 for wiki issues. The submitted answers supported the necessary distinctions. The review retained all five pass grades and tracked the defects above.

[Questions](questions.txt) · [Protocol](protocol.md) · [Answers and grading reasons](answers.csv) · [Original submissions and reviews](benchmark/) · [Batch assignments, timings and hashes](batches.csv) · [Summary](benchmark.json) · [Cited file hashes](benchmark-hashes.json)

### Search diagnostic on all 377 pages

The audit built two local indexes over 881 Braintree and 425 PayPal catalog entries, including older guides and cross-links. The exact test used the canonical URL and capture date, checked the result against the expected route and verified its file hash. The URL index included only entries exposing a canonical URL or a directly referenced capture. The title test searched **all** catalog entries with BM25 using slug and caption tokens. It dropped provider prefixes and common words and normalized a few SDK spellings. Each query came from the page title, with no expected target included in the search. The second run appended each available first raw heading to that entry. Titles can closely resemble those headings. This is a way to diagnose discoverability, with an optimistic bias for title-like queries.

| Local measure | Catalog | Catalog plus first heading |
|---|---:|---:|
| First result | 252 / 377 (66.8%) | 315 / 377 (83.6%) |
| First three | 327 / 377 (86.7%) | 358 / 377 (95.0%) |
| First five | 343 / 377 (91.0%) | 367 / 377 (97.3%) |
| Mean reciprocal rank | 0.7779 | 0.8972 |
| Index construction | 92.5 ms | 138.3 ms |
| Median local keyword search | 65.5 µs | 66.9 µs |
| 95th percentile local keyword search | 150.0 µs | 139.3 µs |

The exact route check passed 377 times, with a median local lookup of 14.7 µs before scoring and hashing. The timings are single-run, warm local measurements that exclude reading the full evidence and generating answers. Small timing differences are inconclusive.

B48-07, the Braintree FXaaS overview, rose from 66th to first. P02-15, “Choose a payout solution”, went from no result to second. B48-08 fell from fifth to sixth. Eight of the ten remaining misses are in B48 and two in P02. Some names such as “Go live (Node.js)” have little distinguishing detail. Prefer explicit SDK, version, integration and route filters over guessing. The two top-five lists together contain 368 correct targets, with up to ten candidates to inspect per query. This union is a diagnostic upper bound for that strategy.

[Catalog results](retrieval.csv) · [Heading results](headings.csv) · [Changes by rank](ranking-changes.json) · [Catalog metrics](retrieval.json) · [Heading metrics](headings.json)

## Recommended sequence

1. Review the Payouts and monitoring corrections, then the two dated qualifications. Keep the original captures immutable. After approval, correct the affected wiki pages and rerun G3, H2, C4, D6 and E6 with paraphrases that start from the older summaries.
2. Add a review step for prior summaries and company-page statements that disagree with new, narrower evidence. Focus on origin versus destination, optional versus mandatory behavior, periods, currencies, and version or product eligibility.
3. Test the heading index with unseen user wording, including the ten missed titles and near-identical SDK variants. Keep direct lookup for exact references. Leave ingestion concurrency unchanged for this test.

## Reproduction

From the repository root, use Python 3.12 with the repository validator available. Run in a copy to retain the recorded timings. [The audit script](audit.py) regenerates the inventories, checks the stored model submissions and grades, and retimes both searches. It does not generate new model answers or change the wiki. The shortlist copy uses normalized line endings. The script reconstructs the original BOM and CRLF before checking its hash. Model evidence, validator outputs and this report describe the recorded snapshot.

```sh
audit_dir=tracking/ingest/paypal-new/audits/2026-12-27-b47-p04
python3 -B "$audit_dir/audit.py"
python3 -B scripts/validate_wiki.py $(cat "$audit_dir/scope.txt")
python3 -B scripts/validate_wiki.py
```

