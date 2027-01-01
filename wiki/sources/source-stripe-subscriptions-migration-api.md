---
title: "Stripe — Migrate Subscriptions Using Stripe APIs"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/billing/subscriptions/import-subscriptions"
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-import-subscriptions-2026-12-29.md"
  - "stripe-billing-subscriptions-import-subscriptions-2026-11-07.md"
  - "stripe-subscriptions-migration-api-2026.md"
tags: [stripe, subscriptions, migration, api, subscription-schedules, legacy-pricing, test-clocks]
---

## December 29, 2026 · Migrate subscriptions to Stripe Billing using Stripe APIs

Use `items.price_data.unit_amount_decimal` for decimal legacy prices when migrating subscriptions to Stripe Billing. The December guide clarifies that `recurring` describes billing frequency and places the amount alongside it.

- Import customers and prepare prices before creating subscriptions. Map customer and price IDs and preserve the remaining term through `billing_cycle_anchor` and `start_date`. For legacy plans that must continue, create a placeholder product and use `items.price_data` to override existing legacy prices.
- For automatic collection, set a default payment method before creating subscriptions. Complete any third-party PAN import first. Stripe-to-Stripe migrations do not require a payments data import.
- Test the pricing import in a sandbox at least once before live mode. Remap IDs after wiping sandbox data and when moving to live mode. Stripe recommends the `Subscription Schedules` API and describes it as the only way to schedule monthly subscriptions more than 30 days ahead. Listing subscriptions confirms existence only.

> [!warning] Contradiction
> Both captures describe a schedule starting June 1, 2022 at 00:00 UTC, but `start_date=1654066801` represents 07:00:01 UTC that day. The intended time remains unresolved (lines 117–125 in both captures).

On 2026-11-07, lines 93–96 described `recurring` as covering amount and frequency and labeled the decimal field `recurring.unit_amount_decimal`. On 2026-12-29, lines 93–96 describe frequency alone and label the field `unit_amount_decimal` directly under `price_data`. Both captures linked to the same decimal field at line 96 and showed `unit_amount` outside `recurring` at lines 39–41. This clarifies the documented nesting without establishing an API behavior change. The customer argument gained quotation marks at line 36 and the testing heading changed at line 102. The import instructions remain unchanged.

Evidence — [[raw/stripe-billing-subscriptions-import-subscriptions-2026-12-29|Migrate subscriptions to Stripe Billing using Stripe APIs, December 29]] · Prepare legacy prices, lines 85–96, especially the `recurring` and `unit_amount_decimal` rows at lines 93 and 96. Compare the `items.price_data` example under Manage legacy products and prices, lines 33–42.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

API-based guide for migrating subscriptions from another processor, an in-house system, or an existing Stripe account into Stripe Billing. Prepare customers and prices, map source IDs and billing dates, test in a sandbox, and create Subscription or Subscription Schedule objects. Schedules are recommended for future starts and phase controls; the guide does not establish that any particular migration has run or collected payment.

## Key Patterns

**Prerequisites**: Review migration stages and set up a Stripe Billing integration once. Request a payments-data/PAN import when moving from another processor; this is unnecessary for Stripe-to-Stripe migration. For third-party card data, complete the PAN import before setting default payment methods. These are instructions, not evidence that an import occurred.

**Automatic collection**: Customers the merchant wants to charge automatically need a default payment source; without one, subscription invoices cannot collect payment. Create or retrieve a PaymentMethod, attach it to the Customer if needed, then set `invoice_settings.default_payment_method` on the applicable Customer. An attached method that only lacks default status need not be recreated. This prerequisite was explicit in the 2026-11-07 capture, not in the earlier prerequisite list.

**Legacy pricing (conditional)**: If legacy plans must continue, create a placeholder product such as `Legacy plan` and use `items.price_data` where needed to override the legacy price. The 2026-05-12 Node.js example and the 2026-11-07 curl example illustrate this pattern; it is not a universal migration prerequisite. The newer legacy-price table states a maximum recurring interval of 3 years, 36 months, or 156 weeks; it also says to set only one of `unit_amount` and `unit_amount_decimal`. This is the captured documentation limit, not a validated account or API-version result.

**Identity and mid-cycle continuity**: Map source customer IDs to Stripe Customer IDs and source price IDs to Stripe Price IDs. Align a schedule's `current_phase.start_date`, `billing_cycle_anchor`, and `start_date` with the remaining source term. Preserve relevant third-party metadata and tax IDs or settings as appropriate.

**Subscription creation**: The Subscription API can create subscriptions, while the guide recommends Subscription Schedules for future starts, including monthly subscriptions more than 30 days ahead, and for phase-specific tax, collection, and coupon settings. A future start permits review before production billing; it does not prove that a scheduled subscription has started.

**Sandbox validation**: Run the pricing-model import in a sandbox before live mode. Remap script IDs after wiping sandbox data and when moving to live mode because price IDs differ. Test clocks simulate time progression in the sandbox; this capture does not demonstrate a production billing outcome.

- [[source-stripe-api-test-clocks]] — Billing Test Clocks API family and sandbox time advancement.

- [[source-stripe-api-test-clocks-object]] — Test Clock object states and scheduled deletion.

- [[source-stripe-api-test-clocks-advance]] — Advance Billing Test Clocks through the dedicated sandbox mutation.

- [[source-stripe-api-test-clocks-create]] — Create a Test Clock for the documented sandbox simulation workflow.

- [[raw/stripe-api-test-clocks-retrieve-2026-11-07]] — Retrieve the Billing Test Clock by ID to inspect its lifecycle state.

**Existence check**: Listing Subscriptions with a `created` filter checks whether Subscription objects exist. It does not by itself verify source-to-Stripe mapping, schedule start, invoice payment, collectability, or completed reconciliation. The older Node.js `stripe.subscriptions.list({ created: { gt: timestamp } })` and newer curl call express the same narrow check.

> [!warning] Contradiction
> The 2026-05-12 raw guide states a maximum legacy-price interval of 1 year (12 months or 52 weeks), while the 2026-11-07 capture states 3 years (36 months or 156 weeks). Retain the old statement as dated evidence; do not treat either captured table as live account validation. Both captures also label their schedule example as June 1, 2022 at 00:00 UTC (the newer prose says May 31 at 17:00 GMT-7), but both retain `start_date=1654066801`, which resolves to June 1, 2022 at 07:00:01 UTC. The intended example time remains unresolved; preserve the literal timestamp and do not infer changed scheduling behavior from the prose revision.

- [[source-stripe-api-plans-create]] — Legacy Plan Create endpoint. Inline migration price_data follows the separate migration guide.

- [[source-stripe-get-started-data-migrations-supplementary-data#Encrypt PCI supplementary data]] — Supplementary migration data protection and authorized status workflow.

## Related Pages

- [[stripe]] — company page
- [[stripe-subscriptions]] — concept page
- [[source-stripe-subscriptions-migration-toolkit]] — toolkit (no-code) migration

## Raw Sources

- [[raw/stripe-billing-subscriptions-import-subscriptions-2026-12-29|December 29, 2026 · Migrate subscriptions to Stripe Billing using Stripe APIs]]

- [[raw/stripe-billing-subscriptions-import-subscriptions-2026-11-07]] — 2026-11-07 guide, including the default-payment-source prerequisite, curl examples, and three-year table (142 lines)
- [[raw/stripe-subscriptions-migration-api-2026]] — 2026-05-12 guide, including the Node.js examples and one-year table (160 lines)
