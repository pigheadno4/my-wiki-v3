---
title: "Configure Stripe Customer Portal in Dashboard"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/customer-management/configure-portal"
raw_files:
  - "stripe-customer-management-configure-portal-2026-11-07.md"
tags: [stripe, customer-portal, dashboard, billing, connect]
---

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

- [[raw/stripe-customer-management-configure-portal-2026-11-07|Customer Portal Dashboard configuration guide]]
