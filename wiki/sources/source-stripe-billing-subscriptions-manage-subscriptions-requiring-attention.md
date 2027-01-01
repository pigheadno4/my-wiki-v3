---
title: "Stripe — Manage subscriptions that require attention"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/billing/subscriptions/manage-subscriptions-requiring-attention"
raw_files:
  - "stripe-billing-subscriptions-manage-subscriptions-requiring-attention-2026-12-29.md"
---

## December 29, 2026 · Manage subscriptions that require attention

Stripe Billing users can find subscriptions with failed invoice finalization attempts through the Dashboard or API, diagnose the referenced draft invoice and verify recovery. The draft cannot accept payment even when the subscription remains `active` and continues generating invoices.

- The read-only `collection_details.requires_attention` property records the latest known finalization failure without changing subscription status or customer access. API search results can temporarily be stale.
- When `reason` is `failed_invoice_finalization`, use `failed_invoice_finalization.invoice` to retrieve the invoice and inspect `last_finalization_error.message`. The `failed_at` field records the attempt time in Unix seconds. Correct subscription settings for future invoices and review the existing draft separately.
- After fixing the draft, set `auto_advance` for automatic or self-managed collection and finalize it. Stripe asynchronously clears `collection_details` to `null` when the referenced invoice or a later-created invoice on the same subscription successfully finalizes, provided no subsequent failure has been recorded.
- Review older drafts separately. Clearing the field leaves them untouched. If finalizing an older draft before deciding how to handle it, set `auto_advance` to `false` to prevent automatic collection. You can also leave it in `draft`.
- For an unsupported currency, cancel the subscription and create a new one in a supported currency. Subscription invoices cannot be deleted and must be finalized before voiding. Leave the invoice in `draft` if the currency prevents finalization.

Evidence — [[raw/stripe-billing-subscriptions-manage-subscriptions-requiring-attention-2026-12-29|Manage subscriptions that require attention, December 29]] · December 29, 2026 capture, lines 5–11 for failure effects and the read-only property, 13–23 for Dashboard filtering and API search, 25–48 for invoice identification and diagnosis, 50–67 for error-specific remedies, and 69–73 for retry, asynchronous recovery and older drafts.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-billing-subscriptions-manage-subscriptions-requiring-attention-2026-12-29|December 29, 2026 · Manage subscriptions that require attention]]

