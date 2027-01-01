---
title: "Stripe Customer Portal API Integration"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/customer-management/integrate-customer-portal"
raw_files:
  - "stripe-customer-management-integrate-customer-portal-2026-12-29.md"
  - "stripe-customer-management-integrate-customer-portal-2026-11-07.md"
tags: [stripe, customer-portal, billing, subscriptions, webhooks]
---

## December 29, 2026 · Integrate the customer portal with the API

Authenticate customers on your site, create a fresh Stripe customer portal session and redirect them to its short-lived URL. Stripe recommends optional browser binding to restrict each session to the browser that first opens the link.

- Configure Connect portals on the platform. Plan or quantity changes require a product catalog. Invoicing alone does not. Test in a sandbox with Dashboard edit permissions, then configure the live portal and webhooks separately.
- Browser binding defaults to off. Set `features.browser_binding.enabled` to `true` on the configuration for new sessions. The example uses `2026-12-16.endive`. No extra session parameter is needed. If switching browsers makes the link appear expired, direct the customer back to your site for a new session.

On 2026-11-07, the guide required `return_url` without a Dashboard default, described Accounts v2 general availability for Connect and said a trial ended immediately on a portal price switch (lines 69–75, 111–113). On 2026-12-29, it adds browser binding, describes `return_url` as an override without addressing a missing default, includes Global Payouts alongside Connect and explicitly allows `features.subscription_update.trial_update_behavior=continue_trial` to preserve the trial (lines 57–72, 86–94, 128). Both captures retain authentication before session creation and separate sandbox and live configurations (2026-11-07 lines 69, 141 and 2026-12-29 lines 86, 154).

Evidence — [[raw/stripe-customer-management-integrate-customer-portal-2026-12-29|Integrate the customer portal with the API, December 29]] · Lines 11–31 and 45–72 cover configuration, testing and browser binding. Lines 74–114 cover authenticated redirects and customer models. Lines 116–154 cover webhook actions and launch. Lines 160–204 cover session overrides and Connect visibility.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Customer Portal integration

The November 7 [[stripe|Stripe]] API integration guide uses separate configurations for live mode and each sandbox. For Connect, configure the portal on the platform. Use a product catalog for plan or quantity changes; invoicing-only use needs no catalog. If using Stripe Tax for automatic collection, the guide describes enabling Tax ID editing and Stripe Billing adding the IDs to invoices. The Dashboard preview is read-only, and preview and testing require a saved sandbox configuration and Dashboard edit permissions. Configure live mode and its webhooks separately. [Configuration and preview](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L11-L55) · [Launch](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L131-L141)

- [[source-stripe-customer-management-activate-no-code-customer-portal#November 2026 activating the no-code Customer Portal]] — No-code Customer Portal activation, login links and workflow boundaries.

### Create an authenticated session

Authenticate the customer on your site before creating a fresh portal session on demand, then redirect to its temporary URL. Send a POST to `/v1/billing_portal/sessions` using `customer_account` for a customer-configured Accounts v2 Account or `customer` for a Customers v1 Customer. Supply `return_url` if the Dashboard configuration has no default. The guide states Accounts v2 is generally available for Connect users and public preview for other users. Its prose requires an API preview version for Accounts v2 preview users, while the example shows no version header. [Session request and representation](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L57-L97)

Choose a configuration override per session when needed; the Dashboard manages the default, and other configurations are managed by API. For Connect, `on_behalf_of` supplies the connected account's branding and includes only subscriptions and invoices with that account's `on_behalf_of` value. Customer identity still comes from the separate customer parameter. The configuration's shareable `login_page`, authenticated short-lived session URL and action-specific deep links are distinct entry points. [Launch and links](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L131-L145) · [Overrides and branding](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L147-L198)

### Process subscription and billing events

- Use `customer.subscription.updated` for plan or quantity changes. This integration guide says a trial ends immediately when the customer switches to a new price. The separately captured [[source-stripe-customer-management#November 2026 Customer Portal overview|November product overview]] describes ending the trial and invoicing immediately by default for trialing-subscription modifications, with `continue_trial` available for an otherwise supported modification. That overview also lists trial offers among the cases that cannot be updated in the portal. It leaves the overlap unresolved. [Overview capture, lines 72–80](../../raw/stripe-customer-management-2026-11-07.md#L72-L80) For period-end cancellation and reactivation, check `cancel_at` set or cleared for flexible billing mode, and `cancel_at_period_end` true or false for classic. Revoke access on `customer.subscription.deleted`.
- Suspend service access when `customer.subscription.paused` signals the actual paused status. Restore on `customer.subscription.resumed`. Scheduling a pause is a separate earlier action.
- For Customers v1, `customer.updated` exposes the new customer default under `invoice_settings.default_payment_method`. For customer-configured Accounts v2, `v2.core.account[configuration.customer].updated` uses `configuration.customer.billing.default_payment_method`. Check a subscription's own `default_payment_method` to see whether its override was removed. Use the updates as billing data. The billing email is unsuitable as a login credential.
- The guide separately lists payment method attach and detach, tax ID creation, deletion and update, portal configuration create and update, and portal session creation events. It also describes invoice-paid notification.

[Billing event handling](../../raw/stripe-customer-management-integrate-customer-portal-2026-11-07.md#L99-L129)

## Related Pages

- [[stripe-subscriptions#Customer Portal]]
- [[source-stripe-api-customer-portal-sessions-create#Overview]]
- [[source-stripe-api-customer-portal-sessions-create#Session visibility and branding]]
- [[source-stripe-customer-management-activate-no-code-customer-portal#November 2026 activating the no-code Customer Portal]]

## Raw Sources

- [[raw/stripe-customer-management-integrate-customer-portal-2026-12-29|December 29, 2026 · Integrate the customer portal with the API]]

- [[raw/stripe-customer-management-integrate-customer-portal-2026-11-07|Customer Portal API integration guide]]
