---
title: "Adyen express checkout overview"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/express-checkout"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/express-checkout/2026-12-27.md"
  - "adyen/docs/payment-methods/express-checkout/2026-09-15.md"
tags: [adyen, express-checkout, wallets, online-payments]
---

## Overview

Merchants can place express payment buttons on product, cart or basket pages so shoppers can pay without visiting a separate checkout page. Express payment methods store shopper payment details and provide details such as billing address and phone number to the merchant after payment for order fulfillment. Implementation requires additional integration steps. Reduced abandonment is a stated benefit without a guaranteed outcome (2026-12-27, lines 19–37).

## Key takeaways

The minimum Component versions depend on the payment method, platform and server-side flow. Apple Pay and Google Pay on Web start at 5.0.0 for Advanced and 6.31.0 for Sessions. PayPal on Web starts at 5.59.0 for both. Apple Pay supports Advanced from 5.0.0 on iOS, 2.11.0 on React Native and 1.11.0 on Flutter. Apple Pay express checkout does not support Sessions on those three platforms (2026-12-27, lines 39–50).

Product-page placement may affect average transaction value. Separate alternatives include instant Apple Pay and Google Pay at the top of checkout, tokenization for returning shoppers and Web-only Click to Pay (2026-12-27, lines 52–86). The implementation links cover all three Web methods and Apple Pay for React Native and Flutter (2026-12-27, lines 88–108).

> [!info] Documentation changes
> The 2026-09-15 capture listed Apple Pay express checkout for Web and iOS, with implementation links only for Web Components (lines 39–48 and 86–98). The 2026-12-27 capture also lists Apple Pay Advanced from React Native Component 2.11.0 and Flutter Component 1.11.0, explicitly excludes Sessions on both platforms and includes their implementation links (lines 39–50 and 88–108). The existing Web and iOS thresholds and the Apple Pay iOS Sessions exclusion remain unchanged. Both captures retain the additional integration requirement, button placement options and separate faster-checkout alternatives (2026-09-15, lines 25–37 and 50–84, 2026-12-27, lines 25–37 and 52–86). The December capture records a December 27 fetch and December 24 last modification (2026-12-27, lines 2 and 11). The captures establish neither the exact date of the additions nor when support began.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen overview of express checkout buttons on product, cart or basket pages, allowing shoppers to choose a supported express payment method without visiting a separate checkout page. It is a 2026-09-15 website snapshot and navigation guide, not a complete integration procedure. It says express methods store shopper payment details and that order-fulfillment details come from the method after payment, but the specific child guides own setup, data availability and payment-result handling.

### Key takeaways · 2026-09-15

- The page says express methods can reduce checkout steps and describes one-click and abandonment benefits, while explicitly saying implementation needs additional integration steps. Treat these as intended benefits, not measured conversion or transaction guarantees (raw lines 19–37).
- Its Component-version matrix is qualified by method, platform and server-side flow: Apple Pay Web Advanced 5.0.0/Sessions 6.31.0; Apple Pay iOS Advanced 5.0.0/Sessions **not supported**; Google Pay Web Advanced 5.0.0/Sessions 6.31.0; PayPal Web Advanced and Sessions 5.59.0. The table states the Component version from which express checkout is supported, not merchant enablement or a universal SDK/API compatibility claim (raw lines 39–48).
- Buttons may appear on product-details or cart/basket pages. The page separately lists checkout-page instant Apple Pay/Google Pay placement, stored-payment-detail tokenization, and Web-only Click to Pay as alternatives; do not conflate those with this express-button matrix (raw lines 50–84).
- Get-started links point to Apple Pay, Google Pay and PayPal Web Component express guides. They are child navigation, not evidence from this page of wallet credential setup, shopper consent, redirect/return completion, authorization, capture or settlement (raw lines 86–98).

### Detail locators · 2026-09-15

- Purpose and claimed benefits/additional integration boundary: raw lines 19–37.
- Method/platform/flow/Component-version matrix: raw lines 39–48.
- Product/cart placement and faster-checkout alternatives: raw lines 50–84.
- Child Web Component express guide routes: raw lines 86–98.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/express-checkout/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/express-checkout/2026-09-15|Adyen express checkout overview snapshot]]
