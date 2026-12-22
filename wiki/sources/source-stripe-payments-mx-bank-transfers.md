---
title: "Stripe — Mexico bank transfer payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mx-bank-transfers"
raw_files:
  - "stripe-payments-mx-bank-transfers-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 guide described single-use domestic MXN bank transfers for Mexican merchants and Connect platforms serving customers in Mexico. It identified Citi as the payment processor and a member of the SPEI network, and covered confirmation timing, customer balance reconciliation, refunds and domestic Connect charges.

## Key takeaways and detail locators

- The guide listed Mexican business and customer locations, local currency settlement, a minimum payment of 10.00 MXN and no cross-border support. It described instant provisional access and settlement in up to three business days. (L10–14, L26–44)
- Citi processed Mexico bank transfers and was a member of the SPEI network. The timing panel listed confirmation in up to one business day. Citi expected to confirm most business-day payments within 30 minutes and generally confirmed non-business-day payments on the next business day. Some payments could take several days or face maintenance delays. (L13, L18, L22–24)
- Customers sent funds using the supplied bank details and reference. Stripe automatically reconciled transfers. Customers could send additional transfers to cover shortfalls. Excess funds remained in customer balance for another payment or a refund. (L20, L127–143)
- The guide excluded manual and partial capture, multiple captures, over-capture and both full and partial disputes. It listed Checkout Sessions and PaymentIntents as supported, excluding `setup_future_usage` and SetupIntents. Checkout required a Customer and supported one-time payments in payment mode. (L52–73, L108–117)
- Billing and subscriptions could use funds customers had already transferred into their balance. Stripe did not automatically debit their bank accounts. A footnote limited collection to `send_invoice` without identifying which product rows it qualified. (L99–121)
- Businesses could submit full or partial refunds through the Dashboard or Refunds API within 180 days of the original payment, subject to their return policy. Refunds were asynchronous, took up to five business days and could not be canceled. Citi returned funds directly to the original bank account without reversing the payment. (L65–82)
- Businesses could track the Refund `status` in the Dashboard or API and receive `refund.updated` or `refund.failed` events. On failure, Stripe returned the amount to the business’s Stripe balance and the business had to arrange another way to refund the customer. (L84–86)
- Connect supported domestic charge types. Stripe rejected `on_behalf_of` by default, but platforms could contact Stripe to request gated access. (L123–125)
- The statement descriptor used the account’s displayable business name and could not be customized. Transfer instructions named the connected account for direct charges and the platform for destination charges or separate charges and transfers. (L145–151)

> [!warning] Contradiction
> The general bank transfers concept describes recurring payments as supported, `on_behalf_of` as unsupported and certain bank-directed refunds as cancelable. The Mexico guide marked recurring payments unsupported while allowing subscriptions to use customer-funded balances, described gated access to `on_behalf_of` and ruled out refund cancellation. (L50, L78, L119–125)

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-mx-bank-transfers-2026-11-07|payments/mx-bank-transfers · 2026-11-07]]
