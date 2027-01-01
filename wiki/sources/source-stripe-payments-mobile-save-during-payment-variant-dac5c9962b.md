---
title: "Stripe — Save payment details during an in-app payment (React Native)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-inapp-payments]
canonical_url: "https://docs.stripe.com/payments/mobile/save-during-payment?platform=react-native&mobile-ui=payment-sheet"
raw_files:
  - "stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-12-29.md"
  - "stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-11-07.md"
---

## December 29, 2026 · Save payment details during an in-app payment (React Native)

The December 29, 2026 React Native Payment Sheet guide shows merchants how to charge for an in-app purchase and save an eligible payment method for agreed future use. The initial checkout requires a `Customer`, and the guide limits mobile `setup_future_usage` to cards and US bank accounts.

- Before saving or charging, explain the intended use in your terms, obtain explicit consent for that use and retain the customer’s written agreement. Use the method only for the agreed purpose. The merchant remains responsible for compliance. Card-present payments use a separate process.
- The server retrieves or creates a `Customer`, creates a `CustomerSession` for scoped SDK access and creates a `PaymentIntent` with the same customer, amount, currency and `setup_future_usage`. The examples use `off_session`. Each method must support the currency and business country. The server returns both client secrets, the customer ID and the publishable key.
- Both React Native flows pass `customerSessionClientSecret` to `initPaymentSheet`. In the optional custom flow, `presentPaymentSheet` collects the selection and the app calls `confirmPaymentSheetPayment` separately. On iOS, forward a custom-scheme return URL to the SDK and set `returnURL`. Universal Links are unsupported, and omitting the URL hides methods that require it.
- With `allowsDelayedPaymentMethods` enabled, sheet completion can leave payment pending. Use server webhooks for the outcome. Normally fulfill on `payment_intent.succeeded`. The event table suggests optional early delivery of digital goods during `payment_intent.processing`, when payment can still fail. Offer another attempt if processing ends in `payment_intent.payment_failed`.
- For a later off-session attempt, the server lists saved methods and creates a new `PaymentIntent` with the identity, saved method ID, amount, currency, `off_session` and `confirm` both true. Authentication can still cause an error. This separate server operation shows `customer` or `customer_account`. Payment Sheet itself excludes customer-configured Accounts. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other users, who need a preview API version.

> [!warning] Contradiction
> The Google Pay instructions say to set `googlePay` to true, while the example passes an object containing `merchantCountryCode` and `testEnv` (lines 649–660).

November 7, 2026 stated the saving purpose and linked to iOS, Android and React Native Payment Sheet variants (lines 5–15). December 29, 2026 retains that purpose and supplies the React Native implementation, including Customer-only checkout, consent, matching server and client credentials, payment outcomes and later off-session attempts (lines 5–37, 126–141, 237–260, 396–475 and 738–763). The November selector supplies no earlier implementation contract from which to infer a migration, feature launch or SDK support change.

Evidence — [[raw/stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-12-29|Save payment details during an in-app payment (React Native), December 29]] · December 29, 2026, lines 9–37, 39–118, 120–212, 214–322, 324–408 and 410–475 cover scope, setup, saving, redirects, events and later charges. Lines 477–690 cover card tests, wallets and scanning, including the public-preview Android Stripe scanner example `24.2.0` at lines 680–689. Lines 692–778 cover customization and separate confirmation.

## Related

[[stripe]] · [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-12-29|December 29, 2026 · Save payment details during an in-app payment (React Native)]]

- [[raw/stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-11-07|Previous November 7 capture for comparison]]

