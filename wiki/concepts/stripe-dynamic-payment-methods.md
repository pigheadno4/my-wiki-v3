---
title: "Stripe Dynamic Payment Methods"
type: concept
category: technology
tags: [stripe, dynamic-payment-methods, payment-element, checkout, ai-models, optimized-checkout, payment-method-rules, a-b-testing]
---

## Definition

With dynamic payment methods, you manage payment method selection in the Dashboard. Stripe uses AI to choose which eligible methods to display and in what order for each checkout session. If webhooks automatically fulfill orders, adding delayed-confirmation methods may require a Payment Intents integration update. Listen for `payment_intent.succeeded` for success and `payment_intent.payment_failed` for a possible failure after initial confirmation.

Works with: Payment Element, Checkout, Payment Links, Hosted Invoice Page.

## Migration from Manual (`payment_method_types`)

- [[source-stripe-migrate-payment-methods-dashboard#December 29, 2026 · Migrate payment methods to the Dashboard|Migrate payment methods to the Dashboard]] — December 29, 2026 guide to migrating PaymentIntent creation with Elements to Dashboard-managed payment methods and handling delayed confirmations.

First check the [[source-stripe-dynamic-payment-methods#December 29, 2026 · Dynamic payment methods|December 29 migration stop conditions]] for each operation. Preserve intentional static lists and disabled configurations. Leave an affected flow unchanged if it relies on immediate results without handling delayed outcomes, or if another stop condition applies. The following changes apply only to eligible creation calls.
- **Checkout Session creation.** Omit `payment_method_types` on eligible calls. Do not add `automatic_payment_methods`.
- **Intent creation from 2023-08-16.** For eligible PaymentIntent and SetupIntent creates, remove `payment_method_types`. Omit `automatic_payment_methods` unless intentionally configuring `allow_redirects`. Preserve `allow_redirects=never` when redirects must stay excluded. Keep or add `return_url` only if a redirect method can be selected and the API or SDK requires it. Under the 2023-08-16 behavior, confirming a PaymentIntent with `off_session=true` does not require it.
- **Intent creation before 2023-08-16.** On eligible calls replace the static list with `automatic_payment_methods[enabled]=true`.
- **Updates and confirmations on any API version.** Before removing `payment_method_types` from PaymentIntent updates or confirmations or SetupIntent updates, verify the Intent was created with dynamic payment methods.

- [[source-stripe-automatic-payment-methods#August 16, 2023 automatic payment methods changelog|August 16, 2023 automatic payment methods changelog]] — Dated Intent defaults, confirmation differences and redirect filtering.

## Excluding Payment Methods Per-Transaction

Check endpoint support on the effective API version before using `excluded_payment_method_types` with PaymentIntents, SetupIntents, Checkout or the Payment Element. Stop if no supported control preserves the required restriction. See [[source-stripe-dynamic-payment-methods#December 29, 2026 · Dynamic payment methods|December migration guidance]].

```js
stripe.paymentIntents.create({
  automatic_payment_methods: { enabled: true },
  excluded_payment_method_types: ['affirm', 'acss_debit'],
})
```

> For the documented per-PaymentIntent exclusion flow, use the integration-specific `wallets` settings to control Apple Pay, Google Pay or Link. Passing those wallet types to `excluded_payment_method_types` in that flow generates an error.

## Payment method eligibility

The guides describe the following checks. Payment method configurations, amount or currency rules and A/B tests can also affect availability.

1. **Dashboard enabled**: must be turned on per account
2. **Product support** varies by method. The May and November dynamic guides cite Bacs as unavailable in Mobile Payment Element. The November support matrix marks mobile UI support and separately excludes Payment Element creation of Bacs SetupIntents. See [[source-stripe-dynamic-payment-methods]] for the dated discrepancy.
3. **Presentment currency**: most PMs support only a subset of Stripe's 135+ currencies
4. **Charge amount**: some PMs have min/max limits; final amount (incl. tax + discounts) is used
5. **API support** filters incompatible methods when `setup_future_usage` or `capture_method: manual` is set. The November 7, 2026 dynamic guide used TWINT as an example of a method without future setup. The November TWINT overview and support matrix list PaymentIntent future setup as supported, and the November matrix footnote limits supported TWINT future setup to `off_session`. The May saving guide shows one `off_session` request. See [[source-stripe-dynamic-payment-methods]] for the dated evidence. The [[source-stripe-dynamic-payment-methods#December 29, 2026 · Dynamic payment methods|December guide]] retains the general filter and omits that specific example.
6. **Customer's country**: most PMs are country-specific (e.g., BLIK Poland-only)

> Apple Pay and Google Pay use different eligibility criteria — see wallet-specific docs.

> With Connect direct charges or `on_behalf_of`, the connected account's settings determine available PMs.

- [[raw/stripe-connect-marketplace-tasks-enable-payment-methods-2026-11-07]] — Exact Marketplace payment method guidance and handoff.

## AI Models (Optimized Checkout Suite)

For each session, AI models determine payment method order and display using:
- 100+ on-session signals (real-time uptime, popularity among similar customers)
- Network signals (preferred PMs of similar businesses)
- Exploration-exploitation framework: proven strategies + continuous testing

Works alongside Dashboard rules and code-based logic.

## Dashboard Customization Features

| Feature | Purpose |
| --- | --- |
| [[stripe-payment-method-rules\|Payment method rules]] | Set visibility by amount, country, or currency for eligible non-card methods. The November 2026 guide excludes wallets, Hosted Invoice Page, and subscription creation through the listed integrations. |
| [[stripe-ab-testing-payment-methods\|A/B testing]] | Roll out PMs to a % of traffic; measure conversion impact |
| [[stripe-payment-method-configurations\|Payment method configurations]] | Different PM sets for different checkout scenarios |
| Embed PM settings component | Let connected account users manage their own PMs |

## Sources

- [[source-stripe-automatic-payment-methods#November 2026 · upgrades/manage-payment-methods]] — November 2026 upgrade guide for Dashboard-managed Intent defaults, confirmation requirements and explicit payment method lists.

> [!warning] Contradiction
> The May guide used `payment_method_types` for the explicit-list confirmation alternative. The November guide used `allowed_payment_method_types` there and retained `payment_method_types` for creation defaults. See [[source-stripe-automatic-payment-methods#November 2026 · upgrades/manage-payment-methods]].

- [[source-stripe-dynamic-payment-methods]] covers the May and November 2026 guides for advanced migration, transaction exclusions, eligibility and ranking, including dated Bacs, TWINT and Swish qualifications.
- [[source-stripe-automatic-payment-methods]] — Aug 2023 API change: omit payment_method_types → Dashboard methods; allow_redirects: never option; Elements migration

## December 2026 documentation

- [[source-stripe-dynamic-payment-methods#December 29, 2026 · Dynamic payment methods|Dynamic payment methods]] — Stripe’s December 2026 guide to migrating static payment method lists across Intents, Checkout, Billing and Payment Links, including stop conditions and `2026-09-30.endive` restrictions.
