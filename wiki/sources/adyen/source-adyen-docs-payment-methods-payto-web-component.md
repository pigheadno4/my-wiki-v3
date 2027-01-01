---
title: "PayTo Web Component integration"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/payto/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/payto/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/payto/web-component/2026-09-15.md"
tags: [adyen, payto, web, components, agreements, subscriptions]
---

## Overview

The 2026-12-27 PayTo Web Component guide covers one-time payments and subscription setup with a first payment through Sessions or Advanced. Both require an existing Web Components integration for the chosen flow, Checkout API v70 or later and PayTo added in Customer Area. Advanced also requires handling the await action (lines 27–53, 1685–1694, 1734–1742).

## Key takeaways

Supply the shopper’s first and last names. Advanced /payments also requires payto and paymentMethod.shopperAccountIdentifier for these initial payments. Subscription setup requires storePaymentMethod set to true, recurringProcessingModel set to Subscription, shopperInteraction set to Ecommerce and mandate terms. For non-adhoc frequencies, mandate.count is required and should be at least one (lines 55–69, 765–782, 1744–1760, 2428–2447).

The bank prompts the shopper to authorize or decline the agreement. An unconfirmed agreement expires after five minutes by default. OFFER_CLOSED reports failure, expiry or shopper cancellation. AUTHORISATION reports authorization or rejection of a payment on an accepted agreement (lines 1594–1615, 3249–3251, 3991–3999).

Later subscription charges require Advanced or API-only. Advanced /payments requires payto, ContAuth and paymentMethod.storedPaymentMethodId from the shopper’s recurring.token.created data.storedPaymentMethodId, usable only under the agreement terms. The RECURRING_CONTRACT passages name recurringDetailReference and pspReference without establishing interchangeability (lines 1596–1601, 1625–1627, 3251–3262, 4009–4011).

> [!warning] Contradiction
> Conflict with the 2026-10-30 summary concerns who decides whether to accept the agreement. The summary assigned that decision to the shopper’s bank. Both captures say the bank notifies the shopper, who authorizes or declines the agreement (2026-09-15 lines 217–219, 533–535, 2026-12-27 lines 1594–1596, 3249–3251).
>
> On 2026-09-15 the Sessions and Advanced OFFER_CLOSED descriptions covered agreement failure or user cancellation, while the test tables already illustrated expiry (lines 230–233, 301, 615–618, 650). On 2026-12-27 both descriptions explicitly include expiry and specify a default five-minute window for shopper confirmation (lines 1607–1610, 3991–3994). The captures do not establish when that default took effect. The separate one-time Sessions mandate end date still defaults to one day after the request (2026-09-15 lines 94–101, 2026-12-27 lines 442–449).
>
> December adds server-library examples alongside curl. Subsequent charges still require Advanced or API-only, and the Advanced request retains the same stored-payment token source, ContAuth requirement and agreement restrictions (2026-09-15 lines 221–224, 537–570, 2026-12-27 lines 1598–1601, 3253–3289, 3291–3334). Both Sessions subscription setup tables require storePaymentMethod set to true despite its omission from both curl requests and December’s Java request (2026-09-15 lines 130, 162–194, 2026-12-27 lines 773, 805–839, 880–894).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen Docs page adds PayTo to an existing Web Components integration. It separates Sessions and Advanced server-side flows, one-time payments, subscription agreement setup with a first payment, and subsequent subscription payments. Its examples use AU/AUD. This is a historical integration source, not evidence of current account enablement, a shopper's bank consent, or a completed payment. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Prerequisites and flow boundary.** Both flows require an existing Web Components integration, Checkout API v70 or later, and PayTo added in Customer Area (raw lines 25–35, 308–317). The Advanced flow also requires handling an await action (line 316). Sessions /sessions covers one-time payment and subscription setup plus first payment; the page explicitly routes subsequent subscription payments to Advanced /payments or API-only, not a later /sessions request (lines 37–51, 221–224).
- **One-time versus agreement setup.** Sessions one-time requests require the shopper's first and last name; the returned mandate is described as adhoc, exact amount, count 1, with an end date defaulting to one day after the request (lines 53–101). Subscription setup adds stored-payment consent parameters and a mandate with frequency, end date, amount, amount rule and remarks; count is conditionally required for non-adhoc frequencies (lines 122–150). Advanced /payments adds the PayTo payment method and shopperAccountIdentifier, which is a bank detail or PayID reference, for the one-time or first subscription payment (lines 355–383, 432–458). The raw examples use AU/AUD, not a statement of universal availability.
- **Agreement, token and payment lifecycle.** The shopper's bank can authorize or decline the agreement (lines 217–219, 533–535). On acceptance, the page describes RECURRING_CONTRACT for a later subscription route; the subsequent /payments table instead points to recurring.token.created data.storedPaymentMethodId, requires shopperInteraction ContAuth, and limits stored-token use to the accepted agreement's conditions (lines 537–546). An Advanced initial response example is Pending with an await action; a subsequent response example is Received (lines 414–429, 515–530, 573–596). Neither example alone proves a final successful payment. AUTHORISATION can report authorized or rejected payment on an accepted agreement; OFFER_CLOSED reports agreement failure or cancellation, and refunds can later fail through REFUND_FAILED (lines 611–641).
- **Source cautions.** Token wording differs within this page: the acceptance prose names recurringDetailReference, the RECURRING_CONTRACT list says pspReference, and the subsequent-payment table names recurring.token.created data.storedPaymentMethodId (lines 219, 248–250, 535, 544, 633–635). Do not equate these fields or webhooks without the flow-specific payload. Several request examples omit commas and both initialization snippets show newPayTo despite importing PayTo (lines 87–88, 189–192, 284–292, 345–353, 507–511, 567–569); they are illustrative, not verified copy-pasteable requests. The email scenarios at lines 294–306 and 643–655 are test simulations, not live-payment evidence.

### Detail locators · 2026-09-15

- Sessions requirements, one-time and subscription request/mandate tables: raw lines 25–150; Sessions webhook and UI sections: lines 217–306.
- Advanced prerequisites, one-time and subscription setup /payments tables and examples: raw lines 308–535; subsequent subscription route: lines 537–597.
- Shopper account identifier patterns: raw lines 599–609; required webhook descriptions: lines 611–641; test email cases: lines 643–655.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/payto/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/payto/web-component/2026-09-15|PayTo Web Component guide, captured 2026-09-15]]
