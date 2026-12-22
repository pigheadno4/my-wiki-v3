---
title: "Save Payment Details During an In-App Payment"
type: source
date_ingested: 2026-04-22
date_updated: 2026-11-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/save-during-payment"
raw_files:
  - "stripe-inapp-save-during-payment-2025.md"
tags: [stripe, mobile, ios, android, react-native, save-payment-method, setup-future-usage, off-session, customer-session, mobile-payment-element]
---

## Summary

The 2026-04-22 [[stripe|Stripe]] guide covers saving payment details during an initial in-app purchase using a server-created PaymentIntent across iOS, Android, and React Native. It labels those archived variants `mobile-ui=payment-element` and shows PaymentSheet examples. Card-present saving through Terminal uses its own flow. See [[source-stripe-inapp-set-up-future-payments]] for mobile SetupIntent collection without an initial charge.

The 2026-11-07 canonical capture states the same purpose and is a variant index linking to iOS, Android, and React Native with `mobile-ui=payment-sheet`. The linked bodies are absent from that capture. The route-label change leaves product migration and current SDK or API compatibility unverified.

## Key Mobile Limitation

The April guide limits mobile Payment Element `setup_future_usage` to **cards and US bank accounts**. This is the limit for that save setting on the initial PaymentIntent. Delayed-method acceptance and collection with a SetupIntent have separate eligibility.

## Server Endpoint Pattern

The April guide retrieves or creates the identity server-side. Its examples use `customer_account` for an Accounts v2 Account with the customer configuration or `customer` for a Customers v1 Customer. The method is attached to that customer identity for future use. The separate CustomerSession gives the SDK temporary, scoped access. The examples configure the `mobile_payment_element` component with save, redisplay, and removal features. The server creates the PaymentIntent with amount, currency, the matching identity, and `setup_future_usage`, then returns the two client secrets, the identity ID, and the publishable key. The guide describes Accounts v2 as generally available to Connect users and in public preview for other Stripe users at capture time. Preview participants need a preview API version.

Illustrative Customers v1 excerpt from the April pattern, with an existing identity:

```js
const customerSession = await stripe.customerSessions.create({
  customer: customer.id,
  components: {
    mobile_payment_element: {
      enabled: true,
      features: {
        payment_method_save: 'enabled',
        payment_method_redisplay: 'enabled',
        payment_method_remove: 'enabled',
      },
    },
  },
});

const paymentIntent = await stripe.paymentIntents.create({
  amount: 1099,
  currency: 'eur',
  customer: customer.id,
  setup_future_usage: 'off_session',
  automatic_payment_methods: { enabled: true },
});
```

## Merchant Consent and Redisplay

The April guide assigns compliance for the intended future use to the merchant. Before saving or charging, state that use in the terms, obtain explicit consent for it, and keep the customer's written agreement. Use the saved method only for the agreed purpose. For later customer-facing display, the guide uses `allow_redisplay` to distinguish attached methods that may be presented for future purchases. Display still calls for consent for that specific use.

## iOS Client Setup

The April UIKit and SwiftUI examples show the `CustomerSessionBetaAccess` import and use a CustomerSession client secret in the PaymentSheet customer configuration. UIKit presents the sheet directly, while SwiftUI uses `PaymentSheet.PaymentButton` with `onCompletion`. When authentication takes the user out of the app, the dated native iOS guide configures a custom scheme, forwards the callback to the SDK, and sets `PaymentSheet.Configuration.returnURL`. This callback path supports custom schemes in the archive. The React Native return-URL instructions are explicitly iOS-only and also specify a custom scheme and SDK callback forwarding. The archived return paths do not support Universal Links. The React Native guide says methods that require a return URL are omitted if it is missing.

```swift
@_spi(CustomerSessionBetaAccess) import StripePaymentSheet

var configuration = PaymentSheet.Configuration()
configuration.merchantDisplayName = "Example, Inc."
configuration.customer = .init(id: customerId, customerSessionClientSecret: customerSessionClientSecret)
configuration.allowsDelayedPaymentMethods = true
configuration.returnURL = "your-app://stripe-redirect"

self.paymentSheet = PaymentSheet(paymentIntentClientSecret: paymentIntentClientSecret, configuration: configuration)
```

## Archived Identity and Credential Discrepancies

- **Accounts v2 identity mapping.** The April iOS and Android server examples return `customer_account`. The displayed UIKit and SwiftUI clients read `json["customer"]`. The ordinary Android PaymentSheet examples pass `networkResult.customer` from a backend adapter. The archive leaves the mapping from the Accounts v2 response to those client fields unshown and gives no current SDK compatibility evidence.
- **Android client credentials.** The ordinary PaymentSheet examples call `createWithCustomerSession`. The optional FlowController example passes `ephemeralKeySecret`.
- **React Native client credentials.** Both April server branches return `customerSessionClientSecret`. Both ordinary client branches expect `ephemeralKey` and pass it as `customerEphemeralKeySecret`. The optional custom flow also passes an ephemeral-key secret. These samples give distinct credentials, and the November index provides no reconciliation.

## Off-Session Charging (After Save)

The April guide lists methods associated with the same Accounts v2 Account or Customers v1 Customer, using cards as the listing example. To attempt a later server-side charge while the customer is away, it creates a new PaymentIntent with that identity, the saved PaymentMethod ID, amount, and currency. It sets `off_session: true` and `confirm: true`; the examples also show a `return_url`. If authentication is requested and the conditions for an exemption are unmet, the attempt can error.

## `allowsDelayedPaymentMethods`

The April guide enables delayed-notification methods, such as US bank accounts, when the business can handle delayed outcomes. Method selection, client Sheet completion, and the server's payment outcome are separate stages. A completed Sheet can support an order acknowledgement while payment remains pending.

Use the server-side PaymentIntent events to determine payment status. `payment_intent.processing` indicates pending, followed later by either `payment_intent.succeeded` or `payment_intent.payment_failed`. The guide ties normal fulfillment to success and suggests offering another payment attempt after failure. Its event table gives optional early fulfillment for digital goods during processing, which leaves payment pending. A client completion or return URL alone cannot establish payment success or settlement.

## Detail Locators

- 2026-04-22 raw lines 22–33 and 634–648 cover consent, redisplay, and the Accounts v2 preview.
- 2026-04-22 raw lines 109–231, 330–552, and 553–632 cover the endpoint, iOS client examples, return URL, and events.
- 2026-04-22 raw lines 1198–1203, 1368–1521, and 1846–1924 cover Android identity fields, ordinary PaymentSheet, and optional FlowController.
- 2026-04-22 raw lines 2070–2152, 2248–2355, 2414–2482, and 2884–2918 cover React Native credentials, iOS return handling, and the optional custom flow. The server events are at lines 2486–2498.
- 2026-04-22 raw lines 640–724 cover the later off-session attempt for both identity models.

## Related Pages

- [[stripe-saved-payment-methods]] — saved PM concept page
- [[stripe-inapp-payments]] — in-app payments concept page
- [[source-stripe-inapp-finalize-payments-server]] — full server confirmation guide

## Raw Sources

- [[raw/stripe-inapp-save-during-payment-2025|2026-04-22 detailed mobile save-during-payment guide for iOS, Android, and React Native]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal. A collected URL can itself be a selector. Collection status alone does not establish that implementation instructions were captured.

- [[raw/stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-11-07|payments/mobile/save-during-payment?platform=android&mobile-ui=payment-sheet · 2026-11-07]] — Saving payment details during an in-app payment with Payment Sheet for iOS, Android and React Native
  - iOS `?platform=ios&mobile-ui=payment-sheet` (collected separately)
  - Android `?platform=android&mobile-ui=payment-sheet` (collected separately)
  - React Native `?platform=react-native&mobile-ui=payment-sheet` (collected separately)

- [[raw/stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-11-07|payments/mobile/save-during-payment?platform=ios&mobile-ui=payment-sheet · 2026-11-07]] — Payment Sheet guides for saving payment details during an in-app payment on iOS, Android and React Native
  - iOS `?platform=ios&mobile-ui=payment-sheet` (collected separately)
  - Android `?platform=android&mobile-ui=payment-sheet` (collected separately)
  - React Native `?platform=react-native&mobile-ui=payment-sheet` (collected separately)

- [[raw/stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-11-07|payments/mobile/save-during-payment?platform=react-native&mobile-ui=payment-sheet · 2026-11-07]] — Saving payment details during an in-app payment with Payment Sheet for iOS, Android, and React Native
  - iOS `?platform=ios&mobile-ui=payment-sheet` (collected separately)
  - Android `?platform=android&mobile-ui=payment-sheet` (collected separately)
  - React Native `?platform=react-native&mobile-ui=payment-sheet` (collected separately)

- [[raw/stripe-payments-mobile-save-during-payment-2026-11-07|2026-11-07 platform variant index]] — navigation to iOS, Android, and React Native Payment Sheet guides
