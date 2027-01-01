---
title: "Adyen Clearpay iOS Component integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/ios-component"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/ios-component/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/ios-component/2026-09-15.md"
tags: [adyen, clearpay, ios, components, redirect, capture, refund]
---

## Overview

The 2026-12-27 Adyen guide adds Clearpay to existing Sessions or Advanced iOS Components integrations. Both require Customer Area setup and redirect handling and use InstantPaymentComponent without extra Clearpay configuration. Sessions requires Checkout API v68 or later (lines 17–38, 782–808, 897–934).

## Key takeaways

The guide lists required shopper, address and line-item fields for POST /sessions and POST /payments and adds server-library examples. The Advanced RedirectShopper example establishes only a redirect step (lines 42–780, 938–1732).

Merchant account settings determine automatic or manual capture. Capture after shipping requires a delay or manual capture. The shopper pays the first installment at authorization. If capture misses the 13-day deadline before the second installment, Clearpay cancels the payment and refunds the first installment to the shopper (lines 814–820, 1738–1744).

Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Contact Support to enable multiple partial captures. An uncaptured payment can be cancelled. Returning funds after capture requires a refund (lines 822–842, 1746–1766).

Testing requires a Clearpay sandbox shopper account. Live acceptance requires a live Customer Area request (lines 880–895, 1804–1819).

The Advanced Components prerequisite links to Drop-in. Both curl examples lack a continuation after POST. The incomplete discount JSON deducts £2 across two units despite describing £1 (lines 66–67, 844–878, 905–906, 962–963, 1768–1802).

> [!warning] Contradiction
> On 2026-09-15, both Sessions and Advanced specified one day for Clearpay test authorization expiry and manual capture of test payments after authorization (lines 154 and 377). On 2026-12-27, both specify 13 days for those test conditions (lines 820 and 1744). The general capture deadline remained 13 days after authorization in both captures (2026-09-15, lines 148–152 and 371–375, and 2026-12-27, lines 814–818 and 1738–1742). The revised test guidance establishes neither a change to live authorization expiry nor an operational effective date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Docs guide adds Clearpay to an **existing iOS Components** integration using Sessions or Advanced flow. It requires Customer Area method setup and redirect handling, then uses `InstantPaymentComponent` with method type `clearpay`. The GB/GBP examples illustrate a test request, not current merchant eligibility, a successful redirect or a completed payment. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- Sessions requires Checkout API v68 or later and an existing Sessions iOS Components integration; Advanced requires an existing Advanced integration. Both require `action.type: redirect` handling and Customer Area setup. The guide says no extra Clearpay configuration parameters are needed, and shows the Component initialized with `.other("clearpay")`; Sessions delegates to the session, while Advanced delegates to `self` (pinned raw lines 25–36, 116–142, 231–268).
- Both `/sessions` and `/payments` tables mark shopper name, email, reference (minimum three characters), country code, billing and delivery addresses and `lineItems` required; phone is optional. The Advanced example supplies `paymentMethod.type: clearpay` and returns a `redirect` action with `RedirectShopper`, which is a redirect step, not evidence of authorization or capture. Example API URLs use v71 for Sessions and v72 for payments; the stated minimum v68 applies to the Sessions requirement (lines 40–114, 270–365).
- Capture depends on merchant-account configuration: automatic after authorization or manual. Capture after sending goods needs a delay or manual capture, and partial capture requires manual capture. Clearpay says capture within 13 days after authorization; otherwise it cancels and refunds the first installment charged during authorization. In test, manual capture must occur within one day (lines 144–154 and 367–377).
- Manual capture uses `/payments/{paymentPspReference}/captures` with full or partial `amount.value` and optional `lineItems`. A first partial capture cancels the remaining amount unless multiple partial captures are enabled through Support; each such capture creates a new invoice. Cancel before capture; refund after capture, including full or partial refunds via `/payments/{paymentPspReference}/refunds` amount, with optional line items (lines 156–176 and 379–399).
- A negative line amount is described for discounts, but the illustrated discount request has material arithmetic and JSON problems noted below. The testing section requires a Clearpay sandbox shopper account, links regional test resources and says a live Customer Area request is needed before accepting live payments (lines 178–229 and 401–452).

> [!warning] Example and navigation inconsistencies
> The Advanced iOS **Components** requirement links to a base URL with `integration=Drop-in` (raw line 239), while its redirect link specifies Components (line 240). The discount prose says a 1 GBP discount on Item #2, but the sample uses quantity 2 at `amountIncludingTax: "-100"` and lowers the order from 1000 to 800 minor units, indicating a 2 GBP discount; the sample also contains an ellipsis and lacks a comma between item objects, so it is not copy-ready JSON (lines 180–212 and 403–435). Both curl examples place `-X POST` on a separate line without a continuation before `-d` (lines 62–63 and 294–295); verify shell syntax before use.

### Detail locators · 2026-09-15

- Sessions scope, field table, sample request and Component setup: pinned raw lines 25–142.
- Sessions capture/refund/discount/test-live sections: lines 144–229.
- Advanced scope, field table, redirect example, lifecycle and test-live sections: lines 231–452.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payments concept
- [[source-adyen-docs-payment-methods-clearpay]] — method overview for GB/GBP and feature qualifications
- [[source-adyen-docs-payment-methods-clearpay-ios]] — iOS integration chooser

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/ios-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/ios-component/2026-09-15|Clearpay iOS Component guide, captured 2026-09-15]]
