---
title: "Adyen Alipay HK API-only integration"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipayhk/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/alipayhk/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/alipayhk/api-only/2026-09-15.md"
tags: [adyen, alipayhk, api-only, web, online-payments]
---

## Overview

The December 27, 2026 guide covers adding Alipay HK to an existing Web Advanced API-only integration. The merchant must add Alipay HK in Customer Area and support redirect actions. For /paymentMethods, specify countryCode HK and amount.currency HKD. The example returns type alipay_hk (lines 17–31, 46–53, 345–356).

## Key takeaways

Offer Alipay HK in the merchant-built payment form. The general flow describes shopper detail entry and instructs merchants to include item information when applicable. The specific sections say the form needs no shopper information and /payments needs no extra Alipay HK parameters (lines 33–42, 358–360).

Adding Alipay HK in the test Customer Area enables Adyen’s Payment Simulator by default. It does not reproduce the Alipay HK app or website journey. Start a redirect payment, select an outcome on Adyen’s page and wait for the shopper to return. For Advanced flow, call /payments/details. Verify handling of the selected outcome and the payment’s appearance in the test Payment list (lines 362–377).

Direct Alipay HK testing uses the listed credentials. Check status in the test Payment list. Live acceptance requires a separate request in the live Customer Area (lines 379–389).

The TEST v72 curl example lacks a continuation after -X POST. It nests value under amount, while Python and Ruby show value at the top level (lines 57–74, 276–284, 301–309).

> [!warning] Contradiction
> Conflict within both captures concerns shopper detail entry. On 2026-09-15 (lines 31–40, 85–87) and 2026-12-27 (lines 33–42, 358–360), the general flow describes entering details, but the form section explicitly says collection is unnecessary. Both instruct merchants to include item information when applicable and require no extra Alipay HK /payments parameters. The Web Advanced API-only prerequisites, HK/HKD discovery and alipay_hk example response remain unchanged (2026-09-15 lines 23–29, 44–83 and 2026-12-27 lines 25–31, 46–74, 345–356). September documented credential-based testing, test status lookup and a live request (lines 89–99). December retains those instructions under direct testing and adds a separate simulator path with an explicit Advanced /payments/details step after return (lines 362–389). September’s lack of a return procedure no longer describes the simulator instructions. December also adds library examples (lines 76–343). Their differing treatment of value does not establish a changed request schema.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide, modified and captured 2026-09-15, adds Alipay HK to an existing **Web-linked Advanced API-only** integration. It covers `HK`/`HKD` method discovery, merchant-built selection, redirect handling and TEST/live setup. See [[adyen-online-payments]] and [[source-adyen-docs-payment-methods-alipayhk|Alipay HK overview]] for the separate dated HK/HKD wallet/redirect matrix. Method lookup, setup and sample response do not establish current merchant eligibility, final authorization, capture or settlement. See primary raw lines 15–29 and 44–99.

### Key takeaways · 2026-09-15

- The prerequisite is an existing API-only integration linked here to a **Web Advanced** main flow, `action.type: redirect` handling and Alipay HK added in Customer Area. The guide describes a merchant-built payment-method choice and says the existing integration handles the redirect. It does not provide a deep-link/return callback, final webhook or payment-state procedure itself. See raw lines 23–42 and 101–103.
- To retrieve Alipay HK with `/paymentMethods`, the page specifies `countryCode: HK` and `amount.currency: HKD`. Its Checkout TEST `/v72/paymentMethods` HK/HKD example shows `type: alipay_hk`; this is a dated sample, not a stated minimum API version or proof of current merchant enablement. See raw lines 44–83.
- The high-level **How it works** list says the shopper enters details in the merchant form and that item information is sent “if applicable,” while the more specific form section says no shopper information needs collecting and the `/payments` section says no additional Alipay HK parameters. The high-level shopper-detail wording does not establish a required field; the item-data instruction is conditional and gives no Alipay HK field schema. Preserve that distinction and follow the base Advanced integration for ordinary request fields. See raw lines 31–40 and 85–87.
- The shown curl command has `-X POST` without a line-continuation character before `-d`; it is not paste-ready as shown. The `idempotency-key` header appears in the example, not as a stated Alipay HK-specific requirement. See raw lines 53–70.
- The TEST section publishes test credentials and directs readers to TEST Customer Area's payment list. It separately says a live Customer Area request for AlipayHK is needed before accepting live payments. The existence of those credentials, a method-list response or request submission does not establish an executed test, approved live account or successful payment. See raw lines 89–99.

### Detail locators · 2026-09-15

- **Web Advanced prerequisite, redirect and shopper-form wording:** raw lines 19–42.
- **HK/HKD method discovery, TEST v72 sample, `alipay_hk` type and curl defect:** raw lines 44–83.
- **No extra Alipay HK `/payments` fields, TEST credentials and live request:** raw lines 85–103.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-alipayhk]]
- [[adyen-payment-testing]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipayhk/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipayhk/api-only/2026-09-15|Alipay HK API-only — captured 2026-09-15]]
