---
title: "Stripe Payment Method Messaging Element"
type: concept
category: technology
tags: [stripe, elements, bnpl, buy-now-pay-later, payment-method-messaging, klarna, affirm, afterpay, clearpay]
---

## Definition

The Payment Method Messaging Element is a Stripe UI component that displays promotional buy now, pay later (BNPL) messaging on product, cart, and payment pages. It automatically determines which BNPL plans a customer is eligible for based on amount, currency, and location — and renders nothing if no eligible plans are available.

## Key Distinction

The captured web example creates this Element with `stripe.elements()` and no `clientSecret`, and places it on product, cart, and payment pages. Its initialization and provider list apply to the captured Web Elements route. See [[source-stripe-payment-method-messaging-element]] for that example. The separate native routes use their own dated SDK and preview setup. See [[source-stripe-inapp-payment-method-messaging-element]] and [[source-stripe-inapp-display-bnpl-messaging]]. The examples do not establish a universal PaymentIntent rule or financing approval, confirmation, capture, or settlement.

```js
const elements = stripe.elements(); // no clientSecret needed
elements.create('paymentMethodMessaging', { amount: 9900, currency: 'USD', countryCode: 'US' })
        .mount('#payment-method-messaging-element');
```

## Supported BNPL Providers

| Provider | Notes |
| --- | --- |
| Affirm | Listed as a supported plan provider; availability depends on customer eligibility. |
| Afterpay / Clearpay | Listed as a supported plan provider; availability depends on customer eligibility. |
| Klarna | Listed for one-time payments only; availability depends on customer eligibility. |

Nothing renders if only "pay now" options are eligible for the given amount/currency/country.

## Dynamic vs Manual Payment Methods

- **When using Dynamic payment methods**: the Element pulls payment method preferences from the Stripe Dashboard and shows eligible plans.
- **Manual selection**: `paymentMethodTypes: ['klarna', 'afterpay_clearpay', 'affirm']` is an alternative; customer eligibility still filters displayed plans.
- **Display order**: the Element uses dynamic ordering by default; `paymentMethodOrder` sets a preferred order. See [[source-stripe-payment-method-messaging-element]].

## Info Modal

Clicking the built-in ⓘ icon opens a modal showing:
- Step-by-step overview of how BNPL works
- Summary of terms per available plan
- Link to full terms per plan

![BNPL info modal](../raw/assets/stripe-payment-method-messaging-element-info-modal.png)

## Options

| Option | Captured role |
| --- | --- |
| `amount` | Shown in both examples in the smallest currency unit; explicit requiredness is not established by these captures. |
| `currency` | Shown in both examples as a currency code; explicit requiredness is not established by these captures. |
| `countryCode` | Marked optional in examples; buyer country affects eligibility. |
| `paymentMethodTypes` | Manual payment method selection; eligibility still applies. |
| `paymentMethodOrder` | Sets a preferred display order in place of default dynamic ordering. |

See [[source-stripe-payment-method-messaging-element]] for the captured examples; the linked option reference was not assessed here.

## Connect

Direct charge Connect platforms must set `stripeAccount` on the Stripe instance before creating the element.

## Appearance

Uses Appearance API. `.PaymentMethodMessaging` CSS rule controls layout (e.g., `textAlign`). Variables control color, font size, font family, and spacing.

## React Native 0.85.1 Per-View Events and Errors

Configuration and state results arrive on each mounted native view instead of the old shared SDK event. React reports its own `loading`, `loaded`, `no_content` or `failed` state; failed results preserve a supplied native message and code and otherwise use a fallback. Android reports invalid configuration or appearance instead of letting parsing throw out of the view. The undeclared iOS `onLoadComplete` export is removed. These are React Native event changes, not changes to web Elements or BNPL eligibility. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.85.0 iOS Prop Update Fix

The iOS bridge cancels an in-flight create task before validating replacement configuration and checks cancellation before and after async creation. Rapid appearance/configuration updates therefore cannot let a superseded task publish its stale result. Invalid replacement input is not shown to clear an already-rendered message. This is an iOS wrapper fix, not a change to web styling, eligibility, or Android events. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.82.0 Android Font Fix

The `@stripe/stripe-react-native@0.82.0` release announces the underscore-name validation fix for PaymentSheet and PaymentMethodMessagingElement. The shared retained validator now allows alphanumeric characters and underscores, then resolves the named resource from `android/app/src/main/res/font`; unknown resources still fail. The Messaging font contract documents that filename, while iOS continues to use a PostScript font name. This is not a change to web Elements CSS, BNPL eligibility or a device-tested guarantee. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## Legal Notes

Merchants are responsible for compliance with applicable laws, rules, and regulations regarding the promotion of BNPL payment options. Stripe also requires disclosure of its data collection practices to customers.

## Key Players

- [[stripe]] — the sole provider of this element

## Sources

> [!warning] Contradiction
> The November 7 Affirm guide qualifies the May description. The replacement displays relevant purchase options, without guaranteeing that every option is shown. See [[source-stripe-affirm-messaging]].


- [[source-stripe-affirm-messaging]] — November 7, 2026 legacy Affirm web messaging guide covering the deprecated Element and its display threshold. Stripe recommends the Payment Method Messaging Element for relevant BNPL options, subject to eligibility.


- [[source-github-stripe-react-native]] - 0.82.0 Android font validation contract/fix announcement; separate from web Elements
- [[source-stripe-payment-method-messaging-element]] — primary reference: initialization, supported plans, info modal, Connect, Appearance API
- [[source-stripe-inapp-payment-method-messaging-element]] — the April 2026 overview describes localized iOS and Android messaging. The November base is an iOS, Android, and React Native index. React Native 0.65.0 announces Public Preview, and the separate retained 0.82.0 component declares Public Preview with its own configuration and messaging states.
- [[source-stripe-inapp-display-bnpl-messaging]] — April 2026 native UIKit, SwiftUI, and Android preview guide. November’s index adds React Native navigation. The guide separately scopes the October React Native 0.82.0 TypeScript keys, which differ from its inline example, and the iOS 26.15.0 CocoaPods release boundary.
