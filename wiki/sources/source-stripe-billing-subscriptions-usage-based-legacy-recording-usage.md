---
title: "Stripe — Record Usage with Legacy Usage Records"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/recording-usage"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-11-07.md"
tags: [stripe, billing, usage-records, subscriptions, metered-pricing]
---

## December 29, 2026 · Record usage for billing

Stripe recommends migrating legacy usage records to Metronome if you haven’t adopted Billing Meters. Existing Billing Meters users can continue using them.

- Report usage through `POST /v1/subscription_items/{id}/usage_records` with the quantity and timestamp. Use idempotency keys to prevent duplicate reports. The default `increment` assumes contemporaneous reporting with `aggregate_usage=sum`. Use `set` for self-aggregated usage with `last_during_period` or `last_ever`.
- Keep timestamps within the current billing period. Only `sum` has an unguaranteed clock-drift allowance for the preceding period’s last few minutes during the new period’s first few minutes. Stripe adds that usage to the previous invoice if still unfinalized, otherwise to the current period. After the allowance expires, prior-period reports fail.
- The legacy guide cites 100 Stripe API calls per second per account, with an increase to 200 available on request. It suggests bundling usage at higher volumes. Invoice previews show the subscription item’s usage as `quantity`, which can lag during processing.

On November 7, 2026, the guide linked to updated usage-based billing documentation and a migration guide without naming a preferred destination (lines 9–11). On December 29, 2026, Stripe explicitly recommends Metronome for usage-record users who haven’t adopted Billing Meters and says existing Billing Meters users can continue using them (line 9). The reporting and preview instructions remain equivalent. The changed example timestamp and shell quoting introduce no documented contract change (November 7 lines 13–53, December 29 lines 11–51).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-12-29|Record usage for billing, December 29]] · December 29, 2026, line 9 for migration guidance, lines 11–33 for reporting and rate limits, lines 35–41 for clock drift and lines 43–51 for invoice previews.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-12-29|December 29, 2026 · Record usage for billing]]

- [[raw/stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-11-07|Stripe guide captured November 7, 2026]]
