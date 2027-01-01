---
title: "GoPay for API only"
type: source
date_ingested: 2026-10-26
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/gopay/api-only"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/gopay/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/gopay/api-only/2026-09-15.md"
tags: [adyen, gopay, indonesia, wallet, api-only, online-payments, tokenization]
---

## Overview

The 2026-12-27 guide adds GoPay to an existing API-only Advanced integration. Merchants must add GoPay in Customer Area and handle redirects. List GoPay without extra GoPay-specific shopper fields (lines 19–44).

## Key takeaways

For /paymentMethods, send countryCode ID, amount.currency IDR, amount.value in minor units and the applicable channel. The /payments table requires paymentMethod.type gopay_wallet, browserInfo and channel. The example returns resultCode RedirectShopper and action.type redirect (lines 48–57, 362–370, 828–842).

To create a recurring token, include storePaymentMethod true, a shopper-unique shopperReference of at least three characters and recurringProcessingModel in the initial /payments request. Configure the server for recurring token lifecycle events. After settlement, recurring.token.created supplies storedPaymentMethodId (lines 844–863).

Later /payments requests use paymentMethod.storedPaymentMethodId, shopperReference and shopperInteraction ContAuth. Set recurringProcessingModel to Subscription or CardOnFile. For Subscription, use resultCode to show the shopper the payment result. For CardOnFile, redirect the shopper to action.url for their GoPay PIN, then submit redirectResult to /payments/details on return. Both models receive final status through the AUTHORISATION webhook, with success true for successful authorization (lines 865–877, 1376–1409).

Adding GoPay in the test Customer Area enables Adyen simulation by default. It excludes the GoPay shopper journey. Contact Support for direct testing. Request GoPay in the live Customer Area before accepting live payments (lines 1411–1434).

> [!warning] Contradiction
> Conflict in the Subscription examples. On 2026-09-15, Java and C# used GoPay wallet details and IDR (lines 207–237, 266–291). On 2026-12-27, the latest Java example selects ACH and uses a currency placeholder. C# uses AchDetails with an unfinished type expression. Curl and Python still specify gopay_wallet and IDR (lines 879–948, 998–1052, 1150–1177). These examples do not establish a switch to ACH.
>
> The summary of the 2026-09-15 capture misleadingly called RedirectShopper an action. Both captures identify RedirectShopper as resultCode. The initial payment example shows action.type redirect. For recurring CardOnFile, the merchant redirects the shopper to action.url for PIN entry and sends redirectResult to /payments/details when the shopper returns (2026-09-15 lines 132–146, 394–419 and 2026-12-27 lines 828–842, 1384–1409).
>
> The 2026-09-15 guide directed merchants to Support for testing generally (lines 421–427). The 2026-12-27 guide applies that direction to direct GoPay testing and documents a default Adyen simulator after test Customer Area setup. Simulation excludes the GoPay app and website journey. Both guides require a live Customer Area request before accepting live payments (2026-12-27 lines 1411–1434).
>
> The API-only Advanced redirect prerequisites, discovery and payment tables, post-settlement token webhook and distinct recurring models remain unchanged (2026-09-15 lines 23–55, 89–97, 148–181, 386–419 and 2026-12-27 lines 25–57, 362–370, 844–877, 1376–1409). Both discovery curl examples omit channel. December adds SDK examples that omit amount.value or place value outside amount. These discrepancies do not change the table's instructions (2026-09-15 lines 48–74 and 2026-12-27 lines 48–78, 102–113, 280–316).

## Related

- [[adyen]] · [[adyen-online-payments]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 GoPay guide is a method-specific add-on to an existing **API-only Advanced-flow** integration, not a full base integration. The integration must handle a `redirect` action, and the merchant must add GoPay in Customer Area. The page covers discovery, a merchant-built payment form, a `/payments` redirect, and separate tokenized Subscription and CardOnFile continuations. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- To discover GoPay via `/paymentMethods`, the table specifies `countryCode: ID`, `amount.currency: IDR`, minor-unit `amount.value`, and a relevant `channel` such as Web, iOS or Android. A sample response has `type: gopay_wallet`. The method needs no additional shopper form field beyond the merchant's payment-method selection. The sample discovery request omits `channel` despite the table listing it. See raw lines 38–87.
- The `/payments` parameter table marks `paymentMethod.type: gopay_wallet`, `browserInfo`, and an applicable `channel` as required. The example `/payments` response has `RedirectShopper` and `action.type: redirect`; handle it through the base API-only redirect flow. The prose's “How it works” step says to include additional information about intended purchase items, but the dedicated request table and sample do not identify item fields. The sample also renders `browserInfo` as a quoted string containing a JSON-looking object and `channel: web` in lowercase, while the table's channel examples are title case. Treat these as documentation/sample inconsistencies, not as field-shape or casing guarantees. See raw lines 31–36 and 89–146.
- For token creation, the initial `/payments` request includes `storePaymentMethod: true`, a shopper-unique `shopperReference` of at least three characters, and `recurringProcessingModel`. **After the initial payment is settled**, the `recurring.token.created` webhook supplies the `storedPaymentMethodId`; the server needs the Recurring tokens life cycle events webhook. [[adyen-tokenization]] See raw lines 148–167.
- A later **Subscription** token payment uses the stored ID, shopper reference, `shopperInteraction: ContAuth`, and `recurringProcessingModel: Subscription`. The response's `resultCode` can be shown to the shopper; the page identifies the processed payment's final status via an `AUTHORISATION` webhook. The examples show `gopay_wallet` and IDR amounts but do not define universal limits. See raw lines 169–392.
- A later **CardOnFile** token payment is different: the shopper must be redirected to GoPay for a PIN challenge. The request uses the stored ID, shopper reference, `ContAuth`, and `CardOnFile`; a `RedirectShopper` action supplies the URL. After return, call `/payments/details` with `redirectResult`, and use the later `AUTHORISATION` webhook for final status. Do not equate the redirect or the shopper's PIN entry with successful authorization. See raw lines 394–419.
- For TEST, the guide says to contact Adyen Support and refers to GoPay's knowledge base. Before accepting live GoPay payments, it says to submit a request in the live Customer Area. This source snapshot does not establish current enablement or an executed payment. See raw lines 421–427.

### Detail locators · 2026-09-15

- Existing API-only integration, redirect handling and Customer Area setup: raw lines 23–29.
- Discovery country/currency/channel table and illustrative `/paymentMethods` request/response: raw lines 38–87.
- Required `/payments` additions, sample request and redirect response: raw lines 89–146.
- Post-settlement token creation and webhook fields: raw lines 148–167.
- Subscription request examples and final-status webhook: raw lines 169–392.
- CardOnFile PIN challenge, return/details call and webhook: raw lines 394–419.
- TEST support and live request gate: raw lines 421–427.

### Related · 2026-09-15

- [[adyen-online-payments]] — API-only online integration context.
- [[adyen-tokenization]] — recurring token lifecycle context.
- [[source-adyen-docs-payment-methods-gopay]] — GoPay method overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/gopay/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/gopay/api-only/2026-09-15|GoPay API-only guide, captured 2026-09-15]]
