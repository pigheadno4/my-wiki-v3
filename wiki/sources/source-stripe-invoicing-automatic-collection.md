---
title: "November 2026 one-off invoice recovery"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/automatic-collection"
raw_files:
  - "stripe-invoicing-automatic-collection-2026-12-29.md"
  - "stripe-invoicing-automatic-collection-2026-11-07.md"
tags: [stripe, invoicing, revenue-recovery, billing]
---

## December 29, 2026 · Automatic collection

Stripe helps recover one-off invoice payments by updating saved cards, notifying customers of failures and retrying failed card payments. When Stripe schedules an automatic retry through Smart Retries or a custom schedule, the December Automatic collection guide identifies `next_payment_attempt` on `invoice.payment_failed` as the scheduled retry time.

> [!warning] Contradiction
> The November 7, 2026 Smart Retries guidance cited in the historical chapter directed Automations users to `invoice.updated` instead of `invoice.payment_failed` for `next_payment_attempt`. The December 29, 2026 Automatic collection guide gives general guidance on `invoice.payment_failed` without resolving whether that Automations exception still applies.

Enabled Smart Retries applies to card payments on invoices with `auto_advance=true`. Set a retry count and a maximum duration of 1, 2 or 3 weeks or 1 or 2 months. New accounts default to up to 8 retries within 2 weeks.

- **Send finalized invoices to customers** applies only to `collection_method=send_invoice`. With automatic partial-payment reconciliation enabled, Stripe credits a shortfall within the configured tolerance on a partially paid invoice and marks it `paid` even though the customer paid less than the total.
- Schedule unpaid one-off invoice reminders before, on or after the due date. Stripe skips a reminder if payments are processing at the scheduled time but sends it for open payments or payments requiring customer action.

On November 7, 2026, line 22 described `next_payment_attempt` in terms of enabling dunning. On December 29, 2026, line 22 explicitly ties it to an automatic retry scheduled through Smart Retries or a custom schedule. Both captures retain the card and `auto_advance=true` conditions and retry defaults (lines 18–20). The finalized-invoice setting changed from **Email finalized invoices to customers** to **Send finalized invoices to customers**, with the same `send_invoice` restriction (both dates, line 36). December lists color and icon where November also listed logo, without establishing that logo customization was removed (both dates, line 30).

Evidence — [[raw/stripe-invoicing-automatic-collection-2026-12-29|Automatic collection, December 29]] · December 29, 2026, lines 18–22 for retry eligibility, defaults and timing, 26–30 for failed-payment emails and branding, 36–38 for sent invoices and reconciliation, and 42–44 for reminders.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-invoicing-automatic-collection-2026-12-29|December 29, 2026 · Automatic collection]]

- [[raw/stripe-invoicing-automatic-collection-2026-11-07|November 2026 one-off invoice recovery guide]]
