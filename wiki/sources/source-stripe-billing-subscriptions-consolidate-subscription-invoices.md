---
title: "Stripe — Consolidate subscription invoices"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions-invoices]
canonical_url: "https://docs.stripe.com/billing/subscriptions/consolidate-subscription-invoices"
raw_files:
  - "stripe-billing-subscriptions-consolidate-subscription-invoices-2026-12-29.md"
---

## December 29, 2026 · Consolidate subscription invoices

Stripe’s Billing Groups private preview lets approved integrators consolidate renewal charges from multiple subscriptions for one customer on a shared invoice schedule while preserving each subscription’s item periods. Use Billing Intent when multiple new subscriptions must share their initial invoice.

- Obtain private preview approval before making requests. Use sandbox server-side credentials and API version `2026-12-16.preview` on every request. Manage groups and membership through the API. The Dashboard supports viewing them. API v2 writes use JSON and a distinct idempotency key per operation, reused for retries. API v1 uses form encoding.
- Both workflows require flexible billing mode, one customer, one currency and non-metered recurring prices. Connect and Managed Payments are unsupported. Avoid subscription schedules, `pending_if_incomplete` updates and prebilling through `billing_schedules` or target-date billing. Grouped subscriptions cannot use `pause_collection` or an explicitly requested pause. Exclude subscriptions with `pause_collection` set or a `paused` status resulting from a pause you requested.
- Set `grouping_behavior.type` to `by_cadence`. Stripe can hold renewal charges until the next group invoice without realigning billing cycle anchors. Creating subscriptions separately does not combine their initial invoices.
- Review `billing_settings` and the group’s top-level `default_payment_method` before attachment. Attachment resets the listed subscription settings without copying them to the group. Membership cannot be cleared or transferred. Repeating the current group ID succeeds without another reset. Omit the listed subscription parameters, including `pending_invoice_item_interval`, even when attempting to clear them. Grouped subscriptions have no independent payment method overrides. Setting the group’s `default_payment_method` to JSON `null` restores the customer default.
- Reserving a Billing Intent fixes the calculated amounts without collecting payment or creating subscriptions. Group invoicing stops until commit or release. For automatic collection with positive `amount_details.amount_due`, create and confirm a PaymentIntent using the reserved balance-adjusted amount in minor units and currency. Wait for `succeeded` before committing with its ID. For zero due, skip payment and omit `payment_intent`. Release an abandoned unpaid reservation to return the Billing Intent to draft or cancel the Billing Intent. Verify `committed` and check that the initial invoice includes lines from each new subscription (December 29, 2026, lines 284–299, 314–348).
- A group allows 200 subscription items across all subscriptions. The defaults are 20 items per subscription and 250 lines per consolidated invoice. Prorations and other invoice items count toward the invoice limit without increasing the group’s subscription-item count. A Billing Intent allows 10 actions.
- Preview with `billing_group` to see consolidated charges. A `subscription` preview covers only that subscription. Neither preview finalizes an invoice or collects payment. Compare line periods with the generated group invoice after the next cycle.
- Stripe cancels a group with no subscriptions 30 days after creation. If all subscriptions are canceled, Stripe cancels the group 30 days after the last cancellation.

Evidence — [[raw/stripe-billing-subscriptions-consolidate-subscription-invoices-2026-12-29|Consolidate subscription invoices, December 29]] · December 29, 2026 capture, lines 7–16 for use cases, 28–86 for approval, setup and preview limits, 88–113 for cadence, shared settings and request formats, 115–198 for group creation, attachment and invoice timing, 200–223 for previews, 225–280 for drafting a Billing Intent, 282–299 and 314–332 for reservation, payment and commit safeguards, 334–348 for verification, 350–383 for settings and payment fallback, and 385–398 for Dashboard views and automatic cleanup.

## Related

[[stripe]] · [[stripe-subscriptions-invoices]]

## Raw Sources

- [[raw/stripe-billing-subscriptions-consolidate-subscription-invoices-2026-12-29|December 29, 2026 · Consolidate subscription invoices]]

