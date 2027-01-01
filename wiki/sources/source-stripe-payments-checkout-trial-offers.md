---
title: "Stripe — Use Trial Offers with Checkout"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/trial-offers"
raw_files:
  - "stripe-payments-checkout-trial-offers-2026-12-29.md"
  - "stripe-payments-checkout-trial-offers-2026-11-07.md"
tags: [stripe, subscriptions-trial-offers]
---

## December 29, 2026 · Use Trial Offers with Checkout

Stripe’s December 29, 2026 private preview guide describes free or paid introductory prices for individual subscription items in hosted Checkout. After successful checkout, Stripe Billing applies the introductory price for the configured number of intervals, then switches the item to its regular recurring price.

- Confirm that the invitation covers Checkout Trial Offers. Use `2026-09-30.preview`, the specified preview server SDK and flexible billing. Restricted keys need `subscription_write` for offers and `checkout_session_write` for Sessions (lines 31–34 and 56).
- Create two active, fixed-amount recurring Prices in the Session’s account and environment with matching currency and tax behavior. Initial recurring intervals and counts must match. Omit `mode`, replace `line_items` with `items` and set `current_trial.trial_offer` on the nested subscription item without `price` or `price_data`. After completion, read `session.items[].subscription.subscription` and track the item’s `current_trial` (lines 27, 38–60 and 77–88).
- The last offer ending resets the billing cycle anchor by default, potentially affecting other items. Set `trial_settings.end_behavior.billing_cycle_anchor` to `unchanged` to preserve it. Hosted Checkout supports Stripe Tax and manual Tax Rates but excludes `discounts` and `allow_promotion_codes`. Unsupported payment method options also remove the corresponding methods (lines 102–104 and 145–164).

The November 7, 2026 guide described paid trials and gave conflicting offer permissions of `subscription_write` and `trial_offer_write` (lines 7–9, 27, 33 and 56). The December 29, 2026 guide covers free and paid offers, consistently specifies `subscription_write` and adds same-Session `one_time_price` items and nested `adjustable_quantity` (lines 7–9, 27, 33 and 56–58). November listed Session item immutability, a minimum initial charge and broader payment method and option exclusions (lines 147–170). December omits the first two restrictions, adds manual Tax Rates, identifies the rejected discount parameters and lists only ACSS Debit for direct method filtering, with seven separate option exclusions (lines 145–159). Removed restrictions alone do not establish runtime support. The concept’s conflicting-permissions warning applies to November.

Evidence — [[raw/stripe-payments-checkout-trial-offers-2026-12-29|Use Trial Offers with Checkout, December 29]] · December 29, 2026, lines 25–34, 36–60 and 77–96 for setup and completion, 100–120 for billing anchors, 123–139 for compliance and testing, and 141–164 for preview limitations.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-checkout-trial-offers-2026-12-29|December 29, 2026 · Use Trial Offers with Checkout]]

- [[raw/stripe-payments-checkout-trial-offers-2026-11-07|payments/checkout/trial-offers · 2026-11-07]]
