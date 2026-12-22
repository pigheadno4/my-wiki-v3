---
title: "Stripe — [Deprecated] Masterpass guide"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/masterpass"
raw_files:
  - "stripe-masterpass-2026-11-07.md"
tags: [stripe, wallets]
---

## Overview

The November 7, 2026 guide documents the deprecated Masterpass web checkout flow. Mastercard deprecated Masterpass in favor of Secure Remote Commerce. Stripe says it does not support new Masterpass integrations and existing integrations must migrate to Secure Remote Commerce as soon as possible. The historical flow uses a redirect from Masterpass to confirm a PaymentIntent created at the start of checkout.

## Key takeaways and detail locators

- **Implementation requirements and terms** (L17–19). The guide directs implementers to consult Mastercard’s implementation requirements first. Using Masterpass through Stripe constitutes agreement to the Masterpass Operating Rules. Masterpass stores customers’ payment and shipping information.
- **Web setup** (Integrating the Masterpass button). The merchant generates a Masterpass Checkout ID in the Stripe Dashboard, configures sandbox and production callback URLs, and loads the appropriate environment’s `merchant.js` script.
- **Button parameters** (Integrating the Masterpass button, L65–70). The button’s click handler calls `masterpass.checkout` with the project `checkoutId`, `allowedCardTypes`, decimal `amount`, `currency` and a merchant-generated `cartId` unique to the purchase. An optional `callbackUrl` overrides the default set during activation.
- **Customer redirect** (Completing the payment). The customer selects an existing payment method or enters a new one on the Masterpass website. On completion, Masterpass redirects the customer to the applicable callback URL and appends `oauth_verifier` as a query parameter.
- **Server-side confirmation** (Completing the payment, L77–105). The Node.js Express callback example confirms the PaymentIntent created at checkout start. It sets `payment_method_data.type` to `card` and passes `oauth_verifier` as `payment_method_data.card.masterpass.transaction_id`. The guide says to reuse the checkout `cartId` as `cart_id` “when creating the source.” The example supplies that value under `payment_method_data.card.masterpass` during confirmation and shows no separate source-creation call. Its success message does not verify the returned PaymentIntent’s status.
- **Environments and testing** (L105 and Testing Masterpass). The guide specifies Masterpass production for Stripe live mode and the Masterpass sandbox for testing. During sandbox checkout, the tester creates a new Masterpass account, configures a Mastercard test card and selects it for payment. The guide describes the return and charge as conditional on the test working correctly.

## Related

- [[stripe]]
- [[stripe-wallets]]

## Raw Sources

- [[raw/stripe-masterpass-2026-11-07|masterpass · 2026-11-07]]
