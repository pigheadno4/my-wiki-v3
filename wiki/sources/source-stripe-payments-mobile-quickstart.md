---
title: "Stripe — Build a mobile checkout with PaymentIntents and PaymentSheet"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/quickstart"
raw_files:
  - "stripe-payments-mobile-quickstart-2026-12-29.md"
  - "stripe-payments-mobile-quickstart-2026-11-07.md"
tags: [stripe, inapp-payments]
---

## December 29, 2026 · Build a mobile integration

Build native iOS or Android checkout by calculating prices on the server, creating a `PaymentIntent` and returning its client secret to the app for `PaymentSheet`. The December 29, 2026 quickstart raises the documented Android minimum to Android 6.0 (API level 23).

- The app requests the `PaymentIntent` when the view loads. Production apps must retrieve their publishable key from the server. Never send personal information with the public sample test key. If delayed methods are enabled, use server webhooks to determine the outcome and fulfill only after payment succeeds.
- For optional off-session reuse, the server supplies `customer` or `customer_account` and sets `setup_future_usage` to `off_session`. Stripe attaches the payment method after success. Regional requirements apply, including in Europe and India. Neither native example configures an Account as the sheet’s customer identity.

> [!warning] Contradiction
> The Android presentation prose repeats iOS view-controller instructions and links to iOS configuration. The Android code uses `PaymentSheet.Configuration.Builder` and `presentWithPaymentIntent` (L1699–1722, L2706–2710).

November 7, 2026 listed Android 5.0 (API 21+) and showed `stripe-android` and `stripecardscan` 23.25.1 (L2416, L2651–2658). December 29, 2026 lists Android 6.0 (API 23+) and shows both at 24.2.0 (L2435, L2686–2693). The development sample adds Stripe CLI v1.51.0 or later and `--all-snapshot` to local forwarding, and the production build changes from `npm build` to `npm run build` (November L2103–2120, December L2103–2123). Both captures retain the server-created `PaymentIntent`, client-secret handoff and delayed-payment webhook requirement (November L2275, L2385–2387, December L2294, L2404–2406).

Evidence — [[raw/stripe-payments-mobile-quickstart-2026-12-29|Build a mobile integration, December 29]] · December 29, 2026 L105–112, L135–180, L2079–2083, L2103–2123, L2292–2298, L2330–2366, L2402–2406, L2430–2468, L2684–2716, L2846–2848.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 quickstart described native iOS and Android checkout using the Payment Intents API and PaymentSheet. The server calculated the order amount, created a PaymentIntent and returned its client secret. The app used that secret to present PaymentSheet and handle the checkout result. The guide also covered delayed payments, wallets, tax collection and saving payment details for later use.

## Key takeaways and detail locators

- The server looked up prices independently of client-supplied amounts and created a PaymentIntent with the order amount and currency. The guide described one charge per PaymentIntent across payment attempts. Its client secret exposed status, amount and currency while hiding metadata and customer information (L105–112, L135–157, L2273–2275).
- The guide prohibited sending personally identifiable information with the public sample test key. Viewing PaymentIntent details in the Dashboard required the developer’s own test key. It instructed production apps to retrieve the publishable key from their server and treated hardcoding it as a demonstration only (L11–15, L2079–2083, L2331, L2665).
- The unversioned iOS installation instructions stated iOS 13 or later and directed developers to select the latest release and add `StripePaymentSheet`. They did not establish the minimum OS for a particular SDK release. The Android instructions stated Android 5.0 or later (API level 21+) and showed `stripe-android:23.25.1` (L2311–2315, L2651–2661).
- Both apps requested the PaymentIntent when the view loaded. Swift presented `PaymentSheet` from a view controller. Android used `PaymentSheet.Configuration.Builder` and `presentWithPaymentIntent`. The examples handled completion, cancellation and failure separately (L1474–1537, L1575–1581, L1643–1722, L2333–2347, L2667–2669).
- Stripe filtered dynamic payment methods by eligibility and preferences, then ranked them using factors including amount, currency and customer location. When delayed methods were enabled, checkout completion could precede settlement or further customer action. The guide required server webhook notifications for the outcome and directed fulfillment after payment success (L2277–2279, L2383–2387, L2811–2813).
- The optional Stripe Tax flow required Dashboard activation. The calculation request body included `currency`, `customer_details` and `line_items`. The guide added exclusive tax to the order total and linked the calculation through `hooks[inputs][tax][calculation]` to record tax on successful payment (L2367–2381).
- Apple Pay setup used the Apple Pay Merchant ID and Stripe account country code. Google Pay required enabling its API in the Android manifest and supplying the environment and business country code. The examples used US country codes and the Android example selected the test environment (L1516–1519, L1713–1725, L2389–2397).
- For future reuse, separate server examples supplied `customer` or `customer_account` with `setup_future_usage` set to `off_session`. The guide described attachment of the PaymentMethod after payment success and noted regional reuse requirements, including in Europe and India. A later charge used a new PaymentIntent with the saved method, `off_session` and `confirm` set to true. The examples anticipated `authentication_required` (L58–104, L135–180, L2431–2449).
- The Account examples concerned server-side PaymentIntents. Neither native PaymentSheet example configured an Account as the sheet’s customer identity. They provide no evidence of an exception to the separate native Payment Sheet guide’s Customer-only restriction when supplying that identity (L159–180, L1512–1527, L1698–1722, L2445).
- The capture combined alternative snippets, including duplicate `amount` declarations. Its Android presentation instructions repeated iOS view-controller language and linked to the iOS configuration reference. The Android code showed the platform-specific implementation. The platform test links pointed to separate guides (L109–111, L1698–1722, L2351–2357, L2671–2675).

## Related

- [[stripe]]
- [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-quickstart-2026-12-29|December 29, 2026 · Build a mobile integration]]

- [[raw/stripe-payments-mobile-quickstart-2026-11-07|payments/mobile/quickstart · 2026-11-07]]

## Related raw API references

The Android and iOS quickstart URLs returned the same multi-platform article as the base URL on November 7, 2026.

- [[raw/stripe-payments-mobile-quickstart-variant-446e168219-2026-11-07|payments/mobile/quickstart?platform=android · 2026-11-07]] — iOS and Android PaymentSheet quickstart for Payment Intents checkout and optional off-session payments

- [[raw/stripe-payments-mobile-quickstart-variant-32408288dc-2026-11-07|payments/mobile/quickstart?platform=ios · 2026-11-07]] — Payment Intents and PaymentSheet checkout for iOS and Android, including delayed payments and saved payment methods for off-session charges.
