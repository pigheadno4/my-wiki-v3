---
title: "Stripe — After a payment link payment"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payment-links/post-payment"
raw_files:
  - "stripe-payment-links-post-payment-2026-12-29.md"
  - "stripe-payment-links-post-payment-2026-11-07.md"
tags: [stripe, payment-links]
---

## December 29, 2026 · After a payment link payment

Stripe documents a no-code Workflows template that emails selected team members when a delayed Checkout payment fails. The email includes the customer’s email, payment amount and Checkout Session ID.

- Choose the team members to notify before publishing **Notify your team when a delayed Checkout payment fails**.
- Stripe sends `checkout.session.completed` for fulfillment and reconciliation. If you enable methods such as bank debits or vouchers, listen for additional webhooks because payment confirmation can take 2–14 days.

On November 7, 2026, the guide covered partner and API fulfillment before moving directly to confirmation settings (lines 38–46). On December 29, 2026, it added instructions for notifying selected team members about delayed Checkout payment failures through Workflows (lines 38–50). Both captures retain the additional webhook guidance for delayed methods (lines 21–23).

Evidence — [[raw/stripe-payment-links-post-payment-2026-12-29|After a payment link payment, December 29]] · Track payments → API, lines 21–23, and Use Workflows to notify your team about payment failures, lines 46–48.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide covers tracking Payment Links payments, automating fulfillment, configuring confirmation messages and redirects, reviewing link performance, and issuing Dashboard refunds. Stripe sends `checkout.session.completed` for fulfillment and reconciliation. Bank debits and vouchers can take 2–14 days to confirm, so integrations using these methods must monitor additional webhooks.

## Key takeaways and detail locators

- **Track payments — Dashboard and API.** Payments appear in the Dashboard payments overview. Users can enable email notifications for all successful payments in Personal details. When no existing customer is specified, the Checkout Session creates a Customer for subscriptions or when saving a payment method for future use. Ordinary one-time payments use a guest customer.
- **Track payments — API.** Stripe sends `checkout.session.completed` when customers complete a payment through a link. The guide calls for additional webhook monitoring when delayed payment methods such as bank debits or vouchers are enabled. It does not name those additional events.
- **Automatically handle fulfillment.** Merchants can automate fulfillment through a Stripe partner or programmatically through the Stripe API and webhooks.
- **Change confirmation behavior — Dashboard and API.** After a successful payment, customers see a localized thank-you message by default. Merchants can replace it with a custom message or redirect customers to a URL using the Dashboard’s **After the payment** settings or the API’s `after_completion` parameter. A redirect URL can include `{CHECKOUT_SESSION_ID}` to receive the current Checkout Session ID. Stripe automatically forwards UTM codes from the payment link query string to the redirect URL on payment completion.
- **Use payment links with Connect.** With Connect, a merchant can split a payment with a connected account by taking application fees.
- **Let customers manage their subscriptions** and **Send email receipts.** Merchants can share a customer portal login link for subscription management and send receipts automatically or manually after payment succeeds.
- **View payment link metrics.** The Dashboard’s **Payments and analytics** tab reports link opens, completed purchases and gross sales volume. Data can lag by up to 18 hours. Analytics are unavailable in sandboxes and unsupported for links containing recurring prices. Revenue appears in the default currency regardless of presentment currency, using the exchange rate on the payment date.
- **Refund payment links.** Dashboard refunds default to the full amount. Enter a different amount for a partial refund. Select a refund reason and add an explanatory note if the reason is **Other**.
- **Bulk refunds.** The Dashboard supports selecting payments across multiple results pages for full refunds. Partial refunds must be issued individually.
- **Refund timing.** Processing and appearance on the customer’s bank statement typically take 5–10 business days. Insufficient funds in the Stripe balance can leave a refund pending until the issue is resolved.

## Related

- [[stripe]]
- [[stripe-payment-links]]

## Raw Sources

- [[raw/stripe-payment-links-post-payment-2026-12-29|December 29, 2026 · After a payment link payment]]

- [[raw/stripe-payment-links-post-payment-2026-11-07|payment-links/post-payment · 2026-11-07]]
