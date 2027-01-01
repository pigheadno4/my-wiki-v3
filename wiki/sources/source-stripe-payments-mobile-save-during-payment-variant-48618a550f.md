---
title: "Stripe — Save payment details during an in-app payment (Android)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-inapp-payments]
canonical_url: "https://docs.stripe.com/payments/mobile/save-during-payment?platform=android&mobile-ui=payment-sheet"
raw_files:
  - "stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-12-29.md"
  - "stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-11-07.md"
---

## December 29, 2026 · Save payment details during an in-app payment (Android)

The December 29, 2026 Android Payment Sheet guide shows how to charge for a purchase and save an eligible payment method for agreed future use. The initial sheet requires a `Customer` for saving, even though the separate server-side instructions for later charges also cover customer-configured Accounts.

- Before saving or charging, the merchant must explain the intended use in the terms, obtain explicit consent, keep the customer’s written agreement and restrict reuse to that purpose. The merchant remains responsible for applicable laws, regulations and network rules. Card-present payments use a separate process.
- The server retrieves or creates a `Customer`, creates a `CustomerSession` for temporary scoped SDK access and creates a `PaymentIntent` with the same customer, amount, currency and `setup_future_usage`. The guide limits mobile Payment Element `setup_future_usage` to cards and US bank accounts. Each method must support the currency and the business’s country.
- The server returns both client secrets, the Customer ID and the publishable key. The Android examples use SDK 24.2.0 and include Financial Connections 24.2.0 for US bank accounts. Both ordinary `PaymentSheet` and optional `FlowController` use `createWithCustomerSession`. The latter lets the app confirm after method selection.
- With `allowsDelayedPaymentMethods` enabled, sheet completion can leave payment pending. Use server events for the outcome. Normally fulfill on `payment_intent.succeeded`. The event table separately suggests optional early fulfillment for digital goods during `payment_intent.processing`, while payment can still fail. Offer another attempt if processing ends in `payment_intent.payment_failed`.
- For a later off-session attempt, the server creates another `PaymentIntent` with the saved method, amount, currency, `customer` or `customer_account`, `off_session=true` and `confirm=true`. Authentication can cause an error if no exemption applies. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other users, who need preview access and a preview API version. This server-side option does not extend Payment Sheet identity support.

November 7, 2026 retained the mobile saving purpose but supplied only an index linking iOS, Android and React Native Payment Sheet variants (lines 5–15). December 29, 2026 retains that purpose and supplies the Android implementation, including the `Customer` restriction, matching server objects, CustomerSession credentials in both client flows and separate later charging options (lines 5–24, 96–111, 233–243, 373–383, 449–514 and 692–711). The comparison establishes newly captured instructions, with no evidence of a rollout or a change in SDK requirements.

Evidence — [[raw/stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-12-29|Save payment details during an in-app payment (Android), December 29]] · December 29, 2026 lines 9–37 cover identity and consent, 39–182 cover SDK setup and the endpoint, 184–447 cover Android checkout and payment events, 449–514 cover subsequent charges, 516–565 cover card and Google Pay testing, 567–664 cover customization and billing collection, and 666–770 cover FlowController confirmation.

## Related

[[stripe]] · [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-12-29|December 29, 2026 · Save payment details during an in-app payment (Android)]]

- [[raw/stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-11-07|Previous November 7 capture for comparison]]

