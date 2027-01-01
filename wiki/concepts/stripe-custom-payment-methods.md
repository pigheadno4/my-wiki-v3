---
title: "Stripe Custom Payment Methods"
type: concept
category: technology
tags: [stripe, payment-element, custom-payment-methods, cpmt, third-party, payment-records, reporting]
---

## Definition

A custom payment method lets a third-party provider process the payment. The December 29, 2026 guide distinguishes display in your payment form with the Payment Intents API from private-preview Checkout redirects with the Checkout Sessions API. See [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|custom payment methods]].

## Key Concepts

- **`cpmt_` IDs**: each CPM has a unique ID starting with `cpmt_`, created in the Stripe Dashboard
- **PM type in API**: `type: 'custom'`, with `custom[type]` = the `cpmt_...` ID
- **Type IDs not API-retrievable**: store the `cpmt_` ID in your own database; retrieve it at payment method creation time
- **Processing**: completely outside Stripe — merchant handles the actual transaction with their third-party PSP
- **Reporting the result.** When you display a method in your own form, reporting through the Payment Records API is optional. For a Checkout redirect, your adapter must start the payment and report the result.
- **Presets and branding.** The May 8, 2026 guide counts more than 50 presets for common external methods. November retains preset guidance for the Payment Element and says to provide custom display name and logo for custom front ends or Payment Methods API use. It gives no updated count.

## Integration Support

The December 29, 2026 matrix separates the two integrations. The November 7 table listed Checkout support and Express Checkout Element private preview together. See [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|the dated product comparison]].

| Integration | Display in your payment form | Redirect via Checkout (private preview) |
| --- | --- | --- |
| Connect | Supported | Unsupported |
| Payment Element | Supported | Checkout Sessions API only |
| Mobile Payment Element | Supported | Unsupported |
| Subscriptions | Supported | Supported |
| Invoicing | Supported | Collect with a saved custom method. Customers cannot add one on the hosted invoice page. |
| Customer Portal | Supported | Customers can manage existing subscriptions but cannot switch a subscription to a custom method. |
| Checkout | Unsupported | Supported |
| Payment Links | Unsupported | Unsupported |
| Express Checkout Element | Private preview | Unsupported |

The May 8, 2026 product matrix marked both Checkout and Express Checkout Element unsupported. The November product overview links an Express Checkout section, while the separate captured base implementation page lists Checkout Sessions and Payment Intents variants only. The November product matrix leaves individual Checkout UI support, account enablement and API parity open. See [[source-stripe-custom-payment-methods]] and [[source-stripe-payment-element-custom-payment-methods]].

## Compliance

**Restricted methods.** The December guide prohibits crypto-related methods for custom payment methods and third-party processing in Indonesia and Thailand.

**Marks requirements**: must follow the PM provider's brand guidelines; cannot use one provider's Marks for another; cannot alter Marks without permission.

**Disclaimer highlights** (Stripe's formal position):

- Stripe is **not responsible** for CPM transaction processing (disputes, refunds, settlements, funds flows)
- Merchant is responsible for direct PSP integration, PSP agreement compliance, and correct CPM presentation
- Immediately remove the custom method and disable the PSP integration if the agreement ends or Stripe gives notice of or documents a prohibition. See [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|PSP responsibilities]].

## Setup Flow

The April 21, 2026 Payment Intents Elements guide starts with a Stripe account and a completed deferred payments integration. See [[source-stripe-payment-element-custom-payment-methods#Payment Intents Elements Setup (April 21, 2026)]].

1. In Dashboard, create the CPM, upload its logo and obtain its `cpmt_` ID.
2. Add it to the `customPaymentMethods` option when initializing Elements.
3. In the deferred form, await `elements.submit()` and handle any submission error before routing by `selectedPaymentMethod`.
4. After external processing, optionally record the actual PSP activity using `paymentRecords.reportPayment(...)`.

## Display Types

### Static

The [[source-stripe-payment-element-custom-payment-methods#December 29, 2026 · Add custom payment methods|December 29 Payment Element guide]] sets `payment.type` to `static`. On form submission, call `elements.submit()`, handle any error and check `selectedPaymentMethod`. For the matching custom method, process payment on your server or redirect to the external provider. The April 21 example below uses `options.type`.

```js
{ id: 'cpmt_....', options: { type: 'static', subtitle: 'Optional subtitle' } }
```

![Static CPM in Payment Element](../raw/assets/stripe-payment-element-custom-pm-static.png)

### Embedded (Preview)

The December 29 Payment Element example sets `payment.type` to `embedded` to render custom UI inside the Payment Element. The April 21 example below uses `options.type`. These examples alone establish no migration requirement.

```js
{ id: 'cpmt_....', options: { type: 'embedded', embedded: {
  handleRender: (container) => { /* render into DOM node */ },
  handleDestroy: () => { /* cleanup: remove SDKs, event listeners */ }
}}}
```

![Embedded CPM with custom content](../raw/assets/stripe-payment-element-custom-pm-embedded.png)

> **XSS warning.** Render only trusted content in each container supplied by `handleRender`. Uncontrolled markup, especially from users or unsanitized sources, can introduce cross-site scripting.

### Express Checkout Embedded Button (Beta Type Surface)

`@stripe/stripe-js@9.14.0` adds an `expressCheckout` configuration for a `cpmt_` method. It requires `type: 'embedded'` and a render callback for the custom button; an optional destroy callback handles cleanup. Express Checkout availability events can use the custom method ID as a dynamic key.

> [!warning] Versioned availability
> The May 8 product matrix marked Express Checkout Element unsupported. The November 7 product matrix lists private preview and links an Express Checkout section outside the captured base page. The Stripe.js 9.14.0 beta declarations describe the typed configuration and require beta access. Hosted availability and merchant enablement need separate confirmation. See [[source-stripe-custom-payment-methods]] and [[source-github-stripe-js]].

## Routing in the Submit Handler

In the April 21, 2026 deferred Payment Intents Elements implementation, await `elements.submit()` and handle errors before branching on `selectedPaymentMethod`. A matching `cpmt_` routes to the merchant's PSP flow. Other selections follow the Stripe flow. The separate November Stripe.js reference scopes submission to Elements created without an Intent and requires awaiting the result before proceeding. Payment status comes from the PSP. See [[source-stripe-payment-element-custom-payment-methods#Submit Handler Pattern]] and [[raw/stripe-js-elements-submit-2026-11-07|Stripe.js Submit reference]].

## Recording to Stripe (Optional)

This section covers the payment-form integration. The private-preview redirect route requires the adapter to report the result. See [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|reporting by integration]].

The April 2026 Payment Intents Elements, mobile and embedded mobile guides show optional server-side reporting for a payment handled by an external provider. Their examples use `2026-03-25.dahlia` with `invoice_partial_payments_beta=v3`. They create a `custom` PaymentMethod using a Dashboard `cpmt_` type ID, then report the actual processor outcome, timing and external reference with the new `pm_` instance ID. Use `guaranteed` only when the PSP result supports it. See [[source-stripe-payment-element-custom-payment-methods#Recording to Stripe (Optional)]], [[source-stripe-inapp-custom-payment-methods#Optional Server-Side Reporting]] and [[source-stripe-inapp-embedded-custom-payment-methods]].

The November [[raw/stripe-api-payment-record-report-2026-11-07|Report a payment API]] example uses `POST /v1/payment_records/report_payment` with `2026-10-28.endive` and inline `payment_method_details[custom][display_name]`. It supplies no PaymentMethod ID. Its initialized response shows `payment_method: null` and zero guaranteed amount. The separate terminal outcome reporting describes external activity. Payment completion depends on the external PSP’s result. The dated examples leave merchant access and cross-version or embedded SDK compatibility undetermined.

Enables unified reporting and back-office workflows (receipts, reports) even for off-Stripe transactions.

## Ordering

CPMs appear last in the Payment Element by default. Override with `paymentMethodOrder` on the Payment Element options.

## Logo Guidelines

- Transparent background: ensure contrast against the Payment Element background
- Background fill: include rounded corners in the file if needed
- Must scale cleanly to 16×16px (use standalone logo mark)

## Legal

Merchant is responsible for compliance with their PSP agreement and applicable laws when integrating a third-party payment processor through CPM.

## Mobile Integration (iOS/Android/React Native)

Same `cpmt_` IDs from Dashboard. Platform-specific handler patterns:

- **iOS PaymentSheet and FlowController**: The April 22, 2026 Swift examples use `async -> PaymentSheetResult` with completed, canceled or failed outcomes. The April PaymentSheet example shows the custom-method SPI import. The prose names `failure(error:)` and the examples use `.failed(error:)`. Swift EmbeddedPaymentElement uses `EmbeddedPaymentElementResult`.
- **Android PaymentSheet and FlowController**: The April guide uses `ConfirmCustomPaymentMethodCallback`. PaymentSheet prose names `onCustomPaymentMethodResult()`, while the Kotlin examples and FlowController prose use `handleCustomPaymentMethodResult()`. The Android FlowController guidance calls for a canceled result when exiting without confirming payment.
- **React Native**: `resultHandler` callback with `CustomPaymentMethodResultStatus`

See [[source-stripe-inapp-custom-payment-methods]] for PaymentSheet and FlowController. See [[source-stripe-inapp-embedded-custom-payment-methods]] for the separately documented EmbeddedPaymentElement handlers on iOS, Android and React Native.

## Notable Use Case: PayPal as CPM

Stripe offers a **low-code PayPal CPM adapter** for adding PayPal to Checkout Sessions and hosted Checkout integrations. The adapter is hosted in the merchant's environment and integrates natively with Checkout.

**Choosing a PayPal integration**

- For processing PayPal exclusively in supported European countries, consider the standard PayPal payment method.
- The PayPal adapter is a preview option requiring access. Geography alone does not establish eligibility. See [[source-stripe-payments-payment-methods-custom-payment-methods-redirect#December 29, 2026 · Redirect-based payment methods|redirect preview registration]].

## Key Players

- [[stripe]] — provides the Payment Element and optional recording infrastructure

## Sources

- [[source-stripe-paypal-custom-payment-method#November 2026 · payments/payment-methods/custom-payment-methods/paypal]] — November 2026 PayPal custom payment method preview guide covering full-page Checkout, embedded forms, Elements, merchant hosting, fees and access.

**Historical scope.**
The [[source-stripe-paypal-custom-payment-method#November 2026 · payments/payment-methods/custom-payment-methods/paypal|November PayPal guide]] offered a conditional European recommendation and required preview access. It did not direct every other merchant to the adapter.

- [[source-stripe-payments-external-payment-methods]] — Deprecated web Payment Element guide covering Divido redirects, regional external method types, Dashboard status and removal obligations.

- [[source-stripe-payment-element-custom-payment-methods]] — primary reference: setup flow, display types, submit handler, recording pattern, XSS warning
- [[source-stripe-custom-payment-methods]] — May and November custom payment method type and instance boundaries, Checkout and Express Checkout product scope, Connect request examples, and merchant and PSP responsibilities
- [[source-stripe-paypal-custom-payment-method]] — When to consider standard PayPal in Europe and how preview access affects the adapter option.
- [[source-stripe-subscriptions-third-party]] — May 2026 Billing guide for custom payment methods and PaymentRecords with external processors; November 2026 base capture links two variants only
- [[source-github-stripe-js]] — `@stripe/stripe-js@9.14.0` embedded Payment Element and beta Express Checkout Custom Payment Method declarations

- [[source-stripe-api-payment-methods-object#Redisplay and custom methods]] — November 2026 object reference for the `custom` type and its Intent boundary.

## December 2026 documentation

- [[source-stripe-payments-mobile-external-payment-methods#December 29, 2026 · Add external payment methods (deprecated)|Add external payment methods (deprecated)]] — December 29, 2026 Mobile Payment Element selector marking external payment methods guidance deprecated and directing developers to Add custom payment methods.

- [[source-stripe-payment-element-custom-payment-methods#December 29, 2026 · Add custom payment methods|Add custom payment methods]] — December 29, 2026 web Elements guide to Payment Intents custom payment methods and the Payment Intents-only Express Checkout Element preview, including button detection and removal.

- [[source-stripe-payments-checkout-custom-payment-methods#December 29, 2026 · Add custom payment methods with Elements|Add custom payment methods with Elements]] — December 29, 2026 Elements guide to displaying custom payment methods with the Checkout Sessions API and building and hosting an adapter for provider redirects.
- [[source-stripe-payments-payment-methods-custom-payment-methods-redirect#December 29, 2026 · Redirect-based payment methods|Redirect-based payment methods]] — December 2026 Stripe Checkout preview guide for redirect-based custom payment methods requiring the Checkout Sessions API and a merchant-hosted adapter to initiate payment, return the redirect URL and report the result.

- [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|Custom payment methods]] — December 2026 guide to externally processed custom payment methods, payment-form display and private-preview Checkout redirects
