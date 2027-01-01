---
title: "Stripe — Credit transfers through the deprecated Sources API"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/sources/credit-transfers"
raw_files:
  - "stripe-payments-sources-credit-transfers-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture of the deprecated Sources guide described customer-initiated bank transfers and required existing ACH Credit Transfer users to migrate to the Payment Methods API. Stripe said it planned to remove support for local payment methods through Sources.

## Key takeaways and detail locators

- The guide directed ACH users to USD Bank Transfer migration documentation. It identified the PaymentIntents and PaymentMethods APIs and the bank transfer payments guide as replacement references (L9–20).
- At checkout, the merchant gave the customer a Stripe-provided virtual account number. The customer initiated the transfer through their bank. Customers could send the wrong amount or take hours or days to initiate payment, and transfer speeds varied by market. Only some methods allowed merchants to control the amount or reuse virtual account numbers (L29–30, L35–38).
- Most methods lacked direct refund support. Stripe contacted the customer to determine how to issue a refund, and the customer might not respond (L31).
- The product table covered only Multibanco (beta) for customers in Portugal. It listed Connect as supported and PaymentIntents, Checkout, Invoicing, Subscriptions, Payment Element, Payment Links and Mobile Payment Element as unsupported (L40–44).

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-sources-credit-transfers-2026-11-07|payments/sources/credit-transfers · 2026-11-07]]
