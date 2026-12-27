---
title: "Stripe — Visa Checkout deprecation and historical web integration"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/visa-checkout"
raw_files:
  - "stripe-visa-checkout-2026-11-07.md"
tags: [stripe, wallets]
---

## Overview

The November 7, 2026 web guide reported that Visa had terminated support for Visa Checkout. Stripe did not support new integrations and required existing integrations to migrate to Secure Remote Commerce as soon as possible. The deprecated guide documented the historical wallet and PaymentIntent confirmation flow.

## Key takeaways and detail locators

- The Secure Remote Commerce program guide superseded this page. The capture linked to that guide without documenting migration steps or establishing current availability (L9–L15).
- Historically, Visa Checkout stored customers’ payment and shipping information. The merchant generated separate Visa Checkout API keys in the Stripe Dashboard for sandbox testing and live production. Each environment used its own SDK script and button image (L17–L50).
- The browser SDK invoked `onVisaCheckoutReady` after loading. Initialization through `V.init` required a decimal `subtotal` and a `currencyCode` in `paymentRequest`. The guide listed American Express, Mastercard, Visa and Discover as default card brands and enabled all shipping and billing countries by default (L53–L79).
- Customers selected or entered a payment method in the Visa Checkout lightbox. The browser’s `payment.success` event indicated wallet completion. Stripe payment confirmation was a separate step. The example used the server-provided client secret and passed `payment.callid` as `payment_method.card.visa_checkout.callid` to `stripe.confirmCardPayment` for the PaymentIntent created at the start of checkout (L83–L104).
- Sandbox testing called for a new Visa Checkout user account created during checkout, the documented test card, a random three-digit CVC and a future expiration date. The guide described a return to the application and charge creation conditional on the test working correctly (L107–L109).

## Related

- [[stripe]]
- [[stripe-wallets]]

## Raw Sources

- [[raw/stripe-visa-checkout-2026-11-07|visa-checkout · 2026-11-07]]
