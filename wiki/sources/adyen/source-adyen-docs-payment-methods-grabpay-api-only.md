---
title: "Adyen GrabPay API-only integration guide"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/grabpay/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/grabpay/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/grabpay/api-only/2026-09-15.md"
tags: [adyen, grabpay, api-only, wallets, paylater, redirects]
---

## Overview

The 2026-12-27 guide covers adding GrabPay Wallet and PayLater to an existing Sessions or Advanced Web API-only integration. Add GrabPay in Customer Area and list it on the merchant-built form. After selection, send the server grabpay_MY for Malaysia/MYR, grabpay_SG for Singapore/SGD or grabpay_PH for the Philippines/PHP. PayLater is unavailable in the Philippines (lines 17–65).

## Key takeaways

For /payments, supply paymentMethod.type, returnUrl, amount and a unique reference of at most 32 characters. Wallet allows only alphanumerics, dashes and underscores. Postpaid and installment PayLater also require deliveryAddress and lineItems with nonzero amountIncludingTax (lines 67–80, 743–754).

Redirect the shopper to action.url. On return, POST the URL-decoded details.redirectResult to /payments/details and display the resultCode. Pending or Received awaits AUTHORISATION. If the shopper closes the browser without returning, wait for webhooks. OFFER_CLOSED with success true means timeout. Cancel the order and notify the shopper. For Cancelled, ask whether to continue or choose another method (lines 1762–1792, 1820–1839).

Adding GrabPay in the test Customer Area enables Adyen’s grabpay_SG simulator by default. Direct GrabPay testing requires Support credentials and phone verification. Request GrabPay separately in the live Customer Area before accepting live payments (lines 1841–1867).

> [!info] Documentation changes
> On 2026-09-15, the only documented test procedure used Support-issued wallet credentials, a registered phone number and a one-time password (lines 976–983). On 2026-12-27, those steps remain under direct GrabPay testing (lines 1858–1865). The earlier summary’s statement that testing requires credentials applies only to that path. December also documents Adyen’s grabpay_SG Payment Simulator, available by default after adding GrabPay in the test Customer Area. It lets the tester select an outcome without reproducing the GrabPay shopper journey (lines 1843–1856). Both captures require a separate live request (September line 985, December line 1867). December splits Wallet and PayLater SDK examples into latest and earlier versions (September lines 80–379, 410–879, December lines 82–725, 756–1744). The test curl examples still mix /payments v68 and /payments/details v72 (September lines 83, 413, 914, December lines 87, 429, 761, 1278, 1779). Neither capture establishes a required SDK upgrade or compatibility across those API versions.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] GrabPay API-only guide, captured 2026-09-15 (page metadata last modified 2019-09-06), describes a merchant-built Web form, country-qualified Wallet versus PayLater requests, redirect handling and payment-result checks. It names existing **Web API-only Sessions and Advanced** integrations as prerequisites, while the detailed example sequence uses `/payments` and `/payments/details`. See [[adyen-online-payments]]. This historical guide does not prove current merchant enablement, PayLater eligibility, a completed payment, capture or settlement. See raw lines 15–37, 39–67 and 897–985.

### Key takeaways · 2026-09-15

- **Country and method scope:** After the shopper selects GrabPay, the merchant passes `grabpay_MY` for Malaysia/MYR, `grabpay_PH` for the Philippines/PHP, or `grabpay_SG` for Singapore/SGD; the `/paymentMethods` response can also supply the type. The page expressly says **GrabPay PayLater is unavailable in the Philippines**. These mappings and that exclusion are source-snapshot scope, not proof a merchant account is enabled. The requirements say to add GrabPay in Customer Area for both Sessions and Advanced. See raw lines 21–63.
- **Wallet versus PayLater requests:** Both paths send `/payments` with `grabpay_XX`, a return URL, merchant reference and amount. Wallet prose limits the reference to 32 alphanumeric/dash/underscore characters; PayLater prose states the 32-character maximum but does not repeat that character-set rule. PayLater, whether postpaid or installment, additionally calls for `deliveryAddress` and `lineItems`; its `amountIncludingTax` cannot be zero. Do not extend PayLater to PH. The `grabpay_SG` TEST samples illustrate requests; `/payments` v68 and `/payments/details` v72 examples are mixed, so API/version compatibility needs separate verification. See raw lines 65–79, 397–409, 410–445 and 897–922.
- **Redirect and result:** The `/payments` response example has `resultCode: RedirectShopper` and an `action.url`; this is a redirect instruction, not final authorization. After the shopper returns, the guide says to POST URL-decoded `redirectResult` in `/payments/details`, then use its `resultCode` to display the result. For mobile integrations it recommends the device default browser; for GET redirects shown in-app it recommends SFSafariViewController or Chrome Custom Tabs rather than WebView. These are redirect recommendations inside this Web API-only guide, not a complete native-integration specification. See raw lines 381–395 and 881–957.
- **Asynchronous outcomes:** `Authorised`, `Cancelled` and `Refused` are documented result codes. `Pending` or `Received` means final status is not yet known and the guide says an **AUTHORISATION webhook** supplies the final result. If the shopper closes the browser without returning, it says to wait for webhooks. The webhook table distinguishes AUTHORISATION success true/false and OFFER_CLOSED success true. A shopper return or sample `Authorised` response does not prove an actual capture, settlement or merchant payout. See raw lines 955–974. The PayLater details response may include `additionalData.paymentMethodVariant`, with wallet and PayLater subvariants listed at raw lines 938–953; that field is not the initial `paymentMethod.type`.
- **Testing and live:** Testing requires Support-provided test-wallet credentials and a simulator login using a registered phone number and its one-time password; test payment status is checked in Customer Area. Live acceptance requires a separate GrabPay request in live Customer Area. The page's See also tokenization link is navigation, not an on-page recurring-payment procedure. See raw lines 976–992.

### Detail locators · 2026-09-15

- Prerequisites, country/currency/type mapping and PH PayLater exclusion: raw lines 21–63.
- Wallet request, examples and redirect action: raw lines 65–395.
- PayLater request, item constraint and examples: raw lines 397–895.
- Redirect return, details, result codes and webhook outcomes: raw lines 897–974.
- TEST and live setup: raw lines 976–985.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/grabpay/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/grabpay/api-only/2026-09-15|GrabPay API only — captured 2026-09-15]]
