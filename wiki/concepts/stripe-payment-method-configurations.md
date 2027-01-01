---
title: "Stripe Payment Method Configurations"
type: concept
category: technology
tags: [stripe, payment-method-configurations, dynamic-payment-methods, payment-element, checkout, connect, pmc]
---

## Definition

Payment method configurations (PMCs) let merchants create named sets of payment methods for different checkout scenarios. Each configuration gets a `pmc_...` ID. Part of the [[stripe-dynamic-payment-methods]] customization suite.

**Checkout integration scope**: The Payment Element and Checkout paths described on this page use dynamic payment methods. The separately dated [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration|October 2025 Clover Customer Portal path]] selects a payment method configuration on the Portal Configuration.

**Default**: every account starts with "Default Config". Additional configs can be created via Dashboard or API.

## Use Cases

- Different PM sets for one-time purchases vs subscriptions
- Different PMs per product category
- (Connect) Offer connected accounts additional PMs for a different subscription fee

- [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration|October 2025 Clover Portal payment method configuration]] — October 2025 Clover route for selecting a payment method configuration through the Customer Portal Configuration.
- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration|November 2025 Clover Portal Configuration object]] — Dated object-side location of the Payment Method Configuration ID and the earlier account-enabled behavior.

- [[raw/stripe-connect-embed-payment-method-settings-2026-11-07]] — Exact Connect embedded Payment Method Settings capture.

## Create a Configuration

### API

```js
stripe.paymentMethodConfigurations.create({
  name: 'MyConfig',
  affirm: { display_preference: { preference: 'on' } },
  klarna: { display_preference: { preference: 'on' } },
})
```

- [[source-stripe-payment-method-configurations#Create a Payment Method Configuration API]] — November 2026 Create API reference for the `name` or `parent` input conditions and child creation.

### Dashboard

In Dashboard Payment methods settings, create and name the configuration. A new Dashboard configuration starts with all payment methods disabled. Set the configuration status to **Active**, save it, then enable the desired methods. Stripe filters the enabled methods for the payment’s currency and location and ranks the eligible methods.

## Use a Configuration at Checkout

Choose the configuration ID when using dynamic selection without an explicit `payment_method_types` list.

- **Server** uses `payment_method_configuration` for PaymentIntent creation or for Checkout Session creation without a Payment Element.
- **Deferred clients** use `paymentMethodConfiguration` on the Web Payment Element and `paymentMethodConfigurationId` in the iOS and Android PaymentSheet intent configuration.

The November 2026 [[source-stripe-payment-method-configurations#Select a Connect configuration by charge type|API overview]] distinguishes direct and child configuration selection by charge type. For connected-account child selection, supplying the parent ID at payment time lets Stripe resolve the associated child. Parents are managed in Dashboard.

- [[source-stripe-payment-method-configurations#November 2026 Connect multiple payment method configurations|Connect parent preference and checkout]] — Dashboard defaults, child readback and checkout resolution by parent ID.

## Dated Checkout wallet guidance

The May 2026 Checkout section describes Apple Pay as enabled by default and Google Pay as disabled by default. It describes Google Pay filtering for automatic tax without a shipping address and says Stripe-hosted Checkout needs no integration changes. The November guide gives general Checkout support for both wallets and links to testing. Current defaults and the automatic-tax filtering behavior remain unresolved from that newer wording.

## Configs vs `excluded_payment_method_types`

| Use | When |
| --- | --- |
| Multiple PMCs | Broad categories (one-time vs subscriptions); consistent offerings across similar transactions |
| `excluded_payment_method_types` | Per-transaction fine-grained control; impractical to implement with configs |

Configurations can be combined with `excluded_payment_method_types`. To control Apple Pay, Google Pay or Link for a transaction, use the integration-specific `wallets` parameters.

## Sources

- [[source-stripe-payment-method-configurations]] covers the May and November 2026 guides for Dashboard activation, server and deferred client configuration, dated Checkout wallet wording and transaction-level exclusions.

- [[source-stripe-api-payment-method-configurations-object]] — November 2026 object reference for active/default flags, child configuration links and method settings.
- [[source-stripe-payment-method-configurations#Update a Payment Method Configuration API]] — November 2026 update endpoint for activation, names and method settings, with a qualified ACSS Debit example.

## December 2026 documentation

- [[source-stripe-payment-method-configurations#December 29, 2026 · Create a payment method configuration|Create a payment method configuration]] — December 2026 Stripe Create Payment Method Configuration API reference covering `name`, child creation with `parent` and the optional `vipps` request object.
- [[source-stripe-payment-method-configurations#December 29, 2026 · Update payment method configuration|Update payment method configuration]] — December 2026 Stripe Update payment method configuration API reference covering activation for new payments, naming and optional `vipps` settings.

- [[source-stripe-payment-method-configurations#December 29, 2026 · Payment method configurations|Payment method configurations]] — December 2026 guide to selecting payment method configurations for dynamic Payment Element or Checkout flows and combining them with transaction-level exclusions.

- [[source-stripe-api-payment-method-configurations-object#December 29, 2026 · The Payment Method Configuration object|The Payment Method Configuration object]] — Stripe Payment Method Configuration object reference covering active and default flags, Connect child links, sandbox mode and nullable `vipps`.
