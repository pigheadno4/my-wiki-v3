---
title: "Stripe — Accept payments with Connect"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-connect-payments]
canonical_url: "https://docs.stripe.com/connect/accept-payments"
raw_files:
  - "stripe-connect-accept-payments-2026-12-29.md"
---

## December 29, 2026 · Accept payments with Connect

Stripe Connect platforms choose a charge type based on who charges the customer and how funds should reach connected accounts. The charge type also affects where to configure payment methods and who handles disputes.

- With direct charges, the connected account charges its own customer. The platform can collect an application fee.
- With indirect charges, the platform creates the charge. A destination charge automatically transfers all or part of the payment to one connected account. Separate charges and transfers let a marketplace split one payment among several sellers.
- Use the charge type and merchant of record to determine where to configure payment methods. With dynamic payment methods, Stripe selects what to offer for each transaction from the available methods.
- If a customer disputes a charge, check the charge type and who is responsible for negative balances to identify which account handles the dispute.

Evidence — [[raw/stripe-connect-accept-payments-2026-12-29|Accept payments with Connect, December 29]] · Lines 9–15 cover charge ownership and transfers. Lines 19–23 cover payment method configuration and dynamic selection. Lines 25–27 cover checkout, payment links, subscriptions and invoices. Lines 29–33 cover fraud screening, dispute responsibility and balances.

## Related

[[stripe]] · [[stripe-connect-payments]]

## Raw Sources

- [[raw/stripe-connect-accept-payments-2026-12-29|December 29, 2026 · Accept payments with Connect]]

