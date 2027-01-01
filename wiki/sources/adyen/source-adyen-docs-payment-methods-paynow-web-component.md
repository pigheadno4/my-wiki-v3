---
title: "PayNow Web Component"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/paynow/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/paynow/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/paynow/web-component/2026-09-15.md"
tags: [adyen, paynow, web-components, qr-code, singapore, online-payments]
---

## Overview

The 2026-12-27 guide explains how to add PayNow to an existing Adyen Web Components integration using Sessions or Advanced. Both flows require adding PayNow in the Customer Area and importing, initializing and mounting the PayNow Component (lines 21–25, 35–37, 47–89, 122–152).

## Key takeaways

Sessions requires Checkout API v68 or later and no extra PayNow parameters in /sessions. Set the required countdownTime in minutes from QR code loading for the shopper to complete payment. Five minutes is an example (2026-12-27, lines 35–43, 59–73).

Advanced requires handling the additional action.type value qrCode and no extra PayNow parameters in /payments. The guide specifies countdownTime only for Sessions (lines 59–73, 118–158).

Adding PayNow in the test Customer Area enables the Adyen Payment Simulator by default. The payment method type is paynow. Start a payment, scan the QR code as the shopper, select an outcome and await the final webhook. Verify handling and the test Payment list entry. The simulator omits the PayNow shopper journey, shopper redirect and /payments/details request. Automatic refresh is specified only for Drop-in (lines 95–106, 164–175).

For direct live testing, use a small amount and a real banking app to scan the QR code. Check Payments > Payment list in the live Customer Area. Direct test-environment transfers debit the bank account and cannot be reversed (lines 108–114, 177–183).

> [!info] Documentation changes
> On 2026-09-15, both Web Component flows required contacting Adyen Support to add PayNow before accepting live payments and recommended against testing in the test Customer Area because bank transfers debit the account and cannot be reversed (lines 89–97, 143–151). On 2026-12-27, both flows explicitly offer the Adyen Payment Simulator by default after adding PayNow in the test Customer Area. The simulator returns the selected outcome by webhook without a shopper redirect or /payments/details request. The irreversible debit warning now explicitly concerns direct PayNow payments in test. Small live payments with a real banking app and live Payment list checks remain documented (lines 91–114, 160–183). December omits the Support instruction, which does not establish that live enablement requirements changed. The Sessions v68 minimum and required countdownTime, Advanced qrCode handling and absence of extra PayNow request parameters remain unchanged (2026-09-15, lines 33–41, 57–71, 105–107, 139–141, and 2026-12-27, lines 35–43, 59–73, 122–124, 156–158).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 guide adds PayNow to an existing Adyen Web Components integration. It has distinct Sessions and Advanced server-side flow instructions and describes QR-code handling and live enablement. It does not show an observed payment result. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions flow:** requires an existing Sessions Web Components integration, Checkout API v68 or later, and PayNow added in Customer Area. The page says no PayNow-specific `/sessions` request parameters are needed. Import `PayNow` from `@adyen/adyen-web`, configure the Component, and initialize/mount the `PayNow` class. The Sessions configuration table marks `countdownTime` required and defines it as minutes after the QR code loads during which the shopper must complete payment; `5` is an example, not a stated default or universal expiry. (raw lines 25–87)
- **Advanced flow:** requires an existing Advanced Web Components integration, handling an additional `action.type: qrCode`, and PayNow added in Customer Area. It also imports and initializes `PayNow`; the page says no PayNow-specific `/payments` parameters are needed. The Sessions-only `countdownTime` table is not repeated in this Advanced section, so its applicability there is not established by this page. (raw lines 99–141)
- **Live and test boundary:** for either flow, the page says to contact Adyen Support to add PayNow in the *live* Customer Area before accepting live payments. It describes penny testing there with a real banking app and checking status in the live Customer Area. It recommends against testing PayNow payments in the test Customer Area because test-environment bank transfers cannot be reversed and funds will be deducted from the bank account. These are source statements about financial effects, not authorization to run a live or test payment. (raw lines 89–97, 143–151)
- **Outcome limit:** Component setup, QR-code display, scan, and status-check instructions do not establish that a particular bank transfer was authorized, captured or settled. This method-specific page gives no payment-success callback or webhook sequence. (raw lines 25–151)

### Detail locators · 2026-09-15

- Sessions prerequisites and no extra session parameters: raw lines 29–41.
- Sessions import, `countdownTime` and initialization: raw lines 43–87.
- Advanced `qrCode` action, import, initialization and no extra payment parameters: raw lines 99–141.
- Live enablement, status location and test bank-transfer warning: raw lines 89–97 and 143–151.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/paynow/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/paynow/web-component/2026-09-15|Adyen PayNow Web Component guide, 2026-09-15 snapshot]]
