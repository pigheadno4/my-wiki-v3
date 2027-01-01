---
title: "November 2026 one-off invoice recovery"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/automatic-collection"
raw_files:
  - "stripe-invoicing-automatic-collection-2026-11-07.md"
tags: [stripe, invoicing, revenue-recovery, billing]
---

## November 2026 one-off invoice recovery

The November 7, 2026 guide describes recovery for one-off invoices, including saved card updates, failed-payment email and scheduled retries (raw lines 5–9).

### Card retries and failed-payment email

The guide says card Smart Retries runs for invoices with `auto_advance=true` when the feature is enabled. Configure retry count and a maximum duration of one, two or three weeks, or one or two months. The guide gives a new-account default of up to eight retries in two weeks. Custom rules can replace Smart Retries, and Billing Automations can segment policies. For dunning, the guide identifies `next_payment_attempt` on `invoice.payment_failed`. The separate [[source-stripe-billing-revenue-recovery-smart-retries#Payment method priority and retry execution|Smart Retries guide]] says Automations users receive `next_payment_attempt` on `invoice.updated` instead of `invoice.payment_failed` (automatic collection raw lines 11–22 and [[raw/stripe-billing-revenue-recovery-smart-retries-2026-11-07|Smart Retries capture]] raw lines 55 and 79).

**Send emails when card payments fail** enables failed-payment emails in Billing settings. With **Link to a Stripe-hosted page** selected, the guide says a one-off failure email can send a hosted invoice page link. Branding settings control color, icon and logo (raw lines 24–30).

### Sent invoices, underpayment and reminders

- The option to always email finalized invoices applies to `send_invoice`. A past-due invoice can remain past due or become uncollectible after 30, 60 or 90 days, according to the settings (raw lines 32–37).
- If the invoice is already partially paid and the unpaid balance is within the configured tolerance, Stripe applies a credit for the outstanding amount and marks the invoice `paid`. The invoice can show `paid` even though the customer paid less than the invoice total. The USD 20 gap is an example of a configurable amount (raw line 38).
- One-off reminders can be scheduled before, on or after the due date. At the scheduled time, the guide says Stripe suppresses reminders for processing payments. An open payment or one needing customer confirmation or another action still gets the scheduled reminder (raw lines 40–44).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-billing-revenue-recovery-smart-retries#Overview|Billing Smart Retries overview]] and [Direct Debit retry eligibility](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries)
- [[source-stripe-customer-balance-reconciliation#Automatic reconciliation|Cash-balance reconciliation]] 
- [Billing Automations](https://docs.stripe.com/billing/automations.md) and [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md)

## Raw Sources

- [[raw/stripe-invoicing-automatic-collection-2026-11-07|November 2026 one-off invoice recovery guide]]
