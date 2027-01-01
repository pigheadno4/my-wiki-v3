---
title: "Save a Payment Method Without Making a Payment"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/save-and-reuse"
raw_files:
  - "stripe-payments-save-and-reuse-2026-12-29.md"
  - "stripe-payments-save-and-reuse-2026-11-07.md"
  - "stripe-save-and-reuse-elements-2025.md"
tags: [stripe, setup-intents, checkout-sessions, save-payment-method, setup-mode, off-session, apple-pay, link, radar]
---

## December 29, 2026 · Save a customer's payment method without making a payment

The December 29, 2026 web guide shows how to save a customer’s payment method with a `SetupIntent` and the Payment Element without taking an initial payment. A later off-session charge uses a separate `PaymentIntent` and may still require customer authentication.

- Obtain explicit consent for the intended uses, including off-session charging and redisplay for future purchases. Keep written agreement covering authorization, timing, frequency, amount determination and any subscription cancellation policy. Disclose Stripe’s use of Elements interaction data and obtain the necessary rights and consents (lines 19–32 and 1005–1007).
- Enable at least one payment method. Some methods cannot be saved. Create the `SetupIntent` on the server with `customer_account` for a customer-configured Accounts v2 `Account` or `customer` for a Customers v1 `Customer`. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users, who must specify a preview version when participating (lines 56–72 and 79–110).
- Stripe recommends Dashboard selection unless code-based selection is needed. The guide says automatic selection defaults on in the latest API version and illustrates manual requests with `allowed_payment_method_types[]`. The April chapter’s `payment_method_types` examples and its separate Dahlia preview warning concern a different field name (lines 83–135).
- Use HTTPS for live checkout and load Stripe.js directly from `js.stripe.com`. Initialize Elements with the SetupIntent client secret and call `stripe.confirmSetup` with a `return_url`. With `redirect: 'if_required'`, redirect-based methods still redirect. Retrieve the `SetupIntent` on return using `setup_intent_client_secret`. `succeeded` confirms saving, `processing` is pending and `requires_payment_method` calls for another method (lines 194–250, 577–581 and 673–725).
- Radar does not act on these SetupIntents by default. Optional `CustomerSession` features support saving and redisplay. Stripe.js sets `allow_redisplay` according to the customer’s checkbox choice. On a `PaymentIntent` or Checkout Session, `setup_future_usage` can override that save choice. Do not combine it with `payment_method_save_usage` in the same payment transaction (lines 188–190, 429–448 and 532–563).
- For a later off-session charge, create a `PaymentIntent` with the matching customer identity, saved method, amount, currency, `off_session=true` and `confirm=true`. On the documented HTTP 402 failure with `requires_payment_method`, notify the customer to return. For `authentication_required`, use the declined PaymentIntent’s client secret with `stripe.confirmPayment`. For other failures, collect replacement details and optionally retry the same PaymentIntent (lines 791–892).
- Wallet display depends on card enablement and the customer’s environment. Enable the wallets and register the domain. India-based Stripe accounts do not support Google Pay. For accounts outside India, users with Indian IP addresses can test Google Pay only in a sandbox. Apple Pay does not display for Indian IP addresses in any mode (lines 994–1003).

On November 7, 2026, the page stated the goal of saving a method to charge later and linked to Checkout Sessions embedded components and Setup Intents Elements variants (lines 5–14). On December 29, 2026, the same URL retained that goal and supplied the Setup Intents web implementation, including ownership and preview qualifications, manual `allowed_payment_method_types[]` request examples, setup verification, later charge recovery and regional wallet rules (lines 5–17, 56–135, 673–725, 791–892 and 994–1003). The November selector provides no earlier implementation contract. The comparison establishes expanded documentation, without dating a service rollout, a parameter migration or withdrawal of the Checkout Sessions route.

Evidence — [[raw/stripe-payments-save-and-reuse-2026-12-29|Save a customer's payment method without making a payment, December 29]] · December 29, 2026 lines 9–34, 56–135, 188–250, 429–448, 532–581, 673–725, 791–892, 894–953 and 994–1007.

Related — [[stripe]] · [[stripe-setup-intents]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The 2026-04-21 [[stripe]] guide describes two web paths to save payment details without an initial charge. Use a Checkout Session in setup mode or use a SetupIntent with the Payment Element. An off-session charge requires a later PaymentIntent with its own outcome. The 2026-11-07 capture links the Checkout Sessions embedded-components and Setup Intents Elements variants. The implementation details below come from the April guide.

## Consent and customer identity

- **Permission.** Collect explicit opt-in for the specific future use, including separate scope for charging while the customer is offline and displaying the method for future purchases. For offline charges the April guide says to keep written agreement covering permission, expected timing and frequency, amount determination and the cancellation policy for subscriptions. Card-present Terminal uses a separate process (lines 16–34, 247–264 and 1065–1069).
- **Identity.** Use `customer_account` for the Accounts v2 customer-configured Account and `customer` for the Customers v1 Customer in the applicable requests. The April guide describes Accounts v2 as generally available for Connect users and in public preview for other Stripe users, with a preview API version required for preview participants (lines 51–61 and 287–297).

## Checkout Sessions Path

- **Set up and attach.** The April example creates a Session with `mode: 'setup'` and `ui_mode: 'elements'`. After successful completion, handle `checkout.session.completed`, retrieve the linked `Session.setup_intent`, and read its `payment_method`. Stripe attaches the method automatically if an existing customer identity was supplied at Session creation. Otherwise, attach it to the appropriate customer-configured Account or Customer (lines 83–139).
- **Charge and recover.** Create and confirm a separate PaymentIntent with the saved PaymentMethod ID, matching customer identity and `off_session: true`. On the documented HTTP 402 and `requires_payment_method` path, bring the buyer back to a new Checkout Session in `mode: 'payment'` under the same identity so they can pay with a replacement method (lines 141–237).

## Setup Intents Path

- **Set up.** Enable at least one payment method. Create the SetupIntent on the server for the applicable customer identity and initialize the Payment Element with that Intent's client secret. The client calls `stripe.confirmSetup` with a return URL. With `redirect: 'if_required'`, redirect-based payment methods still redirect (lines 281–386, 501–518 and 848–853).
- **Verify and save.** Retrieve the SetupIntent using `setup_intent_client_secret` on the return page and distinguish `succeeded`, `processing` and `requires_payment_method`. Successful confirmation saves the method to the supplied Account or Customer. Browser return alone does not establish successful setup or payment (lines 946–1054).
- **Charge and recover.** Create and confirm a later off-session PaymentIntent with the saved PaymentMethod and matching customer identity. The guide describes HTTP 402 with `requires_payment_method`. For `authentication_required`, bring the customer back to authenticate that PaymentIntent with its own client secret and `stripe.confirmPayment`. For other failures, the existing PaymentIntent can be retried with replacement details (lines 1065–1190).
- **Dated API change.** The April manual method-list examples use writable `payment_method_types`. The separately captured `2026-08-26.preview` changelog removes writes on SetupIntent create and update and PaymentIntent create, update and confirm. Requests passing it on those endpoints return HTTP 400 with `payment_method_types_no_longer_supported`. The computed response property remains read-only. See the REST passage at lines 7–34 of [[raw/stripe-changelog-dahlia-2026-08-26-removes-payment-method-types-parameter-from-payment-intents-setup-intents-2026-11-07|Dahlia preview changelog, captured 2026-11-07]].

- [[source-stripe-api-setup-intents-object]] — SetupIntent object ownership and lifecycle reference alongside the Elements workflow.

## Optional Elements features in the April Setup Intents variant

- **Radar.** Radar does not act on SetupIntents without an initial payment by default in this guide. The Dashboard setting is **Use Radar on payment methods saved for future use** (lines 454–456).
- **Apple Pay and Google Pay.** The HTML and React examples configure Apple Pay merchant tokens for a deferred payment with `applePay.deferredPaymentRequest`. Wallet display also depends on card enablement and the customer's environment, wallet settings and domain registration. The April guide names an India support and tester-IP restriction (lines 526–545, 620–654 and 1292–1301).
- **Link.** Optionally supply the customer's email using `defaultValues.billingDetails.email` or let the customer enter it in the Payment Element (lines 666–696).
- **Stored methods.** A server-created CustomerSession with the `payment_element` component can enable saving and redisplay. Use its dedicated client secret alongside the SetupIntent secret. Stripe.js sets `allow_redisplay` based on the buyer's save choice in this flow. Attachment and permission to redisplay are distinct (lines 700–719, 802–834 and 1067–1069).

The April Checkout variant describes the setup and payment routes above. Its coverage does not establish Checkout-wide wallet, Radar or saved-method UI exclusions or automatic Link prefill.

## Related Pages

- [[stripe-saved-payment-methods]] — concept and related flows
- [[source-stripe-checkout-save-and-reuse]] — earlier Checkout setup mode source (hosted and embedded)
- [[source-stripe-save-during-payment-elements]] — save with an initial payment

## Raw Sources

- [[raw/stripe-payments-save-and-reuse-2026-12-29|December 29, 2026 · Save a customer's payment method without making a payment]]

- [[raw/stripe-payments-save-and-reuse-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-save-and-reuse-elements-2025|Save without payment, captured 2026-04-21]] — full 1,312-line guide for both API routes.

## Related raw API references

- [[raw/stripe-payments-save-and-reuse-2026-11-07|Save without payment variant selector, captured 2026-11-07]] — navigation for Checkout Sessions and Setup Intents.
