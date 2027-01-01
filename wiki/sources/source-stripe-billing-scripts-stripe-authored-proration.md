---
title: "Stripe-Authored Proration Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored/proration"
raw_files:
  - "stripe-billing-scripts-stripe-authored-proration-2026-11-07.md"
tags: [stripe, billing, scripts, prorations, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes two prebuilt [[stripe-billing-scripts|proration scripts]] activated through **Settings → Billing → Billing customizations**. In preview, Stripe reserves the right to use standard behavior, pause subscription processing, or both if customization fails or causes harm (raw lines 7–31).

## Prorate by custom interval

When a subscription triggers proration, Stripe's default calculates it down to the second. The authored script offers hour, day, week or month granularity. Nearest-interval rounding resolves ties upward. Always-up leaves the old price in effect for the full unit, while always-down moves the customer to the new price for that unit. Timezone-agnostic boundaries follow the billing start date and time, including a specified start, the trial end, or the time of a billing-cycle reset. Day boundaries can therefore occur at times other than midnight (raw lines 15–48).

The example snaps a 6 am upgrade to the earlier midnight boundary because it is before the midpoint for that subscription's day interval. Preview the proration before finalizing the change, then inspect the generated invoice (raw lines 50–73).

## Credit and debit full product price

Set the metadata key and value on each applicable Product and in the script's configuration. For a mid-cycle change, matching Products are credited or debited at full price as appropriate. Unmatched Products use default proration. The example uses a full USD 40 credit for an old plan and a full USD 80 debit for the new plan, giving an illustrative net charge of USD 40 (raw lines 75–118).

## Related Pages

- [[stripe-billing-scripts]] — Script catalog.
- [[source-stripe-billing-scripts-configure]] — Activation and failure monitoring.
- [[source-stripe-billing-scripts-prorations]] — Custom typed Prorations extension.
- [[source-stripe-subscriptions-prorations]] — Standard proration and optional script routes.
- [[stripe-subscriptions-prorations]] — Subscription proration rules.

## Raw Sources

- [[raw/stripe-billing-scripts-stripe-authored-proration-2026-11-07|Stripe guide captured November 7, 2026]]
