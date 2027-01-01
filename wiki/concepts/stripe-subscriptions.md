---
title: "Stripe Subscriptions"
type: concept
category: technology
tags: [stripe, subscriptions, recurring-payments, billing, checkout, customer-portal, webhooks, entitlements, flexible-billing]
---

## Stripe Subscriptions

Stripe's recurring billing product. Manages subscription lifecycle — creation, renewal, failure handling, cancellation — and integrates with Checkout, Invoicing, and the Customer Portal.

**Design decisions**: (1) Pricing model: flat rate, per-seat, tiered (volume or graduated), usage-based (fixed+overage / pay-as-you-go / credit burndown). (2) Checkout interface: Stripe-hosted, embedded, custom form, pricing table, one-click buttons (Express Checkout Element: Link/Apple Pay/Google Pay/PayPal/Klarna/Amazon Pay), payment link (not for usage-based), mobile app. (3) Billing timing: pay up front, free trial (signup can omit a payment method), freemium. See [[source-stripe-subscriptions-free-trials#December 29, 2026 · Use free trial periods on subscriptions|trial end behavior]].

**Billing object chain**: The 2026-11-07 Billing APIs overview says a `Subscription` generates an `Invoice` each cycle and describes `PaymentIntent` creation when an invoice has an amount due; automatically charged subscriptions use the subscription or customer default payment method. See [[source-stripe-billing-apis]].

> [!warning] Contradiction
> The same November snapshot's PaymentIntent table says invoices automatically create PaymentIntents without the amount-due condition; the May capture also uses broad wording. Treat this as unresolved documentation tension, not a universal runtime rule.

**Payment behavior**: The 2026-05-12 overview describes `default_incomplete` for post-creation collection, `allow_incomplete` for an immediate attempt, and `error_if_incomplete` for failed creation on payment failure. The 2026-11-07 overview says defaults depend on payment method and API `payment_behavior` can override them; it does not establish a universal recommendation. The 2026-11-07 collection-method guide adds that, when the first invoice requires payment, `default_incomplete` starts `incomplete` and its PaymentIntent needs separate confirmation; with `collection_method=charge_automatically`, `allow_incomplete` immediately attempts payment and marks an unsuccessful initial attempt `incomplete`. See [[source-stripe-billing-collection-method]].

**23-hour first invoice window**: in the `allow_incomplete` / `default_incomplete` path, if the first invoice requires payment and remains unpaid after 23 hours, the subscription becomes final `incomplete_expired`, voiding the open invoice and preventing future invoices. The subscription overview advises creating a new subscription for a returning customer. This is the initial `charge_automatically` payment path; `send_invoice` without a trial can start `active` with its first invoice unpaid. See [[source-stripe-subscriptions-overview]].

**Delayed-confirmation payments.** A subscription can become `active` while its PaymentIntent is still `processing`. The [[source-stripe-subscriptions-overview#December 29, 2026 · How subscriptions work|December 29 subscription guide]] says a later failure leaves the invoice `open` and changes the subscription to `past_due`. Activation alone does not prove settlement. The November 7 guide described a voided invoice with the subscription still `active`.

**8 subscription statuses**: `trialing`, `active`, `incomplete` (awaiting initial payment or action), `incomplete_expired`, `past_due`, `canceled` (terminal in this overview), `unpaid`, `paused` (trial-end missing-method path in this overview). For reactivation from `past_due` or `unpaid`, the captured default uses the most recent non-voided invoice; an all-invoices setting requires all applicable outstanding invoices to be settled. `active` does not prove every invoice is paid. See [[source-stripe-subscriptions-overview]].

**11 core billing objects**: Account (v2, customer-configured) or Customer (v1), Product, Price, Subscription, Invoice, PaymentIntent, PaymentMethod, Feature, ProductFeature, Entitlement.

- [[source-stripe-billing-apis#November 2026 Billing guide and testing routes]] — Billing.

- [[raw/stripe-billing-subscriptions-analytics-benchmarking-2026-11-07]] — Billing subscriptions analytics benchmarking.

- [[source-stripe-subscriptions-backdate#November 2026 Checkout backdating preview]] — Billing subscriptions backdating.

- [[raw/stripe-billing-subscriptions-change-2026-11-07]] — Billing subscriptions change.

- [[source-stripe-subscriptions-setup-intents#November 2026 deferred subscription payment]] — Billing subscriptions deferred payment.

- [[source-stripe-billing-subscriptions-manage-fraud]] — Billing subscriptions manage fraud.

- [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance]] — Billing subscriptions manage ios.

- [[raw/stripe-billing-subscriptions-migrate-subscriptions-2026-11-07]] — Billing subscriptions migrate subscriptions.

- [[source-stripe-billing-subscriptions-pause-schedules]] — Billing subscriptions pause schedules.

- [[source-stripe-billing-subscriptions-quantities]] — Billing subscriptions quantities.

- [[source-stripe-billing-subscriptions-sales-led-billing]] — Billing subscriptions sales led billing.

- [[source-stripe-billing-subscriptions-script-coupons]] — Billing subscriptions script coupons.

- [[source-stripe-billing-subscriptions-service-period-coupons]] — Billing subscriptions service period coupons.

## Server SDK 23.0.0 Pause and Billing Contracts

The retained Endive SDK adds `stripe.subscriptions.pause(id, params)`, a POST to `/v1/subscriptions/{id}/pause`. Its comment describes a true paused status: no invoices and no new billing periods, resumable via the resume endpoint, but no attached schedule. This is distinct from `pause_collection`. Schedule-managed pauses instead have `pause_schedules` on create/update (only one entry supported), optional resume timing/settings, and operation statuses; omit an update to preserve it or pass an empty string to clear it.

Update/resume `billing_cycle_anchor` becomes an object with `type: 'now' | 'unchanged'`; invoice previews also permit a timestamp variant. Resume adds `payment_behavior` (direct endpoint default `resume_on_payment_attempt`; new schedule resume settings default `resume_on_payment_success`). Item `current_trial`, trial-end anchor settings and invoice/subscription `status_details` add typed lifecycle information. This is SDK contract evidence, not proof of universal Billing eligibility. Source: [[source-github-stripe-node]].

> [!warning] Contradiction
> The historical trial-only paused-status description above is not exhaustive for this SDK: the 23.0.0 generated status comment repeats it even though that same file implements explicit pause and exposes `pause_requested` reasons. Preserve the old guide/version evidence; consult the version-qualified endpoint and product prerequisites rather than treating that comment as a restriction. See [[stripe-node-sdk]] and [[source-github-stripe-node]].

- [[source-stripe-billing-contracts]] — Billing contracts.

- [[source-stripe-billing-contracts-automatic-collection]] — Billing contracts automatic collection.

## PHP 22.0.0 Pause and Anchor Contracts

PHP exposes `$stripe->subscriptions->pause($id, $params)`, POST `/v1/subscriptions/{id}/pause`, distinct from `pause_collection`. Its endpoint comment says paused subscriptions stop invoices/new periods and excludes subscriptions with attached schedules. `pause_schedules` on SubscriptionSchedule provides a separate schedule-managed surface. Update/resume `billing_cycle_anchor` now uses an array with `type`; invoice-preview anchors additionally allow `timestamp`. Resume adds `payment_behavior`; subscription items expose `current_trial`, and subscription/invoice responses add `status_details`. These are SDK contracts, not standalone product-eligibility guarantees. Source: [[source-github-stripe-php]].

> [!warning] Contradiction
> PHP22.0.0's `Subscription::$status` comment still says paused status is only entered after a trial ends without a payment method, but its service implements the new explicit pause endpoint. Preserve the earlier guide/version information and consult endpoint prerequisites; that comment is not an exhaustive rule. See [[source-github-stripe-php]].

## PHP 21.3.0 Cancellation Feedback

The PHP SDK adds `billing->feedbackOptions` create/list/retrieve/update/deactivate operations, portal cancellation `feedback_options`, and subscription cancellation/update `cancellation_details.feedback_option`. Deactivated feedback options cannot be used in portal configurations. These generated contracts extend custom cancellation reasons; they do not change the irreversible canceled-subscription boundary. Source: [[source-github-stripe-php]].

- [[source-stripe-api-customer-portal-configurations-object#September 2026 Endive portal cancellation feedback options]] — 2026-09-30.endive reference. Dated cancellation feedback options and separate SDK scope.

## Integration Paths

| Path | Best for |
| --- | --- |
| Checkout (`mode: 'subscription'`) | New signups; hosted or embedded UI |
| Payment Links | No-code recurring; no website needed |
| Subscriptions API directly | Custom checkout UI; programmatic control |
| Dashboard (no-code) | Manual setup for small volume |

- [[source-stripe-billing-apis#November 2026 Billing guide and testing routes]] — November Billing landing-page guidance for sandbox selection and links to detailed testing.
- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element]] — November 2026 Android Mobile Payment Element subscription guide, with Customers v1, ephemeral keys, PaymentSheet and delayed-payment handling.
- [[source-stripe-build-subscriptions#November 2026 iOS Mobile Payment Element]] — Native iOS fixed-price flow with a Customer, first-invoice confirmation secret, ephemeral key and signature-verified webhooks. Delayed PaymentSheet completion can precede the payment result.
- [[source-stripe-build-subscriptions#November 2026 React Native Mobile Payment Element]] — React Native fixed-price subscriptions with a Customer, first-invoice confirmation secret and a Basil-versioned ephemeral key. Delayed PaymentSheet completion can precede the payment result.

- [[raw/stripe-billing-subscriptions-amazon-pay-variant-9d45a6ebe3-2026-11-07]] — November Amazon Pay subscription variant selector for the Payment Intents query.

- [[source-stripe-subscriptions-amazon-pay#November 2026 Amazon Pay with hosted Checkout]] — Amazon Pay subscription guidance for hosted Checkout.

- [[source-stripe-subscriptions-amazon-pay#November 2026 Amazon Pay with Setup Intents]] — Amazon Pay subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-11-07]] — Billing subscriptions bank transfer.

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-66e2b44856-2026-11-07]] — November embedded Checkout variant navigator.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Subscription integration variant using Elements with Checkout Sessions.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents]] — Subscription integration variant using Elements with Payment Intents.

- [[raw/stripe-billing-subscriptions-kakao-pay-variant-9d45a6ebe3-2026-11-07]] — November Kakao Pay subscription variant selector for the Payment Intents query.

- [[source-stripe-subscriptions-kakao-pay#November 2026 Kakao Pay with hosted Checkout]] — Kakao Pay subscription guidance for hosted Checkout.

- [[source-stripe-subscriptions-kakao-pay#November 2026 Kakao Pay with Setup Intents]] — Kakao Pay subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-kr-card-variant-9d45a6ebe3-2026-11-07]] — November South Korean cards subscription variant selector for the Payment Intents query.

- [[source-stripe-subscriptions-kr-card#November 2026 South Korean cards with hosted Checkout]] — South Korean cards subscription guidance for hosted Checkout.

- [[source-stripe-subscriptions-kr-card#November 2026 South Korean cards with Setup Intents]] — South Korean cards subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-naver-pay-variant-9d45a6ebe3-2026-11-07]] — November Naver Pay subscription variant selector for the Payment Intents query.

- [[source-stripe-subscriptions-naver-pay#November 2026 Naver Pay with hosted Checkout]] — Naver Pay subscription guidance for hosted Checkout.

- [[source-stripe-subscriptions-naver-pay#November 2026 Naver Pay with Setup Intents]] — Naver Pay subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-ng-card-2026-11-07]] — Billing subscriptions ng card.

- [[raw/stripe-billing-subscriptions-ng-card-variant-9d45a6ebe3-2026-11-07]] — November Nigerian cards subscription variant selector for the Payment Intents query.

- [[source-stripe-billing-subscriptions-ng-card-hosted-checkout]] — Nigerian cards subscription guidance for hosted Checkout.

- [[source-stripe-ng-card-set-up-future-payments#November 2026 Nigerian cards with Setup Intents]] — Nigerian cards subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-payto-2026-11-07]] — Billing subscriptions payto.

- [[raw/stripe-billing-subscriptions-payto-variant-9d45a6ebe3-2026-11-07]] — November PayTo subscription variant selector for the Payment Intents query.

- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — PayTo subscription guidance for hosted Checkout.

- [[source-stripe-billing-subscriptions-payto-setup-intents]] — PayTo subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-revolut-pay-variant-9d45a6ebe3-2026-11-07]] — November Revolut Pay subscription variant selector for the Payment Intents query.

- [[source-stripe-subscriptions-revolut-pay#November 2026 Revolut Pay with hosted Checkout]] — Revolut Pay subscription guidance for hosted Checkout.

- [[source-stripe-subscriptions-revolut-pay#November 2026 Revolut Pay with Setup Intents]] — Revolut Pay subscription guidance for Setup Intents.

- [[raw/stripe-billing-subscriptions-satispay-2026-11-07]] — Billing subscriptions satispay.

- [[source-stripe-connect-subscriptions#November 2026 subscriptions with Connect]] — Connect direct and destination subscriptions, fee behavior and billing connected businesses.

## Checkout Integration

1. Create Product + recurring Price (`recurring: { interval: 'month' }`)
2. Create a Checkout Session with `mode: 'subscription'`. For licensed pricing include the price and quantity in `line_items`. For metered usage-based billing pass the price and omit `quantity`. See the [[source-stripe-checkout-subscriptions-quickstart#December 29, 2026 · Build a prebuilt subscription page with Stripe Checkout|December Checkout quickstart]].
3. Optional: `subscription_data.billing_mode: { type: 'flexible' }` (see versioned creation and modification rules below)
4. On `checkout.session.completed`, save the subscription ID and the corresponding Customer ID (`customer`) or customer-configured Account ID (`customer_account`). A `trialing` subscription can receive trial access, while paid access after an initial `incomplete` payment requires active subscription status or active entitlements. The hosted Billing quickstart's post-payment example verifies `active` status. Delayed payment methods also require a later success event. Its event snippets do not themselves implement provisioning. See [[source-stripe-checkout-subscriptions-quickstart]] and [[stripe-checkout]]
5. On `invoice.paid`: for paid access or recovery, check governing subscription status or active entitlements before granting or renewing access
6. On `invoice.payment_failed`: notify and handle initial `incomplete` collection directly; later recurring failures may use configured retries and Customer Portal recovery

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — November 2026 fixed-price Elements with Checkout Sessions variant and its client secret, webhook and billing-cycle qualifications.

- [[source-stripe-checkout-build-subscriptions#November 2026 hosted SaaS subscriptions]] — Dated hosted SaaS guide with delayed-payment access checks, Billing Test Clocks and active-Session anchor timing.

## Provisioning Pattern

Check `product.id` (not `price.id`) in subscription event handlers — decouples access from pricing:

```text
customer.subscription.created/updated/deleted
  └─ items[0].price.product → product_id
  └─ status → active | past_due | canceled | ...
```

Store the product ID, subscription ID, subscription status and the corresponding customer identifier. In a Customers v1 integration, store `customer_id`. For a customer-configured Account, store its Account ID. Use the matching portal Session field, `customer` or `customer_account`. See the [[source-stripe-checkout-subscriptions-quickstart#December 29, 2026 · Build a prebuilt subscription page with Stripe Checkout|December Checkout quickstart]].

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents]] — November 2026 Elements with Subscriptions API and PaymentIntent confirmation, with dated customer-model prerequisites and webhook boundaries.
- [[source-stripe-billing-subscriptions-manage-fraud]] — Applies invoice resolution, verified event handling, and the application’s grace-period and access policy to nonpayment risk.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Subscription integration variant using Elements with Checkout Sessions.

- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element]] — Subscription integration variant using Android Mobile Payment Element.

## Key Webhook Events

| Event | Action |
| --- | --- |
| `checkout.session.completed` | Save identifiers and allow eligible trial access. For delayed payments, wait for payment success and verify subscription status or entitlements before paid fulfillment. |
| `checkout.session.async_payment_succeeded` | For delayed methods, recheck state and provision eligible access idempotently. |
| `invoice.paid` | For paid access or recovery, check subscription status or active entitlements before renewal |
| `invoice.payment_failed` | Notify; collect initial `incomplete` payment directly or follow configured recurring recovery |
| `customer.subscription.created` | Record state and allow eligible trial access. For paid access check active status or entitlements and confirm payment success for delayed methods. |
| `customer.subscription.updated` | Recheck status and entitlements. For delayed payments confirm payment success before paid fulfillment. |
| `customer.subscription.deleted` | Revoke access. If `request.id` is set, your API request canceled the subscription. Skip handling you already completed at cancellation. A null value indicates automatic cancellation under your subscription settings. See [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents#December 29, 2026 · Build a subscriptions integration|December 29 guide]]. |

When using Billing Automations, the November 2026 guide places `next_payment_attempt` on `invoice.updated` instead of `invoice.payment_failed`. See [[source-stripe-billing-automations]].

- [[source-stripe-billing-revenue-recovery-smart-retries]] — Billing revenue recovery smart retries.

## Modifying Subscriptions

Existing subscriptions can be changed without cancel-and-recreate. Two categories of change:

- **Billing-related updates** — can create prorations and generate invoices, depending on the change and settings: price, quantity, billing period, add/remove items.
- **Non-billing updates** generally take effect immediately without prorations. An `incomplete` subscription with automatic collection permits only `metadata` and `default_source` updates. See [[source-stripe-api-subscriptions-object#December 29, 2026 · The Subscription object|subscription status restrictions]].

**Discount-only changes**: updating coupons or promo codes alone doesn't create proration invoice items — new discount applies to next invoice. Exception: if combined with a proration-triggering update in the same API call (e.g. quantity change), Stripe calculates the proration using the **updated discount state**.

**Pending updates**: for changes that trigger a new invoice, use pending updates so the change only applies if the invoice is successfully paid.

- [[source-stripe-api-subscription-items-delete]] — Item deletion, metered usage clearing and billing controls.

- [[source-stripe-api-subscriptions-update]] — November 2026 Subscription Update API with proration, payment, discount and saved-method rules.

- [[source-stripe-billing-subscriptions-credit-proration-deferral]] — Separate public-preview credit-proration deferral rules.

### Changing price (upgrade / downgrade)

Two methods: (1) `stripe.subscriptions.update` with `items[].id` + new `price`; (2) `stripe.subscriptionItems.update` with new `price` (when no subscription-level changes needed).

**Pitfall**: omitting the item `id` when updating a subscription's price **adds** a new subscription item — both prices become active simultaneously.

**Quantity resets to 1** on price change — pass existing quantity explicitly to preserve it.

**Billing period on price change**: The separate [[source-stripe-subscriptions-change-price]] guide says a same-interval change keeps dates, a different interval resets the billing period, and adding a trial moves it to trial end. The November [[source-stripe-subscriptions-billing-mode-compare]] qualifies the interval statement by mode: classic can reset its anchor for an interval change, while flexible preserves the anchor for that change unless `billing_cycle_anchor` is explicitly reset or `trial_end` is updated.

**Zero-amount edge cases**: The price-change guide says zero-amount to non-zero generates an invoice and resets the period, while zero quantity to non-zero does neither. For the flexible free-to-paid scenario, the November comparison instead says charges remain pending until the next cycle unless `proration_behavior=always_invoice` or `billing_cycle_anchor=now` is used for immediate invoicing. Keep each source’s mode and scenario qualification.

- [[raw/stripe-api-subscription-items-2026-11-07]] — Subscription Item API operation map for the separate item-level update route.

## Flexible Billing Mode

`subscription_data.billing_mode: { type: 'flexible' }` selects flexible mode in the documented Checkout example. This guide documents two subscription billing modes, `classic` and `flexible`; `fixed` is not one of them. When an API create request omits `billing_mode`, flexible is the documented default for `2025-08-27.preview` and later preview versions or `2025-09-30.clover` GA and later GA versions; other API versions default to classic. Full API modification of flexible subscriptions requires `2025-06-30.basil` or later; Dashboard creation and classic-to-flexible updates have a separate version boundary. See [[source-stripe-subscriptions-billing-mode]] for the dated guide and migration/schedule limits.

> [!warning] Contradiction
> The May 2026 [[source-stripe-subscriptions-billing-mode-compare]] capture says flexible mode resets the anchor only when explicitly set, and broadly calls pending invoice items always included. Its own pending-items prose/table differ. The November capture adds a `trial_end` reset exception and limits pending-item behavior by update and `payment_behavior`. Use the dated comparison for the relevant scenario.

- [[source-stripe-subscriptions-billing-mode#August 2025 Basil flexible billing third-party tax|August 2025 Basil flexible billing third-party tax]] — August 2025 Basil changelog for third-party tax app compatibility on flexible Subscription Create and Update.
- [[source-stripe-subscriptions-billing-mode#September 2025 Clover flexible billing default|September 2025 Clover flexible billing default]] — The September 30, 2025 Clover release flips the GA API default to flexible for new subscriptions and describes the separate Dashboard defaults and account cohorts.

## Customer Portal

- [[source-stripe-api-customer-portal-sessions-create#December 29, 2026 · Deep links in the customer portal|Deep links in the customer portal]] — December 29, 2026 Stripe Customer Portal Session Create guide to single-action deep links and completion redirects for Accounts v2 and Customers v1.

Stripe-hosted page for self-service subscription management:

- Payment method updates, cancellations, plan changes
- Create: `stripe.billingPortal.sessions.create({ customer/customer_account, return_url })`
- Configure in Dashboard (which actions to allow)
- Monitor subscription status through appropriate webhooks, including relevant `customer.subscription.created`, `customer.subscription.updated`, and `customer.subscription.deleted` events. Check subscription status or active entitlements for eligibility. For delayed payment methods, also confirm payment success before granting paid access. The [[source-stripe-inapp-digital-goods-customer-portal]] sample only branches on created/deleted and does not implement the full status handling its guide requires.

- [[source-stripe-api-customer-portal-configurations-create]] — 2026-11-07 configuration Create REST reference for required features, hosted login, and return URL defaults.
- [[source-stripe-api-customer-portal-configurations-object]] — 2026-11-07 REST object reference explaining configuration active status, default selection, and the per-session return override.
- [[source-stripe-api-customer-portal-configurations-update]] — 2026-11-07 Update REST reference for configuration activation, existing portal settings, and the distinct per-session URL override.
- For security, create Portal Sessions on demand. The November 2026 [[source-stripe-api-customer-portal-sessions#Session lifecycle and event|Portal Sessions API family]] says session URLs are short-lived and expire when they go unvisited.
- [[source-stripe-api-customer-portal-sessions-create]] — 2026-11-07 Session Create REST reference for customer identity, configuration selection, return URLs, and `on_behalf_of` visibility and branding.

- [[source-stripe-api-customer-portal-configurations-create#September 2024 Acacia Portal subscription update options|September 2024 Acacia Portal subscription update options]] — Dated Configuration Create field optionality with subscription updates disabled.

- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades|October 2024 Acacia scheduled Portal downgrades]] — 2024-10-28.acacia changelog for configuring end-of-cycle downgrades in the Portal.
- [[source-stripe-api-customer-portal-configurations-object#December 2024 Acacia Portal schedule response requiredness|December 2024 Acacia Portal schedule response requiredness]] — 2024-12-18.acacia changelog for the schedule-at-period-end Configuration response field.

- [[source-stripe-api-customer-portal-configurations-create#July 2025 Basil Portal quantity adjustment|July 2025 Basil Portal quantity adjustment]] — July 2025 Basil changelog for per-product quantity controls on Customer Portal configurations.
- [[source-stripe-api-customer-portal-configurations-create#September 2025 Clover Portal trial update behavior|September 2025 Clover Portal trial update behavior]] — The September 30, 2025 Clover release lets Portal configuration select whether a trial continues during a subscription upgrade or downgrade.

- [[source-stripe-api-customer-portal-configurations-create#December 2025 Clover Portal billing-cycle anchor|December 2025 Clover Portal billing-cycle anchor]] — The dated release sets the billing cycle anchor for customer-initiated Portal subscription changes on the Portal Configuration.

- [[source-stripe-api-customer-portal-sessions-create#August 2026 Dahlia customer update deep link|August 2026 Dahlia customer update deep link]] — Dated Billing Portal Session Create flow for opening the customer’s billing information page and the corresponding Session response fields.

- [[source-stripe-customer-management#November 2026 Customer Portal overview]] — Customer Portal self-service, Connect configuration and subscription limits.

- [[source-stripe-customer-management-activate-no-code-customer-portal#November 2026 activating the no-code Customer Portal]] — No-code Customer Portal activation, login links and workflow boundaries.

- [[source-stripe-api-customer-portal-configurations-object#November 2026 Customer Portal cancellation and retention settings]] — Portal cancellation feedback, coupon configuration and the separate Retention Rules option.

- [[source-stripe-customer-management-configure-portal#November 2026 configuring Customer Portal in Dashboard]] — Dashboard Portal configuration, subscription changes and cancellation settings.

- [[source-stripe-customer-management-integrate-customer-portal#November 2026 Customer Portal integration]] — Portal configuration, authenticated session creation and subscription webhook integration.

- [[source-stripe-api-customer-portal-sessions-create#November 2026 Customer Portal deep links]] — Dated Customer Portal deep-link flows, completion and return behavior.

## Subscription Statuses

For automatic collection with `allow_incomplete` or `default_incomplete`, an initial invoice requiring payment can leave the subscription `incomplete`. Paying it activates the subscription. If still unpaid after 23 hours, the status becomes `incomplete_expired`, the invoice is voided and invoicing stops. With `error_if_incomplete`, a failed initial payment prevents creation. Delayed methods can initially show `active` while payment is processing. As described above, later failure can leave the invoice open and the subscription `past_due`. Required customer action can also cause `past_due`. After retries run out, settings determine `canceled` or `unpaid`. For `send_invoice`, missing the due date produces `past_due` and missing the additional deadline produces `canceled` or `unpaid`. A `trialing` subscription can also enter `paused` under the configured trial-end policy. See [[source-stripe-api-subscriptions-object#December 29, 2026 · The Subscription object|collection and status]].

- [[source-stripe-api-customers-object#Customer delinquency and subscription status]] — 2026-11-07 object reference for Customer-wide invoice delinquency and the separate per-subscription status check.

- [[source-stripe-api-subscriptions-list]] — November 2026 List API status filters, item-period bounds and test-clock scope.
- [[source-stripe-api-subscriptions-object]] — November 2026 object fields, cancellation timestamps and collection-specific status descriptions.

## Yearly Prices in Monthly Terms

Dashboard setting (Checkout and Payment Links settings → "per month") shows equivalent monthly rate below yearly total in Checkout, Payment Links, pricing tables, and buy buttons. With upsell: strikethrough shown if yearly has lower monthly equivalent. Not eligible when: recurring + one-time mix, non-annual intervals, free trials, billing cycle anchors, usage-based pricing.

## Subscription Upsells

Dashboard-only feature to offer longer-term plan upgrades (e.g., monthly → yearly) during Checkout:

- Configure on Price details page; immediately applies to eligible sessions
- **Price pair requirements**: same Product, currency, both recurring, matching tax_behavior/tiers/transform_quantity; non-metered only
- **Session eligibility**: subscription mode + exactly 1 recurring price
- Savings displayed as amount or percentage (1-billing-cycle basis)
- Always retrieve `line_items` after `checkout.session.completed` — they update to reflect the selected price
- Trial length unchanged; coupons apply to upsell price with duration counting from first application

## Billing Cycle Anchor

- `subscription_data.billing_cycle_anchor` in Checkout subscription mode — Unix timestamp that aligns future billing-cycle dates. The first full invoice can precede a config-derived anchor; see [[source-stripe-subscriptions-billing-cycle]] (2026-05-12 lines 112–114; 2026-11-07 lines 83–85).
- Default `proration_behavior: 'create_prorations'` — prorated charge for initial period
- `proration_behavior: 'none'` — initial period is free; no $0 invoice; `payment_status = 'no_payment_required'`
- **Checkout limitations**: Checkout cannot combine a trial with a billing-cycle anchor, and its `proration_behavior=none` cannot be used with one-time prices. The Subscriptions API does document `trial_end` with an anchor; see [[source-stripe-subscriptions-billing-cycle]] (2026-05-12 lines 160–207; 2026-11-07 lines 115–149). The existing `amount_off` coupon restriction with `create_prorations` remains a separate Checkout limitation, not established by this billing-cycle guide.

- [[source-stripe-subscriptions-backdate#November 2026 Checkout backdating preview]] — November private-preview Checkout backdating, eligible billing mode and completion scope.

## Limit Customers to One Subscription

- Detection: Stripe matches by `Customer` object (if in session) or **email address**
- Redirect to portal or your website — configured in Dashboard → Checkout and Payment Links settings
- Portal requires no-code portal + login link enabled; disabling login link re-enables multi-sub creation
- Active statuses that trigger redirect: `active`, `past_due`, `unpaid`, `paused`
- Works with Checkout (hosted + embedded) and Payment Links

## Free Trials

Stripe's May and November 2026 guides label the `trial_end`/`trial_period_days` free-trial period a legacy integration path and recommend separate Trial Offers for new integrations. Trial Offers have their own preview and flexible-billing constraints; Checkout's documented no-payment-method trial path here remains the legacy period path. [[source-stripe-subscriptions-free-trials]]

- At Checkout creation use `subscription_data.trial_period_days` or a future Unix timestamp in `subscription_data.trial_end`. For an existing subscription, `trial_end=now` ends the trial immediately. See [[source-stripe-subscriptions-free-trials#December 29, 2026 · Use free trial periods on subscriptions|subscription trial timing]].
- Max 730 days; practical issues at longer trials: PM expiry, lower conversion
- **No PM in this Checkout Session**: `payment_method_collection: 'if_required'` makes payment-information collection optional; set `subscription_data.trial_settings.end_behavior.missing_payment_method` to `cancel` or `pause` for the documented Checkout end behavior. [[source-stripe-subscriptions-free-trials]]
- **End behavior**: `subscription_data.trial_settings.end_behavior.missing_payment_method: 'cancel'` or `'pause'`
  - Pause = no invoices and can remain paused indefinitely. A payment method may be added through the portal, but resume and payment of the resumption invoice are required before reactivation; the API can begin resume without a method attached. The 23-hour auto-void applies only if the invoice's PaymentIntent has no attached method and remains unconfirmed. [[source-stripe-subscriptions-free-trials]]
- Before sending a payment reminder from `customer.subscription.trial_will_end`, check the subscription status and latest invoice for a payment already collected. Shortening a trial to fewer than three days can fire the event immediately, including in the payment transaction. See [[source-stripe-api-events-types#Trigger distinctions]]. The reminder can direct the customer to the portal when the payment check supports sending it.
- Card network compliance requirements apply

- [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer requirements]] — Item-level Trial Offers with an invited hosted Checkout exception and a prebilling override of missing-method behavior.

- [[source-stripe-subscriptions-free-trials#May 2018 trial_from_plan default and exception|May 2018 Plan trial change]] — historical `trial_from_plan` default and exception for a Subscription that is already trialing when the Plan changes.

## Extensions

- **Free trials.** Use `trial_period_days` or `trial_end` on subscription creation. In Checkout, `subscription_data.trial_period_days` sets the duration. Use `subscription_data.trial_settings` to choose what happens if the payment method is missing. See [[source-stripe-subscriptions-free-trials#December 29, 2026 · Use free trial periods on subscriptions|legacy subscription trials]].
- **Dynamic trial updates** (private preview): update `subscription_data.trial_period_days` or `subscription_data.trial_end` server-side via `runServerUpdate`; `trial_period_days` and `trial_end` are mutually exclusive; must use same field to remove as was used to set; see [[source-stripe-checkout-dynamic-trials]]
- **Discounts/coupons**: apply at checkout or via API
- **Usage-based billing**: metered prices; `usage_type: 'metered'` on Price
- **Pricing tiers**: `billing_scheme: 'tiered'` with `tiers` array
- **Prorations**: automatic on plan changes; configurable
- **Entitlements.** For a recurring service Product with associated Features, the 2026-11-07 Billing APIs overview says an active Entitlement is created for each associated Feature on subscription creation. The 2026-11-07 subscription overview instead ties active-entitlement creation to the subscription becoming `active`. Its 2026-05-12 capture also described creation at subscription creation. Treat the timing as a dated documentation conflict. Check retrieved active entitlements or tracked active subscription status. For delayed methods, also confirm payment success before granting paid features. A `trialing` subscription can receive trial access separately. Use `entitlements.active_entitlement_summary.updated` ([[raw/stripe-api-events-types-2026-12-29|December 29 event types, lines 410–411]]) to recheck access when entitlements change. See [[source-stripe-billing-apis]], [[source-stripe-subscriptions-overview]] and [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element#December 29, 2026 · Build a subscriptions integration|delayed payment fulfillment]].
- **Multiple products**: multiple `line_items` per subscription session

- **Item quantity and grouping**. One Subscription groups same-currency Prices on an invoice, while separate Subscriptions keep independent billing periods, invoices and charges. Explicit quantity applies to licensed Prices. The Quantities guide lists 100 flexible and 20 classic items. The generic Create reference describes an up-to-20 request array, leaving the limit for one flexible Create request unresolved. See [[source-stripe-billing-subscriptions-quantities]].

## Plan Change

```js
await stripe.subscriptions.update(subscriptionId, {
  cancel_at_period_end: false,
  items: [{ id: currentItemId, price: newPriceId }],
});
// Triggers customer.subscription.updated
```

**Customers v1.** Use `stripe.invoices.createPreview({ customer, subscription, subscription_details: { items: [...] } })` to show customers the prorated amount before confirming.

**Accounts v2.** Supply the customer-configured Account ID as `customer_account`. The example preview handler reads `customerAccountId`. Check the identifier sent by the client against the handler before copying the [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (iOS)|iOS]] or [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (React Native)|React Native]] sample.

## Cancellation

`stripe.subscriptions.del(subscriptionId)` → triggers `customer.subscription.deleted`.

> **Canceled subscriptions cannot be reactivated.** Collect updated billing information, update the customer’s default payment method, then create a new subscription on the existing customer record. See [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element#December 29, 2026 · Build a subscriptions integration|the December subscription guide]].

- [[source-stripe-api-subscriptions-object#March 2026 Dahlia test subscription retention cancellation reason|March 2026 Dahlia test subscription retention cancellation reason]] — March 2026 Dahlia adds the test/sandbox-only reason for automatic cancellation under Stripe’s retention policy.

## Customer Models

- **Customers v1**: `stripe.customers.create(...)` — `customer` param on session
- **Accounts v2**: The 2026-04-21 Elements subscriptions guide recommends customer-configured Accounts for most use cases and says Accounts v2 was generally available to Connect users but in public preview for other Stripe users; preview participants needed a preview API version. Its `2026-03-25.dahlia` is a dated example pin, not a universal requirement or current account-access proof. The guide uses `stripe.v2.core.accounts.create(...)` with `configuration.customer` and `customer_account` on a Checkout Session. See [[source-stripe-build-subscriptions-elements]].

- [[source-stripe-accounts-v2-use-accounts-as-customers]] — November 2026 customer-model guide for Accounts v2 interoperability, webhook mapping and preview limits.

- [[source-stripe-api-customers-create]] — 2026-11-07 Customers v1 Create REST reference for conditional tax inputs, invoice balance, and legacy source attachment.
- [[source-stripe-api-customers-delete]] — 2026-11-07 Customers v1 Delete REST reference for permanent deletion, immediate active-subscription cancellation, and historical retrieval.
- [[source-stripe-api-customers-list]] — 2026-11-07 Customers v1 List REST reference for filtering, pagination, and the test-clock exclusion.
- [[source-stripe-api-customers-retrieve]] — 2026-11-07 Customers v1 Retrieve REST reference for ordinary Customer reads and reduced deleted Customer responses.
- [[source-stripe-api-customers-search]] — 2026-11-07 Customers v1 Search REST reference for query syntax, pagination, indexing delay, and merchant scope.

The [[source-stripe-billing-customer#December 29, 2026 · Customers|December 29 Customers guide]] permits billing a Customer in other currencies. The default stays fixed once set or once an invoice, invoice item or credit balance is created. One Customer cannot have two active subscriptions in different currencies.

The November 2026 Customers v1 Billing guide says a Customer’s recurring billing currency locks on setting it or creating an invoice, invoice item or credit balance. The guide recommends one Customer per currency for an entity billed in more than one. See [[source-stripe-billing-customer]].

- [[source-stripe-billing-multi-entity-business]] — November 2026 multi-entity Billing architecture, account-scoped subscriptions, catalogs and entitlement lookups.

- [[source-stripe-customer-balance#November 2026 manual credit on an open invoice]] — Billing customer balance.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents#Customer identity and Subscription creation]] — November Elements with Payment Intents Customer fields, Accounts v2 preview and example version.

- [[source-stripe-api-customers-create#September 2025 Clover Customer business and individual names|September 2025 Clover Customer business and individual names]] — The September 30, 2025 Clover change adds business and individual name fields to Customers v1 and records the omitted `name` precedence on Create.

## Checkout Sessions Subscription Flow

**Elements with Checkout Sessions.** Create a Session with `mode: 'subscription'` + `ui_mode: 'elements'` + `customer` or `customer_account`. Client uses `checkout.createPaymentElement()` + `actions.confirm()`. `canConfirm` property gates the Pay button. Display `session.lineItems` and `session.total.total.amount`.

**Embedded Checkout.** For the [[source-stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6#December 29, 2026 · Build a subscriptions integration (embedded Checkout for web)|embedded subscription page]], set `ui_mode=embedded_page` and use the returned Session `client_secret` to mount Checkout.

- [[source-stripe-subscriptions-backdate#November 2026 Checkout backdating preview]] — Separate Checkout subscription backdating guide for the `2026-09-30.preview` API version.

## Sources

- [[source-stripe-checkout-build-subscriptions#November 2026 · payments/subscriptions]] — November 2026 Checkout Sessions overview of subscription pricing models, private-preview Trial Offers and free trials.

- [[source-stripe-payments-checkout-subscriptions-update-payment-details]] — November 2026 Checkout guide to changing future invoice payment defaults for an existing subscription or customer using setup mode and REST updates.

- [[source-stripe-no-code-subscriptions]] — November 2026 no-code Dashboard guide to manual subscription setup, usage-based invoicing, cancellation, payment collection pauses and iOS app limitations.


- [[source-stripe-checkout-build-subscriptions]] — Full Checkout subscription integration: product/price setup, session creation, webhook provisioning, customer portal, flexible billing mode, test cards
- [[source-stripe-build-subscriptions-elements]] — End-to-end Elements subscriptions guide: entitlements, plan change, proration preview, cancel pattern, Accounts v2
- [[source-stripe-inapp-digital-goods-custom-checkout]] — April/November 2026 iOS digital-goods subscription guide: merchant-owned Elements web checkout, Accounts v2 or Customers v1 identity, default_incomplete initial payment, verified invoice/subscription webhooks, and universal-link return; Apple Pay US/EEA scope is a dated guide statement
- [[source-stripe-inapp-digital-goods-customer-portal]] — iOS subscription management portal: billingPortal.sessions.create, customer.subscription.* webhooks, product catalog config, tax ID collection
- [[source-stripe-recurring-payments-overview]] — Stripe recurring payments overview: subscription creation via Dashboard/Payment Links/Checkout/Elements, flexible billing_mode, Accounts v2 customer_account, confirmation_secret expand
- [[source-stripe-billing-apis]] — Billing API objects overview (May and November 2026 captures): 11 objects, customer model variants, entitlements, and the qualified Invoice → PaymentIntent narrative/table conflict
- [[source-stripe-subscriptions-overview]] — Dated subscription lifecycle: collection-method split, 8 statuses, configurable invoice-based status resolution, initial versus recurring recovery, active-entitlement provisioning

> [!warning] Contradiction
> The 2026-05-12 overview describes active entitlements at subscription creation and a paid invoice as unconditionally activating a subscription; the 2026-11-07 overview ties entitlements to activation and makes status depend on governing invoices. The newer overview also excludes Smart Retries for an initial `incomplete` payment despite the older generic retry advice. Preserve the May capture as dated evidence and consult [[source-stripe-subscriptions-overview]] for the captured conditions.
- [[source-stripe-billing-collection-method]] — Billing collection-method guide (2026-11-07 capture): invoice and subscription collection choices, first-payment and failed-payment conditions
- [[source-stripe-checkout-subscriptions-quickstart]] — May and November 2026 hosted Checkout subscription quickstart: recurring Price lookup key, customer portal, webhook and active-status access check; dated variants and optional features in source
- [[source-stripe-subscriptions-design-integration]] — Design guide: 4 pricing models, 7 checkout interfaces, 3 billing timing models, integration matrix
- [[source-stripe-build-subscriptions]] — Full integration guide: 3 UI paths (hosted/embedded/Elements), billing_mode:flexible, provision access pattern, test payment methods
- [[source-stripe-recurring-pricing-models]] — May and November 2026 overview of flat-rate, per-seat, tiered and usage-based models. See the source for the dated usage-based route and quantity or usage tier calculations.
- [[source-stripe-flat-rate-pricing]] — May and November 2026 flat-rate guides covering Products, monthly and yearly recurring Prices, and Subscription setup.
- [[source-stripe-per-seat-pricing]] — May and November 2026 per-seat guide for recurring Prices, subscription-item seat quantity and dated Dashboard scheduling instructions
- [[source-stripe-usage-based-pricing]] — Usage-based pricing: licensed vs metered usage_type, billing_scheme:tiered + meter, credit burndown via billing.creditGrants
- [[source-stripe-tiered-pricing]] — Tiered pricing guide covering volume and graduated calculations, flat amounts at zero quantity, and the May and November 2026 API examples.
- [[source-stripe-subscriptions-setup-intents]] — SetupIntents for zero-payment subs: auto-created, requires_action vs requires_payment_method, doesn't auto-cancel on subscription end
- [[source-stripe-subscriptions-migration]] — Migration overview: Zuora/Recurly/Chargebee → toolkit (no-code) or APIs; PAN import; 4-scenario decision matrix
- [[source-stripe-subscriptions-migration-toolkit]] — Billing migration toolkit (May and November 2026 captures): three CSV paths, scheduled-start and cancellation windows, collection validation, toolkit-specific proration default, and tax/sample contradictions

> [!warning] Contradiction
> The May toolkit capture said blank/omitted `proration_behavior` defaults to `create_prorations` and blank external-tax fields would follow the Billing integration after go-live. The November capture says this toolkit CSV defaults to `none` and blank tax fields do not enable future automatic tax. Its unchanged Basic example also says 20 USD in prose but puts 50 in the one-time amount field. See the dated [[source-stripe-subscriptions-migration-toolkit]]; do not treat sample rows as verified upload templates.
- [[source-stripe-subscriptions-migration-api]] — API migration: Subscription API permitted, Schedules recommended for future starts; default payment method for automatic collection, conditional legacy price_data, ID and mid-cycle mapping, sandbox test clocks

> [!warning] Contradiction
> The 2026-05-12 API migration capture lists a one-year legacy-price interval limit; the 2026-11-07 capture lists three years. They are dated documentation claims, not a live API validation. Both prose examples denote June 1, 2022 at 00:00 UTC, but their unchanged `start_date=1654066801` denotes 07:00:01 UTC. The intended sample time is unresolved. See [[source-stripe-subscriptions-migration-api]] and its preserved raw captures.
- [[source-stripe-subscriptions-webhooks]] — May and November 2026 subscription webhook guide: 26 main-table events, four additional risk/customer-data rows, versioned risk-event lookup, active-status access gate, invoice.created finalization risk, and EventBridge/Event Grid routing
- [[source-stripe-subscriptions-billing-cycle]] — Billing-cycle guide (2026-05-12 and 2026-11-07): new-subscription config or timestamp, versioned reset-to-now behavior, private-preview flexible-mode timestamp reset, trial-as-anchor, and automatic reset cases
- [[source-stripe-subscriptions-trial-offers]] — Trial Offers API (preview): discounted/free/upgrade/item-level trials, flexible billing required, opt-in cancellation
- [[source-stripe-subscriptions-free-trials]] — Legacy trial_end/trial_period_days (May and November 2026): no-PM end choices, paid-invoice resume gate, conditional 23-hour void, billing-anchor example
- [[source-stripe-subscriptions-billing-mode]] — Flexible billing mode: migrate API, proration_discounts itemized/included, schedule inheritance, cannot revert to classic
- [[source-stripe-subscriptions-billing-mode-compare]] — Classic vs flexible billing comparison (May and November 2026 captures): prorations, usage, anchors, pending items, cancellations, trials, mixed intervals, and item limits; scenario-specific differences
- [[source-stripe-subscriptions-mixed-interval]] — Mixed interval subscriptions: item-level periods, interval alignment rules, cancellation, Checkout limitation
- [[source-stripe-products-prices]] — Catalog modeling with recurring Prices, the matching interval and count rule outside flexible billing, and the three-year maximum
- [[source-stripe-subscriptions-coupons]] — Coupons/promotion codes: duration behaviors, stackable discounts, promo code restrictions, update rules
- [[source-stripe-subscriptions-modify]] — Modify subscriptions hub: billing-related vs non-billing update distinction, discount+proration mixed-call behavior, pending updates
- [[source-stripe-subscriptions-change-price]] — Change price (upgrade/downgrade): item-ID pitfall, quantity reset, billing period rules, zero-amount edge cases, usage meter notes
- [[source-stripe-subscriptions-prorations]] — Prorations: 6 triggers, exhaustive non-trigger list, classic vs flexible credit prorations, preview locking, unpaid invoice handling
- [[source-stripe-subscriptions-pending-updates]] — Pending updates: payment_behavior=pending_if_incomplete, 27 supported PMs, expiry logic, metered item edge cases, 3 webhook events
- [[source-stripe-subscriptions-cancel]] — Cancel subscriptions: immediate/period-end/custom-date/schedule methods, invoice item handling, dispute config, billing anchor behavior
- [[source-stripe-subscriptions-pause]] — True pause (flexible billing only): bill_for, 6 blocking conditions, resume invoice 23h window, 4 webhook events
- [[source-stripe-subscriptions-prebilling]] — May 2026 preview and November 2026 prebilling guides: `billing_schedules`, `bill_until`, licensed-item scope, updated API prerequisite and total-cycle limit, invoice timing by `proration_behavior`
- [[source-stripe-subscriptions-invoices]] — Subscription invoices: lifecycle, 4-level payment priority, draft window, void rules, metadata propagation
- [[source-stripe-subscriptions-ach-debit]] — ACH subscription: 10-day microdeposit window, default PM webhook required, trial SetupIntent flow, Checkout delayed notification events
- [[source-stripe-subscriptions-amazon-pay]] — May 2026 Amazon Pay subscription guide: SetupIntents, PaymentIntents and hosted Checkout paths; November 2026 capture is a variant index
- [[source-stripe-subscriptions-bacs-debit]] — Bacs subscription: Checkout-only, delayed notification, 9 test accounts, inline pricing, trials, tax rates, coupons
- [[source-stripe-subscriptions-bank-transfers]] — Set `collection_method=send_invoice` and configure `days_until_due`. The bank transfer subscription examples use 30 days and `customer_balance`. The guide also covers cash balance payments and the Accounts v2 path.
- [[source-stripe-subscriptions-becs-debit]] — AU BECS subscription guide (May/November 2026): SetupIntent and DDR, first-payment check, conditional insufficient-funds retry, mandate URL sharing
- [[source-stripe-subscriptions-cash-app-pay]] — Cash App Pay subscription guide: three detailed paths in the 2026-05-13 capture; 2026-11-07 base capture is a variant index. Direct API examples show QR/redirect authentication.
- [[source-stripe-subscriptions-klarna]] — Klarna subscription: Checkout (recommended) + Payment Element, 23 countries, email-based test approve/deny, BNPL options vary by country
- [[source-stripe-subscriptions-paypal]] — May 2026 PayPal subscription guide: Stripe-hosted Checkout + Direct API SetupIntent; billing agreement, update off_session guidance, mandate.updated on revoke; November 2026 index links variants only
- [[source-stripe-subscriptions-pix]] — Pix subscription: November variant index; May combined guide covers three mandate-based paths, cross-border tax-ID statement, setup versus payment outcomes and six sandbox email patterns
- [[source-stripe-subscriptions-revolut-pay]] — Revolut Pay subscription: May 2026 guide covers three paths; `usage=off_session` on SetupIntent creation and `off_session=true` on SetupIntents-path subscription creation; November capture is variant navigation only
- [[source-stripe-subscriptions-kr-card]] — May 2026 KR card subscription guide: KRW pricing instruction and SetupIntent, direct Subscriptions API, and hosted Checkout examples. `usage=off_session` and `mandate_data` occur in specific direct requests, while the Checkout example omits them; the November 2026 capture is a variant index only.
- [[source-stripe-subscriptions-kakao-pay]] — May 2026 Kakao Pay subscription guide: dated KRW instruction and SetupIntent, direct Subscriptions API, and hosted Checkout paths with request-specific examples (the Checkout sample lists `card` and `kakao_pay`); the November 2026 capture is a navigation-only variant index.
- [[source-stripe-subscriptions-naver-pay]] — May 2026 Naver Pay subscription guide: dated KRW instruction and SetupIntent, direct Subscriptions API, and hosted Checkout paths with request-specific examples (the Checkout sample lists `card` and `naver_pay`); the November 2026 capture is a navigation-only variant index.
- [[source-stripe-subscriptions-acss-debit]] — Canadian PAD subscription guide (2026-05-13 and 2026-11-07): Checkout subscription-mode waitlist, conditional insufficient-funds retries, payment-confirmed fulfillment, default-PM webhook, 10-day microdeposit window
- [[source-stripe-subscriptions-sepa-debit]] — SEPA subscription: Checkout + Payment Element, delayed notification, 20+ country IBAN test tables
- [[source-stripe-subscriptions-stablecoins]] — Stablecoin subscription: May 2026 three-path guide with crypto method examples; Payment Intents uses a USDC price example, Checkout and Setup Intents use USD examples; MetaMask and Amoy are recommended sandbox tools; November capture is variant navigation only
- [[source-stripe-subscriptions-twint]] — dated May 2026 TWINT subscription examples for Checkout, Setup Intents and Subscriptions API; November 2026 variant index. Direct API examples include mandate_data and return_url, while the Checkout example does not; setup success and first-payment success are distinct.
- [[source-stripe-subscriptions-ideal]] — 2026-05-13 iDEAL→SEPA variants: hosted Checkout first payment or refunded 0.01 EUR trial collection; Direct API refunded setup collection, generated SEPA method, and off_session update guidance. 2026-11-07 capture is a variant index only.
- [[source-stripe-subscriptions-pause-payment]] — pause payment collection: 3 behaviors (void/keep_as_draft/mark_uncollectible), vs true pause, resumes_at, unpausing
- [[source-stripe-subscriptions-third-party]] — May 2026 guide for own-processor custom PaymentMethods/PaymentRecords and separate out-of-band invoices, including its 23-hour reporting window; November 2026 base capture is a variant index only
- [[source-stripe-billing-taxes-collect]] — collecting taxes on subscriptions: Stripe Tax (Elements without Intent, address validation) vs Tax Rates (cascade rules, dynamic Checkout)
- [[source-stripe-billing-customer-tax-ids]] — Customer Tax IDs: 130+ types, reverse charge flag, AU/EU/GB auto-validation, customer.tax_id.updated webhook
- [[source-stripe-billing-taxes-migration]] — migrating subscriptions to Stripe Tax: automated tooling, manual steps, tax_behavior immutability, schedule to avoid prorations
- [[source-stripe-subscriptions-schedules]] — subscription schedules: phases, dual proration settings, metadata merge rules, direct update auto-split, 10 use cases
- [[source-stripe-subscriptions-backdate]] — backdating: classic vs flexible line items, 3 usage patterns, coupon duration gotcha (counts from backdate, not API call)
- [[source-stripe-billing-analytics]] — billing analytics: MRR definition + 6 growth components, ARPU, LTV, cohort retention, configurable discount/subscriber settings, 3 CSV reports
- [[source-stripe-billing-benchmarks]] — benchmarking: k-NN peer matching, ≥5 subs access, 7 benchmarked metrics, percentile display

- [[source-stripe-subscriptions-modify#November 2026 Subscription Item Create API]] — Item addition with payment and proration controls.
- [[source-stripe-api-subscription-items-object]] — November 2026 item periods, billed coverage and discount and tax precedence.
- [[source-stripe-subscriptions-modify#November 2026 Subscription Item Update API]] — Direct item price, quantity and invoice behavior.
- [[source-stripe-api-subscriptions-create]] — November 2026 direct Create API, first-invoice payment behaviors and prebilling boundary.

- [[stripe-billing-test-clocks]] — Billing test-mode simulation, clock operations, and lifecycle events.

- [[source-stripe-subscriptions-kakao-pay#November 2026 Kakao Pay with Setup Intents]] — November Kakao Pay SetupIntents branch. Documents separate creation and payment steps with unresolved sequence wording.
- [[source-stripe-subscriptions-naver-pay#November 2026 Naver Pay with hosted Checkout]] — Stripe-hosted subscription Checkout with Customer authorization for subsequent Naver Pay payments.
- [[source-stripe-billing-subscriptions-ng-card-hosted-checkout]] — November Naira card subscription Checkout. Uses the returned Session URL and requires authorization for future card use.
- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — PayTo subscription mode, future bank-account authorization and an amount-limited mandate example.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations#December 29, 2026 · Adds browser binding to Customer Portal Configurations|Adds browser binding to Customer Portal Configurations]] — Stripe `2026-12-16.endive` release note on optional browser binding for hosted Customer Portal sessions through Configuration Create and Update.
- [[source-stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update#December 29, 2026 · Adds timestamp support to Subscription billing cycle anchor updates|Adds timestamp support to Subscription billing cycle anchor updates]] — Stripe `2026-12-16.preview` changelog for flexible-mode Subscription anchor timestamp updates, paused Subscription resumes and invoice previews.
- [[source-stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error#December 29, 2026 · Adds an error code for invalid billing cycle anchor timestamp|Adds an error code for invalid billing cycle anchor timestamp]] — Stripe `2026-12-16.endive` changelog for invalid billing cycle anchor timestamps on subscription updates and invoice previews.

- [[source-stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions#December 29, 2026 · Adds an error code for billing cycle anchor and trial validation on subscriptions|Adds an error code for billing cycle anchor and trial validation on subscriptions]] — Stripe `2026-10-28.endive` changelog for billing cycle anchor and trial end validation errors on subscription updates and invoice previews.
- [[source-stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions#December 29, 2026 · Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions|Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions]] — Stripe `2026-10-28.endive` changelog for subscription invoice settings on Checkout Session creation and Payment Link creation and updates.
- [[source-stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions#December 29, 2026 · Adds support for the SeQura payment method for invoices and subscriptions|Adds support for the SeQura payment method for invoices and subscriptions]] — Stripe API `2026-10-28.endive` release note on SeQura installments for `send_invoice` invoices and subscriptions in Spain and authorization for each invoice.

- [[source-stripe-build-subscriptions-elements#December 29, 2026 · Build a subscriptions integration with Elements|Build a subscriptions integration with Elements]] — December 29, 2026 Stripe web guide to fixed-price subscriptions with Elements and Payment Intents, including conditional tax setup, first-payment confirmation and webhook-based access management.

- [[source-stripe-api-plans-object#December 29, 2026 · The Plan object|The Plan object]] — December 29, 2026 Stripe Plan object REST reference covering sandbox `livemode` values and licensed versus metered subscription billing.
- [[source-stripe-subscriptions-bank-transfers#December 29, 2026 · Set up a subscription with bank transfers|Set up a subscription with bank transfers]] — December 29, 2026 Stripe Billing guide to bank transfer subscriptions for Customers v1 and Accounts v2, including the revised Accounts v2 cash balance path.
- [[source-stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6#December 29, 2026 · Build a subscriptions integration (embedded Checkout for web)|Build a subscriptions integration (embedded Checkout for web)]] — December 29, 2026 Stripe Billing guide to embedded Checkout for fixed-price web subscriptions, return-page retries and access provisioning.
- [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (iOS)|Build a subscriptions integration (iOS)]] — Stripe’s December 29, 2026 native iOS PaymentSheet guide for fixed-price subscriptions, first-invoice confirmation, conditional tax setup and verified webhook handling.
- [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (React Native)|Build a subscriptions integration (React Native)]] — Stripe’s December 29, 2026 React Native Mobile Payment Element guide covers fixed-price subscriptions, first-invoice confirmation, recurring Apple Pay and verified webhook handling.

- [[source-stripe-billing-subscriptions-manage-subscriptions-requiring-attention#December 29, 2026 · Manage subscriptions that require attention|Manage subscriptions that require attention]] — Stripe Billing Dashboard and API guide to failed subscription invoice finalization, recovery through the referenced or a later-created invoice, and separate handling of older drafts.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents#December 29, 2026 · Build a subscriptions integration|Build a subscriptions integration]] — Stripe web guide for fixed-price subscriptions with Elements and Payment Intents, covering Subscription creation before payment collection, conditional tax setup and verified webhook handling.
- [[source-stripe-subscriptions-migration-toolkit#December 29, 2026 · Migrate subscriptions to Stripe Billing using toolkit|Migrate subscriptions to Stripe Billing using toolkit]] — Stripe Billing migration toolkit guide, December 29, 2026 — choose `create_prorations` to bill backdated service on the initial invoice or `none` to suppress prorations.
- [[source-stripe-recurring-payments-overview#December 29, 2026 · Recurring payments|Recurring payments]] — Stripe’s December 2026 recurring payments guide covers charging saved methods when customers are absent, setting installment phase `duration` on API `2025-06-30.basil` or later and using `end_behavior=cancel` to cancel the subscription at phase end.

- [[source-stripe-api-plans-create#December 29, 2026 · Create a plan|Create a plan]] — Stripe Plan Create REST reference, December 29, 2026 — choosing Product inputs and licensed or metered billing for `POST /v1/plans`.
- [[source-stripe-checkout-subscriptions-quickstart#December 29, 2026 · Build a prebuilt subscription page with Stripe Checkout|Build a prebuilt subscription page with Stripe Checkout]] — Stripe’s December 29, 2026 hosted Checkout subscription quickstart covers same-sandbox portal testing and the `active` status check after successful payment and redirect.

- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element#December 29, 2026 · Build a subscriptions integration|Build a subscriptions integration]] — Stripe’s December 2026 Android Mobile Payment Element guide for fixed-price subscriptions, first-invoice confirmation and webhook-based access management.
- [[source-stripe-subscriptions-free-trials#December 29, 2026 · Use free trial periods on subscriptions|Use free trial periods on subscriptions]] — Stripe’s December 2026 legacy subscription trial guide covers creation timestamps, missing payment methods and resumption.
- [[source-stripe-api-subscriptions-object#December 29, 2026 · The Subscription object|The Subscription object]] — December 2026 Stripe Subscription object reference covering collection issues and sandbox `livemode` values.
- [[source-stripe-api-customers-create#December 29, 2026 · Create a customer|Create a customer]] — 2026-12-29 Stripe Customers v1 Create REST reference for the 10-attribution limit and conditional tax and payment source inputs.

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions#December 29, 2026 · Build a subscriptions integration|Build a subscriptions integration]] — Stripe web guide for fixed-price subscriptions using Elements with Checkout Sessions, including tax setup, verified webhooks, billing anchors and customer disclosures.
- [[source-stripe-connect-subscriptions#December 29, 2026 · Create subscriptions with Stripe Billing|Create subscriptions with Stripe Billing]] — December 2026 Stripe Connect subscription guide covering charge models, Accounts v2 and Customers v1 billing, webhooks and disconnection.
- [[source-stripe-subscriptions-webhooks#December 29, 2026 · Using webhooks with subscriptions|Using webhooks with subscriptions]] — Stripe’s December 2026 subscription webhook guide covers payment failures, access decisions and invoice identification by endpoint API version.
- [[source-stripe-customer-management#December 29, 2026 · Provide a customer portal to your customers|Provide a customer portal to your customers]] — December 2026 Stripe Customer Portal guide covering self-service setup, subscription changes and cancellation limits.
- [[source-stripe-customer-management-integrate-customer-portal#December 29, 2026 · Integrate the customer portal with the API|Integrate the customer portal with the API]] — Stripe Customer Portal API integration guide for authenticated redirects, browser binding and subscription webhooks
- [[source-stripe-customer-management-configure-portal#December 29, 2026 · Configure the customer portal|Configure the customer portal]] — Stripe Dashboard guide to customer portal subscription changes, cancellation offers, pause durations and billing settings
- [[source-stripe-customer-management-activate-no-code-customer-portal#December 29, 2026 · Set up the no-code customer portal|Set up the no-code customer portal]] — Stripe no-code customer portal setup, email login matching and the Connect indirect-charge exception

- [[source-stripe-billing-customer#December 29, 2026 · Customers|Customers]] — Stripe Billing Customers guide, December 29, 2026 — default currency lock, multi-currency billing and the active subscription currency limit.
- [[source-stripe-subscriptions-billing-cycle#December 29, 2026 · Set the subscription billing renewal date|Set the subscription billing renewal date]] — Stripe renewal-date guide, December 29, 2026 — flexible-mode timestamp resets in public preview on `2026-12-16.preview` and Checkout Session redirects.
- [[source-stripe-subscriptions-design-integration#December 29, 2026 · Design a subscriptions integration|Design a subscriptions integration]] — Stripe subscription design guide covering pricing, checkout interfaces, payment timing and six implementation examples
- [[source-stripe-subscriptions-migration-api#December 29, 2026 · Migrate subscriptions to Stripe Billing using Stripe APIs|Migrate subscriptions to Stripe Billing using Stripe APIs]] — Stripe Billing API migration guide for importing subscriptions, mapping legacy prices and scheduling future starts.
- [[source-stripe-subscriptions-overview#December 29, 2026 · How subscriptions work|How subscriptions work]] — Stripe Billing subscription lifecycle guide covering delayed payment failures, renewal retries and access decisions by subscription status
- [[source-stripe-billing-subscriptions-quantities#December 29, 2026 · Set product or subscription quantities|Set product or subscription quantities]] — Stripe Billing guide to grouping subscription items, setting licensed quantities and configuring a meter for the email pricing example.
- [[source-stripe-payments-checkout-subscriptions-update-payment-details#December 29, 2026 · Update payment details|Update payment details]] — December 2026 Stripe Checkout guide to choosing payment methods in setup mode and updating Customer or Subscription defaults for future invoices.
