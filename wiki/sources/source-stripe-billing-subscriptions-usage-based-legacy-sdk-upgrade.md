---
title: "Stripe — Upgrade the SDK While Keeping Legacy Usage Records"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/sdk-upgrade"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-11-07.md"
tags: [stripe, billing, usage-records, api-versioning, sdk]
---

## December 29, 2026 · Upgrade your SDK without migrating from usage records

Stripe documents a temporary way to upgrade an SDK while retaining legacy `UsageRecords` in classic billing mode. For usage records users who haven’t adopted Billing Meters, Stripe now recommends migrating to Metronome.

- The SDK must support `RawRequest`, and legacy Prices must have `recurring.usage_type=metered` with no `recurring.meter` value.
- Pin each affected request to a pre-Basil API version. The examples use `2025-02-24.acacia` for reporting usage, reading summaries and creating or updating subscriptions with legacy metered Prices. Basil and later block those subscription operations without a version pin.
- Stripe says existing Billing Meters integrations remain fully supported. Review feature and product compatibility before choosing a migration destination.

On November 7, 2026, Stripe linked directly to the Billing Meters migration guide (lines 9–16). On December 29, 2026, Stripe recommends Metronome for usage records users who haven’t adopted Billing Meters and retains the Billing Meters migration guide for those who choose it after reviewing compatibility (lines 9–18). The temporary workaround is unchanged. Revised customer and Price ID placeholders in the subscription examples do not change the documented requests (November 7, lines 206–219 and 312–323, December 29, lines 208–221 and 314–325).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-12-29|Upgrade your SDK without migrating from usage records, December 29]] · December 29, 2026, lines 9–18 cover migration choices and prerequisites. Lines 20–113 cover reporting usage, 115–198 reading summaries, 200–304 creating subscriptions and 306–395 updating subscriptions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-12-29|December 29, 2026 · Upgrade your SDK without migrating from usage records]]

- [[raw/stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-11-07|Stripe guide captured November 7, 2026]]
