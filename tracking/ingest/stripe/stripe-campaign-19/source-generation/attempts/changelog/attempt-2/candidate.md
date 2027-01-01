---
title: "Stripe API Changelog"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog"
raw_files:
  - "stripe-changelog-2026-11-07.md"
tags: [stripe, api, changelog, versioning, migration]
---

## How to read the changelog

The November 7, 2026 capture is an index of Stripe changes by release. Each row records the change title, affected products, breaking-change label, and category. Start with the exact dated version heading, then use the category to distinguish `api` changes from `stripejs` changes. Follow a verified change note for migration steps and the relevant API reference or SDK documentation for operation or package behavior.

## Named release families and preview companions

| Release family | Selected rows in the captured index |
| --- | --- |
| Endive | `2026-10-28.endive` lists expired Customer Portal session recovery and subscription pausing as non-breaking Billing API changes. `2026-10-28.preview` separately lists breaking Treasury and v2 changes, including Financial Address and Received Credit shape updates. `2026-09-30.endive` marks Trial Offer and v1 thin-event general availability as non-breaking API changes. Its Checkout Session and Payment/Setup Intent payment method type removals are breaking API rows, while the related Elements removal is a breaking Stripe.js row. `2026-09-30.preview` separately lists Trial Offer archiving and end-behavior settings as a breaking Billing API change (lines 11–50, 116–226). |
| Dahlia | `2026-07-29.dahlia` lists adding the allowed payment method types parameter for Payment and Setup Intents as a non-breaking API change. `2026-08-26.preview` separately lists removing support for specifying payment method types for those Intents as a breaking API change. `2026-08-26.dahlia` lists the subscription item limit increase as a non-breaking API change. `2026-03-25.dahlia` lists the Checkout Session UI mode enum update as a breaking API change and the Embedded Checkout initializer rename as a breaking Stripe.js change (lines 274–369, 627–653). |
| Clover | `2025-09-30.clover` lists flexible billing by default for new subscriptions as a breaking API change. In the same release, removal of `redirectToCheckout` and the change to synchronous `initCheckout` are breaking Stripe.js rows (lines 1048–1069). |
| Basil | `2025-03-31.basil` lists the move from Upcoming Invoice methods to Create Preview Invoice and removal of legacy usage-based billing as breaking API changes. That release lists adding Checkout Session custom UI mode as a non-breaking API change and adding `initCheckout` as a non-breaking Stripe.js change (lines 1452–1493). |
| Acacia | `2024-09-30.acacia` lists Meter Event v2 endpoints as a non-breaking Billing API addition and consent modeling when saving cards with Terminal as a breaking Terminal API change (lines 1762–1813). |

The `2026-09-30.endive` Trial Offer general-availability row gives a release classification. The November [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer requirements|Trial Offers guide]] supplies the integration scope. It specifies `2026-09-30.endive` or later and flexible billing for subscription use, private preview for invited accounts using flexible-billing Stripe-hosted Checkout, and separate public preview for API-only subscription schedules with timestamp offers. Its schedule examples pin `2026-03-25.preview` (November Trials guide lines 25–43 and 241–279).

## Historical release references

The archive runs from the date-only releases in 2024 back to 2011. For example, `2022-11-15` lists the end of automatic refund expansion on Charges and removal of the PaymentIntent `charges` attribute as separate breaking rows (lines 1937–1944).

> [!warning] Archive link mismatches
> The captured `2019-08-14` capability-rename row points to a person account-opener file, and the next row about account openers points to a file about specifying capabilities. The `2019-05-16` bank-pull refunds row points to a capability-rename file (lines 2049–2064). Use the visible release and row text as the index evidence and independently verify a linked note before relying on its operational details.

### 2011 and 2012

See the raw archive from lines 2717–2807. The `2012-11-07` row renames the Charge field from `disputed` to `dispute`. The `2011-06-21` row records exceptions for unrecognized API parameters.

### 2013

See the raw archive from lines 2657–2715. The `2013-12-03` rows describe an expandable `account` on application fees and proportional application fee refunds.

### 2014

See the raw archive from lines 2513–2655. Among the historical Connect rows, `2014-08-04` indexes balance-history retrieval in place of relying on Transfer fields (line 2590).

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-versions|How API versioning works]]
- [[source-stripe-api-versioning|November 2026 Stripe API Versioning by Client]]
- [[source-stripe-api-tour|Stripe API Tour for operation evidence]]
- [[source-stripe-payment-element|Stripe Payment Element for browser Stripe.js integration]]
- [[stripe-node-sdk|Stripe Node SDK package history]]
- [[stripe-subscriptions-trial-offers|Stripe Trial Offers]]

## Raw Sources

- [[raw/stripe-changelog-2026-11-07|Stripe API Changelog, captured November 7, 2026]]
