---
title: "Stripe Payment Methods API"
type: source
date_ingested: 2026-04-19
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-methods"
raw_files:
  - "stripe-api-payment-methods-create-2026-12-29.md"
  - "stripe-changelog-basil-2025-03-31-naver-pay-payment-method-2026-11-07.md"
  - "stripe-api-payment-methods-2026-11-07.md"
  - "stripe-api-payment-methods-attach-2026-11-07.md"
  - "stripe-api-payment-methods-create-2026-11-07.md"
  - "stripe-api-payment-methods-detach-2026-11-07.md"
  - "stripe-api-payment-methods-retrieve-2026-11-07.md"
  - "stripe-api-payment-methods-update-2026-11-07.md"
  - "stripe-payments-payment-methods-2026-11-07.md"
  - "stripe-payment-methods-api-2025.md"
tags: [stripe, payment-methods, webhooks, ach, sepa, bank-debit, customer-actions]
---

## December 29, 2026 · Create a PaymentMethod

The December 29, 2026 Stripe Create API documents `vipps` as a PaymentMethod type and an optional request object. `POST /v1/payment_methods` creates and returns a PaymentMethod, with payment authorization for Vipps taking place in the customer's Vipps app.

Stripe recommends PaymentIntents for immediate payment and SetupIntents for collecting details ahead of a future payment. The reference marks `type` optional and describes a matching hash on the resulting PaymentMethod. Particular methods may require billing details. Direct card-number submission requires PCI compliance, and Stripe strongly recommends Stripe.js. Stripe does not process user-defined `custom` methods, which cannot be used in PaymentIntents or SetupIntents. `allow_redisplay` defaults to `unspecified`, while `limited` can restrict display to a particular subscription.

On November 7, 2026, the Create reference went directly from `us_bank_account` to `wechat_pay` in both the type enum and the request objects (lines 424–428 and 439–443). On December 29, 2026, it adds `vipps` to the enum and an optional `vipps` details object, describing customer authorization in the Vipps app (lines 424–431 and 442–449). The curl example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument (both captures, lines 14–17). The US bank account example and PaymentMethod return contract remain unchanged (November lines 17–66 and 451–453, December lines 17–66 and 457–459). These edits establish neither a minimum Vipps API version nor account eligibility or live availability.

Evidence — [[raw/stripe-api-payment-methods-create-2026-12-29|Create a PaymentMethod, December 29]] · December 29, 2026, lines 5–21 and 24–66 for purpose and example, Parameters lines 82–92, 112–125, 259–260, 310–311, 427–428 and 445–446 for conditions and Vipps inputs, Returns lines 457–459.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April 19 and November 7, 2026 [[stripe]] Payment Methods API guides describe instrument details, customer actions, immediate and delayed outcomes, reusable and single-use methods, and server-side status tracking. Use a PaymentMethod with a PaymentIntent to take payment, or with a SetupIntent and Customer to save payment details for later.

## PaymentMethod and customer actions

A PaymentMethod contains instrument and billing details, including the `type` and matching type-specific hash. The payment amount and currency belong to the payment. Stripe recommends creating PaymentMethods with Stripe.js to handle sensitive payment data and customer actions. The Dashboard enables methods available to the account. Both captures say activation is generally immediate without additional contracts and point to a separate guide for geographic availability.

When the PaymentIntent requires a customer action, its `next_action` specifies the action. Card payments without 3D Secure illustrate a flow without extra authentication beyond collecting card details.

| Action | Example |
| --- | --- |
| Redirect to bank | Customer approves and authenticates in the bank's online service |
| One-time code | Customer supplies a code to verify account ownership, and the merchant sends it to the Stripe API |
| Push funds | Customer sends a transfer through the bank's online service |

### PaymentMethod REST routes and events

The November 7, 2026 [Payment Methods API family](https://docs.stripe.com/api/payment_methods) describes collecting payments with a PaymentMethod and PaymentIntent or saving instrument details on a Customer for later use. Its endpoint map lists create and update under `/v1/payment_methods`, and separates direct reads from Customer-scoped reads (raw lines 7–39 and 55–57).

| Read scope | Retrieve | List |
| --- | --- | --- |
| PaymentMethods | [`GET /v1/payment_methods/{payment_method_id}`](https://docs.stripe.com/api/payment_methods/retrieve.md) | [`GET /v1/payment_methods`](https://docs.stripe.com/api/payment_methods/list.md) |
| A Customer's PaymentMethods | [`GET /v1/customers/{customer_id}/payment_methods/{payment_method_id}`](https://docs.stripe.com/api/payment_methods/customer.md) | [`GET /v1/customers/{customer_id}/payment_methods`](https://docs.stripe.com/api/payment_methods/customer_list.md) |

The map also links the separate [`POST /v1/payment_methods/{id}/attach`](https://docs.stripe.com/api/payment_methods/attach.md) and [`POST /v1/payment_methods/{id}/detach`](https://docs.stripe.com/api/payment_methods/detach.md) endpoints (raw lines 33–39). Their operation references govern setup, ownership and removal.

The family lists `payment_method.attached` and `payment_method.detached` for attachment and detachment, `payment_method.automatically_updated` for network updates, and `payment_method.updated` for updates through the API (raw lines 41–53). See the [[source-stripe-api-events-types|event catalog]] for separate event trigger scope and the [[#Webhook events|status-tracking section]] for PaymentIntent outcomes.

- [[raw/stripe-changelog-2020-08-27-renames-automatically-updated-event-type-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical PaymentMethod event type rename.

- [[source-stripe-api-payment-methods-list]] — Generic List PaymentMethods endpoint.

- [[source-stripe-api-payment-methods-customer-list]] — Customer-scoped List PaymentMethods endpoint.

- [[source-stripe-payment-methods#Retrieve an account-scoped PaymentMethod]] — Direct account-scoped Retrieve endpoint and its Customer-scoped counterpart.

- [[source-stripe-payment-methods#Attach a PaymentMethod API]] — Attach an instrument and check the separate future-use optimization guidance.

- [[source-stripe-payment-methods#Detach a PaymentMethod API]] — Permanent detachment behavior for the same instrument.

### Create a PaymentMethod directly

The November 7, 2026 [Create API reference](https://docs.stripe.com/api/payment_methods/create) documents `POST /v1/payment_methods` and returns a PaymentMethod. Stripe recommends PaymentIntents for immediate payment and SetupIntents to collect details for future payment. The parameter table labels `type` optional and describes a matching type-specific hash on the resulting object. Individual methods can require billing details. Direct submission of a card number requires PCI compliance. The reference supports a Stripe token in the card hash for backward compatibility and strongly recommends Stripe.js (raw lines 5–9, 112–125, 259–260 and 451–453).

`allow_redisplay` defaults to `unspecified`. Checkout and Elements use the field when deciding whether to show a saved method. The schema also lists `always` and context-restricted `limited`. See [[source-stripe-payment-element-saved-pms]] for the separate display and consent conditions (raw lines 82–92).

The `custom` type is user-defined, Stripe doesn't process it, and it cannot be used in PaymentIntents or SetupIntents. See [[source-stripe-payment-element-custom-payment-methods]] for the separate custom-method integration. The optional `customer` and `payment_method` entries mention the original owner and method to share. This capture does not define sharing permissions or a complete cloning contract (raw lines 133–137, 205–206 and 310–311).

The `2026-10-28.endive` example returns an unattached non-live US bank PaymentMethod. It does not show verification or payment. Find the dated method-specific schemas and type enum in the raw parameter table (raw lines 13–66, 68–260 and 261–449).

- [[source-stripe-api-payment-methods-object#January 2026 preview Stripe Balance PaymentMethod source type]] — 2026-01-28.preview reference. Stripe Balance PaymentMethod Create no longer accepts source_type, and the response field is nullable.

## Immediate and delayed notification

| Notification | Example | PaymentIntent outcome |
| --- | --- | --- |
| Immediate | Card payment without additional authentication | `succeeded` on success or `requires_payment_method` after a failed attempt |
| Delayed | ACH Direct Debit | `processing` until a result, then `succeeded` on success or `requires_payment_method` after a failed attempt that can be retried |

While the PaymentIntent is `processing`, November recommends keeping the merchant order pending and waiting for verified success before fulfillment.

The April capture described `succeeded` as guaranteeing receipt of funds. November defines it as successful completion under the method's processing flow and says funds remain subject to refund, dispute, return, or reversal. The separate November [lifecycle guide](../../raw/stripe-payments-paymentintents-lifecycle-2026-11-07.md#L33-L34) uses funds-in-account and fulfillment language. The November [verifying-status guide](../../raw/stripe-payments-payment-intents-verifying-status-2026-11-07.md#L30-L34) places later refunds, disputes, and outcomes on the Charge even when the PaymentIntent remains `succeeded`. Verified success supports fulfillment. Balance detail and payout timing are separate, and some Charge balance data can be deferred under asynchronous capture.

## Single-use and reusable methods

Set up a reusable method, such as a card or bank debit, during a payment or in a separate setup without charging. This reduces later payment friction, including authentication and declines. Some bank transfers are single-use, are consumed after an attempt, and cannot be attached to a Customer.

- [[source-stripe-connect-charges#November 2026 Connect direct-charge PaymentMethod cloning]] — Dated platform PaymentMethod reuse across separate connected accounts.

### Attach a PaymentMethod API

The November 7, 2026 [Attach API reference](https://docs.stripe.com/api/payment_methods/attach) documents `POST /v1/payment_methods/{id}/attach`. Supply the PaymentMethod ID. The parameter table lists `customer` and `customer_account` as optional fields for a Customer or an Account representing the customer, respectively. It does not describe their combined use. The endpoint returns a PaymentMethod (raw lines 5–7, 24–29 and 83–96).

For future payments, Stripe recommends using a SetupIntent or a PaymentIntent with `setup_future_usage`. Direct attachment without prior qualifying setup does not optimize the method for later use and can increase declines or friction. To make it the Customer default for invoice or subscription payments, separately set `invoice_settings.default_payment_method` to the method ID. See [[source-stripe-payment-intents#Saving a payment method|intent-based setup]], the [[source-stripe-api-customers-update|Customer Update API]] and [[source-stripe-legacy-apis#Migration Guide (Charges → Payment Intents)|legacy saved-method migration]] (raw lines 7–11).

The `2026-10-28.endive` fixture uses a Customer ID. Its setup creates a US bank PaymentMethod, while the separate response shows an attached non-live card. The fixtures do not establish verification, continuity of the instrument, or a future payment result (raw lines 13–81).

### Detach a PaymentMethod API

The November 7, 2026 [Detach API reference](https://docs.stripe.com/api/payment_methods/detach) documents `POST /v1/payment_methods/{id}/detach` with a required PaymentMethod ID. Detachment from a Customer is permanent. The same PaymentMethod can no longer be used for payments or reattached to a Customer. The endpoint returns a PaymentMethod (raw lines 5–7, 18–22 and 76–83).

The example uses `2026-10-28.endive`. Its setup creates a US bank PaymentMethod and does not show an attachment. The response fixture instead shows a non-live card with `customer=null`. These examples do not show one continuous flow or establish repeat-detach behavior (raw lines 9–74).

See [[source-stripe-payment-element-saved-pms]] for the Payment Element's separate removal controls and active-subscription warning, and [[source-stripe-subscriptions-payment-methods-setting]] for subscription payment settings.

## PaymentMethod object structure

This abbreviated SEPA example illustrates the type and matching hash.

```json
{
  "id": "pm_123",
  "type": "sepa_debit",
  "billing_details": { "email": "...", "name": "..." },
  "sepa_debit": { "bank_code": "...", "last4": "3000", "country": "FR" }
}
```

- [[raw/stripe-api-payment-methods-customer-2026-11-07]] — Retrieve a PaymentMethod using both Customer and PaymentMethod IDs. The dated bank-account setup and card fixture differ.

- [[source-stripe-api-payment-methods-object]] — Dated PaymentMethod object schema, attachment and field visibility.

### Retrieve an account-scoped PaymentMethod

The November 7, 2026 [Retrieve API reference](https://docs.stripe.com/api/payment_methods/retrieve) documents `GET /v1/payment_methods/{id}`. Supply the required PaymentMethod ID. It retrieves a PaymentMethod attached to the Stripe account and directs callers to the [Customer-scoped retrieve endpoint](https://docs.stripe.com/api/payment_methods/customer.md) for a PaymentMethod attached to a Customer. The captured read returns a PaymentMethod. It does not give an error or permission contract for missing or differently scoped IDs (raw lines 5–7, 18–22 and 68–75).

The `2026-10-28.endive` example creates a US bank PaymentMethod, then reads it with a secret-key placeholder. Its non-live response shows `customer=null` and `allow_redisplay=unspecified` (raw lines 9–66). See the separate [[source-stripe-api-payment-methods-object|object reference]] for field meanings.

### Update an existing PaymentMethod

The November 7, 2026 [Update API reference](https://docs.stripe.com/api/payment_methods/update) documents `POST /v1/payment_methods/{id}`. It requires the PaymentMethod ID and says the PaymentMethod must be attached to a customer before update. It returns a PaymentMethod. Optional fields include `allow_redisplay`, billing details, card and US bank account settings, and metadata. Empty values can clear a key or the entire metadata map (raw lines 5–7, 18–23 and 71–102).

The reference describes `unspecified` as the object's redisplay value when unset. `limited` can restrict display to contexts such as a particular subscription. The enum does not establish consent or actual rendering. See the [[source-stripe-payment-element-saved-pms|saved Payment Element methods guide]] for consent-qualified use of the update (raw lines 76–86).

The `2026-10-28.endive` example sets metadata. Its setup only creates a US bank PaymentMethod, and the non-live response shows `customer=null`. The example leaves that discrepancy unresolved and supplies no exception to the stated attachment requirement or an error contract for unattached methods (raw lines 9–23 and 27–69).

#### March 2025 Basil Naver Pay PaymentMethod update restriction

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. Its REST table removes `naver_pay` from PaymentMethod Update. Stripe directs integrations to set Naver Pay-specific parameters when first creating the PaymentMethod. `POST /v1/payment_methods/:id` can no longer change those fields under this version (changelog raw lines 9–25, 67–74).

Python, Java, Node.js and .NET list removals on their Update bindings. The Go row names `PaymentMethodParams` and links to the Create reference, whereas the REST row points to Update. The Go link leaves the exact binding scope unclear and does not establish a REST Create removal. Ruby and PHP are marked unaffected (changelog raw lines 27–63). The change note gives no error payload or migration instructions for already stored methods. See [[source-stripe-naver-pay-accept-payment|Naver Pay acceptance]] for integration context.

## Webhook events

For methods that require customer action or report the outcome later, configure an event destination. The November Payment Methods API guide explicitly directs merchants to verify webhook signatures to authenticate Stripe as the sender. The companion Intent lifecycle documentation already covers verified webhooks.

| Event | Meaning | Merchant action |
| --- | --- | --- |
| `payment_intent.processing` | Submitted for a method with delayed notification | Keep the order pending and wait for the outcome |
| `payment_intent.succeeded` | Payment completed successfully | Fulfill on verified success |
| `payment_intent.payment_failed` | Payment attempt failed | Ask the customer for another payment method |

Other tracking options include the Dashboard for low-volume delayed payments, rate-limited API polling with lower reliability at scale, and a partner application.

## Related Pages

- [[stripe]] — Stripe company page
- [[source-stripe-payment-intents]] — PaymentIntents and SetupIntents lifecycle, verified webhooks, and asynchronous capture
- [[stripe-payment-methods]] — payment-method selection, regional availability, and integration routes
- [[stripe-payment-intents]] — PaymentIntent states and verification

## Raw Sources

- [[raw/stripe-api-payment-methods-create-2026-12-29|December 29, 2026 · Create a PaymentMethod]]

- [[raw/stripe-changelog-basil-2025-03-31-naver-pay-payment-method-2026-11-07|March 31, 2025 Basil Naver Pay PaymentMethod update changelog]]
- [[raw/stripe-api-payment-methods-2026-11-07|Payment Methods API family, 2026-11-07]]
- [[raw/stripe-api-payment-methods-attach-2026-11-07|Attach a PaymentMethod API, 2026-11-07]]
- [[raw/stripe-api-payment-methods-create-2026-11-07|Create a PaymentMethod API, 2026-11-07]]
- [[raw/stripe-api-payment-methods-detach-2026-11-07|Detach a PaymentMethod API, 2026-11-07]]
- [[raw/stripe-api-payment-methods-retrieve-2026-11-07|Retrieve a PaymentMethod API, 2026-11-07]]
- [[raw/stripe-api-payment-methods-update-2026-11-07|Update a PaymentMethod API, 2026-11-07]]
- [[raw/stripe-payments-payment-methods-2026-11-07|November 7, 2026 Payment Methods API overview]]
- [[raw/stripe-payment-methods-api-2025|April 19, 2026 Payment Methods API overview]] — instrument roles, customer actions, notification timing, reuse, and webhooks
