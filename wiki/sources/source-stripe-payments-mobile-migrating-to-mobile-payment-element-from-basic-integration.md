---
title: "Stripe — Migrate from the Basic Integration to the Payment Sheet"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/migrating-to-mobile-payment-element-from-basic-integration"
raw_files:
  - "stripe-payments-mobile-migrating-to-mobile-payment-element-from-basic-integration-2026-11-07.md"
tags: [stripe, inapp-payments]
---

## Overview

The November 7, 2026 guide documented the end of legacy Basic Integration support for credit card and wallet payments in the iOS, Android and React Native SDKs effective November 4, 2024. It described separate Payment Sheet migration paths for checkout and wallet flows on iOS and Android.

## Key takeaways and detail locators

- SDK versions published after November 4, 2024 required apps to remove Basic Integration references and upgrade to Payment Sheet. The guide said older SDK versions could still process payments but risked missing critical security enhancements and new features. It listed affected iOS and Android classes. (L9–12, L21–35)
- **Checkout.** `PaymentSheet.FlowController` collected payment details in the sheet and let the user initiate payment with the app’s final pay button. The guide directed developers to create the Intent after rendering the sheet, using `PaymentSheet.IntentConfiguration` in `payment` mode with the amount and currency. To retain the ability to add cards to the user’s account, it specified `setupFutureUsage` of `onSession`. (L41, L46–65)
- **Wallet.** For cards added now and used later in a separate payment flow, the guide specified Payment Sheet in `setup` mode to save cards automatically. It directed developers to create the Intent after rendering the sheet and explicitly requested both amount and currency in the setup configuration. (L42, L67–82)
- **Legacy dependencies.** Integrations using the Charges API with tokens had to migrate to the Intents API. The guide also directed developers to convert iOS `STPPaymentConfiguration` or Android `PaymentSessionConfig` to `PaymentSheet.Configuration`. (L84–94)

## Related

- [[stripe]]
- [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-migrating-to-mobile-payment-element-from-basic-integration-2026-11-07|payments/mobile/migrating-to-mobile-payment-element-from-basic-integration · 2026-11-07]]
