---
title: "PayPal Subscriptions & Recurring Payments"
type: concept
category: technology
tags: [paypal, recurring-payments, subscriptions, vault, stored-credentials, billing-cycles, usage-pattern]
---

## Overview

PayPal offers two paths for recurring payments:

1. **Orders API + Vault** — flexible merchant-initiated charges using stored payment tokens; the Vault token describes the usage pattern, while Orders describes each subsequent charge; works with cards, PayPal Wallet, and contract-modeled Venmo subject to product eligibility
2. **Subscriptions API** — structured subscription management with billing plans, trial periods, and automated lifecycle (pause, cancel, reactivate); dashboard or REST API

## Vault-Based Recurring (Orders API)

PayPal's vault stores buyer payment methods for future merchant-initiated charges.

**Token lifecycle**:
1. Setup token created during buyer consent (expires in 3 days)
2. Payment token (vault ID) created on approval — persistent stored credential
3. Merchant uses `vault_id` in Orders API for subsequent charges

See [[paypal-vault]] for full token lifecycle details.

### `stored_credential` fields (required on every MIT)

```json
{
  "payment_initiator": "MERCHANT",
  "payment_type": "RECURRING",
  "usage": "SUBSEQUENT"
}
```

`usage_pattern` does not belong in the Orders `stored_credential` object. It belongs to the Payment Method Tokens wallet contract used while establishing the stored payment method.

### 8 `usage_pattern` values

| Pattern | Type | Amount | Frequency |
| --- | --- | --- | --- |
| `SUBSCRIPTION_PREPAID` | Subscription | Fixed | Regular |
| `SUBSCRIPTION_POSTPAID` | Subscription | Fixed | Regular |
| `RECURRING_PREPAID` | Recurring | Variable | Regular |
| `RECURRING_POSTPAID` | Recurring | Variable | Regular |
| `UNSCHEDULED_PREPAID` | Unscheduled | Fixed/variable | Irregular |
| `UNSCHEDULED_POSTPAID` | Unscheduled | Fixed/variable | Irregular |
| `INSTALLMENT_PREPAID` | Installment | Fixed | Defined |
| `INSTALLMENT_POSTPAID` | Installment | Fixed | Defined |

PREPAID = charged before delivery; POSTPAID = charged after delivery.

## Subscriptions API

The overview guides describe product and plan setup, button display, buyer agreement, subscription creation and confirmation. The December [[source-paypal-portal-subscriptions-integrate-v6|JavaScript SDK v6 guide]] gives a different sequence. The merchant’s server creates the subscription on button selection, before buyer approval. After `onApprove`, verify `ACTIVE` server-side before fulfillment. Activation alone does not establish a successful charge.

### TypeScript server SDK baseline at `2.3.0`

`@paypal/paypal-server-sdk@2.3.0` exposes a broad `SubscriptionsController`: product create/list/get/update; plan create/list/get/patch/activate/deactivate/pricing updates; and subscription create/list/get/patch/revise/suspend/cancel/activate/capture/transaction listing. This is typed API-surface evidence, not proof of merchant eligibility or a complete production billing implementation. See [[source-github-paypal-typescript-server-sdk]].

The independent exact REST-contract baseline at `90e8041` separates Catalog Products 1.0 from Subscriptions 1.8. Catalog owns product create/list/get/patch; Subscriptions owns plan management and the subscription create/get/patch/revise/suspend/cancel/activate/outstanding-balance/transaction lifecycle. See [[source-github-paypal-rest-api-specifications]].

### TypeScript server SDK delta at `2.5.0`

`@paypal/paypal-server-sdk@2.5.0` adds optional subscription response fields `status`, `statusChangeNote`, and `statusUpdateTime`, plus the public `SubscriptionStatus` enum. These expose lifecycle state; they do not introduce new activation operations or prove a successful charge. Missing optional status must not be treated as active. [[source-github-paypal-typescript-server-sdk]]

The new `BillingCycle.frequency: CycleFrequency` belongs to the merchant-managed recurring-plan metadata surface, including `OrderBillingPlan`. Its `FrequencyIntervalUnit` includes `LIFETIME`, with an interval count documented as ignored for that unit. This is **not** the subscription-plan creation type: `PlanRequest.billingCycles` still uses `SubscriptionBillingCycle` with `Frequency` and `IntervalUnit` (DAY/WEEK/MONTH/YEAR). Do not infer LIFETIME support for Subscriptions API plans. [[source-github-paypal-typescript-server-sdk]]

### v6 sample baseline at `b5f2df2`

The current sample initializes `paypal-subscriptions`, requests `RECURRING_PAYMENT` eligibility, and starts `createPayPalSubscriptionPaymentSession()`. Its Node server uses `PAYPAL_SUBSCRIPTION_PLAN_ID` when supplied; otherwise it creates a sample service product, an active USD 9.99 monthly plan, and then the subscription. This is a creation and approval example, not evidence of lifecycle management, retries, cancellation, or production eligibility.

### Historical create, activate, and revise samples at `5409a3b`

The September 2023 `paypal-examples/paypal-sdk-server-side-integration` baseline shows three JS SDK 5.1.x paths. The ordinary flow creates a subscription with a configured plan and defaults `application_context.user_action` to `SUBSCRIBE_NOW`. A `CONTINUE` example activates the approved subscription through `POST /v1/billing/subscriptions/{id}/activate`. A revise example sends another configured plan ID to `POST /v1/billing/subscriptions/{id}/revise`.

> [!warning] Historical sample validation gaps
> These examples are illustrative rather than production-ready. Their Fastify schemas require neither `subscriptionId` nor plan configuration; missing plan values become the literal string `"undefined"`. The revise browser ignores the server response, returns the original subscription ID, and then displays success. Use current Subscriptions documentation for supported lifecycle semantics and validation requirements.

### Postman lifecycle baseline at `7f7240a`

The Public APIs collection provides runnable examples for product and plan setup, plan activation/deactivation and pricing changes, and subscription create, show, update, revise, suspend, activate, cancel, balance capture, authorized-amount capture, and transaction listing. Its revise operation covers plan, quantity, shipping amount, and shipping-address changes and explicitly requires buyer consent. Stored responses are commit-qualified examples, so current lifecycle constraints and errors must still be checked against the API contract and current documentation.

### Billing plan structure (`billing_cycles` array)

A plan can include up to two trial periods followed by regular billing. The `billing_cycles` entries describe tenure, sequence, frequency, cycle count and applicable pricing. `total_cycles` controls the number of billing occurrences, with `0` for indefinite regular billing. The plan examples place setup fees in `payment_preferences.setup_fee` and taxes in `taxes`. The future-start example uses `start_time` when creating the subscription.

### 4 pricing models

Fixed, quantity-based, volume, tiered. Volume vs tiered distinction: volume applies one rate to all units based on total; tiered applies different rates to each tier bracket.

### Key constraints

- Single currency per plan
- Cannot change currency after plan created
- Dashboard integration available (no code) vs REST API (full control)
- 12 customization capabilities including trial periods, custom billing cycles, subscriber management

## Relevant Concepts

- [[recurring-payments]] — generic concept: dunning, retry logic, stored credentials standard, SCA
- [[paypal-vault]] — token lifecycle (setup token → payment token)

## Payment Failure & Recovery

The May 2025 subscription recovery guide describes automatic retries every five days, up to twice per billing cycle. After the second unsuccessful retry, the failed amount enters the outstanding balance. The [[source-paypal-portal-subscriptions-dashboard-use-dashboard|December dashboard guide]] lets merchants set the missed-cycle limit before a pause and optionally enable automatic billing of outstanding payments. The recovery guide describes full or partial capture of an outstanding balance and shows retries stopping after cancellation.

The [[source-paypal-payment-failures|payment-failures guide captured April 19, 2026]] describes algorithmic retry timing, merchant-configurable dashboard schedules and manual retries through the dashboard or Subscriptions API. The May 2025 recovery guide gives a fixed cadence. The December dashboard guide documents missed-cycle limits and optional billing of the outstanding balance. The captures do not establish how these retry instructions fit together.

**Key failure codes for subscriptions**:

- `CANNOT_BILL_PAST_DUE_BALANCE` — subscription suspended; past due balance exceeded maximum
- `REJECTED_DUE_TO_RISK_REVERSAL` — payment rejected due to a risk reversal, such as a chargeback or dispute.

**Webhook events**:

- `BILLING.SUBSCRIPTION.PAYMENT.FAILED` — failed subscription payment
- The March 2025 Subscriptions webhook reference lists `PAYMENT.SALE.COMPLETED` for a subscription payment. The [[source-paypal-payment-failures|payment-failures guide captured April 19, 2026]] lists `BILLING.SUBSCRIPTION.PAYMENT.SUCCEEDED`. The captures do not establish whether these names are interchangeable. `BILLING.SUBSCRIPTION.ACTIVATED` denotes activation alone.

See [[source-paypal-payment-failures]] for full error code reference.

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-subscriptions-choose-solution]] - 2026-12-26 · PayPal Subscriptions comparison of manual, no-code Business dashboard management and REST API automation requiring backend development and OAuth 2.0 authentication
- [[source-paypal-portal-subscriptions-dashboard-add-subscriptions]] - 2026-12-26 · PayPal Subscriptions dashboard guide for embedding a customized button, testing checkout with a sandbox buyer account and verifying active subscription status in the merchant’s PayPal account
- [[source-paypal-portal-subscriptions-dashboard-customize-subscription-button]] - 2026-12-26 · PayPal Subscriptions dashboard guide for merchants with a PayPal business account to turn on a plan, customize its checkout button and copy the code
- [[source-paypal-portal-subscriptions-dashboard-use-dashboard]] - 2026-12-26 · PayPal Subscriptions no-code dashboard guide for business owners and account admins with a PayPal Business account to save a draft or publish a plan for subscriber signup
- [[source-paypal-portal-subscriptions-integrate-v5]] - 2026-12-26 · PayPal Subscriptions JavaScript SDK v5 guide for maintaining or troubleshooting existing integrations only, with v6 recommended for new integrations
- [[source-paypal-portal-subscriptions-integrate-v6]] - 2026-12-26 · PayPal Subscriptions JavaScript SDK v6 integration guide covering recurring-payment eligibility before button display, `paypal-subscriptions` in place of deprecated `paypal-billing-agreements`, server-side creation and `ACTIVE` verification before fulfillment

### Earlier entries

- [[source-paypal-portal-subscriptions-about]] - 2026-12-26 · PayPal Subscriptions overview for recurring billing with a no-code PayPal Business dashboard button or a JavaScript SDK button that calls the Subscriptions API after buyer agreement

- [[source-paypal-checkout-recurring-payment]] — Orders API recurring: vault flow, `stored_credential` fields, billing agreement
- [[source-paypal-subscriptions-overview]] — Subscriptions API: 6-step flow, billing plan structure, 4 pricing models, 12 customization capabilities
- [[source-paypal-checkout-recurring-payments-module]] — Full `usage_pattern` table, billing plan constraints, setup vs purchase paths
- [[source-paypal-checkout-save-payment-methods-recurring]] — Save payment methods for recurring: field-level RBA schema, 7 use cases, 422 errors
- [[source-github-v6-web-sdk-sample-integration]] — runnable v6 subscription session and sample product/plan creation
- [[source-github-paypal-sdk-server-side-integration]] — historical create, `CONTINUE` activation, and plan-revise sample with documented validation gaps
- [[source-github-paypal-typescript-server-sdk]] — package-qualified `2.3.0` controller and model surface for products, plans, and subscription lifecycle operations
- [[source-github-paypal-rest-api-specifications]] — exact-SHA Catalog Products 1.0 and Subscriptions 1.8 contracts
- [[source-github-postman-collections]] — runnable product, plan, and subscription lifecycle examples at exact commit
