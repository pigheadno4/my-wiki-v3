---
title: "Configure Stripe Customer Portal in Dashboard"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/customer-management/configure-portal"
raw_files:
  - "stripe-customer-management-configure-portal-2026-12-29.md"
  - "stripe-customer-management-configure-portal-2026-11-07.md"
tags: [stripe, customer-portal, dashboard, billing, connect]
---

## December 29, 2026 · Configure the customer portal

After setting up the Stripe customer portal, use the Dashboard to choose which subscription changes, cancellations, pauses, billing edits and invoice history customers can access. For plan or quantity changes, choose whether to invoice prorated charges and credits immediately or include them on the next invoice.

- Downgrades default to immediate updates. If you enable period-end scheduling, the portal creates and attaches a subscription schedule for matching downgrade conditions. Follow Stripe’s schedule guidance to avoid unexpected subscription overwrites.
- Choose either retention coupons or targeted retention rules. Both default off. Pauses also default off and start at the current billing period’s end for eligible subscriptions. Offer up to five unique durations of up to three years each, with one month as the default.

On November 7, 2026, the guide described immediate or period-end proration, limited period-end downgrades to prices for the same product and restricted pauses to the redesigned portal (lines 19–21). On December 29, 2026, it describes invoice timing, links to downgrade conditions and pause eligibility, and specifies duration limits without repeating those two restrictions. Their omission does not establish broader eligibility (lines 19–20, 35–42). December adds lost-benefit messaging and mutually exclusive retention options, clarifies that Tax ID editing defaults off and marks the headline optional where November marked it required despite providing fallback text (November lines 30–32, 49, 59 and December lines 29–33, 64, 73).

Evidence — [[raw/stripe-customer-management-configure-portal-2026-12-29|Configure the customer portal, December 29]] · Lines 9–21, 23–42, 44–64 and 66–86 cover Dashboard choices and defaults. Lines 88–102 cover Connect branding and session visibility. Lines 104–113 cover sandbox invoice preview.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 configuring Customer Portal in Dashboard

The November 7 [[stripe|Stripe]] guide configures an existing self-serve Customer Portal in Dashboard. Plan switching, quantity changes, proration for subscription updates, and promotion codes are off by default in its table. The default downgrade setting updates immediately. Scheduled end-of-period downgrades work between prices for the same product and cause the portal to create and attach a subscription schedule. The guide points to schedule practices to avoid unexpected overwrites. Pause is off by default, starts at current period end, offers up to five configured duration presets and requires the redesigned portal. [Subscription settings](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L9-L22)

### Cancellation, billing and customization

Cancellation and cancellation reasons default on in the dated table, with reason capture depending on cancellation being enabled. Retention coupons default off. The guide says customers can renew a canceled subscription until the billing period ends. Name, email, billing address and phone edits are shown as on and shipping address as off. Email editing is unavailable through the no-code portal. The Tax ID row contains both `Off` and `On` cells and leaves the exact default unresolved. Payment-method updates and invoice history are on in the table. [Cancellation and billing settings](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L24-L51) · [Invoice history](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L65-L69)

The guide describes a default headline when none is entered and fallback terms from public account details. Without a default redirect URL, the portal omits the return link. One custom portal domain is allowed per account. Dashboard email settings apply to all Stripe emails sent to customers. [Customization](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L53-L75)

### Connect branding, session visibility and sandbox preview

Connected-account branding uses the relevant Accounts v1 or v2 settings. Direct-charge interfaces generally use connected-account branding, with the stated exception for platform-branded Connect emails such as onboarding or risk communications. Indirect charges without `on_behalf_of` use platform branding unless overridden. For indirect charges with `on_behalf_of`, most interfaces use connected-account branding unless overridden, with Connect emails listed as an exception. For the portal, set `on_behalf_of` on the CustomerPortalSession to include only subscriptions and invoices with a matching value. Platforms and non-Connect users manage their own branding in Dashboard. [Branding and visibility](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L77-L97)

For invoicing quick view, use a sandbox customer with an invoice and select **Open customer portal** under the customer's Actions. The guide explicitly excludes live-mode customers from quick view. [Invoice preview](../../raw/stripe-customer-management-configure-portal-2026-11-07.md#L99-L108)

## Related Pages

- [[stripe-subscriptions#Customer Portal]]
- [[source-stripe-customer-management#November 2026 Customer Portal overview]]
- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades]]
- [[source-stripe-api-customer-portal-sessions-create#Session visibility and branding]]

## Raw Sources

- [[raw/stripe-customer-management-configure-portal-2026-12-29|December 29, 2026 · Configure the customer portal]]

- [[raw/stripe-customer-management-configure-portal-2026-11-07|Customer Portal Dashboard configuration guide]]
