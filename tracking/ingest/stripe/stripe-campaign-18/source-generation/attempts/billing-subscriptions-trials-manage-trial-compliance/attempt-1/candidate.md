---
title: "Stripe — Trial and Promotion Compliance Requirements"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-trials-manage-trial-compliance-2026-11-07.md"
  - "stripe-subscriptions-trial-compliance-2026.md"
tags: [stripe, subscriptions, trials, compliance, statement-descriptor, reminder-email]
---

## Summary

Visa card network compliance requirements for trials. Covers reminder emails, statement descriptor limits, and the manual compliance path without Stripe features.

This Visa-specific summary describes the May capture. See [[#November 2026 trial compliance guidance]] for the separately captured November Stripe guidance.

## Reminder Emails

- Stripe-hosted: enable in Dashboard → "Link to Stripe-hosted page"; not sent in sandbox
- Self-hosted: listen to `customer.subscription.trial_will_end` event
- Timing: 7 days before trial end; if trial <7 days → sent immediately at trial start

## Statement Descriptor

22-char limit. If descriptor >10 chars → truncated to 10 + `* TRIAL OVER`. Product descriptors auto-append trial text; manual descriptors need manual trial text addition.

## Without Stripe Features

- Use `invoice.upcoming` event for email notification timing
- On `customer.subscription.updated`: check if trial ended → update `latest_invoice` statement descriptor
- Must update within 1 hour of invoice creation while in `draft` status

## November 2026 trial compliance guidance

The [November 7, 2026 guide](https://docs.stripe.com/billing/subscriptions/trials/manage-trial-compliance) covers free trials and temporary discounts that convert to the regular rate. It directs businesses to consult the applicable card network documentation alongside the Stripe guide. The [May 12 capture](https://docs.stripe.com/billing/subscriptions/trials/compliance) links to Visa and a Visa requirements-change guide. The two dated captures establish their own URL and link scopes. They leave any redirect, current network rule or verified compliance outcome unspecified (November raw lines 5–9 and 45–47; May raw lines 1–8 and 44–46).

### Reminder and cancellation paths

To use Stripe-hosted reminders, enable **Link to a Stripe-hosted page** in the Dashboard’s **Subscriptions and emails** settings. The link lets customers add or update payment details. Stripe does not send trial reminder emails in a sandbox. When enabled, the described reminder goes seven days before end, immediately at the start for shorter trials, and again when a trial renews. If both trial and renewal reminders are on, Stripe sends only the trial-ending reminder during trial. Renewal notices apply to subsequent periods (November raw lines 11–27).

For application-hosted mail, use `customer.subscription.trial_will_end` as an event signal. The guide says seeing the event means the email was sent, but the event alone does not establish that the merchant’s application sent or delivered mail. Use the application’s send result separately. See [[source-stripe-api-events-types#Trigger distinctions]] for event behavior and reminder checks. If successful-payment emails are enabled, Stripe includes trial details and the cancellation URL. Responsibility for meeting the applicable requirements remains even when these settings are unused (November raw lines 19–21).

The guide describes a cancellation link on card-payment receipts and trial reminder emails and a customer portal route to view, manage and cancel a trial. For a subscription with item-level Trial Offers, it also describes removing a trial offer from the Subscription without canceling the entire Subscription. This is distinct from portal permissions. See [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer comparison]] (November raw lines 29–33).

### Descriptors and merchant-managed procedures

Add trial text yourself if you manually set the invoice’s descriptor. The guide says Stripe appends it to a Product descriptor or, if neither a manual invoice descriptor nor a Product descriptor applies, to the account descriptor. The limit is 22 characters. The guide says characters after the first ten are overwritten with `* TRIAL OVER` when appending to a longer descriptor (November raw lines 35–43).

When using neither Stripe trial features nor their reminder configuration, the guide points to `invoice.upcoming` for reminder timing. On `customer.subscription.updated`, check whether the trial or promotion ended and update the descriptor on the Subscription’s latest invoice. Do so within one hour of invoice creation while it is still `draft` (November raw lines 45–53).

## Related Pages

- [[stripe-subscriptions-trial-offers]] — concept page (updated with compliance requirements)

## Raw Sources

- [[raw/stripe-billing-subscriptions-trials-manage-trial-compliance-2026-11-07|November 2026 trial and promotion compliance guide (53 lines)]]
- [[stripe-subscriptions-trial-compliance-2026]] — verbatim trial compliance guide (52 lines)
