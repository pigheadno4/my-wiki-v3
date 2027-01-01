# Adyen knowledge audit · C71–C77

**December 29, 2026 · Review before the next ingestion round**

Every selected page is present and traceable. The fresh benchmark passed **45 of 48** questions under a strict rubric. The most important risks are assigning responsibility to the wrong party, overlooking a condition in a linked guide and giving a single value when two Adyen references disagree.

**Recommendation**

Review findings 1–3 first. A targeted correction and a repeat of the affected questions would address more risk than another pass through all 631 pages. No source, concept, routing rule, raw page or queue entry was changed for this audit.

[All 48 questions, first answers, notes, citations and grades](answer-review.csv) · [631-page ledger](coverage.csv) · [Scoring protocol](protocol.md) · [Individual grades](grades.csv)

## Findings in priority order

1. **The POS refund summaries assign a loss to a specific party without evidence.** In C75, [2169, lines 20 and 27](../../../../../wiki/sources/adyen/source-adyen-docs-point-of-sale-basic-tapi-integration-refund-payment.md#L20) and [2173, lines 16 and 29](../../../../../wiki/sources/adyen/source-adyen-docs-point-of-sale-basic-tapi-integration-refund-payment-unreferenced.md#L16) identify the merchant as liable for losses from fraudulent or duplicate unreferenced refunds. The [comparison, line 42](../../../../../raw/adyen/docs/point-of-sale/basic-tapi-integration/refund-payment/2026-12-27.md#L42) and [detailed warning, lines 23 and 58](../../../../../raw/adyen/docs/point-of-sale/basic-tapi-integration/refund-payment/unreferenced/2026-12-27.md#L23) address the reader as “you”. Neither allocates losses between a merchant and a platform. [Management 2857, lines 30 and 39](../../../../../wiki/sources/adyen/source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings.md#L30) already preserves that distinction. E3 correctly rejected a QR-wallet shortcut but repeated the actor inference. Review both POS chapters and their accepted answers together, keeping the scope of the warning explicit. The current actor check looks for a settings field that the prose-only guides lack.

2. **Capture amount changes can reverse the apparent split outcome.** [1917](../../../../../wiki/sources/adyen/source-adyen-docs-platforms-how-adyen-applies-split-instructions.md#L18) and [the pilot paragraph](../../../../../wiki/concepts/adyen-automatic-split-configuration.md#L43) accurately give the general order of capture request, authorization request, then applicable store profile. But the December [online capture guide, line 49](../../../../../raw/adyen/docs/platforms/online-payments/split-transactions/split-payments-at-capture/2026-12-27.md#L49) and [in-person guide, line 48](../../../../../raw/adyen/docs/platforms/in-person-payments/split-transactions/split-payments-at-capture/2026-12-27.md#L48) require fresh capture instructions when the amount differs. They say omission puts all funds on the liable account. Keep [automatic profile recalculation](../../../../../wiki/concepts/adyen-automatic-split-configuration.md#L26) separate. Link the exception next to the priority order and identify the pilot scope. E6 found it through both linked guides outside the shortlist. The overview alone could mislead.

3. **The CashOut minimum is unresolved.** [464, line 24](../../../../../wiki/sources/adyen/source-adyen-docs-marketplaces-cash-out-instantly.md#L24) states 0.01, matching the [overview, line 65](../../../../../raw/adyen/docs/marketplaces/cash-out-instantly/2026-12-27.md#L65). The [request error guidance, lines 928–936](../../../../../raw/adyen/docs/marketplaces/cash-out-instantly/cashout-request/2026-12-27.md#L928) gives 1 for EUR, USD, GBP and AUD. Its [earlier wiki summary](../../../../../wiki/sources/adyen/source-adyen-docs-marketplaces-cash-out-instantly-cashout-request.md#L22) also gives one unit. Flag the disagreement on both routes. These captures cannot identify the enforced floor. C6 asked about the ceiling including fees, exclusions and settlement. That answer passed. A minimum-specific question would be a useful new regression case.

4. **Eleven summaries omit the scope of the multiple-capture exception.** Nine Clearpay variants, Afterpay API-only 775 and Cash App Afterpay API-only 1029 describe the remaining balance broadly. The December sources qualify the exception to automatic cancellation as applying after the **initial** capture. They do not promise identical treatment after every later partial capture. [Clearpay example, line 1179](../../../../../raw/adyen/docs/payment-methods/clearpay/api-only/2026-12-27.md#L1179) and [PayBright 1450, line 26](../../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-paybright-api-only.md#L26) show the distinction. The [12-page comparison](partial-captures.csv) includes that correctly scoped control. Keep this separate from H2, which tested sandbox and general capture deadlines.

5. **Two answers lost their limits between reading and answering.** D6 found the correct instrument ID, roles and irreversible deletion. Its notes acknowledge that the [instrument guide, lines 629–633 and 951](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L629) gives no bank-field-by-field rule for loss of verification. The answer discusses related legal-entity changes without stating that limit. F2 correctly describes the browser payment prerequisites. Only the notes point out that [POST /sessions, lines 24–373, especially 78](../../../../../raw/adyen/api-explorer/Checkout/latest/post/sessions/2026-12-27.md#L78) does not list `browserInfo` or `origin` as separate top-level session body properties. Neither answer should imply greater field-level certainty. Restore those limits in the answer itself and retest the same questions.

6. **Other linked instructions deserve short qualifications.** [Multi pay-in refunds 1967](../../../../../raw/adyen/docs/platforms/multi-pay-in/refunds/2026-12-27.md#L51) marks the split account required, while its Commission example at lines 80–87 omits it. Its approved first answer flags that discrepancy, but the current chapter omits it. The same guide requires matching authorization currency at line 38 and describes a different-currency case for a split at line 52. Keep the two levels distinct. [On-demand payouts 504](../../../../../raw/adyen/docs/marketplaces/custom-payouts/on-demand-payouts/2026-12-27.md#L1832) limits retries by return code and describes updating bank details to clear a block. The current chapter abbreviates the recovery step. [Scheduled payouts 506](../../../../../raw/adyen/docs/marketplaces/custom-payouts/scheduled-payouts/2026-12-27.md#L1216) requires every configured priority to be valid at setup, then uses the first valid route for the amount at execution. The historical chapter and the Platforms concept carry this distinction. Add the decision-changing detail to the current chapter when reviewing those guides.

7. **Secondary links and broad titles slow discovery.** All 1,304 company and concept placements link back to the expected source, with matching provider captions. On 31 source pages, 35 secondary concept links occur only inside the retained historical text. All current primary concept links work. Filter [routes](routes.csv) on `current_route=False`. Review those 35 for present relevance before moving any. The [topic screen](topics.csv) found 183 tags shared by at least three selected pages. For 92 there was no exact or tagged Adyen-specific or same-name generic concept match. Many are format labels or covered by a broader concept. CashOut is a strong candidate for a distinct section under Platforms. Clearpay and SEPA already have guidance under Online Payments. No automatic concept creation is justified by a tag alone.

8. **Global issues are outside the Adyen selection.** [Global validation](validator-global.txt) found one missing tags field and ten unresolved links on PayPal pages. The independent [Adyen validation](validator-scoped.txt) had zero failures. [GitHub](validator-github.txt) passed structural checks and [Metronome](validator-metronome.txt) passed with 327 unreferenced raw pages. The [numbered legacy inventory](legacy-inventory.csv) observed 4,064 unreferenced top-level files out of 8,080, including 4,062 Stripe files during ongoing collection. None is an Adyen shortlist page. No missing legacy stubs or source pages lacking raw-file frontmatter were found. These counts are a point-in-time inventory, with no routing decisions implied.

## Coverage and consistency

| Check | Observed result |
| --- | ---: |
| Selected, uniquely owned, canonical and reachable | 631 / 631 |
| C71, C72, C73, C74, C75, C76, C77 | 41, 100, 100, 100, 100, 100, 90 |
| Existing guides, existing API pages, new guides | 468, 109, 54 |
| Current and prior capture identities and SHA-256 checks | 631 + 577 / 1,208 |
| Prior chapters preserved for revisions | 577 / 577 |
| Reviewed quote strings found at the cited line | 3,152 / 3,152 |
| Archived two-answer sets reconciled | 631 sets, 1,262 answers |
| Catalog entries and company source count | 3,260 / 3,260 |
| Scoped structural checks | 694 files, zero errors |

The [coverage checks](coverage.json) compare the frozen shortlist, accepted collection records, campaign manifests, review receipts, installed owner hashes, raw lists, history, primary and secondary routes, company and both indexes. The 694 files comprise 631 sources, 59 concepts, the company, Adyen log and two navigation indexes. Index checks use link resolution and placement because the indexes have no typed YAML schema. Fifteen source corrections supersede earlier pairs. The separate 2115 concept correction does not replace its source pair. The only differences between 19 approved C72 drafts and their installed pages were trailing spaces on empty quote lines. All 631 installed hashes match the final campaign pins. Items 1054 and 1059 remain outside this selection.

All 631 pages received automated screening. Detailed judgment checks concentrated on flagged passages, cross-page comparisons and benchmark evidence. The [screening notes](screening.md) explain the results. The checks do not establish that every sentence was independently reread. A valid quote does not establish the interpretation of every surrounding claim. Existing ingestion answers were checked for identity and integrity only. No saved answer was substituted into the fresh benchmark.

## Fresh query benchmark

The [48 prompts](questions.json) are distinct from the archived acceptance prompts. They deliberately test difficult cases across all seven rounds. Eight independent readers each received six questions without expected owner IDs, archived answers or grades. Each question has one reader and a separate coordinator grade. There was no same-question inter-rater test. Only claims in the answer earned credit. A caveat in a separate note was insufficient.

| Question group | Strict passes |
| --- | ---: |
| Single-guide decisions | 16 / 17 |
| Single API lookups | 5 / 6 |
| Change questions | 7 / 7 |
| Multiple sources, including some dated comparisons | 17 / 18 |
| **Total** | **45 / 48 (93.75%)** |

The answers scored 47/48 on accurate decisions and scope, 46/48 on completeness and 47/48 on support for the claims. E3 missed accuracy and support. D6 and F2 missed completeness. The [citation ledger](citations.csv) verified all 152 cited references across 130 dated files and 114 document identities. Eighteen identities were outside the shortlist, including two capture guides. Readers cited 64 of 66 preselected question-to-page pairs. In D1 and E6 they used more specific evidence in place of general guide 1988. Both substitutions support the asked comparison.

[Reader timing](benchmark.json) ran from 08:46:25 to 08:53:50 UTC on December 29. Wall time was **7m 25s** including 58s of start spread. Six-question batches took 169–409s, with a 279.5s median. Total reader time was 2,398s. This includes search, checking raw evidence and writing answers. It excludes subsequent grading and report work. There is no directly comparable earlier Adyen run on these questions, so no speedup or change in answer quality can be inferred.

## Retrieval on the full selection

A local diagnostic ranked all 3,260 Adyen catalog entries using BM25 on each source slug and provider caption. The second run added each wiki source title once. Neither run used the expected owner ID as a search term. Each probe used the captured document title or API heading. A separate exact-route check verified all 631 known owners against their canonical URL and latest raw bytes.

| Diagnostic | Slug and caption | With wiki title |
| --- | ---: | ---: |
| Catalog build | 47.5 ms | 212.7 ms |
| Intended page first, deterministic tie order | 294 / 631 | 355 / 631 |
| Unambiguous first result | 292 / 631 | 353 / 631 |
| Intended page in top five | 490 / 631 | 540 / 631 |
| Intended page in top ten | 541 / 631 | 574 / 631 |
| Median and p95 per title lookup | 0.232 and 1.093 ms | 0.240 and 1.088 ms |
| At least one intended page in top five for full questions | 36 / 48 | 38 / 48 |
| All intended pages in top five for full questions | 27 / 48 | 29 / 48 |
| All intended pages in top ten for full questions | 36 / 48 | 36 / 48 |

The two modes used warm local files, one pass each. The timings describe search alone. Title inclusion helped 50 more probes reach the top five on net. For example, “Redirect 3DS Components integration” still leaves the platform unspecified. Across the set, 101 probes shared normalized query terms with another page. For full questions the additional title recovered just two more complete top-five sets on net. Keep exact API identification and targeted linked-evidence lookup. Test a cached title index and explicit product, channel and operation terms before using ranking to narrow evidence. This experiment did not change the live query path.

[Title probes](retrieval.csv) · [Probes with added wiki titles](title-retrieval.csv) · [Question ranks](question-search.csv) · [Question ranks with titles](title-question-search.csv) · [Original reader files](answers/)

## Proposed next step

Review the first three findings and the three failed answers. Then make scoped corrections and repeat the same 48 questions, adding separate checks for the CashOut floor and later partial captures. Preserve older captures and their historical wording. Keep 1054 and 1059 separate until their own review.

Run the two commands below from the repository root with a fresh output directory to repeat structural checks, rankings and verification of the saved answers. These commands do not call models. The broad inventory and runtime measurements can change. The original reader instructions refer to temporary batch files that contained just the IDs and question texts in the saved set.

```sh
audit=tracking/ingest/adyen/audits/2026-12-29-c71-c77
output=$(mktemp -d)
python3 -B "$audit/audit.py" "$output"
python3 -B "$audit/verify_answers.py" "$output"
```
