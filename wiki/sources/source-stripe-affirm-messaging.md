---
title: "Stripe: Display Affirm Messaging (Legacy)"
type: source
date_ingested: 2026-05-06
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/affirm/site-messaging"
raw_files:
  - "stripe-payments-affirm-site-messaging-2026-11-07.md"
  - "stripe-affirm-messaging-2025.md"
tags: [stripe, bnpl, affirm, messaging, legacy, payment-method-messaging]
date_updated: 2026-12-20
---

## November 2026 · payments/affirm/site-messaging

The November 7, 2026 guide confirms the May 6 deprecation warning and minimum amount for the legacy `affirmMessage` web Element. It describes installment calculations, the Affirm information modal and integration through HTML and JavaScript or React. Stripe said the feature was unavailable in the latest Stripe.js at capture time and recommended the Payment Method Messaging Element for relevant buy now, pay later options.

- **Purpose and placement** (`[Deprecated] Display Affirm messaging`). The legacy Element calculated and displayed installment amounts and displayed the Affirm information modal. Stripe suggested placing it on product, cart and payment pages.
- **Minimum amount** (`Include the Element`). The guide states an Affirm minimum transaction amount of 50 USD or 50 CAD. The legacy promotional message does not render when `amount` is below the corresponding minimum.
- **Web integration** (`HTML + JS` and `React`). Both examples initialize Stripe.js with a publishable key and pass `amount` and `currency`, using `5000` for 50 USD. The JavaScript example creates `affirmMessage` with `elements.create` and mounts it in a placeholder. The React example uses React Stripe.js and the Stripe.js loader to render `AffirmMessageElement` inside `Elements`.
- **Appearance** (`Customize the message`, `Logo color` and `Style with CSS`). The guide identifies `logoColor`, `fontColor`, `fontSize` and `textAlign` as customization options.

> [!warning] Contradiction · **Correction to the May 6, 2026 replacement description**
> The earlier statement that the replacement covers all BNPL methods dynamically is too broad. Under `Deprecated`, Stripe recommends the Payment Method Messaging Element to show options relevant to the customer's purchase. The 50 USD or 50 CAD messaging threshold belongs to the legacy Affirm guide and should not be applied to the replacement.

See [[stripe-payment-method-messaging-element]].

## Summary

**Legacy** guide for the `affirmMessage` Element — no longer available in the latest Stripe.js. Stripe recommends the Payment Method Messaging Element instead. Includes the legacy API, minimum amount note, and CSS customization options.

## Key Details

> [!warning] **Deprecated** — `affirmMessage` Element is no longer available in the latest Stripe.js. Use the [Payment Method Messaging Element](https://docs.stripe.com/elements/payment-method-messaging.md) instead.

**Legacy API**: `elements.create('affirmMessage', { amount: 5000, currency: 'USD' })` → mount to DOM element. Minimum $50 USD/CAD — no render below threshold.

**Customization**: `logoColor`, `fontColor`, `fontSize`, `textAlign`.

**Recommended replacement**: Payment Method Messaging Element — covers all BNPL methods dynamically.

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-affirm-site-messaging-2026-11-07|payments/affirm/site-messaging · 2026-11-07]]

- [[stripe-affirm-messaging-2025]] — verbatim webpage content (94 lines); fixed `_Legacy_` → `*Legacy*`
