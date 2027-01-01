---
title: "Stripe — Sign up customers for Metronome contracts with Checkout"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/payments/checkout/metronome-contracts"
raw_files:
  - "stripe-payments-checkout-metronome-contracts-2026-12-29.md"
---

## December 29, 2026 · Sign up customers for Metronome contracts with Checkout

Checkout collects the first payment for a Metronome package and creates the contract after payment succeeds. The December 29, 2026 private preview supports a contract alone or a contract paired with a Stripe subscription on the full hosted Checkout page.

- Use Checkout Sessions API version `2026-12-16.preview`. Connect one Metronome account per mode to the Stripe account creating Sessions. The package must match the Session currency, bill subscriptions in advance, use prepaid commits and issue at most one contract-start invoice.
- For combined billing, charge each fee in only one system. Equal billing frequencies require matching next invoice dates in UTC at Session creation. Fix the subscription date to prevent later drift. Disclose material future charges that Checkout omits on the Checkout page, even when nothing is due today.
- Wait for Metronome’s `contract.create` before granting access and also for Stripe’s `customer.subscription.created` when selling both. Stripe refunds a successful payment if contract creation fails. Refunds and disputes do not automatically end an existing contract.

Evidence — [[raw/stripe-payments-checkout-metronome-contracts-2026-12-29|Sign up customers for Metronome contracts with Checkout, December 29]] · Lines 27–75 cover sign-up and package validation, 77–146 cover Session parameters and customer matching, 164–211 cover combined billing, 213–264 cover redirects, access and testing, and 269–337 cover preview limits, invoice timing, Pix and disclosures.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-metronome-contracts-2026-12-29|December 29, 2026 · Sign up customers for Metronome contracts with Checkout]]

