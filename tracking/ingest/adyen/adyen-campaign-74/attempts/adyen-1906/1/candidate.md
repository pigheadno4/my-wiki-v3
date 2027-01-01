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

The December 27, 2026 Adyen for Platforms guide covers scheduled and on-demand transfers from a user's balance account to their verified bank account. Platforms can adjust when funds become available and schedule payouts by time and balance. On-demand payouts can supplement or replace a schedule. Third-party transfers require separate Business Accounts verification (lines 17–33).

## Key takeaways

The Transfers API credential needs the TransferService Webservice Initiate role. The Customer Area operator needs Initiate payouts to transfer instruments. The user needs sendToTransferInstrument. Link the account holder and transfer instrument to the same legal entity. Receiving both payout types at one bank account requires separate local and numberAndBic instruments. Tracking webhooks are optional (lines 41–48).

Local priorities vary by route. Cross-border payouts use crossBorder only. For EUR, GBP and USD, the counterparty's region determines whether the table specifies iban, numberAndBic or either. It also requires the bank account owner's address. The general numberAndBic instruction and CZK example do not fully match the table (lines 52–123).

Check route amounts, local cutoffs and delays. The SEPA wire example uses 16:30 ET while the table lists 16:55 CET (lines 127–190). TEST scenarios cover success, returns and failures. Neither a request nor a test establishes bank receipt (lines 201–347).

> [!warning] Contradiction
> Conflict within both captures persists over cross-border identification and timing. On 2026-09-15 and 2026-12-27, lines 48 and 80 specify numberAndBic for the second instrument and describe account number or IBAN plus BIC for cross-border requests. Lines 119–123 allow or require iban in some counterparty regions for EUR, GBP and USD. Neither table lists the CZK example from line 67. Both SEPA wire examples use 16:30 ET (lines 137–138), while the tables give 16:55 CET (2026-09-15 line 176, 2026-12-27 line 174).
>
> The 2026-09-15 cutoff table listed Bulgarian BGN wire and regular payouts at 10:45 CET with same-day settlement, a 1.00 minimum and respective maxima of 999,999,999.99 and 99,999.99 (lines 149–157). The 2026-12-27 heading explicitly mentions amounts, which both tables already included. The December table omits both Bulgarian rows and retains the other values (lines 149–190 versus September lines 149–192). BGN regular and wire success and return tests remain (September lines 219–220 and 291–292, December lines 217–218 and 289–290). The omission leaves the Bulgarian cutoff and limits unconfirmed and establishes no withdrawal of live support.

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
