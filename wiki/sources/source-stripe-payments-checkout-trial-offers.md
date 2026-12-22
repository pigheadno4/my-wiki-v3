---
title: "Stripe — Use Trial Offers with Checkout"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/trial-offers"
raw_files:
  - "stripe-payments-checkout-trial-offers-2026-11-07.md"
tags: [stripe, subscriptions-trial-offers]
---

## Overview

The November 7, 2026 guide documents an invitation-only private preview for Stripe-hosted Checkout. After successful checkout, Checkout creates a subscription and Billing charges a discounted recurring price for the configured number of intervals before switching the individual item to its regular recurring price.

## Key takeaways and detail locators

- Confirm that the invitation covers Checkout Trial Offers. Use `2026-09-30.preview`, the preview server SDK specified in the invitation and flexible billing. Direct HTTP requests must set the corresponding `Stripe-Version` header (lines 29–34).

> [!warning] Contradiction
> The prerequisites specify `subscription_write` for creating offers with a restricted key, while the Session instructions specify `trial_offer_write`. Both specify `checkout_session_write` for Session creation. The guide does not resolve the offer permission discrepancy (lines 33 and 56).

- On the server, create the offer using two active, fixed-amount recurring Prices in the Session’s account and sandbox or live environment. Both must share currency and tax behavior. Define the duration in trial Price intervals and save the offer ID. All initial recurring Prices must match in interval and interval count, but the post-trial Price can use a different interval (lines 36–52 and 58).
- The May 2026 guidance directing Checkout users to legacy free trials predates this private preview. Existing subscription-mode integrations remain supported. For this paid-trial flow, omit `mode` and replace `line_items` with `items`. Each top-level `items[].type=subscription` creates one subscription. Put settings under `items[].subscription` and recurring items under `items[].subscription.items[]`. Set `current_trial.trial_offer` on an offer item without `price` or `price_data`. Other nested items can use ordinary Prices (lines 54–88).
- Redirect the customer with HTTP `303` to `session.url`. After completion, read the created subscription at `session.items[].subscription.subscription` instead of `session.subscription`. Track the offer through the subscription item’s `current_trial` because a paid trial does not imply `trialing` status. Verify webhook signatures before changing access based on subscription events (lines 27 and 77–96).
- The billing cycle anchor resets by default when the last offer ends, which can affect other items. Set `trial_settings.end_behavior.billing_cycle_anchor` to `unchanged` to preserve the anchor. The period through the next anchor can be prorated (lines 100–120).
- Only hosted Checkout is supported. Elements, embedded Checkout, Payment Links and Pricing Table are excluded. The Session item cannot be changed after creation. The initial payable amount must meet the minimum charge even after customer credit. Stripe Tax is supported, but Session discounts, promotion codes, coupons and recurring commit schedules are excluded (lines 143–151).
- Checkout filters out ACSS Debit, Konbini, Swish and Vipps. A separate restriction applies to payment method options. Supplying an unsupported option removes both the option and its corresponding method. The complete options list is at lines 157–170. Further exclusions include card installments, card brand filtering, cross-sells, optional items, surcharging and Managed Payments (lines 152–175).
- The guide directs readers to review trial and promotion compliance before launch and provides test scenarios for cards, BECS Direct Debit and SEPA Direct Debit (lines 123–139).

## Related

- [[stripe]]
- [[stripe-subscriptions-trial-offers]]

## Raw Sources

- [[raw/stripe-payments-checkout-trial-offers-2026-11-07|payments/checkout/trial-offers · 2026-11-07]]
