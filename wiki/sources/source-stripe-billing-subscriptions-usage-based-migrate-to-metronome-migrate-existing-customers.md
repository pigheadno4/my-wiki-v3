---
title: "Stripe — Migrate Existing Customers to Metronome"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/migrate-to-metronome/migrate-existing-customers"
raw_files:
  - "stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers-2026-11-07.md"
tags: [stripe, metronome, billing, usage-based, migration]
---

## Prepare customer and contract records

The November 7, 2026 [[stripe|Stripe]] guide moves existing basic usage-based billing customers to Metronome. Create a Metronome Customer with the linked `stripe_customer_id` and an ingest alias for the internal customer ID. Set the customer unbillable using `setBillableStatus` and configure Stripe as its billing provider. Create contracts using the standard rate card and original Stripe Subscription start date. In the parallel-run setup start invoice generation at the beginning of that run, reflect migrated credits or commits, and use the configured Stripe billing provider (raw lines 7–29).

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up#Stripe connection and customer billing handoff]] — This existing-customer guide first sets the customer unbillable before configuring the provider. The separate new-customer setup guide leaves the provider unset until ready for live billing and after basic Stripe usage-based billing stops charging.

## Validate in parallel or switch at period end

**Month-boundary parallel run, recommended.** Send usage to both systems. Keep the Stripe Subscriptions active and invoice normally. Metronome generates unbillable parity invoices that stay in Metronome. Compare the two totals before cutover. If recorded usage appears without invoice charges, inspect how the event property values match the Rate Card’s pricing group keys (raw lines 31–47).

**Hard cutover.** End the Stripe Subscriptions at the end of the current period using a Subscription Schedule or a Subscription update with `cancel_at_period_end=true`. Schedule Metronome billability from the start of the next period and stop the Stripe event feed. Metronome generates invoices for the new period and pushes them to Stripe for collection. Post-cutover, the guide permits leaving Stripe Meters dormant or removing their configuration, archives unused Prices, switches reporting and alerting flags, and retires the dual-write pipeline (raw lines 49–67).

## Recreate remaining Stripe credit balances

Active Credit Grants are recreated manually. The Credit Grant object holds the original grant amount. Fetch **remaining** balances using `GET /v1/billing/credit_balance_summary` before cutover. Create matching commits or credits on the relevant Metronome Contract with the remaining amount, priority, expiration and applicability. A Stripe `paid` grant maps to a Prepaid Commit with an invoice schedule. A `promotional` grant maps to a complimentary Credit without one. The guide describes Metronome taking over drawdown against its usage invoices after cutover (raw lines 69–86).

- [[raw/stripe-api-billing-credit-balance-summary-retrieve-2026-11-07]] — Separate November Credit Balance Summary retrieval reference.

## Threshold billing and auto-recharge

The optional threshold flow starts with auto-recharge disabled through the parallel run and parity validation. At cutover, end the Stripe Subscription, migrate the remaining balance into a Metronome Commit, enable auto-recharge and set the Customer billable. This sequence is specific to the threshold branch. Metronome ignores unbillable status when contract auto-recharge is enabled, so the guide says to enable it only when ready to go live (raw lines 88–100).

> [!warning] Contradiction
> The optional threshold branch puts auto-recharge before billable status. The separate Stripe deployment checklist puts it after billable status. The guides give these sequences in different contexts. See [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy#Production parity and cutover]].

The guide routes to separate testing and deployment instructions and does not specify atomic cutover, rollback, historical invoice transfer or observed migration results (raw lines 41–43 and 102–104).

## Related Pages

- [[stripe-usage-based-billing#Credit Grants]] — Stripe credit grants and balances.
- [[source-stripe-subscriptions-cancel#Cancellation paths]] — Subscription cancellation.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — design and integration-pattern decisions.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — choose scope and migration strategy.
- [[metronome-spend-threshold-billing#Configuration and lifecycle]] — Metronome threshold billing and auto-recharge.
- [[source-metronome-integrations-invoice-integrations-stripe]] — Stripe invoice and collection integration.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers-2026-11-07|Stripe guide captured November 7, 2026]]
