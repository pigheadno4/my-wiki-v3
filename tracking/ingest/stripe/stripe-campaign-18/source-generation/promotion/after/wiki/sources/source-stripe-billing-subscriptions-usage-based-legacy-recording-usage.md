---
title: "Stripe — Record Usage with Legacy Usage Records"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/recording-usage"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-11-07.md"
tags: [stripe, billing, usage-records, subscriptions, metered-pricing]
---

## Report legacy usage against an item

The November 7, 2026 [[stripe|Stripe]] legacy guide reports consumption through `POST /v1/subscription_items/{id}/usage_records`, with the Subscription Item ID, `quantity` and `timestamp`. Choose the reporting interval for active metered subscriptions and use idempotency keys to protect against duplicate reports. The documented billing workflow aggregates usage and calculates an invoice at period end (raw lines 9–31).

The default `action=increment` assumes `aggregate_usage=sum` and contemporaneous reporting. Use `action=set` if the application aggregates usage itself and the Price uses `last_during_period` or `last_ever` (raw lines 32–34).

## Timestamp validation and clock drift

The timestamp must normally be inside the current billing period. For `sum` only, the guide describes a short, unguaranteed clock-drift exception. During the first few minutes of the next period, a timestamp from the last few minutes of the preceding period can count toward the old invoice if it is still unfinalized. Otherwise Stripe bills that usage in the current period. After the exception window, prior-period reports are rejected. The guide supplies no exact duration and says to avoid relying on it for off-period reporting. Other aggregation modes require the timestamp to be in the current period (raw lines 32–43).

The legacy guide says usage reporting is rate limited and gives a Stripe API account-rate statement of 100 calls per second, with 200 on request. It suggests bundling units, such as reporting per thousand requests, for higher volume. Those figures belong to the captured legacy guide and do not establish a particular account’s capacity or modern Meter Event limits (raw line 35).

## Inspect current usage

Preview the Subscription’s invoice and inspect the invoice item `quantity` for the relevant Subscription Item. The quantity can lag while records are processed. The sample has no explicit API-version header, and the capture leaves error types, version-specific operation and actual billing completeness unspecified (raw lines 45–53).

## Related Pages

- [[stripe-usage-based-billing#Ingestion Methods]] — separate ingestion routes.
- [[source-stripe-billing-subscriptions-usage-based-legacy#Report and aggregate metered usage]] — legacy modes and subscription lifecycle.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide#Prepare the Meter and report in parallel]] — transition version guidance.
- [[source-stripe-usage-based-billing-recording-usage]] — modern Billing Meter recording route.
- [[source-stripe-api-invoices-create-preview]] — invoice preview.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-11-07|Stripe guide captured November 7, 2026]]
