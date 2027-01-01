---
title: "Stripe — Disputed Instant Bank Payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/link/instant-bank-payments/disputed-payments"
raw_files:
  - "stripe-payments-link-instant-bank-payments-disputed-payments-2026-11-07.md"
tags: [stripe, instant-bank-payments]
---

## Overview

The November 7, 2026 US guide explains how merchants respond when a customer disputes a Link Instant Bank Payment through their bank and how the ACH return code guides evidence selection.

## Key takeaways and detail locators

- Stripe debits the merchant’s balance for the payment amount and dispute fee. Merchants respond through the same guided Dashboard process used for card disputes. (L8–9)
- Merchants have 14 days from dispute creation to submit evidence that the customer authorized or agreed to the transaction. (L15)
- Every dispute uses `debit_not_authorized`. The network reason code identifies the underlying ACH return code. (L11)
- For R10, Stripe suggests evidence of authorization or purchase activity, such as authentication records or checkout device details. For R07 or R08, it suggests evidence of agreement to the terms, such as customer correspondence. For R11, it suggests showing both the agreed terms and how the debit matched them. These examples are illustrative, and merchants can include other relevant documentation. (L17–23)

## Related

- [[stripe]]
- [[stripe-instant-bank-payments]]

## Raw Sources

- [[raw/stripe-payments-link-instant-bank-payments-disputed-payments-2026-11-07|payments/link/instant-bank-payments/disputed-payments · 2026-11-07]]
