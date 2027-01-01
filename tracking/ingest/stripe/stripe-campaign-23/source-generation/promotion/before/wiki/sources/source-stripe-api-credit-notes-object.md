---
title: "Stripe — Credit Note object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/object"
raw_files:
  - "stripe-api-credit-notes-object-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, refunds, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes the `credit_note` resource, its invoice/customer references, credited line items and financial allocations. `status` is `issued` or `void`, with a nullable `voided_at` timestamp (raw lines 67–94, 105–112, 159–166, 190–191).

## Allocation and type

- `pre_payment_amount` records the reduction to the invoice's `amount_remaining` and `amount_due`. `post_payment_amount` records amounts refunded, credited to the customer's balance, or credited outside Stripe. Separate fields identify the related customer balance transaction, refunds and out-of-band amount (raw lines 93–94, 123–136, 153–154).
- The `type` prose describes `pre_payment` as issued while the invoice was open and `post_payment` as issued while it was paid. The same capture's enum additionally lists `mixed` without defining its meaning there. Use the amount fields to inspect allocation and the separate Create API for allocation rules (raw lines 129–133, 183–188).

## Detail locators

- Raw lines 75–100 and 168–181 describe monetary, tax and discount fields, with `subtotal_excluding_tax` excluding all tax and invoice-level discounts, and `total_excluding_tax` including discounts.
- Raw lines 102–127 describe the printable issue date, customer-facing memo, note number and PDF link. The test-mode example at lines 9–65 shows an issued `pre_payment` note and an embedded line-list envelope.

## Related

- [[stripe-subscriptions-invoices]] — invoice lifecycle context
- [[source-stripe-api-credit-notes-create]] — create request and allocation contract
- [[source-stripe-api-credit-notes-lines]] — retrieve the note's line collection
- [[source-stripe-billing-taxes-collect]] — tax collection guide with credit note examples
- [[source-stripe-customer-balance]] — customer cash and invoice balance context

## Raw Sources

- [[raw/stripe-api-credit-notes-object-2026-11-07|2026-11-07 Credit Note object API reference]]
