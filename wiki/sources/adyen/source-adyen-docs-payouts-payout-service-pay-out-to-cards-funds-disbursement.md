---
title: "Adyen Payout Service third-party card disbursement"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/pay-out-to-cards/funds-disbursement"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/pay-out-to-cards/funds-disbursement/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/pay-out-to-cards/funds-disbursement/2026-09-15.md"
tags: [adyen, payout-service, card-payouts, transfers-api, tokenization]
---

## Overview

The 2026-12-27 Adyen Payout Service guide covers one-off and recurring Transfers API payouts from a balance account to a third-party Mastercard or Visa card, with webhook tracking (lines 17–23, 47–54, 5255–5259).

## Key takeaways

Arrange account enablement through Adyen. The balance platform credential needs Bank Transfer Initiation Webservice and TransferService Webservice Initiate roles. Subscribe to Transfer and Transaction webhooks and configure an accepting server. Adyen recommends checking card eligibility (lines 31–37).

POST /transfers with amount, source balanceAccountId, category card and counterparty.card. Only fully PCI-compliant integrators may use raw details for one-off payouts. The raw table requires cardHolder.reference matching the token's shopperReference, although the curl example omits it (lines 36–67, 76–111).

Saved tokenized details are mandatory without full PCI compliance and for every recurring payout, even with full PCI compliance. Use CardOnFile when storing cards for one-off payouts or Subscription for recurring payouts. Supply the matching cardHolder.reference and cardIdentification.storedPaymentMethodId under counterparty.card (lines 31–41, 1859–1885, 3557–3583).

Scheduling requires executionDate.date within 30 days despite omissions in some SDK examples. Timezone defaults differ in the prose and table. Adyen checks funds and any requested team approval before its single attempt. Errors produce failed status and a webhook (lines 1206–1227, 1329–1330).

All three HTTP 2XX examples show received with reason pending. Track booking and deduction separately through webhooks (lines 1196–1200, 2903–2907, 4601–4605, 5257).

> [!warning] Contradiction
> Conflict between the scheduling tables and some added SDK examples leaves the date requirement important. On 2026-09-15 the tables required executionDate.date and the curl examples supplied it (lines 654–656, 696–699, 1316–1318, 1357–1360, 1977–1979, 2018–2021). On 2026-12-27 the tables and curl examples retain the date (lines 1225–1227, 1269–1272, 2932–2934, 2975–2978, 4630–4632, 4673–4676). The added Java v38.0.0 to latest examples set only the timezone in ExecutionDate (lines 1283, 1329–1330, 2989, 3034–3035, 4687, 4732–4733). Those omissions do not make the date optional. Both captures describe the Balance Platform timezone as the default for execution checks and Europe/Amsterdam as the field default (September lines 641–656, December lines 1210–1227). Both also require a token-linked cardHolder.reference in the raw-card table while omitting it from the raw curl request (September lines 63–107, December lines 65–111).
>
> The three successful response examples changed from authorised with reason approved on 2026-09-15 (lines 627–631, 1289–1293, 1950–1954) to received with reason pending on 2026-12-27 (lines 1196–1200, 2903–2907, 4601–4605). The earlier summary accurately described September's examples. The revised examples establish neither a universal initial status nor a processing change. Both guides distinguish authorisation from booking and deduction (September line 2033, December line 5257).
>
> December separates newer and earlier SDK examples and expands scheduling examples (September lines 110–164, 660–707, December lines 71–176, 636–733, 1233–1348). September named Visa and Mastercard test cards (line 2039). December adds a Payout eligible Visa test card for testing success and identifies payoutEligible Y as the eligibility-check result for eligible cards (line 5263).
>
> The one-off CardOnFile token creation instructions and recurring Subscription requirement remain unchanged (September lines 713–735, 1374–1396, December lines 1863–1885, 3561–3583). Both captures describe using the stored card for an outgoing payout. Neither establishes a general procedure for subsequent Checkout charges.

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Payout Service guide, last modified 2023-11-30 and captured 2026-09-15, describes Transfers API payout requests that debit a source balance account and send funds to a **third-party Mastercard or Visa card**. It belongs under [[adyen-payouts]]; it is not Issuing a card, an internal balance-account transfer, or the legacy Online Payout API. The guide offers one-off raw-card, one-off tokenized-card and recurring tokenized-card request paths, followed by separate webhook status tracking.

### Key takeaways · 2026-09-15

- Prerequisites are a Payout Service integration, Checkout API tokenization capability for the saved-card paths, a balance-platform Transfers API credential with **Bank Transfer Initiation Webservice** and **TransferService Webservice Initiate** roles, Transfer and Transaction webhook subscriptions with an accepting server, and Adyen-representative enablement. Checking card payout eligibility is recommended. If not fully PCI compliant **or** making recurring payouts, tokenization/saved card details are required; the page allows raw details for a fully PCI-compliant one-off route. See raw lines 23–39.
- POST `/transfers` with `amount`, debited source `balanceAccountId`, `category: card` and `counterparty.card`. The cardholder address/name/type and identification details are described in the route-specific tables; internal `reference` is not sent to the recipient. Raw-card examples provide number/expiry, while tokenized requests use `cardIdentification.storedPaymentMethodId`. The one-off tokenized route first stores the card with `recurringProcessingModel: CardOnFile`; recurring payouts require a saved card with `recurringProcessingModel: Subscription`. See raw lines 41–66, 709–735 and 1370–1396.
- The raw-card parameter table marks `cardHolder.reference` required and says it must equal the token-creation `shopperReference`, yet the immediately following raw-card curl example omits that reference (raw lines 58–107). Do not infer from the example that it is optional or that raw-card/token requirements are fully resolved. Card numbers and tokens in examples are TEST illustrations, not usable recipient credentials. Versioned SDK examples span several languages and versions; consult the pinned raw for syntax, not as execution proof. See raw lines 67–581 and 737–1905.
- The one-off and recurring HTTP 2XX response examples have `direction: outgoing`, `reason: approved`, `status: authorised` and `type: cardTransfer`; HTTP 2XX/`authorised` is not booked debit or a credited card outcome. The guide points to status webhooks for received, authorised and booked/deducted stages. See raw lines 583–633, 1246–1295, 1907–1956 and 2031–2035.
- `executionDate.date` can schedule processing within 30 days in YYYY-MM-DD format, with optional tz-database timezone. The guide says a successful future request stays `received`/`pending` until processing, with a one-time attempt after balance sufficiency and any optional team review are checked. Errors including insufficient funds end `failed` with a webhook. The prose says the 00:00–03:00 window uses the Balance Platform timezone by default, while the field table names `Europe/Amsterdam` as timezone default; do not assume these defaults coincide. See raw lines 637–707, 1299–1368 and 1960–2029.

### Evidence boundary · 2026-09-15

A card-payout request, eligible-card check, saved token, HTTP 2XX or `authorised` response does not establish a booked balance-account debit or cardholder receipt. Webhooks track later changes; the pinned guide does not document a final recipient-credit guarantee. The repeated future-date sections have the same one-attempt/no-automatic-retry boundary, not three different processing policies. Historical SDK and TEST examples do not prove present-day product enablement.

### Detail locators · 2026-09-15

- Requirements and raw-card route: raw lines 23–66 and 67–633.
- Future-date scheduling: raw lines 637–707, 1299–1368, 1960–2029.
- One-off CardOnFile token route: raw lines 709–1295.
- Subscription recurring route: raw lines 1370–1956.
- Webhook tracking and TEST cards: raw lines 2031–2043.

### Related · 2026-09-15

- [[adyen-payouts]]
- [[source-adyen-docs-payouts-payout-service-pay-out-to-cards-manage-card-details]]
- [[source-adyen-docs-payouts-payout-service-pay-out-to-cards-payout-webhooks]]

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/pay-out-to-cards/funds-disbursement/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/pay-out-to-cards/funds-disbursement/2026-09-15|Payout Service third-party card payout guide, 2026-09-15 capture]]
