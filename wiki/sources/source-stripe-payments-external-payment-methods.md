---
title: "Stripe — External payment methods in the Payment Element (deprecated)"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/external-payment-methods"
raw_files:
  - "stripe-payments-external-payment-methods-2026-11-07.md"
tags: [stripe, custom-payment-methods]
---

## Overview

The November 7, 2026 web integration guide documents the deprecated external payment methods feature through a Divido checkout example. The Payment Element displays the method and the customer completes payment outside Stripe. Stripe recommends [Add custom payment methods](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md) as the successor. The deprecation notice does not announce withdrawal of all external methods or provide a migration procedure (L5–23).

## Key takeaways and detail locators

- The guide requires a Stripe account, a completed Payment Element integration and a working direct integration with each provider in the intended region. Only listed external methods are permitted, using the corresponding type from the regional table (L25–29, L159, L166–223).
- The HTML/JavaScript example sets `externalPaymentMethodTypes` to `['external_divido']` when initializing Elements. After mounting the Payment Element, a `change` listener tracks the selection so checkout can redirect on submission or display the provider’s button in place of **Pay now**. Testing covers the redirect and subsequent confirmation or failure handling (L31–95, L131–139).
- Stripe’s smart ordering excludes external methods. `paymentMethodOrder` can position them, but they cannot be the default selection and appear no earlier than the second slot. Stripe-supported methods that follow remain intelligently ranked (L118–129).
- The Dashboard shows `incomplete` for PaymentIntents associated with externally processed transactions because Stripe cannot determine their outcome. If payment details are collected before creating an Intent, those external transactions produce no `incomplete` Dashboard entries (L141–145).
- The merchant must maintain the direct integration and provider agreement, comply with its terms, secure rights to provider marks and ensure correct redirects. The merchant or provider completes the purchase flow, including confirmation and reconciliation. Stripe disclaims responsibility for processing, refunds, disputes, settlements and funds flows (L147–160).
- The merchant must immediately remove the affected method if the provider agreement ends or Stripe withdraws availability. Stripe may withdraw a method at any time and says it will notify merchants using it. They must remove it from their code immediately. A withdrawn method left in the code will no longer render (L158–164).

## Related

- [[stripe]]
- [[stripe-custom-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-external-payment-methods-2026-11-07|payments/external-payment-methods · 2026-11-07]]
