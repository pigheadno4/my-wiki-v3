---
title: "Alipay+ iOS Component"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/ios-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/ios-component/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/ios-component/2026-09-15.md"
tags: [adyen, alipay-plus, ios, components, redirect, wallets]
---

## Overview

The 2026-12-27 guide adds Alipay+ to existing iOS Components integrations using InstantPaymentComponent. Both Sessions and Advanced flows require redirect handling and adding Alipay+ in Customer Area. Sessions requires Checkout API v68 or later. The Advanced requirements specify no API or SDK minimum (lines 17–38, 54–71, 102–112, 122–138).

## Key takeaways

Neither flow needs extra Alipay+ configuration or additional parameters for its respective /sessions or /payments request. The Swift examples check for alipay_plus, assign the session as delegate for Sessions or self for Advanced, and call initiatePayment() (lines 40–71, 114–145).

The Advanced integration link points to Drop-in despite its Components label. Its redirect and payment links specify Components (lines 110–111, 145).

Both flows describe Adyen simulator testing and direct live penny tests. Direct testing uses an Alipay+ wallet app set up with a credit or debit card. Check direct payments in the live Customer Area payment list. Before accepting live Alipay+ payments, the guide requires a live Customer Area request for Alipay, leaving the naming discrepancy with Alipay+ setup unresolved (lines 38, 74–100, 112, 147–173).

> [!warning] Contradiction
> On 2026-09-15, both Sessions and Advanced sections stated that Alipay+ had no test environment and recommended live penny tests (lines 72–82, 129–139). On 2026-12-27, both sections describe the Adyen Payment Simulator as available by default after adding Alipay+ in the test Customer Area and retain direct wallet testing as a live penny payment (lines 74–100, 147–173). The simulator checks integration with Adyen and does not reproduce the Alipay+ app or website journey. The captures do not establish when simulator availability began or demonstrate live enablement or payment success.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide adds Alipay+ to an existing iOS Components integration, with separate Sessions and Advanced flow instructions. The page uses Adyen's `InstantPaymentComponent` for the generic `alipay_plus` method and requires the existing integration to handle a redirect action. It is an integration add-on, not proof of current wallet-level eligibility, live enablement or a completed payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions:** The existing iOS Components Sessions flow must use Checkout API v68 or later, handle `action.type: redirect`, and have Alipay+ added in Customer Area. The page says no extra `/sessions` or Alipay+ configuration parameters are needed. The Swift example checks for `.other("alipay_plus")` in session payment methods, sets the session as delegate and calls `initiatePayment()`. Component initialization does not by itself prove a final payment result. (raw lines 25–69)
- **Advanced:** The existing iOS Components Advanced flow must handle the redirect and have the method added in Customer Area. The page says no extra Alipay+ configuration or `/payments` parameters are needed. The example checks for `.other("alipay_plus")`, sets the Component's delegate to `self` and calls `initiatePayment()`. This section states no Checkout API or iOS SDK version minimum. (raw lines 84–127)
- **Source link mismatch:** The Advanced requirement calls for an “iOS Components integration” but its linked base URL has `integration=Drop-in`; the redirect and payment-request links use `integration=Components`. Treat the base-guide link as inconsistent rather than evidence that Advanced Drop-in and Components are interchangeable. (raw lines 90–94, 123–127)
- **Environment and setup ambiguity:** Both flow sections state that Alipay+ has no test environment and recommend live penny tests; neither shows an observed transaction. Both require adding **Alipay+** in Customer Area, but their live acceptance instruction says to submit a request for **Alipay** in the live Customer Area. This name mismatch is unresolved; the live request remains a separate documented prerequisite. No wallet/card/account operation was performed. (raw lines 33–36, 72–82, 92–94, 129–139)
- **Scope:** The page does not describe wallet selection, wallet-specific `paymentMethod` values, webhook finality, tokenization, recurring, capture or settlement. These cannot be inferred from the generic Component example or redirect requirement; the Alipay+ overview and API-only guide are separate authorities. (raw lines 15–139)

### Detail locators · 2026-09-15

- Sessions requirements, no extra request/configuration and Swift Component example: raw lines 25–69.
- Sessions TEST/live and naming mismatch: raw lines 72–82.
- Advanced requirements, mismatch in base link, Component setup and request additions: raw lines 84–127.
- Advanced TEST/live and naming mismatch: raw lines 129–139.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-alipay-plus]]
- [[source-adyen-docs-payment-methods-alipay-plus-api-only]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/ios-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/ios-component/2026-09-15|Adyen Alipay+ iOS Component guide, 2026-09-15 snapshot]]
