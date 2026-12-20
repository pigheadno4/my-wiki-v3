---
title: "Stripe — Advanced Billing Test Clock Simulations"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/testing/test-clocks/api-advanced-usage"
raw_files:
  - "stripe-billing-testing-test-clocks-api-advanced-usage-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, sandbox]
---

## Create and attach a sandbox simulation

The November 7, 2026 [[stripe|Stripe]] guide describes [[stripe-billing-test-clocks|Test Clocks]] for advancing simulated billing time in the Dashboard or API. Create the clock first with Unix-epoch `frozen_time`. For a new simulation the start can be past or future, and advances move forward only. The Dashboard setup adds new customers, up to three. A simulation allows three subscriptions including schedules per customer, and ten unattached quotes (raw lines 24–81 and 452–458).

The API can create a clock for an existing Customer within the object limits, with no configured Automations and a starting time that is not in the past. Attachment is permanent (raw lines 460–468).

For Customers v1, set `test_clock` on creation. For a customer-configured Account v2, set the clock ID when first adding the customer configuration, at Account creation or update. The v2 walkthrough attaches a PaymentMethod through a SetupIntent or PaymentIntent using `customer_account`, then updates the Account's default. The Account Update fixture uses `2026-04-22.preview`. The guide describes Accounts v2 as generally available for Connect and public preview for others, with a preview version required for preview participants. A subscription inherits the clock from its customer (raw lines 83–179).

## Advance, observe and clean up

Advance by up to two of the shortest service periods determined by the recurring price. Without subscriptions or schedules, this guide permits up to two years from initial frozen time. A successful advance request precedes completion. Poll the clock or listen for `test_helpers.test_clock.advancing` and `test_helpers.test_clock.ready`. After updates, advance and check the expected Billing lifecycle effects again (raw lines 181–237).

Simulations automatically delete after 30 days. Finish simulation in Dashboard or delete the clock through the API when done. The general cleanup section says deletion removes associated test customers and cancels their subscriptions. The existing-Customer subsection says the customer and all subscriptions are deleted. The wording leaves subscription-record persistence unresolved. The guide scopes simulation and cleanup to sandboxes (raw lines 239–260 and 460–468).

## Visibility, rate limits and delayed bank debits

Unfiltered list methods can omit clock-generated objects. The needed filter is resource-specific. The guide gives Customer List by `test_clock` and invoices filtered by customer, test clock or subscription. Repeated subscription updates at the same frozen time can hit rate limits. The guide advises advancing by a few minutes before additional requests and lists 10 new invoices per minute, 20 per day and 200 quantity updates per hour, each per subscription (raw lines 157–159 and 470–488).

The guide says bank debits are collected after advancement. Its failure test uses a failing `us_bank_account` and **Cancel subscription after all payment retries fail**. The subscription can still be `active` when the clock finishes. Watch `invoice.payment_failed` for the later payment failure and `customer.subscription.deleted` for cancellation (raw lines 490–504).

## Renewal, proration and trial fixtures

The renewal example advances to the next billing date and then through the illustrated draft period. The trial example covers `trialing`, a zero-value invoice, the configured trial-ending notification window, and payment-dependent activation (raw lines 262–357 and 398–450).

The mid-cycle upgrade example says `proration_behavior=always_invoice` creates an invoice and attempts payment on update. The subsequent prose says no invoice has been generated at that point, and shows prorations on a later draft invoice. The capture does not reconcile the timing within the walkthrough (raw lines 359–396). Use the separately scoped Subscription Update and pending-update references for operation details.

## Related Pages

- [[stripe-billing-test-clocks#Creation and advancement]] — Test Clock concept and endpoint routes.
- [[source-stripe-api-test-clocks-create]] and [[source-stripe-api-test-clocks-advance]] — exact creation and advance API contracts.
- [[source-stripe-billing-testing]] — general Billing test scenarios.
- [[source-stripe-billing-test-subscription-cleanup]] — teardown and Dashboard bulk cleanup.
- [[source-stripe-subscriptions-modify#Pending updates]] — subscription-update operation scope.

## Raw Sources

- [[raw/stripe-billing-testing-test-clocks-api-advanced-usage-2026-11-07|Stripe — Advanced Billing Test Clock Simulations, captured November 7, 2026]]
