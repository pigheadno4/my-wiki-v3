---
title: "Stripe Billing Contracts Automatic Collection"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/contracts/automatic-collection"
raw_files:
  - "stripe-billing-contracts-automatic-collection-2026-12-29.md"
  - "stripe-billing-contracts-automatic-collection-2026-11-07.md"
tags: [stripe, billing, contracts, collection, invoices]
---

## December 29, 2026 · Collect contract payments automatically

Stripe attempts payment at invoice finalization when a Billing Contract uses `charge_automatically`. Switching collection methods affects only invoices created after the update, so existing invoices retain their original collection rules.

- Attach a payment method to the customer. The contract’s `billing_settings.default_payment_method` overrides the customer’s `invoice_settings.default_payment_method`. An effective default card requiring a mandate fails validation (lines 15–17).
- Setting `billing_settings.invoice_time_until_due` with `charge_automatically` fails validation. When switching to automatic charges, ensure a default exists. An existing payment term can remain unused. Before switching to `send_invoice`, ensure the customer has a valid email address and configure `invoice_time_until_due` (lines 17 and 124).
- Payment failure does not reverse activation or an immediate update. If service access depends on successful payment, confirm that the required invoices were paid before granting or restoring access. Inspect the invoice before requesting a retry because payment may still be processing. The fixed `unpaid` deadlines remain 15 days after finalization for unresolved automatic payments and 30 days after the due date for outstanding sent invoices. Cycle drafts created while `unpaid` keep `auto_advance=false` after recovery (lines 54–60, 64, 73–76, 97, 100 and 104–106).

November 7, 2026 required private preview access and showed `2026-10-28.preview` with the customer and payment default under `billing_settings.billing_profile_details` and the collection method under `billing_settings.collection_settings_details` (lines 13–21 and 24–54). December 29, 2026 describes public preview and shows `2026-12-16.preview` with top-level `customer` and direct `billing_settings` fields for the default, collection method and invoice payment term (lines 11–21 and 24–50). The December guide adds explicit switching instructions and explains how existing invoices and payment terms are treated (lines 108–124). The November guide went directly from unpaid drafts to testing (lines 106–114).

Evidence — [[raw/stripe-billing-contracts-automatic-collection-2026-12-29|Collect contract payments automatically, December 29]] · December 29, 2026, Before you begin and Create and activate the contract, lines 13–56. Update collection settings, lines 108–124. Monitor collection status through Handle recurring invoices while unpaid, lines 58–106, especially lines 64, 97 and 100 for access and retry decisions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-contracts-automatic-collection-2026-12-29|December 29, 2026 · Collect contract payments automatically]]

- [[raw/stripe-billing-contracts-automatic-collection-2026-11-07|Stripe guide captured November 7, 2026]]
