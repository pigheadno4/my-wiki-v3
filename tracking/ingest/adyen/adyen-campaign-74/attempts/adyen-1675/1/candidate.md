---
title: "Adyen Titres-Restaurant Web Component integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/titres-restaurant/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/titres-restaurant/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/titres-restaurant/web-component/2026-09-15.md"
tags: [adyen, titres-restaurant, meal-voucher, web, components, partial-payments]
---

## Overview

The December 27 guide covers Titres-Restaurant in an existing Adyen Web Components integration. The base minimum is v5.4.0. Activate the method to obtain a Carte de domiciliation CONECS, then add it in Customer Area with your SIRET and Conecs MID. Select the issuer and check shopper availability before mounting (lines 21–29, 48–54, 133–146, 226–239, 316–329).

## Key takeaways

Both Sessions variants specify v6.0.0 or later despite retained v5 examples. The server sends the full purchase amount to /sessions. If either the voucher balance or transaction limit falls short, the Component creates a full-value order and makes the first partial payment. Use onOrderUpdated to offer other methods for data.order.remainingAmount. Updated sessionData is documented from v6.48.0 (lines 43, 68–80, 125–131, 148–168, 218–224, 369–387).

With a custom Pay button, set showPayButton to false and call balanceCheck(). If both limits cover the purchase, obtain shopper confirmation through onRequiringConfirmation, then resolve or reject accordingly (lines 154–168, 241–247).

Advanced requires onBalanceCheck and /paymentMethods/balance. Optional partial payments require additional requests and payment outside the Component (lines 44, 249–270, 331–359). Obtain test credentials directly from the issuer and contact Adyen Support for live activation (lines 361–365).

> [!warning] Contradiction
> Conflict. On 2026-09-15, ordinary Sessions specified v5.18.0 or later and a custom Pay button specified v5.21.0 or later. Both used onOrderCreated(orderStatus) for insufficient balance. The custom button used submit() after shopper confirmation when the balance sufficed (lines 66–76, 150–168). On 2026-12-27, both tabs specify v6.0.0 or later and require onOrderUpdated(data) after a partial payment leaves a remainder. Updated sessionData is documented from v6.48.0. The custom button must hide the built-in button, check both balance and transaction limit and use resolve() or reject() for full-amount confirmation (lines 68–80, 148–168, 241–247). The general v5.0.0 Sessions default, v5.4.0 base minimum and retained v5 creation examples do not establish support for the revised Sessions flow on v5 (December lines 27, 43, 125–131, 218–224). The December guide newly describes Component-managed Sessions payments, fulfillment on successful order closure and expiry handling (lines 369–422). Merchant setup, Advanced balance and optional order handling, issuer testing and live activation remain materially unchanged (September lines 25–27, 250–271, 332–366 and December lines 27–29, 249–270, 331–365). In both captures, shopper cancellation triggers the merchant's Advanced cancellation request. The callback alone does not establish cancellation (September lines 271, 288–292 and December lines 270, 287–291).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide, last modified 2022-05-10 and captured 2026-09-15, adds Titres-Restaurant to an **existing Web Components integration**. It covers issuer selection, a balance-dependent split-payment path, and different `/sessions` versus `/payments` Component callbacks. It is historical implementation guidance, not proof of current issuer or merchant eligibility, live activation, or payment completion. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Setup and version gates:** The base Web Components integration requires version **5.4.0 or later**. Before integration, activate Titres-Restaurant to obtain a `Carte de domiciliation CONECS`, then add the meal-voucher method in Customer Area with SIRET and Conecs MID. The `/sessions` tab states support from Components **v5.18.0**; its own-Pay-button variant states **v5.21.0**. The general API-reference line calls `/sessions` the default from v5.0.0, which is broader than these method-specific tab gates; use the tab's stated minimum for its features. The `/payments` tab covers an additional use case or integrations before v5.18.0 (raw lines 21–42, 66–68, 150–152, 250–252).
- **Issuer and Component choice:** Configure `mealVoucher_FR_natixis` for Bimpli, `mealVoucher_FR_sodexo` for Sodexo, or `mealVoucher_FR_groupeup` for Up Dejeuner; the page also says Apetiz and the Natixis type refer to Bimpli. Web Components v6 imports `MealVoucherFR` and creates it with `new MealVoucherFR(checkout, configuration)`; the v5.x path uses `checkout.create(...)`, within the overall v5.4.0 minimum. Mount after `isAvailable()` confirms availability. The v6 import link on this Components page points to a **Drop-in** integration route, so follow the Components integration context when resolving imports (raw lines 29–35, 44–52, 114–147).
- **Sessions balance path:** No additional Titres-Restaurant request fields are specified. The ordinary `/sessions` path requires `onOrderCreated(orderStatus)` when the voucher balance is below the transaction; `orderStatus.remainingAmount` can drive another payment Component for the balance. With a merchant-owned Pay button, call `balanceCheck()`; if the balance covers the full amount, the shopper must confirm via `onRequiringConfirmation` before `submit()`. This variant has its own v5.21.0 gate (raw lines 37–42, 66–93, 150–168).
- **`/payments` and optional partial payments:** The `/payments` tab requires `onBalanceCheck` to call `/paymentMethods/balance`. For partial payments, optional `onOrderRequest` creates an order for the total amount when balance is low, and `onOrderCancel` cancels it. The page says no payment is made when the balance is insufficient; after the order is created, use `/payments` **outside the Component** with the order data to make partial payments and complete the order. Do not treat order creation or the example `resultCode: Success` as final payment completion (raw lines 250–271, 332–360).
- **Test and live:** Test credentials must come directly from Bimpli, Sodexo, or Up Déjeuner. Before live acceptance, contact Adyen Support to activate Titres-Restaurant in the live environment (raw lines 362–366). The examples show EUR order amounts, not a complete eligibility or currency matrix.

### Detail locators · 2026-09-15

- Requirements, account setup, v6 import route and issuer identifiers: pinned raw lines 21–52.
- Sessions event, order-status example, versioned Component creation and availability check: lines 66–147.
- Own Pay button, balance check, confirmation and versioned Component setup: lines 150–248.
- `/payments` balance/order callbacks, optional partial payments and outside-Component payment: lines 250–360.
- Test issuer credentials and live Support activation: lines 362–366.

### Related · 2026-09-15

- [[source-adyen-docs-payment-methods-titres-restaurant]] — method overview for separate regional and capability context
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/titres-restaurant/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/titres-restaurant/web-component/2026-09-15|Titres-Restaurant Web Component guide, captured 2026-09-15]]
