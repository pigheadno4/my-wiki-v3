---
title: "Stripe Billing Contracts Automatic Collection"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/contracts/automatic-collection"
raw_files:
  - "stripe-billing-contracts-automatic-collection-2026-11-07.md"
tags: [stripe, billing, contracts, collection, invoices]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers automatic collection for [[stripe-billing-contracts|Billing Contracts]] in private preview. Set `collection_method=charge_automatically` and attach a payment method to the Customer. The Contract’s `billing_settings.billing_profile_details.default_payment_method` takes precedence over the Customer’s `invoice_settings.default_payment_method`. If the effective default is a card requiring a mandate, validation fails. Setting `billing_settings.bill_settings_details.invoice.time_until_due` with `charge_automatically` is a separate validation error. Stripe attempts payment when the invoice finalizes. The Contract becomes active on activation even if payment is processing or fails. The guide also says payment failure does not roll back an immediate Contract update. The integration controls service provisioning (raw lines 9–21 and 58–64).

## Collection status, priority and deadlines

The Contract’s `collection_status` summarizes its invoices independently of its lifecycle `status`. If invoices qualify for multiple states, the order is `unpaid`, `blocked`, `past_due`, then `current`. A finalization failure can result in `blocked`. Inspect the affected draft invoice's `last_finalization_error`, resolve it and then finalize or delete the invoice (raw lines 62–75).

- **Automatic charge**. A declined, processing or authentication-pending payment can make the Contract `past_due`. It becomes `unpaid` for a payment unresolved 15 days after invoice finalization. Retrying does not restart that clock, and exhausting retries does not advance the deadline. An invoice awaiting a first attempt remains `current`, and a temporary error may also leave it current before the deadline (raw line 77).
- **Sent invoice**. An outstanding invoice can become `past_due` after the due date and `unpaid` 30 days after that date. Payment processing or failure before the due date leaves it current on that invoice's account (raw lines 68 and 78).

The deadlines are fixed. Resolving an invoice by payment, voiding it or marking it uncollectible clears that invoice's past-due or unpaid contribution, and other invoices may still affect status. Confirm invoice payment directly when provisioning depends on it (raw lines 80 and 99–104).

## Recovery and drafts

Contract collection webhooks report changes to the Contract's aggregate status. Invoice payment webhooks report individual attempts. Inspect the invoice before asking a customer to retry because a payment can still be processing. For overdue, declined or authentication-required cases, the guide routes the customer to the hosted invoice page. The merchant implements its access policy and any cancellation separately (raw lines 82–104).

For both methods, an `unpaid` Contract continues to generate draft cycle invoices with `auto_advance=false`, and outstanding invoices remain collectible. After recovery, new cycle invoices advance normally, but drafts created during the unpaid period retain `auto_advance=false`. Review those drafts separately before enabling advancement (raw lines 80 and 106–110).

## Related Pages

- [[stripe-billing-contracts]] — Contract terms, lifecycle and collection.
- [[source-stripe-billing-contracts]] — Contract setup, term changes and invoice listing.
- [[source-stripe-billing-collection-method#Two collection methods]] — General Billing collection methods.

## Raw Sources

- [[raw/stripe-billing-contracts-automatic-collection-2026-11-07|Stripe guide captured November 7, 2026]]
