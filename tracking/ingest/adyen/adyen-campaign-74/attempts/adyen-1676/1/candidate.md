---
title: "Adyen Titres-restaurant Web Drop-in integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/titres-restaurant/web-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/titres-restaurant/web-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/titres-restaurant/web-drop-in/2026-09-15.md"
tags: [adyen, titres-restaurant, web, drop-in, meal-vouchers, partial-payments]
---

## Overview

The December 27, 2026 guide adds Titres-restaurant to existing Web Drop-in v5.4.0 or later. Activate the method to obtain the Carte de domiciliation CONECS, then add it in Customer Area with your SIRET and Conecs MID. For v6, import AdyenCheckout and MealVoucherFR from @adyen/adyen-web (lines 21–37).

## Key takeaways

No extra method-specific request fields are required. For Sessions, the merchant server sends only POST /sessions for the full purchase amount. Drop-in needs no voucher-specific configuration (lines 41–56, 146–149).

If both voucher balance and transaction limit cover the purchase, Drop-in pays without creating an order. If either falls short, Drop-in creates a full-amount order, takes the voucher payment and offers other methods for the remainder. Once authorizations cover the total, ORDER_CLOSED with success true permits fulfillment before capture (lines 118–138).

If the shopper cancels the voucher payment, Drop-in cancels the order. An unpaid remainder causes expiry. In either case Adyen schedules cancellation or refund and sends ORDER_CLOSED with success false, without separate reversal webhooks per partial payment (lines 171–176).

For Advanced partial payments, implement balance, order and cancellation callbacks (lines 44, 58–70). Obtain test credentials directly from the issuer and contact Adyen Support for live activation before accepting live payments (lines 110–114).

> [!info] Documentation changes
> On 2026-09-15, the guide identified /sessions as the default with no voucher-specific configuration and described /payments as an additional use case requiring three callbacks (lines 37–66). On 2026-12-27, it names /payments as Advanced and explicitly requires additional event-triggered requests for partial payments. The callback table retains the same triggers and total order amount (lines 39–70). December newly explains that the Sessions server submits the full purchase amount once and Drop-in handles the subsequent requests, including order creation if either the balance or transaction limit falls short (lines 118–138, 146–168). It also documents fulfillment on fully authorized ORDER_CLOSED with success true and scheduled cancellation or refund on cancellation or expiry with success false (lines 138, 171–176). September ended with testing and related references without describing those Sessions outcomes (lines 106–116). The minimum version, merchant setup, v6 imports and separate test and live requirements remain unchanged (2026-09-15 lines 19–35, 106–110 and 2026-12-27 lines 21–37, 110–114). The added documentation does not establish when the behavior became available.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen page adds French Titres-restaurant meal vouchers to an **existing Web Drop-in** integration. It distinguishes the default `/sessions` route from a `/payments` additional use case that needs balance and order callbacks. This is method-specific guidance, not a complete base integration or proof of current issuer/merchant enablement or live payment. See [[adyen]], [[adyen-online-payments]], and [[source-adyen-docs-payment-methods-titres-restaurant|the method overview]] for issuer, channel, activation, and historical usage qualifications.

### Key takeaways · 2026-09-15

- **Prerequisites and version:** The page requires an existing Web Drop-in integration at **version 5.4.0 or later**. Before setup, activate Titres-Restaurant to obtain the `Carte de domiciliation CONECS`, then add the meal voucher method in Customer Area with the merchant's SIRET and Conecs MID. For Web Drop-in v6, import `AdyenCheckout` and `MealVoucherFR` from `@adyen/adyen-web` (pinned raw lines 21–35).
- **Endpoint split:** The guide says no additional Titres-Restaurant request fields are needed. It identifies `/sessions` as the default with Drop-in v5.0.0 or later and `/payments` for an additional use case. The `/sessions` tab says there is no method-specific Drop-in configuration; the `/payments` tab instead marks the three callbacks below as required. Do not read the no-extra-fields statement as removing the `/payments` callback requirement (lines 37–66).
- **`/payments` callbacks:** `onBalanceCheck(resolve, reject, data)` calls `/paymentMethods/balance` when the shopper pays with Titres-Restaurant. If card balance is below the transaction amount, `onOrderRequest(resolve, reject, data)` calls `/orders` with the **total transaction amount**. On shopper cancellation, `onOrderCancel(order)` calls `/orders/cancel`. The examples assign one `mealVoucherConfiguration` to `mealVoucher_FR_natixis`, `mealVoucher_FR_sodexo`, and `mealVoucher_FR_groupeup`; the page says Apetiz and the Natixis key refer to Bimpli (lines 58–104).
- **Test and live:** Get test credentials **directly from the meal voucher issuer** (Bimpli, Sodexo, or Up Déjeuner). Before accepting live payments, contact Adyen Support to activate Titres-restaurant in the live environment. The captured Support hyperlink points to a test Customer Area URL, so verify the appropriate live-support route rather than treating that link as proof of live activation (lines 106–110).

> [!warning] Configuration examples are illustrative
> The fenced blocks at raw lines 72–102 are labeled `json` but contain JavaScript-style functions/comments, placeholder response names, and missing commas between callback entries and issuer keys. They show the callback and issuer-key arrangement, not a copy-ready configuration object. The method overview has separate issuer-contract and historical usage qualifications; follow it for those claims rather than inferring universal voucher acceptance from this page.

### Detail locators · 2026-09-15

- Existing Drop-in, minimum version and CONECS/SIRET setup: pinned raw lines 19–27.
- Web v6 import and API endpoint split: lines 29–42.
- Sessions versus additional-use-case `/payments` configuration: lines 44–66.
- Callback and issuer-key examples, including Bimpli naming: lines 68–104.
- Issuer-provided test credentials and live Support step: lines 106–110.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept
- [[source-adyen-docs-payment-methods-titres-restaurant]] — meal-voucher overview and activation context

## Raw Sources

- [[raw/adyen/docs/payment-methods/titres-restaurant/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/titres-restaurant/web-drop-in/2026-09-15|Titres-restaurant Web Drop-in guide, captured 2026-09-15]]
