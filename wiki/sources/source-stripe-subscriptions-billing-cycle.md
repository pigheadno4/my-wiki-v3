---
title: "Stripe — Set the Subscription Billing Renewal Date"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/billing-cycle"
raw_files:
  - "stripe-billing-subscriptions-billing-cycle-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-polymorphic-billing-cycle-anchor-2026-11-07.md"
  - "stripe-billing-subscriptions-billing-cycle-2026-11-07.md"
  - "stripe-subscriptions-billing-cycle-2026.md"
tags: [stripe, subscriptions, billing-cycle, billing-cycle-anchor, proration, trial]
---

## December 29, 2026 · Set the subscription billing renewal date

Stripe’s guide explains how to align subscription renewal dates with a billing cycle anchor. The December 29, 2026 capture documents resetting an existing subscription to a specific timestamp in public preview using `2026-12-16.preview` and flexible billing mode.

- On creation, `billing_cycle_anchor_config` supports monthly and yearly subscriptions. Direct Unix timestamps also support daily and weekly intervals. The first full invoice can precede a calculated anchor (lines 30–35, 83–89).
- For a specific-time update, set `billing_cycle_anchor.type=timestamp` and supply `billing_cycle_anchor.timestamp` in Unix seconds. Stay within one price interval of the current time, using the shortest interval for mixed prices, and after any current trial end. Stripe creates prorated credits or debits by default (lines 16, 198–217).
- For a reset to `now`, the example uses `2026-09-30.endive`. Disabling proration risks overcharging. Flexible mode requires `proration_behavior=always_invoice` to trigger an invoice for the reset alone. Concurrent item changes whose prorations do not fully cancel trigger immediate invoicing regardless of that setting (lines 165–183).

On November 7, 2026, Stripe described specific-time subscription updates as private preview, provided an access request and specified `2026-09-30.preview` (lines 192–224). On December 29, 2026, the guide describes public preview and specifies `2026-12-16.preview` in both the requirements and request example (lines 192–212). Flexible billing mode and the timestamp limits remain unchanged (November lines 210–211, 226–235 and December lines 198–199, 214–223). The December Checkout example also explicitly instructs the integration to save the Session ID and redirect the customer to the Session `url` with HTTP 303 (November lines 124–140 and December lines 124–140).

Evidence — [[raw/stripe-billing-subscriptions-billing-cycle-2026-12-29|Set the subscription billing renewal date, December 29]] · December 29, 2026, lines 192–225, “Reset the billing period to a specific time”, and lines 124–149, “Checkout” and its proration guidance.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's billing-cycle guide explains how recurring price intervals and billing-cycle anchors align future renewal dates. It documents anchor configuration and direct timestamps when creating a subscription, changing an existing cycle with a now reset or trial, and a 2026-11-07 **private preview** for a specific-timestamp update of flexible-mode subscriptions. The May and November API examples use different shapes and must be read with their capture and version context.

- [[source-stripe-subscriptions-schedules#September 2025 Clover schedule phase end computation]] — 2025-09-30.clover reference. Dated schedule phase end calculation for omitted end dates.

## New subscriptions: anchor configuration

`billing_cycle_anchor_config` calculates an anchor for monthly or yearly subscriptions, including short months and leap years; `day_of_month=31` gives an end-of-month cycle, and `month` can align multi-month or yearly cycles. Hour, minute, and second can be specified; omitted values come from the subscription creation time, with the anchor expressed in UTC. Config does not support anchoring on a backdated start date (old lines 29–40, 60–87; new lines 30–68).

A config-derived `billing_cycle_anchor` can be more than one billing period after creation. The **first full invoice** still occurs within one billing period of creation or trial end, and can precede that anchor. The guide's two-month February example has an August 31 anchor but a first full invoice in February after an initial prorated period (old lines 112–114; new lines 83–85). The anchor aligns future cycle dates; it need not equal the first full invoice date.

## New subscriptions: direct timestamp

On **creation**, `billing_cycle_anchor` accepts a Unix timestamp directly through the Subscriptions API or Checkout. This option covers daily or weekly intervals as well as timestamp preference for other intervals. The page shows separate customer-configured Accounts v2 and Customers v1 creation examples (old lines 116–158; new lines 87–113). A direct arbitrary timestamp on an ordinary **update** is not established by these creation examples; see the qualified existing-subscription options below.

The 2026-05-12 capture renders creation examples in Node.js, and the 2026-11-07 capture renders them in curl. This presentation change does not establish Node SDK deprecation.

## Initial proration and Checkout boundary

By default, the creation-to-first-full-invoice period gets a prorated invoice. Setting `proration_behavior=none` makes that initial interval free, with no invoice until the first full billing period. In the **Subscriptions API**, `trial_end` can be combined with an anchor; a prorated invoice can follow the trial depending on the dates (old lines 160–167; new lines 115–122).

In **Checkout subscription mode**, `subscription_data.billing_cycle_anchor` sets the anchor, but Checkout does **not** support combining a trial with it. Checkout's `proration_behavior=none` makes the initial interval free and does not generate an invoice until the first billing period; one-time prices cannot be used in that case (old lines 169–207; new lines 124–149). The Checkout trial restriction is specific to Checkout, not the Subscriptions API.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Separate Elements with Checkout Sessions guide and its initial invoice and payment boundary.

- [[raw/stripe-changelog-2018-02-05-subscriptions-delay-first-full-invoice-future-date-2026-11-07]] — 2018-02-05 archived Stripe API reference. First full subscription invoice and future billing anchor.

## Existing subscriptions: reset to now

The 2026-11-07 guide uses `billing_cycle_anchor.type=now` for an update. Its curl example pins `Stripe-Version: 2026-09-30.endive` and sets `billing_cycle_anchor[type]=now` with `proration_behavior=create_prorations` (new lines 165–183). Proration can credit days already paid; disabling it can overcharge. Do not generalize this example's parameter shape to other API versions.

**Flexible-mode invoice exception:** resetting the anchor to now on `billing_mode[type]=flexible` does not automatically create an invoice. To trigger an invoice for that reset, set `proration_behavior=always_invoice`. If subscription items also change and their prorations do not fully cancel, Stripe immediately invoices regardless of `proration_behavior` (new lines 169–171). This qualifies the guide's general immediate-invoice wording at line 167.

The 2026-05-12 variant instead shows a Node.js update with scalar `billing_cycle_anchor: "now"` and `proration_behavior: "create_prorations"` (old lines 222–239). The two captures do not establish interchangeability of scalar and typed forms across API versions.

The May Dashboard path said **Bill today instead** under Billing and payment collection (old lines 241–246); November says **Reset the billing cycle** under Advanced options with a Prorate changes toggle (new lines 185–190). These are dated UI descriptions, not evidence that the old option was removed everywhere.

- [[source-stripe-api-customer-portal-configurations-create#December 2025 Clover Portal billing-cycle anchor]] — 2025-12-15.clover reference. Dated Customer Portal subscription update billing-cycle anchor field.

### September 2026 Endive polymorphic subscription billing cycle anchor

The September 30, 2026 Endive changelog changes the request format for `billing_cycle_anchor` on Subscription Update and Resume and `subscription_details.billing_cycle_anchor` on Invoice Create Preview. The fields now use a typed object. Replace the prior `now` and `unchanged` scalars with `{type: 'now'}` and `{type: 'unchanged'}` respectively. The specific example for previewing a new subscription’s invoice at a future timestamp replaces the scalar timestamp with `{type: 'timestamp', timestamp: 1234567890}` (changelog raw lines 9–32).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 92–99). The future-timestamp example applies to Invoice Create Preview. The note gives no ordinary Endive Update or Resume timestamp eligibility, old-shape error code, or actual invoice and proration effects. The guide below separately describes the flexible-mode private preview for updating an existing subscription to a timestamp. See [[source-stripe-api-subscriptions-update#Proration and payment|Subscription Update]] and [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]].

## Existing subscriptions: specific timestamp private preview (2026-11-07)

A specific-timestamp **update** is in **private preview** and requires API version `2026-09-30.preview` and a subscription using **flexible billing mode**. The request sets `billing_cycle_anchor.type=timestamp` and `billing_cycle_anchor.timestamp`. Stripe describes credits or debits for prior/new period days through proration, with proration behavior controlling immediate invoicing or disabling prorations (new lines 192–224).

The requested timestamp must be within one price interval of the current time; for mixed intervals, the smallest price interval governs, and with a free trial it must be after the current `trial_end` (new lines 226–235). The page also mentions specific timestamps for preview-invoice creation and resuming a paused subscription (new line 237). The capture does not prove preview enrollment, account eligibility, or that any particular update succeeded.

## Existing subscriptions: trial and automatic changes

Adding a free trial to an existing subscription can set its anchor to `trial_end`; the guide's example shifts the next full cycle from July 23 to August 1. `proration_behavior=none` can prevent prorations for the change (old lines 248–262; new lines 239–253).

Automatic anchor changes described in the guide include adding a paid price after all prices were zero, setting or changing `cancel_at` before renewal under the stated future-anchor condition, and switching to a price with a different recurring interval (old lines 216–220; new lines 159–163). The flexible-mode statement that the anchor remains unchanged on certain create/update changes is about **automatic** changes; it does not prohibit an explicit reset-to-now or qualified preview timestamp request (new lines 159, 169–171, 210–213).

The May Dashboard trial path listed **Continue subscription and send invoice**, **Cancel subscription**, and **Pause subscription** when a trial ends without a payment method (old lines 275–288). The November path is shorter (new lines 262–268). Its omission does not establish removal of those older UI choices.

## Usage-based billing and thresholds

If a changed cycle ends a usage-based service period early, the guide says usage accrued during the shortened period is charged. A subscription can also bill when an amount threshold is reached and optionally reset the service period at that threshold (old lines 290–298; new lines 270–278).

## Related pages

- [[stripe-subscriptions]] — subscription concept
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-billing-cycle-2026-12-29|December 29, 2026 · Set the subscription billing renewal date]]

- [[raw/stripe-changelog-endive-2026-09-30-polymorphic-billing-cycle-anchor-2026-11-07|September 2026 Endive polymorphic subscription billing cycle anchor]]
- [[raw/stripe-billing-subscriptions-billing-cycle-2026-11-07|2026-11-07 billing-cycle guide capture]]
- [[raw/stripe-subscriptions-billing-cycle-2026|2026-05-12 billing-cycle guide capture]]
