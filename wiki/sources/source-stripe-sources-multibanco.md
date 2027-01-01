---
title: "Stripe — Multibanco payments with Sources (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/multibanco"
raw_files:
  - "stripe-sources-multibanco-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented the deprecated Sources and Charges workflow for Stripe users in Europe and the United States accepting EUR payments from customers in Portugal. Customers pushed funds asynchronously to a single-use receiver before the integration requested a charge with synchronous confirmation. Stripe directed existing integrations to migrate to the Payment Methods API.

## Key takeaways and detail locators

- Stripe planned to remove Sources support for local payment methods. The guide pointed to [migration to Payment Intents and Payment Methods](https://docs.stripe.com/payments/payment-methods/transitioning.md) and [Multibanco payments](https://docs.stripe.com/payments/multibanco.md) as superseding documentation. The legacy integration required Dashboard activation and compliance with the Multibanco Terms of Service (L9–22).
- The integration could create a Source client-side with Stripe.js and a publishable key or server-side through the Source creation endpoint. The guide specified `multibanco`, a positive integer amount in the smallest currency unit, `eur`, a return URL and the customer's email address (L28–40).
- A `pending` Source could not be charged. Customers used the entity and reference numbers to transfer funds through a computer, phone or ATM. The optional hosted page returned customers whether or not they had sent funds. The return URL's `client_secret` helped confirm the returning customer's identity. Source IDs were not secret (L109–125).
- Funding could take minutes to seven days. The guide required webhooks to track Source and Charge status. Once funds arrived, the `source.chargeable` handler could submit the Source ID to `/v1/charges`. The Source could not be reused for recurring or additional payments (L26, L144–174).
- The charge returned an immediate success or failure confirmation and normally succeeded unless an unexpected error occurred. Stripe recommended using `charge.succeeded` to confirm the order to the customer. The guide described no dispute process that could result in a chargeback withdrawing funds from the Stripe account (L26, L176–190).
- An unfunded `pending` Source expired after seven days. A funded Source had to be charged within six hours of becoming `chargeable`. Otherwise Stripe canceled it, sent `source.canceled` and automatically refunded the payment without moving money into the business's account. The guide instructed the business to cancel the order and notify the customer. Stripe also automatically initiated refunds for funds sent to canceled or expired Sources (L194, L204–208).
- The legacy guide limited refund submissions through the Dashboard or API to 180 days from the original charge. Stripe emailed the customer for account information and issued an IBAN credit transfer. Businesses interested in collecting the required IBAN, account holder name and full address themselves were directed to contact Stripe (L196–202).

> [!warning] Contradiction
> The legacy Sources guide specified 180 days from the original charge for refund submissions (L198). The separate Multibanco guide recorded 365 days in May and 456 days in November. The evidence does not establish which window applied to an individual charge.

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-multibanco-2026-11-07|sources/multibanco · 2026-11-07]]
