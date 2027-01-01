---
title: "Stripe — Test a Billing Integration"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/testing"
raw_files:
  - "stripe-billing-testing-2026-11-07.md"
tags: [stripe, billing, subscriptions, testing, test-clocks, webhooks]
---

## Billing sandbox and customer setup

The November 7, 2026 [[stripe|Stripe]] guide covers sandbox [[stripe-subscriptions|subscription]] sign-up, Portal changes, invoice collection, trials, failures, and lifecycle webhooks. The sign-up scenario covers both Customers v1 and customer-configured Accounts v2. In this capture Stripe calls Accounts v2 generally available for Connect users and in public preview for other users (raw lines 9–27).

## Test Clock simulations and trials

The Dashboard can disable **Run simulation** when the customer has more than three subscriptions including scheduled subscriptions, or a complex profile with more than 25 quotes, invoices, or other related objects. The guide describes increments of up to two subscription intervals at a time from the initial frozen time. Use the dedicated Test Clock Advance API reference for its exact time horizon. **Finish simulation** deletes associated sandbox objects, including customer and subscription, without affecting live mode (raw lines 43–66).

The trial fixture expects `trialing` and a zero-value invoice. Advance to the configured `customer.subscription.trial_will_end` notification window (three days by default), then past trial end and through invoice finalization and collection. On successful payment, the example expects an `active` subscription and paid invoice. Without a clock the guide describes a short `trial_end` through the Subscriptions API, while Checkout's `subscription_data.trial_end` must be at least two days ahead. Short trials can end before background notification processing picks them up (raw lines 68–131).

- [[source-stripe-checkout-build-subscriptions#November 2026 hosted SaaS subscriptions]] — Hosted subscription setup, delayed-payment provisioning and late billing anchor.

## Lifecycle webhooks and payment test scenarios

Use actual sandbox subscriptions and actions for flow-level coverage. The CLI and Dashboard can send synthetic events to exercise individual handlers. The fixture data does not correspond to actual subscription resources. Verify signatures and avoid depending on event order. Both customer representations use `customer.subscription.*` events (raw lines 133–146).

An initial payment failure can leave a subscription `incomplete`. For a post-trial failure, the fixture sets a failure test payment method, ends the trial, and waits for invoice finalization and collection. Check `invoice.payment_failed`, the resulting states, and account-configured retries and notifications. In the 3D Secure scenario, successful authentication pays the invoice and activates an associated `incomplete` subscription. Failed authentication leaves the invoice `open` (raw lines 148–176).

For the bank-transfer invoice test, use `send_invoice` and `customer_balance`, then send the invoice. The guide points to retrieval of virtual bank details and their display on the hosted invoice and PDF. For a default test payment method, attach it to the customer before setting `default_payment_method` on the invoice or subscription. The guide also gives sandbox tax-ID verification fixtures specifically for ABN, EU VAT, and GB VAT, including an indefinitely pending outcome (raw lines 178–206).

- [[raw/stripe-invoicing-integration-testing-2026-11-07]] — Dated invoice sandbox and lifecycle testing guide.

## Automated runs

Use separate sandboxes for local and CI runs to isolate settings and test objects. Stripe also points to its sandbox subscription data-retention policy and advises against sharing coupon and promotion-code resources across tests (raw lines 208–216).

## Related Pages

- [[source-stripe-billing-apis]] — Billing object and integration routes.
- [[stripe-billing-test-clocks]] — Test Clock states, advance rules and cleanup.
- [[source-stripe-api-test-clocks-advance]] — dedicated advancement contract.
- [[source-stripe-automated-testing]] — general automated sandbox testing.
- [[stripe-cli]] — CLI event and local testing routes.

- [[source-stripe-billing-test-subscription-cleanup]] — Keep test subscriptions lean.

- [[source-stripe-billing-test-clocks-api-advanced-usage]] — API and advanced usage.

## Raw Sources

- [[raw/stripe-billing-testing-2026-11-07|Stripe — Test a Billing Integration, captured November 7, 2026]]
