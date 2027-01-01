---
title: "Stripe — Upgrade the SDK While Keeping Legacy Usage Records"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/sdk-upgrade"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-11-07.md"
tags: [stripe, billing, usage-records, api-versioning, sdk]
---

## Temporary SDK upgrade workaround

The November 7, 2026 [[stripe|Stripe]] guide shows how to upgrade an SDK while retaining legacy metered billing. This path keeps Subscriptions in **classic billing mode**. The SDK must support `RawRequest`, and the legacy Price must use `recurring.usage_type=metered` without `recurring.meter`. The guide scopes the workaround to legacy UsageRecords and meter-less metered Prices after the Basil SDK deprecation. It uses a pre-Basil version on each affected request and does not migrate usage to Billing Meters (raw lines 5–16).

## Versioned request routes

All six language examples use **`2025-02-24.acacia`** for the affected call. Python and Ruby show a `stripe_version` option, Node.js uses `apiVersion`, Go and Java set the `Stripe-Version` header through request options, and PHP passes `stripe_version` in its request options. The guide does not provide a minimum SDK release matrix or a date through which the workaround will continue (raw lines 28–111, 121–196, 206–302 and 312–393).

| Operation | Request and purpose |
| --- | --- |
| Report legacy usage | `POST /v1/subscription_items/{id}/usage_records`. The workaround guide lists `quantity`, `timestamp` and `action` (`set` or `increment`); its examples explicitly send `increment`. |
| Read summarized usage | `GET /v1/subscription_items/{id}/usage_record_summaries`. Retrieves aggregated usage for the Subscription Item over a billing period. |
| Create a Subscription | `POST /v1/subscriptions` with the legacy Price. The examples include `payment_behavior=default_incomplete` and saving the default method on the Subscription. |
| Update a Subscription | `POST /v1/subscriptions/{id}` to add or swap a legacy metered item. |

The guide says legacy-price Subscription creation and update are blocked on Basil and later unless the individual request is pinned to a pre-Basil version. The examples show request structure without proving live execution, account eligibility or a particular error response (raw lines 18–26, 113–119, 198–219 and 304–322).

## Related Pages

- [[stripe-usage-based-billing#Ingestion Methods]] — distinguish legacy reporting from Billing Meters.
- [[source-stripe-api-versioning#Release cadence and client defaults]] — request-level Stripe API versioning.
- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — legacy timestamps and aggregation actions.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — separate migration to Billing Meters.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-11-07|Stripe guide captured November 7, 2026]]
