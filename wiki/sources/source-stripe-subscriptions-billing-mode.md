---
title: "Stripe — Flexible Billing Mode for Subscriptions"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/billing-mode"
raw_files:
  - "stripe-changelog-basil-2025-08-27-3p-tax-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-billing-mode-default-flexible-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-itemize-proration-discount-amounts-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-subscriptions-billing-mode-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-migrate-subscription-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-billing-mode-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-billing-mode-hash-2026-11-07.md"
  - "stripe-billing-subscriptions-billing-mode-2026-11-07.md"
  - "stripe-subscriptions-billing-mode-2026.md"
tags: [stripe, subscriptions, flexible-billing, billing-mode, proration-discounts, api-version]
---

## Overview

Stripe's subscription billing mode guide documents the `classic` and `flexible` modes, their version-dependent defaults, creation and migration routes, and proration discount display. The 2026-11-07 capture expands the post-migration and subscription-schedule guidance. The 2026-05-13 capture remains historical evidence for the already documented default and prospective-migration rules. [[stripe-subscriptions]] is the central concept; [[stripe]] is the company route.

## Key facts

- Flexible is recommended for new Billing users, but not required. Classic remains for backward compatibility. A subscription cannot be migrated from flexible back to classic.
- When an API request omits `billing_mode`, the guide documents `flexible` for `2025-08-27.preview` and later preview versions, or `2025-09-30.clover` GA and later GA versions; all other API versions default to `classic`. Upgrading to the cited GA version changes the default for new subscriptions, so integrations that need classic must set it explicitly.
- Dashboard creation or classic-to-flexible updating is described as possible regardless of the integration API version; full modification in the API requires `2025-06-30.basil` or later. The Dashboard default setting governs new Dashboard-created subscriptions and Dashboard-generated Payment Links and Pricing Tables, not API-created subscriptions or migrations. API-version default logic separately governs subscriptions from API-created Payment Links and Pricing Tables. The guide's general basil prerequisite should be read with this Dashboard/full-API distinction.
- Flexible billing can be selected on subscription creation or through the `/v1/subscriptions/{id}/migrate` API for an existing classic subscription. The May Node and November curl examples are dated examples, not evidence of a performed migration. The guide also points to Checkout Sessions, Subscription Schedules, and Quotes as creation routes.
- Migration changes behavior only for new activity. Pre-migration resources, including pending proration invoice items, are not recalculated. The November guide adds that credit prorations use the original debited amount, usage-based billing uses the price effective when usage was reported, and the billing cycle anchor is never automatically reset.
- For a subscription with an active schedule, the November guide directs migration through the migrate API; the Dashboard does not support this case, and API migration updates the schedule's `billing_mode` automatically. An unstarted schedule with no active subscription cannot be migrated; cancel and recreate it with `billing_mode` set to `flexible`. When creating a schedule with `from_subscription`, omit `billing_mode` if the subscription already has one: the schedule inherits it, and specifying it produces an error.
- For flexible subscriptions, `proration_discounts=itemized` (recommended) displays gross proration amounts and discount amounts; `included` preserves the older net-amount, zero-discount-amount display. Setting itemized requires API version `2025-06-30.basil` or later and a create or migrate route.

- [[raw/stripe-changelog-basil-2025-08-27-billing-mode-default-flexible-2026-11-07]] — 2025-08-27.preview reference. Dated preview flexible-billing default and distinct later Clover rollout.

### September 2025 Clover itemized proration discounts

The September 30, 2025 Clover note documents `billing_mode.flexible.proration_discounts=itemized` for flexible-mode subscriptions. It lists Subscription Create, Subscription Schedule Create, Quote Create, Checkout Session Create, Invoice Create Preview, and Subscription Migrate. The illustrative Create request gives `included` as the default for `proration_discounts`. Stripe says a subscription cannot revert from `itemized` to `included`. Existing invoices retain the representation used when created, and one invoice can mix included and itemized lines when a subscription migrates between creating prorations. The release gives no starting-mode condition for that example. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. See the guide’s separate Basil version floor above.

- [[source-stripe-api-invoice-line-item-object|Proration Line Item]]. In `included`, `amount` is net, item-level discounts are missing, and group discounts can appear with zero amounts. In `itemized`, `amount` is gross and `discount_amounts` includes actual applied discounts.
- [[source-stripe-api-invoiceitems-object|Invoice Item]]. `amount` is net in `included` and gross in `itemized`. The changelog table defines `net_amount` as net for non-discountable invoice items and null otherwise in either mode. `proration_details` shows discounts with zero amounts in included mode and actual amounts in itemized mode. Stripe directs existing net-amount readers to `net_amount`, subject to that field’s nullable scope.
- [[source-stripe-api-invoices-object|Invoice]]. In `included`, `subtotal` incorporates net prorations and the summary excludes proration discounts from the totals. The example still shows a group discount ID with zero amount. In `itemized`, `total_discount_amounts` includes the proration discounts, while `subtotal` reflects item-level discounts and applies group discounts separately.

The illustrative $10 debit proration has a $1 item discount and a $2 group discount. It shows included line and invoice item amounts of 700 and invoice subtotal 700. In itemized mode, the line and invoice item amounts are 1,000, Invoice Item `net_amount` is 700, and Invoice `subtotal` is 900, all in minor units. See [[source-stripe-subscriptions-prorations|Subscription prorations]] for the separate calculation guide.

### April 2025 flexible billing preview

The April 30, 2025 preview introduced `billing_mode` for creating Subscriptions, Invoice Previews, Checkout Sessions, and Subscription Schedules. The REST table places it in Checkout Session Create `subscription_data`, Invoice Create Preview `schedule_details` and `subscription_details`, and Quote Create `subscription_data`, as well as directly on Subscription Create and Subscription Schedule Create. The same table lists the field on Quote `subscription_data`, Quote Preview Subscription Schedule, Subscription Schedule, and Subscription resources. The direct REST version was `Stripe-Version: 2025-04-30.preview`. (April raw lines 9, 25–40 and 84–93.)

The April comparison says classic credit prorations use current price, tax, and quantity and the last discounts used. Flexible uses the original debit, including its taxes, and issues no credit proration if there was no debit. On re-entering a trial, classic retains `trial_start` and flexible records the latest start. Setting `cancel_at` before the next cycle resets the classic billing cycle anchor to `cancel_at`. Moving from all 0 USD prices to at least one price above 0 USD, or switching to a price with a different recurring interval, resets the classic anchor to the current time. Flexible leaves the anchor unchanged in all three cases. (April raw lines 11–21.) See [[source-stripe-subscriptions-billing-mode-compare#Billing cycle anchor and prorations|Billing cycle anchor and prorations]] for the later implementation comparison. The Key facts above cover later defaulting and migration guidance.

### June 2025 Basil flexible billing launch and migration

At the `2025-06-30.basil` launch, `classic` remained the default for new and existing subscriptions. Set `billing_mode[type]=flexible` to opt in during Subscription, Invoice Preview, Checkout Session, Quote, or Subscription Schedule creation. The REST row places the option under Checkout and Quote Create `subscription_data` and under Invoice Create Preview `schedule_details` or `subscription_details`. It also lists fields on the Subscription and Subscription Schedule objects and on Quote `subscription_data`. An existing classic subscription could opt in via the dedicated migrate endpoint with `billing_mode[type]=flexible`. That migration is one-way. The SDK upgrade instructions’ 72-hour Workbench API-version rollback is a separate operation. (June raw lines 7–13, 48–70, 148 and 162.)

- **Proration and metered items.** Flexible credits use the original debited amount and historical taxes and discounts. Discounts are allocated proportionally across subscription items for prorations. Adding metered items omits zero-value lines and omits the invoice if it would be empty. Usage uses the price effective when reported. Removing a metered item by API or at a phase transition generates an invoice item for unbilled usage, and a cycle during a phase transition produces a single invoice for the documented metered-item case. (Lines 15–26.)
- **Dates, trials and updates.** Flexible avoids the listed implicit anchor resets, such as setting `cancel_at` or switching to a nonzero price. On creation, `proration_behavior` can suppress prorations when `cancel_at` truncates the first period. Backdating generates a line item per billing period and uses `backdate_start_date` as the anchor unless set explicitly. The table describes using the latest trial start for a second trial, preserving `trial_end` when moving `cancel_at` before it, uniform trial-line descriptions, and billing only trial changes. Invoices for updates include all available pending invoice items. (Lines 27–37.)
- **Launch incompatibilities.** The changelog lists HTTP 400 on subscription Create or Update with flexible enabled for prebilling preview, billing thresholds, legacy usage-based billing, legacy third-party tax using `pay_immediately=false`, legacy `max_occurrences`, and subscription-specific `retry_settings` preview. These are the June launch conditions. See [[source-stripe-subscriptions-billing-mode-compare#Key differences|the later mode comparison]] for newer guidance. (Lines 39–46.)

- [[source-stripe-usage-based-billing-thresholds-setup#May 2025 Basil billing thresholds restoration]] — Separate May Basil billing_thresholds restoration and general operation map.

- [[source-stripe-usage-based-billing-thresholds-setup#July 2025 Basil flexible-billing thresholds]] — 2025-07-30.basil reference. Dated thresholds support with flexible billing.

### August 2025 Basil flexible billing third-party tax

The August 27, 2025 Basil changelog documents using third-party tax apps to calculate tax for subscriptions configured with flexible billing. Stripe says flexible Subscription Create and Update no longer return HTTP 400 for this compatibility issue when using a third-party tax app. The direct upgrade header is `Stripe-Version: 2025-08-27.basil`. The release leaves provider setup, other validation and the full `pay_immediately` scope unspecified. Read the June launch conditions above and separate Accounts v2 preview guidance in their own version scopes. (Changelog raw lines 7–24.)

### September 2025 Clover flexible billing default

The September 30, 2025 Clover release makes `flexible` the default for new API-created subscriptions on `2025-09-30.clover` and later GA versions. Older GA requests default to `classic`, and `billing_mode.type=classic` explicitly selects it. The separate [[raw/stripe-changelog-basil-2025-08-27-billing-mode-default-flexible-2026-11-07|August 27 preview announcement]] documents its own flexible default on `2025-08-27.preview` (August raw lines 9–26 and 28–37).

Stripe calls the default change breaking because flexible billing changes subscription behavior and invoice calculations. It lists Subscription Create, Invoice Create Preview, Subscription Schedule Create, Quote Create, and subscriptions created through the Checkout Session and Payment Link APIs. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`.

Dashboard defaults are configured separately in Billing Settings. New users who have never created a subscription in live or test mode see only `flexible`. Existing users see both modes with `classic` selected by default. Billing Settings can change the editor default, hide classic, and configure Payment Links and Pricing Tables. The announcement gives no individual account setting, existing-subscription migration result, or invoice example.

## Detail locators

- Two modes, recommendation, nonmandatory adoption, and one-way migration: November raw lines 9–24; May raw lines 8–23.
- Dashboard versus API version authority and defaults: November lines 28–69; May lines 27–68. For Dashboard creation, the November editor places Billing mode under **Billing and payment collection** (lines 41–46); for Dashboard migration, under **Advanced settings** (lines 520–523). The May UI steps differ (lines 40–45 and 498–501).
- Dated creation request and response examples: November lines 71–510 (curl); May lines 70–488 (Node). The illustrated subscription remains incomplete, its invoice open, and its PaymentIntent requires confirmation (November lines 431, 447, 498); the example proves no successful payment.
- Migration route, prospective effect, and expanded consequences: November lines 512–570; May lines 490–536. Both captures describe the prospective/no-recalculation boundary. Both also say `billing_mode.updated_at` in migration prose while labeling the response example `billing_mode_details.updated_at` (November lines 529 and 541–549; May lines 507 and 525–535). That inconsistency does not establish a response-field contract.
- Active and unstarted schedule cases, plus inheritance and `from_subscription` error: November lines 572–578; May line 540 covers the inheritance/error case only.
- Itemized versus included proration discount display and API floor: November lines 580–603; May lines 542–578.

- [[raw/stripe-api-subscriptions-migrate-2026-11-07]] — Migrate Subscription billing mode through the dedicated endpoint.

### May 2025 preview flexible subscription migration

The `2025-05-28.preview` release added `/v1/subscriptions/:subscription/migrate` to move an existing subscription from `classic` to `flexible`. The announcement describes passing `billing_mode: flexible` for that request. It added `billing_mode_details` on the Subscription object and names the migration timestamp `billing_mode_details.updated_at`. The REST upgrade specifies `Stripe-Version: 2025-05-28.preview`. (May changelog raw lines 7–29 and 101–110.)

The separately versioned [[raw/stripe-api-subscriptions-migrate-2026-11-07|November Migrate API reference]] declares `billing_mode` a required object. Its Endive curl example sends `billing_mode[type]=flexible` and its response illustrates `billing_mode_details.updated_at`. That example agrees with the May 2025 timestamp name. The dated guide prose and sample still differ on the timestamp, as described above. (November API raw lines 24–31, 45–49 and 177–187.)

### June 2025 preview billing mode object migration

The breaking `2025-06-30.preview` change replaces the `billing_mode` strings `classic` and `flexible` with an object containing `type`. The Subscription response loses `billing_mode_details`; the before-and-after illustration moves `billing_mode_details.updated_at` to `billing_mode.updated_at`. The direct REST upgrade header used `Stripe-Version: 2025-06-30.preview`. This is a preview serialization change. It leaves the later guide timestamp discrepancy described above unresolved. (June raw lines 7–39, 51–55 and 150–159.)

The REST table separates the following changes (June raw lines 57–62).

- **Creation and preview requests.** Checkout Session Create `subscription_data`, Invoice Create Preview `schedule_details` and `subscription_details`, Quote Create `subscription_data`, Subscription Create, and Subscription Schedule Create move from the two-value string enum to `billing_mode` object input.
- **Object fields.** Quote `subscription_data.billing_mode` moves to the `billing_mode` object. QuotePreviewSubscriptionSchedule, Subscription, and SubscriptionSchedule `billing_mode` move to `SubscriptionsResourceBillingMode`. These four field entries are the ones listed as changing from optional to required.
- **Migration request.** Subscription Migrate `billing_mode` changes separately from the literal `flexible` to `billing_mode_migrate`. That input change governs how a caller requests migration. It establishes no change to the default mode or result of an individual migration.

## Related

- [[stripe-subscriptions]] — central subscriptions concept
- [[source-stripe-subscriptions-billing-mode-compare]] — mode comparison
- [[source-stripe-subscriptions-mixed-interval]] — mixed intervals
- [[stripe]] — company

## Raw Sources

- [[raw/stripe-changelog-basil-2025-08-27-3p-tax-2026-11-07|August 27, 2025 Basil flexible billing third-party tax changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-billing-mode-default-flexible-2026-11-07|September 30, 2025 Clover flexible billing default changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-itemize-proration-discount-amounts-2026-11-07|September 30, 2025 Clover itemized proration discounts changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-subscriptions-billing-mode-2026-11-07|April 30, 2025 flexible subscription billing mode preview]]
- [[raw/stripe-changelog-basil-2025-05-28-migrate-subscription-2026-11-07|May 28, 2025 flexible subscription migration preview changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-billing-mode-2026-11-07|June 30, 2025 Basil flexible billing launch changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-billing-mode-hash-2026-11-07|June 30, 2025 preview billing mode object migration changelog]]
- [[raw/stripe-billing-subscriptions-billing-mode-2026-11-07|Stripe billing mode guide, captured 2026-11-07]] — complete guide, 1023 lines
- [[raw/stripe-subscriptions-billing-mode-2026|Stripe billing mode guide, captured 2026-05-13]] — prior complete guide, 966 lines
