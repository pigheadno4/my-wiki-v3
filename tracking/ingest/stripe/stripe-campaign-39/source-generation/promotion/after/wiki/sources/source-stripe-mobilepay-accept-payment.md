---
title: "Stripe: Accept a MobilePay Payment"
type: source
date_ingested: 2026-05-07
date_updated: 2026-11-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobilepay/accept-a-payment"
raw_files:
  - "stripe-mobilepay-accept-payment-2025.md"
tags: [stripe, wallets, mobilepay, denmark, finland, checkout, elements, direct-api, ios, android, react-native, manual-capture, 5-minute-window]
---

## Summary

The 2026-05-07 Stripe guide describes MobilePay as a single-use card wallet used in Denmark and Finland. Stripe processes the underlying card transaction. The guide covers six variants: Checkout, Elements, Direct API, iOS, Android and React Native. The 2026-11-07 capture of the same URL indexes those six variants. The integration details below come from the May guide.

## Key Details

- **Checkout.** The May guide covers dynamic payment method selection and manual Checkout Session configuration with `mobilepay` in `payment_method_types`. It lists an EEA business location and EUR, DKK, SEK or NOK for every line item. Checkout is documented in payment mode only. Hosted and embedded are two presentations within Checkout.
- **Elements.** Create the PaymentIntent on the server and confirm it with the Payment Element on the client using `stripe.confirmPayment` and a `return_url`. The guide describes Dashboard-managed and manually listed payment methods, and explicitly calls for enabling MobilePay in the Dashboard when using the Dashboard-managed path. The automatic-payment-method example uses USD as a sample currency. That sample establishes no MobilePay USD eligibility. Limit client secret exposure to the customer and use the PaymentIntent status to decide what to show on return.
- **Direct API.** The May instructions list EUR, DKK, SEK and NOK. The example creates the PaymentIntent on the server with `mobilepay` in `payment_method_types` and `payment_method_data.type`. Confirm by PaymentIntent ID. The example moves from `requires_confirmation` to `requires_action`, at which point `next_action.redirect_to_url.url` is the customer-action destination.
- **Mobile SDKs.** The May iOS, Android and React Native paths call for enabling MobilePay in the Dashboard and show server-created PaymentIntents with client-side SDK confirmation. iOS uses `STPPaymentHandler.confirmPayment()` with `STPPaymentMethodMobilePayParams` and a custom return URL scheme forwarded to the SDK. Android uses `PaymentLauncher.confirm()` with `ConfirmPaymentIntentParams` and the MobilePay-specific `PaymentMethodCreateParams.createMobilePay()`. React Native shows client `confirmPayment` with `paymentMethodType: "MobilePay"`, a webview for authorization, and custom return URL configuration scoped to iOS. The iOS 13+ compatibility wording and Android 23.7.0 example reflect the May snapshot.
- **Customer authentication.** The May failure sections give the customer five minutes to authenticate while the PaymentIntent is in `requires_action`. On timeout the PaymentMethod detaches and the Intent returns to `requires_payment_method`. The May iOS and Android introductions say completing the purchase requires no additional action in the app, while the confirmation and failure sections describe in-app authorization and the five-minute timeout. The May guide distinguishes test-page approval or failure examples from live web redirects and app behavior. It routes post-payment actions through Stripe events such as `payment_intent.succeeded`. For fulfilment, follow the Stripe payment event rather than inferring completion from creation, redirects or an SDK callback.
- **Manual capture.** The May Checkout, Elements and Direct API instructions specify capturing the full amount after authorization, when the PaymentIntent enters `requires_capture` and Stripe reports `payment_intent.amount_capturable_updated`. In Checkout the example sets `payment_intent_data.capture_method` to `manual`. The separate 2026-11-07 [MobilePay overview](https://docs.stripe.com/payments/mobilepay) documents manual and partial capture and says a partial capture is final: Stripe releases the uncaptured remainder and a second capture cannot collect it. See [[source-stripe-mobilepay]] for the conflicting dated guidance and separate partial refunds. The effective change date, individual variant behavior and account eligibility remain unverified.
- **Cancellation, refunds and disputes.** The May guide documents cancelling the associated PaymentIntent before expiry. Refunds and disputes follow Visa and Mastercard network rules.

## Detail locators

- May raw lines 8–228 cover Checkout, including hosted and embedded examples at lines 59–117. Lines 229–832 cover Elements, including return-page status and post-payment handling at lines 611–748. Lines 833–1083 cover Direct API, including confirmation, customer redirect and test outcomes at lines 958–1025.
- May raw lines 1084–1380 cover iOS, lines 1381–1604 Android, and lines 1605–1888 React Native. The React Native iOS return configuration and example payment-method spelling are at lines 1750–1832.

## Related

- [[stripe-wallets]] — MobilePay and other Stripe wallets.
- [[stripe]] — Stripe company and source routes.

## Raw Sources

- [[raw/stripe-mobilepay-accept-payment-2025|MobilePay acceptance guide captured 2026-05-07]] — verbatim webpage content (1,888 lines); fixed `*Prices*` ×1, `*webhook*` ×4, `*client secret*` ×4, `*confirm*` ×3, `*PaymentMethod*` ×2, `*require*` ×1

## Related raw API references

- [[raw/stripe-payments-mobilepay-accept-a-payment-2026-11-07|MobilePay acceptance variant index]] — 2026-11-07 navigation capture for Checkout, Elements, Direct API, iOS, Android and React Native.

- [[raw/stripe-js-payment-intents-confirm-mobilepay-payment-2026-11-07]] — November 2026 raw reference — Confirm a MobilePay payment.

