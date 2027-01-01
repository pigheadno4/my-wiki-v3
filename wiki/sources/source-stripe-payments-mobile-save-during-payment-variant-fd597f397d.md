---
title: "Stripe — Save payment details during an in-app payment (iOS)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-inapp-payments]
canonical_url: "https://docs.stripe.com/payments/mobile/save-during-payment?platform=ios&mobile-ui=payment-sheet"
raw_files:
  - "stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-12-29.md"
  - "stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-11-07.md"
---

## December 29, 2026 · Save payment details during an in-app payment (iOS)

The December 29, 2026 iOS Payment Sheet guide shows merchants how to collect a payment and save an eligible payment method for future purchases, recurring charges or a later balance payment. Initial setup requires a `Customer` and limits `setup_future_usage` to cards and US bank accounts.

- The guide describes iOS 13 or later, a Stripe account and server endpoints. Each method must support the transaction currency and the business’s country. Card-present payments use a separate process.
- The merchant remains responsible for applicable laws, regulations and network rules. Before saving or charging, explain the intended use in the terms, obtain explicit consent for that use and retain the customer’s written agreement. Restrict reuse to the agreed purpose.
- The server retrieves or creates a `Customer`, creates a `CustomerSession` for temporary scoped SDK access and creates a `PaymentIntent` with the same customer, amount, currency and `setup_future_usage`. The examples use `off_session`. The app receives both client secrets, the Customer ID and publishable key. UIKit and SwiftUI examples configure `PaymentSheet`. External authentication returns through a custom URL scheme forwarded to the SDK. Universal Links are unsupported for this return.
- With `allowsDelayedPaymentMethods` enabled, `.completed` can precede payment success or failure. Use server events for fulfillment. Acknowledge pending payment on `payment_intent.processing` and normally fulfill on `payment_intent.succeeded`. The event table allows considering early delivery of digital goods while processing. Offer another attempt if processing ends in `payment_intent.payment_failed`.
- For a later off-session charge, the server lists the customer’s saved methods and creates a new `PaymentIntent` with the identity, saved method ID, amount, currency, `off_session=true` and `confirm=true`. Authentication can cause an error if exemption conditions are unmet. This separate server operation shows both `customer` and `customer_account`. The capture describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users, who need a preview version. Customer-configured Accounts remain unsupported in the initial Payment Sheet flow.

On November 7, 2026, the same URL described saving during an in-app payment and supplied only an index linking iOS, Android and React Native Payment Sheet variants (lines 5–15). On December 29, 2026, the purpose remained the same, but the capture supplied the iOS implementation, including Customer-only initial setup, consent, eligible methods, server payment outcomes and separate later-charge identity options (lines 5–37, 103–118, 191–201, 430–436 and 502–580). The change establishes what readers can now implement from this capture. It does not date a product launch or establish a change in SDK support or account eligibility.

Evidence — [[raw/stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-12-29|Save payment details during an in-app payment (iOS), December 29]] · December 29, 2026, lines 9–37, 39–61, 93–189, 191–255, 277–293, 430–514 and 516–580. Card tests appear at lines 583–592, Apple Pay at 594–720, scanning and customization at 722–803 and optional app-controlled confirmation at 805–916.

## Related

[[stripe]] · [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-12-29|December 29, 2026 · Save payment details during an in-app payment (iOS)]]

- [[raw/stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-11-07|Previous November 7 capture for comparison]]

