---
title: "Stripe — Reduce Subscription Fraud and Nonpayment Risk"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/manage-fraud"
raw_files:
  - "stripe-billing-subscriptions-manage-fraud-2026-11-07.md"
tags: [stripe, billing, subscriptions, radar, fraud-prevention]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes ways to reduce unpaid access and credits for unpaid service. It connects Subscription status resolution, payment-gated changes, credit deferral and recovery timing. The application applies its own access policy and decides how much recovery time to give customers (raw lines 5–13).

## Restore access after applicable invoices settle

Stripe recommends **All invoices** when all applicable outstanding invoices must be settled before a Subscription returns to `active`. Under the default **Most recent invoice** setting, payment of a later invoice can restore `active` while older balances remain unpaid. For **All invoices**, verify webhook signatures, then use `invoice.paid` to recheck that the Subscription is `active` before restoring access. An application can revoke access for `unpaid` or `canceled` and give a grace period for `past_due`. See [[source-stripe-subscriptions-overview#Status Resolution and Payment Outcomes]] for which invoices govern status (raw lines 15–21).

## Payment-gated updates and credits

For an ordinary supported invoice-generating change such as a paid upgrade, `payment_behavior=pending_if_incomplete` keeps the update pending on payment failure. For changes that generate prorations, `proration_behavior=always_invoice` creates the invoice and attempts payment immediately. Stripe recommends waiting for the update to apply before upgrading access (raw lines 23–29).

The companion [[source-stripe-subscriptions-pending-updates#Default behavior, prerequisites, and request|Pending Updates guide]] documents a specific exception. If resumption moves a paused Subscription to `active` or `past_due`, Stripe applies a matching pending update even when payment fails. Verify the payment result on its invoice before granting access conditional on payment, independently of whether Stripe applied the change (companion [[raw/stripe-billing-subscriptions-pending-updates-2026-11-07|November 7 Pending Updates capture]] lines 26–28 and 93–102).

Credit proration deferral complements pending updates. The account setting can hold credits associated with unpaid debit invoices, including renewal invoices. When the original debit invoice is paid, the deferred credit is eligible for the next invoice. Stripe recommends `prorate=false` when canceling a delinquent Subscription. See [[source-stripe-billing-subscriptions-credit-proration-deferral#Account setting and credit timing]] for the preview controls and [[source-stripe-subscriptions-cancel#November 2026 Immediate Subscription Cancel API]] for the endpoint (raw lines 31–37).

## Recovery policy and earlier intervention

Review the retry duration, final status and application access together. A longer retry window gives customers more time and can extend unpaid use if access continues. Application access can end when the final action sets `unpaid` or cancels the Subscription. If it stays `past_due`, the application can limit unpaid usage. Eligible flexible-mode subscriptions can pause after the first failed renewal attempt or after retries finish. The application can then use `paused` to suspend access (raw lines 39–45).

For services billed after use, Radar pay-as-you-go abuse evaluation can assess the expected invoice amount before the cycle ends. The guide suggests review, early invoicing, prepayment or limiting usage as possible responses. After a failed invoice payment, a configured Workflows custom action can evaluate `non_payment_abuse` and apply a merchant-chosen response before retries end. The guide illustrates cancellation and subsequent application restriction for high risk. Free-trial abuse checks are a separate signup route (raw lines 47–55).

- [[source-stripe-billing-revenue-recovery-smart-retries]] — Exact Smart Retries guide and documented payment-method controls.

- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure]] — Exact Revenue Recovery pause eligibility and effect on billing.

## Related Pages

- [[stripe-subscriptions#Provisioning Pattern]] — application provisioning and Subscription state.
- [[source-stripe-subscriptions-overview#Status Resolution and Payment Outcomes]] — governing invoices and reactivation.
- [[source-stripe-subscriptions-pending-updates#Observe and resolve a pending update]] — update application and invoice outcomes.
- [[source-stripe-subscriptions-prorations#Unpaid invoices]] — unpaid-service credits and ordinary proration controls.
- [[source-stripe-radar-payg-abuse#When to Evaluate]] — expected invoice and postpaid risk evaluation.
- [[source-stripe-radar-free-trial-abuse]] — signup evaluation.

## Raw Sources

- [[raw/stripe-billing-subscriptions-manage-fraud-2026-11-07|Stripe guide captured November 7, 2026]]
