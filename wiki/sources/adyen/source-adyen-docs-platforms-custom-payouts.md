---
title: "Adyen Platforms custom payouts to user bank accounts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/custom-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/custom-payouts/2026-12-27.md"
  - "adyen/docs/platforms/custom-payouts/2026-09-15.md"
tags: [adyen, platforms, custom-payouts, transfers, bank-accounts]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers payouts from a user's balance account to their verified bank account. Platforms can adjust settlement delay, schedule payouts by time and balance, and pay on demand alongside or instead of a schedule. Third-party bank transfers follow the Business Accounts route with additional verification (lines 17–33).

## Key takeaways

An Adyen for Platforms integration is required. The Transfers API credential needs the TransferService Webservice Initiate role, the Customer Area operator needs Initiate payouts to transfer instruments, and the user needs sendToTransferInstrument. Link the account holder and transfer instrument to the same legal entity. For local and cross-border payouts to one bank account, create two instruments with a local accountIdentification.type on one and numberAndBic on the other. Tracking webhooks are optional (lines 41–48).

Cross-border payouts use crossBorder only. USD payouts to Canadian or Hong Kong users with US bank accounts are excluded. Correspondent banks may deduct lifting fees and arrival is uncertain. Hosted onboarding restricts adding non-domestic accounts to EU/EEA, Swiss or UK residents (lines 67–78). For EUR, GBP and USD transfers, the counterparty region determines the table's identification options. The general numberAndBic instruction and CZK example do not fully match that table (lines 67, 80, 119–123).

The guide conflicts on Czech CZK wire and Australian AUD instant eligibility (lines 91, 112, 158, 197). The SEPA wire example uses 16:30 ET versus 16:55 CET in the table. After cutoff, the US regular example describes end-of-day processing despite the general next-day rule (lines 127–145, 174). Route amounts and delays appear at lines 149–190. TEST scenarios distinguish success, returns and failures. Neither a request nor a test confirms bank receipt (lines 201–347).

> [!warning] Contradiction
> Conflict persists within both the 2026-09-15 and 2026-12-27 captures. For local and cross-border payouts to one bank account, both require a second instrument with numberAndBic alongside the local instrument (line 48 in both). The general cross-border POST /transfers instruction specifies an account number or IBAN plus BIC (line 80 in both). For EUR, GBP and USD transfers, the table requires iban in counterparty regions where IBAN is mandatory, permits iban or numberAndBic where optional and specifies numberAndBic elsewhere. Neither table lists the CZK-to-Slovakia example (lines 67 and 119–123 in both).
>
> Both country tables list only regular for Czech CZK and regular, fast and wire for Australian AUD (lines 91 and 112 in both). Czech wire nevertheless appears in the cutoff tables (2026-09-15 line 160, 2026-12-27 line 158), and the Instant descriptions include Australia (2026-09-15 line 199, 2026-12-27 line 197). Neither discrepancy establishes route eligibility. Both SEPA wire examples use 16:30 ET (lines 137–138 in both), while the tables give 16:55 CET (2026-09-15 line 176, 2026-12-27 line 174). Both US regular examples describe end-of-day processing after cutoff despite the general next-day rule (lines 127 and 145 in both).
>
> The 2026-09-15 cutoff table listed Bulgarian BGN wire and regular payouts at 10:45 CET with same-day settlement, a 1.00 minimum and respective maxima of 999,999,999.99 and 99,999.99 (lines 149–157). The 2026-12-27 heading adds amounts, and the table omits both Bulgarian rows while retaining the other values (lines 149–190 versus 2026-09-15 lines 149–192). BGN regular and wire success and return tests remain (2026-09-15 lines 219–220 and 291–292, 2026-12-27 lines 217–218 and 289–290). These changes leave Bulgarian cutoffs and limits unconfirmed and establish neither withdrawal nor continued live support.
>
> The 2026-09-15 wiki summary overstated the effect of payout amount on cutoff and settlement delay. Both tables already listed minimum and maximum amounts alongside cutoffs and delays by location, currency and priority (2026-09-15 lines 149–192, 2026-12-27 lines 149–190). Neither establishes that changing the amount within a route changes its cutoff or delay. The country and priority matrix in each capture gives no payout amount limits (lines 82–123 in both).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms custom-payouts overview, last modified 2024-06-06 and captured 2026-09-15, routes user funds from that user's balance account to that user's verified bank account through scheduled or on-demand bank transfer requests. Unlike the linked managed-payout route, it lets the platform choose a settlement delay, payout schedule, and on-demand initiation. Third-party bank transfers are presented as a separate Business Accounts product with additional verification. This overview is about available request paths and route constraints; it does not establish an actual transfer outcome or beneficiary bank receipt.

### Key takeaways · 2026-09-15

- Prerequisites include an Adyen for Platforms integration, a Transfers API credential with `TransferService Webservice Initiate role`, a Customer Area user with `Initiate payouts to transfer instruments`, and the user's `sendToTransferInstrument` capability. The account holder and transfer instrument must link to the same legal entity. For local and cross-border payouts to the same bank account, the page requires separate transfer instruments: one with local account identification and one with `numberAndBic`. Transfer and transaction webhooks are optional subscriptions for tracking platform fund movements.
- Local payouts use a matching country and currency, with route-dependent `regular`, `fast`, `instant`, and `wire` priorities. Cross-border payouts have only `crossBorder` priority. The overview prose instructs a POST `/transfers` with bank account number/IBAN and BIC under `NumberAndBicAccountIdentification`, while its route table allows or requires `iban` for some destinations; use the applicable current contract and route row. The detailed table qualifies country, currency, bank format, priority, transfer description, and amount availability; its cross-border table lists EUR, GBP, and USD while the prose gives a CZK-to-Slovakia example. Do not infer CZK route eligibility from that example without checking current route rules.
- The cross-border route excludes USD payouts to Canadian or Hong Kong users with US bank accounts. Correspondent banks can make arrival timing uncertain and deduct lifting fees; non-domestic bank account onboarding also has geographic restrictions in the hosted-onboarding example. A bank transfer request or internal booked event is not proof of beneficiary bank credit.
- Payout cutoff and settlement delay depend on location, currency, priority, amount, local timezone, and business day. Requests before a cutoff are described as *typically* processed within the stated delay; after-cutoff requests shift processing. The narrative SEPA wire example uses a 16:30 ET cutoff, while the table lists 16:55 CET for SEPA wire. Treat both as dated illustrative values and verify the current route and local cutoff before relying on a schedule.
- `## Testing` supplies TEST-only successful and unsuccessful bank details for `POST /transfers` with matching currency and priority, including return and failure scenarios/reason codes. Some testing rows use `cashout`, which the `## Transfer priority` list does not define. Test details do not prove live route availability or receipt. This overview links separate schedule, on-demand, webhook, and internal-transfer guides; it does not state approval, cancellation, retry, or irreversible-booking rules for a particular payout.

### Detail locators · 2026-09-15

- `# Custom payouts` and `## Next steps`: managed/custom contrast, settlement-delay, scheduled and on-demand child routes, and separate third-party Business Accounts scope.
- `## Requirements`: API and Customer Area roles, user capability, same-legal-entity transfer instrument, dual local/cross-border instrument setup, webhook subscriptions.
- `## Payout types` and `## Payout countries, currencies, and priorities`: local versus cross-border routing, exceptions, country/currency/bank-format matrix.
- `## Transfer cut-off times` and `## Transfer priority`: dated local cutoff/delay/min-max table and priority descriptions; conflicting SEPA example/table time.
- `## Testing`: TEST-only successful and unsuccessful scenario bank details, including return/failure reason codes and `cashout` inconsistency.

### Related · 2026-09-15

- [[adyen-platforms]] — main Platforms concept and source route.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/platforms/custom-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/custom-payouts/2026-09-15|Adyen custom payouts (fetched 2026-09-15)]]
