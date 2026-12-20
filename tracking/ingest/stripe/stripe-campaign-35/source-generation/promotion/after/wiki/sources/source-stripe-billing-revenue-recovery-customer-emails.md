---
title: "Stripe Billing Revenue Recovery Customer Emails"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/revenue-recovery/customer-emails"
raw_files:
  - "stripe-billing-revenue-recovery-customer-emails-2026-11-07.md"
tags: [stripe, billing, revenue-recovery, email, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-revenue-recovery|Revenue Recovery]] guide describes Dashboard email settings for customers who need to confirm a payment, correct a failure or update a payment method. The emails and hosted pages use account branding. General payment-method and subscription management links can point to Stripe Customer Portal or a merchant page (raw lines 9–30).

## Notifications and audiences

- **Failed card payment**. Enable the failed card payment email in Revenue Recovery. Stripe then emails the customer after each failed subscription payment covered by the setting (raw lines 32–36).
- **Unpaid recurring invoice**. A separate setting sends reminders on the configured schedule for recurring invoices with `send_invoice` (raw lines 38–42).
- **Trial ending**. The reminder is seven days before the trial ends. If the trial ends without a payment method and the subscription pauses, the hosted page lets the customer add a method and pay the first invoice to activate it (raw lines 44–48).
- **Renewal**. Renewal reminders apply to `charge_automatically` subscriptions only. Dashboard settings specify how many days before the end of the current renewal period Stripe sends the reminder. The renewal date shown in the email uses the customer timezone, then the account timezone, then UTC (raw lines 50–58).
- **Payment confirmation**. For payments requiring customer intervention such as 3DS or Boleto, Stripe can email a hosted confirmation link. Separate reminders can continue at configured intervals until confirmation or expiry (raw lines 60–65).
- **Expiring card**. When enabled, email goes out one month ahead if the saved card is the default payment method or default source (raw lines 67–71).

## Hosted links, sandbox and email logs

The private hosted recovery link is excluded for manually sent subscription invoices. It enables payment-method updates and can let the customer pay outstanding invoices where applicable. It becomes invalid 30 days after the trial-ending email was sent, when the subscription reaches the guide’s `cancelled`, `incomplete_expired` or `unpaid` values, when a trial has ended and the customer already supplied a payment method, or when the current renewal period expires. The guide spells the first status `cancelled` (raw lines 73–84).

For sandbox testing, use a confirmed address of an active team member with access to the sandbox. A connected sandbox account can also use a confirmed address of a user on its controlling platform. When the settings and trigger conditions are met, the guide lists sandbox notifications for failed payments, upcoming invoices, trial endings and expiring cards. Customer email logs cover the past 60 days, update daily and exclude current-day email (raw lines 86–112).

- [[source-stripe-invoicing-send-email#November 2026 invoicing emails and recipients]] — Invoice email controls, recipients, PDF attachments and delivery evidence scope.

## Related Pages

- [[stripe-billing-revenue-recovery]] — Failed-payment recovery and email routes.
- [[source-stripe-billing-collection-method]] — Collection-method setup.
- [[source-stripe-subscriptions-webhooks]] — Subscription and invoice status events.

## Raw Sources

- [[raw/stripe-billing-revenue-recovery-customer-emails-2026-11-07|Stripe guide captured November 7, 2026]]
