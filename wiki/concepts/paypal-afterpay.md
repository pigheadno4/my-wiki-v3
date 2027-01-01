---
title: "Afterpay via PayPal"
type: concept
category: technology
tags: [paypal, apm, afterpay, bnpl, checkout]
---

## Afterpay via PayPal

In PayPal’s January 1, 2027 limited-release guides, Afterpay (ClearPay in the UK) is a push payment. PayPal captures on approval. The verified capture webhook determines whether to fulfill, even if the buyer closes checkout. See [[paypal-apm|PayPal alternative payment methods]] and [[paypal]].

## Eligibility and lifecycle

The guide lists GB and US sellers and payers and GBP and USD transactions. Onboard the seller in advance. Each order needs payer approval and cannot be vaulted. PayPal supports full, partial and multiple refunds within 120 days of capture. [[source-paypal-portal-afterpay|Afterpay overview]]

## Integration and verification

Set `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Require an invoice ID in each purchase unit. Verify the signature, match `resource.supplementary_data.related_ids.order_id` and fulfill once on `PAYMENT.CAPTURE.COMPLETED`. Withhold fulfillment on `PAYMENT.CAPTURE.DECLINED`. [[source-paypal-portal-afterpay-orders-api|Orders v2 integration]]

Load `afterpay-payments` and check eligibility before rendering. The hosted field collects only the full name. Supply email, billing address and invoice ID on the server. Read the order in `onApprove`. Calling capture there risks `422 ORDER_COMPLETION_IN_PROGRESS`. [[source-paypal-portal-afterpay-js-sdk|JavaScript SDK v6]]

## Sources

- [[source-paypal-portal-afterpay]] — Afterpay covers UK and US installment payments, automatic capture and a 120-day refund window.
- [[source-paypal-portal-afterpay-orders-api]] — Afterpay Orders v2 requires an invoice ID, automatic capture settings and verified, deduplicated webhooks.
- [[source-paypal-portal-afterpay-js-sdk]] — Afterpay SDK v6 hosts the name field, opens a popup and leaves capture to PayPal.
