---
title: "Stripe — Legacy Usage Records"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-2026-12-29.md"
  - "stripe-changelog-basil-2025-03-31-deprecate-legacy-usage-based-billing-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-legacy-2026-11-07.md"
tags: [stripe, billing, subscriptions, usage-based, usage-records]
---

## December 29, 2026 · Usage records

Stripe recommends migrating legacy Usage Records integrations to Metronome if they haven’t adopted Billing Meters. Existing Billing Meters users can continue using them.

- Report usage throughout each billing period using the Subscription Item ID. The legacy Price’s `aggregate_usage` defaults to `sum` (lines 153–157, 401–408 and 421–424).
- If your SDK deprecated UsageRecords and you need an upgrade for unrelated features, use `RawRequest` with a pre-Basil API version for legacy UsageRecords and metered Price calls. The overview gives no exact version pin (lines 11–13 and 27).

> [!warning] Contradiction
> The subscription example passes `quantity=1`, while the aggregation instructions say to omit `quantity` (lines 127–135 and 421–424). The first tier’s per-unit price also differs between the Dashboard table and API example (lines 85–90 and 112–114). The `max` example’s `unit_amount=10000`, stated USD 0.10 per word and USD 2 total for 2,000 words remain inconsistent (lines 385–399).

On November 7, 2026, Stripe recommended Metronome for new integrations and directed pay-as-you-go users to the basic billing migration guide (lines 9 and 23). On December 29, 2026, Stripe also recommends Metronome for Usage Records users who haven’t adopted Billing Meters, explicitly allows existing Meter users to continue and directs readers to the Meter migration guide if they choose it after reviewing compatibility (lines 9, 17 and 25). The pre-Basil API version pin through `RawRequest` remains unchanged (November lines 13 and 25, December lines 13 and 27).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-legacy-2026-12-29|Usage records, December 29]] · Get started, lines 15–27, especially lines 17 and 25. Upgrade your SDK, lines 11–13.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Legacy Usage Records and SDK upgrades

The November 7, 2026 [[stripe|Stripe]] guide documents the legacy Usage Records path and recommends Metronome for new integrations. For an SDK upgrade after UsageRecords deprecation in the SDK, it describes maintaining legacy UsageRecords and metered Price APIs through `RawRequest` with a pinned **pre-Basil** API version. The overview gives no exact version pin. It links separate upgrade and migration guides, including migration to basic Billing Meters for a pay-as-you-go model (raw lines 5–25).

- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — Separate November migration guide from Usage Records to Billing Meters.

- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Separate November SDK upgrade guide with dated version boundaries.

### March 2025 Basil legacy usage billing retirement

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It defines a legacy usage-based Price as `usage_type=metered` without a specified Meter and says creating one returns an error. The changelog gives no exact error code or treatment of already attached legacy Prices. The release prose bars attaching existing legacy Prices to Quotes, upcoming invoices and Subscriptions. The breaking-change list names Subscriptions, Subscription Schedules and Quotes (raw lines 9–20, 159–166).

| Removed REST surface | Listed scope |
| --- | --- |
| Usage Records | `UsageRecord` and `UsageRecordSummary` resources, their Create and List respectively, and `SubscriptionItem.usage_record_summaries`. |
| `aggregate_usage` | Plan Create and object, and the `recurring` object for Price Create and Price object. |
| `billing_thresholds` | Invoice Create Preview under `schedule_details.phases[]`, its `items[]` and `subscription_details.items[]`; Subscription Create and Update at the top level and in `items[]`, plus the Subscription object; rows labeled Subscription Item Create and Update, plus the Subscription Item object; Subscription Schedule Create, Update and object under `default_settings`, `phases[]` and `phases[].items[]`. The two Subscription Item operation labels link to parent Subscription Create and Update `items` anchors. |

The REST change table records the removals above (raw lines 32–47). The release separately lists SDK binding changes and matching upgrade versions (raw lines 49–155, 170–243). To keep using the legacy UsageRecords API after upgrading an SDK, Stripe documents calling it through `RawRequest` with a pinned pre-Basil API version (raw lines 24–28). The Meter path is covered by [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide#Prepare the Meter and report in parallel|Prepare the Meter and report in parallel]]. See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]] and [[source-stripe-usage-based-billing-thresholds-setup#Key Details|billing threshold guidance]] for their separately scoped information.

- [[source-stripe-usage-based-billing-thresholds-setup#May 2025 Basil billing thresholds restoration]] — May Basil restoration of billing_thresholds, with legacy Usage Records and aggregate_usage still outside the newer endpoint scope.

## Report and aggregate metered usage

In the legacy workflow, the merchant records and reports usage against the Subscription Item ID. Stripe uses those records for billing. The guide’s tiered example uses a metered monthly Price and a graduated fixed-plus-usage model. In Test Clocks, align usage-record timestamps to the simulated clock’s window. Usage during a free trial is excluded from the later charge. An incomplete Subscription becomes `incomplete_expired` if the initial payment is unsuccessful and no successful payment occurs within 23 hours of creation. `past_due` does not guarantee another payment attempt. `active` can coexist with outstanding invoices depending on the status resolution setting (raw lines 27–68, 81–135 and 151–188).

| Legacy Price `aggregate_usage` | Documented billing input |
| --- | --- |
| `sum` (default) | Sum of the period’s usage records. |
| `last_during_period` | Most recent record in the current period, or zero if absent. |
| `last_ever` | Most recent record, including a prior period when the current period has none, or zero if none exists. |
| `max` | Largest record in the billing period, or zero if absent. |

Choose the Usage Records API’s `action` for the way usage is recorded. `transform_quantity` can divide measured usage and round before pricing. The example divides minutes by 60 and rounds up, billing 150 minutes as three hours (raw lines 383–426 and 428–458).

> [!warning] Contradiction
> The graduated-price table gives zero per-unit cost in the first tier, while the Price cURL fixture sets its `unit_amount` to 10. The early Subscription example passes `quantity=1`, while the later aggregation instructions say to omit `quantity`. Separately, the `max` Price command sets `unit_amount=10000` in USD, while the prose states 2,000 words and 0.10 USD per word and reports a USD 2 invoice. Preserve these as fixture discrepancies and use the stated aggregation definitions for the legacy modes (raw lines 83–88, 104–133 and 383–426).

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Separate legacy Pricing Models guide and its mixed licensed and metered examples.

- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Separate legacy Usage Record submission, monitor and time-window guide.

## Cancellation and a price-change preview

Shortening a service period can bill usage accrued during the shorter period. Undo `cancel_at_period_end` before the cancellation takes effect by setting it to false. A completed cancellation is terminal and requires a new Subscription on the existing Customer record to resume selling. A Subscription that cancels at period end includes metered usage on the final invoice. For a price-change estimate, the preview request marks the old item deleted with `clear_usage: true` and supplies a replacement Price. The preview leaves those changes unapplied (raw lines 192–202 and 233–263).

## Legacy billing thresholds

A monetary threshold applies to a Subscription and a usage threshold to a Subscription Item, one of each per relevant object. A threshold invoice can occur mid-period without resetting the billing cycle anchor by default. Optional reset acts like period rollover and is unavailable with `aggregate_usage=last_ever`. The guide lists a positive monetary threshold in minor units, with a stated minimum of 50 currency units. Monetary thresholds must exceed the sum of flat rates on metered items. The Dashboard can set monetary thresholds. The guide uses the API for item usage thresholds (raw lines 265–312 and 372–381).

Tiers persist across threshold invoices until the period ends or the configured anchor resets. A lower volume-tier price after a threshold invoice can reprice all usage and produce a negative adjustment. The guide illustrates carrying a resulting credit to the customer’s balance at period end. Trials and the 24 hours before subscription end are excluded from threshold evaluation. For monetary thresholds, the calculation includes discounts and applicable prorations and excludes tax. Invoice timing may lag the threshold and amounts or usage can exceed it (raw lines 314–381).

## Related Pages

- [[stripe-usage-based-billing#Definition]] — basic Billing Meters, legacy Usage Records and Metronome.
- [[source-stripe-usage-based-billing-how-it-works#November 2026 usage-based billing routes]] — modern product-selection guide and migration navigation.
- [[source-stripe-usage-based-billing-thresholds-setup#Key Details]] — separate threshold guidance.
- [[source-stripe-subscriptions-change-price#Usage and zero-amount cases]] — price updates and distinct usage handling.
- [[source-stripe-billing-subscriptions-quantities#Licensed quantity, tiers and transformation]] — quantity and metered Price calculation.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-legacy-2026-12-29|December 29, 2026 · Usage records]]

- [[raw/stripe-changelog-basil-2025-03-31-deprecate-legacy-usage-based-billing-2026-11-07|March 31, 2025 Basil legacy usage-based billing changelog]]
- [[raw/stripe-billing-subscriptions-usage-based-legacy-2026-11-07|Stripe guide captured November 7, 2026]]
