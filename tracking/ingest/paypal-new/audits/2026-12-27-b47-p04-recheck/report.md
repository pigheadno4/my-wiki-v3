# Braintree and PayPal audit after corrections

**December 27, 2026 · B47 through P04 · Same 377 entries and 48 questions**

The eight fresh answer batches finished **30.3% sooner**. The median batch improved by only **0.9%**. The slowest two batches account for most of the change. First-pass quality fell by one partial answer. The 377 exact lookups still passed and the correct page ranked first on 66 more title searches. The tests do not establish a general speedup for individual questions.

[Original report](../2026-12-27-b47-p04/report.md) · [New answers and grading reasons](answers.csv) · [All 377 routes](coverage.csv) · [Before and after checks](regressions.csv)

## 1. Fresh answers

| Measure | Original audit | Rerun |
|---|---:|---:|
| First passes | 48/48 | 47/48 |
| Partial / failed | 0 / 0 | 1 / 0 |
| First start to last submission | 428.8 s | 299.0 s |
| Median six-question batch | 175.6 s | 174.0 s |
| Sum of eight batch durations | 1,633.7 s | 1,381.0 s |
| Primary captures cited | 107 | 100 |
| Different raw files cited, including related history | 144 | 138 |
| Direct routes exercised | 5/5 | 5/5 |

[Question text](questions.txt) and [the original selection](shortlist.csv) are byte-identical to the control. Eight new contexts each received the same six questions as the corresponding original batch. A different context graded each batch. No subject received earlier answers, expected sources or grades. Reviewers were from the same model family and had also answered a different batch. Coverage and evidence checks reached all six rounds. All 488 answer and 433 grade citation ranges were in bounds. Each subject cited at least one primary capture for every answer.

The measured answer window includes reading rules, navigation, evidence checks, writing and staggered starts. It excludes coordinator preparation, grading and follow-up. Start and finish values come from the sessions, at approximately one-second precision. Five batches finished sooner, three later. Batch G went from 281 to 176 seconds and H from 375 to 266. Different model runs, load, evidence choices and scheduling may all affect elapsed time. This is a single repeated workload. The summed durations overlap and must not be added to wall time.

[Batch times and hashes](batches.csv) · [Timing changes](timing-comparison.json) · [Evidence hashes](benchmark-hashes.json) · [First submissions and grades](benchmark/) · [Rules used at dispatch](benchmark/query-at-dispatch.md.txt)

### The one partial answer

**A3** correctly recommended separate request objects and identified the nonce, error and eligibility limits. It said the button changed the flag on tap. The [December 26 iOS guide](../../../../../raw/braintree/docs/guides/paypal/pay-later-offers/ios/v7-2026-12-26.md#L38) says the supplied request is changed and leaves the timing unspecified. This matters when the normal button is used first.

Outside the dated question corpus, [the 7.14.0 release record in the wiki](../../../../../wiki/sources/braintree/github/changelog-github-braintree-ios.md#L23) identifies the [exact Swift initializer](../../../../../raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/Sources/BraintreeUIComponents/PayPalPayLaterButton.swift#L55). It writes `request.offerPayLater = true` at line 64. Lines 90–93 launch the flow on selection. This December 27 collection supports the version-specific diagnosis and was kept outside both benchmark scores. For this version, create separate request objects before constructing the buttons.

### Follow-up after the final corrections

**4/4 passed independently.** Two additional contexts answered the same A3, C3, D5 and H2 questions in separate packets after the timing rule and last legacy corrections. Different reviewers graded the packets. The fresh A3 answer explicitly leaves mutation timing open under the December 26 evidence cutoff. The other three preserved the GraphQL, API version and payout restrictions. These four checks add no first-pass credit and their time is excluded from the 299 seconds. The other 44 questions were not run a third time.

[Follow-up answers and grades](followup/summary.csv) · [Original evidence and review files for these four](followup/)

## 2. Retrieval on the same pages

The diagnostic used the full provider catalogs, with 881 Braintree and 425 PayPal entries. Each mode received identical queries. Catalog-only and heading-only rankings were reproduced for every original title. The new [search command](../../../../../scripts/wiki_catalog_search.py) adds a first raw heading where available and gives an explicit single platform or version additional weight. Ambiguity still requires inspection. A missing heading leaves the caption searchable.

| Diagnostic | Plain catalog | Add first heading | Heading and SDK preference |
|---|---:|---:|---:|
| Titles ranked first | 252 (66.8%) | 315 (83.6%) | 318 (84.4%) |
| Titles in top three | 327 | 358 | 361 |
| Titles in top five | 343 (91.0%) | 367 (97.3%) | 368 (97.6%) |
| Median title lookup | 59.9 µs | 58.4 µs | 75.6 µs |
| Median full-question lookup across both providers | 318.3 µs | 297.6 µs | 341.8 µs |
| Questions with any prior primary citation in top five | 42/48 | 43/48 | 43/48 |
| Questions with every prior primary citation in top five | 24/48 | 26/48 | 25/48 |
| Prior question and primary-page pairs recovered | 78/118 | 83/118 | 81/118 |

The microbenchmark used one warm-up and twelve measured runs, rotating method order. Each title used its provider. Each whole question was submitted to both catalogs without using the old answer to choose the provider. The question timing sums the two per-provider medians. The top-five cutoff applies separately per provider. Frozen prior citations were used only to evaluate these search lists after ranking. A different guide may also support a correct answer. The subjects could reformulate a question, follow links and use full raw evidence. No search list was used as an answer key.

The local ranking step got slightly slower. Initial construction of both indexes took 0.176 seconds for the catalog and 0.327 seconds with headings. The default is helpful for version-specific title lookups. For broad questions, keep full search available. The heading-only method recovered two more prior citation pairs than the SDK preference. Avoid using a fixed top-five list as an evidence cutoff. The nine remaining title misses are seven B48 guides and two P02 guides, listed in [paired metrics](paired-metrics.json).

[Title ranks](paired-titles.csv) · [Question results](paired-questions.csv) · [Exact route check](retrieval.csv)

## 3. Consistency and corrections

All 129 Braintree and 248 PayPal primary captures matched the original selection. Across 169 comparison assignments, all 545 distinct raw captures retained their hashes. All 372 approved summaries retained their original bytes, receipts and separate review identities. The five direct routes stayed raw-only. All 1,849 stored quotations matched. The 43 concepts have 376 verified reciprocal routes and zero caption mismatches, down from one. The audit checked all 377 entries structurally with targeted semantic reviews and checks against supporting evidence. It cannot certify every sentence.

1. **Payouts.** Corrected [the historical overview](../../../../../wiki/sources/source-paypal-payouts-overview.md#L115) and [Payouts concept](../../../../../wiki/concepts/paypal-payouts.md#L42) for cancellation before claim, origin versus destination, and regional USD options. The [April 16](../../../../../raw/paypal-payouts-country-feature.md#L37) and [April 17](../../../../../raw/paypal-payouts-countries-features-2025.md#L30) tables have the same 93 distinct country codes and tiers. The [Standard guide](../../../../../raw/paypal-payouts-standard.md#L10) describes 96 countries. The two automatic conversion lists differ on TWD. The difference does not establish withdrawal of support.
2. **Monitoring.** The [historical summary](../../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-overview.md#L19) and [concept](../../../../../wiki/concepts/braintree-card-brand-monitoring.md#L12) now direct readers to the dated network-specific sales period. The December FAQ uses June sales for Visa and May sales for Mastercard when calculating June chargeback ratios.
3. **Venmo and FXaaS.** Updated [the company page](../../../../../wiki/companies/paypal.md#L168) and [Vault](../../../../../wiki/concepts/paypal-vault.md#L104) to distinguish historical limitations, the documented US v6 platform route, seller ownership and live eligibility. Dated [the holding-currency figures](../../../../../wiki/concepts/paypal-fxaas.md#L21) separately from settlement codes.
4. **Metadata.** Aligned the [Subscriptions entry](../../../../../wiki/concepts/paypal-subscriptions.md#L135). PayPal now counts 413 unique source summaries, including all 247 from P01–P04. The inherited total had grown partly through changelog increments. The [reconciliation](count-reconciliation.json) shows the historical gap. The 19 linked changelogs and 11 Stripe cross-links remain accessible. Braintree reconciles at 877.
5. **Additional reviewer findings.** C3 and D5 passed, but their reviewers located two older misleading statements. The [GraphQL summary](../../../../../wiki/sources/braintree/source-braintree-graphql-guides-transactions.md#L19) now distinguishes the PayPal walkthrough from the explicit [PayPal and Venmo scope](../../../../../raw/braintree/graphql/guides/transactions-2026-09-16.md#L25). The [troubleshooting page](../../../../../wiki/sources/source-paypal-orders-api-troubleshooting.md#L47) separates Orders v2 `INVALID_REQUEST` from Payments v1 `VALIDATION_ERROR`. Both the [API-specific guidance](../../../../../raw/paypal-new/api/rest/troubleshooting/rest_validation_error-2026-12-26.md#L13) and older generic caption are preserved in context.

The original audit's fixes preceded the 48 answers. After the answers were submitted, the second country-table caption, TWD wording and two new reviewer findings were corrected. Follow-up answers for A3, C3, D5 and H2 are scored separately. These changes leave all 377 selected raw files, the 372 original source owners and both search catalogs unchanged.

[Quoted evidence](grounding.jsonl) · [Corrections by location](regressions.csv) · [Inventory](inventory.json) · [Concept coverage](concepts.csv) · [Recurring topics](topics.csv) · [Numeric and identifier checks](consistency.csv)

## 4. Rules and checks

The [shared ingestion rules](../../../../../rules/ingest.md#check-earlier-summaries-when-a-claim-changes) now trace affected claims through old summaries, company prose, tables and captions. [Braintree](../../../../../rules/psp/braintree-ingest.md#merge-review-after-b48) and [PayPal](../../../../../rules/psp/paypal-new-ingest.md#check-broad-eligibility-claims-in-every-destination) require the checks within existing review gates. [Query rules](../../../../../rules/query-and-synthesis.md#paypal-and-braintree-catalog-search) retain exact API lookup and standard fallback. After A3, the answer checklist also requires verification of side-effect timing and disclosure when it is unspecified. No concurrency changes, new ingestion, collection, commit or publication were performed.

- [419 original files](validator-scoped.txt) and [four legacy summaries](validator-legacy.txt) passed [combined validation](validator-combined.txt). [The global validator](validator-global.txt) exactly matches [preflight](validator-before.txt), with 11 issues in eight older pages. The [GitHub validator](validator-github.txt) still reports 32 separate structural errors. These are outside this website audit. [Metronome](validator-metronome.txt) and the [top-level inventory](other-unassigned.txt) remain informational.
- [Six new search tests](../../../../../tests/test_wiki_catalog_search.py) passed. The [997-test suite](test-results.json) returned six failures, all matching GitHub registry failure IDs from the P04 checkpoint. The suite still fails overall.
- Run [recheck.py](recheck.py) from the repository root with Python 3.12. It uses the [original audit code](../2026-12-27-b47-p04/audit.py), checks the control hashes, regenerates structural results and timings, and validates saved answers. It makes no new model calls. Retain a copy to preserve measured timings. The literal regression checks cover the recorded findings and cannot detect arbitrary semantic errors.
