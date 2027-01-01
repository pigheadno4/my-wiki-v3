---
title: "Stripe Payment Records API"
type: source
date_ingested: 2026-04-19
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-records"
raw_files:
  - "stripe-api-payment-record-report-payment-attempt-report-2026-11-07.md"
  - "stripe-api-payment-attempt-record-2026-11-07.md"
  - "stripe-payments-payment-records-2026-11-07.md"
  - "stripe-payment-records-api-2025.md"
tags: [stripe, payment-records, orchestration, multi-processor, off-stripe, reconciliation]
---

## Summary

The April 19 and November 7, 2026 guides describe a unified ledger for on-Stripe and external payments. The combined [[stripe-orchestration|Orchestration]] example says Stripe automatically creates a PaymentRecord for each on-Stripe PaymentIntent and the merchant reports external payments. Orchestration is the condition for that automation example. The guide separately describes Checkout entries for Stripe's custom PayPal adapter.

Payment Records support tracking multi-capture and third-party and partner-initiated payments, including Stripe-instructed card transactions. The guide names Subscriptions smart retries, out-of-band Invoice payments and Radar as related uses.

## Three-level history

- **PaymentRecord** tracks a payment across attempts and outcomes. `latest_payment_attempt_record` points to the most recent attempt.
- **PaymentAttemptRecord** represents an individual processing attempt. One PaymentRecord may have several.
- **PaymentAttemptRecordEntry** records an individual event in an append-only attempt log. Entries are limited to preview users in both captures. April illustrates `initiated`, `authenticated`, `authorized` and `guaranteed`. The November diagram illustrates declined attempts and a subsequent successful retry. These are examples of event histories, with ordering depending on the attempt. A guaranteed outcome or amount records the reported payment state.

### Payment Attempt Records API family

The [November 7, 2026 Payment Attempt Records reference](https://docs.stripe.com/api/payment-attempt-record) says each attempt tries to collect a fixed amount from a fixed customer and payment method, on or off Stripe. Attempts belong to a Payment Record. Only one attempt per Payment Record can have guaranteed funds. See the earlier guide context above for how reported outcomes relate to payment history (Payment Attempt Records API raw line 17).

- [[source-stripe-api-payment-attempt-record-object]] — Payment Attempt Record fields and their place in the record hierarchy.

## Report payment activity

| Operation | Documented use |
| --- | --- |
| `reportPayment` | Record an external payment with amount, method, processor and timestamps. Stripe creates the first associated attempt. The examples use `outcome=guaranteed` and `processor_details.type=custom`. |
| `reportPaymentAttemptFailed` | Report the failure time against the existing PaymentRecord ID. |
| `reportPaymentAttempt` | Report a new attempt on the same PaymentRecord with the same or a different method or processor. |
| `reportRefund` | Record a previously processed full or partial refund. Omit `amount` to report the entire guaranteed amount. Report multiple partial refunds until the full amount has been reported. |

The refund operation updates the payment history. The separate November Orchestration overview says third-party processors administer refunds for payments routed to them. Record outcomes and guaranteed amounts do not establish settlement.

### Report a new attempt on an existing Payment Record

The November 7, 2026 [Report a payment attempt reference](https://docs.stripe.com/api/payment-record/report-payment-attempt/report) documents `POST /v1/payment_records/{id}/report_payment_attempt`. A new attempt can be reported only if all other attempts on the record are canceled or failed. Supply the Payment Record ID and `initiated_at` in Unix seconds (raw lines 5–16 and 70–76).

The optional `outcome` accepts `canceled`, `failed`, or `guaranteed`, with separate detail objects. Success returns the updated Payment Record with a new `latest_payment_attempt_record`. An existing guarantee on the Payment Record is an example error (raw lines 78–113).

The April 19 and November 7 guides describe retrying with the same or a different payment method and processor. Their retry examples show changing the method through `payment_method_details`. This November 7 endpoint also lists `payment_method_details`, but supplies no top-level `processor_details` input or documented way to select a different processor here. Processor selection remains unresolved for this call (April guide lines 93–111, November guide lines 161–170, endpoint raw lines 70–109).

The `2026-10-28.endive` request shows a new attempt with only `initiated_at` in its body. The response fixture is labeled live mode and shows zero guaranteed. The capture leaves omitted-outcome defaults, replay behavior and actual funds movement unresolved (raw lines 11–68).

## Retrieve records, attempts and entries

- Retrieve a PaymentRecord by its own ID, which is returned in the orchestrated PaymentIntent response. For historical payments, the guide also documents lookup by PaymentIntent ID.
- Retrieve the latest PaymentAttemptRecord using the ID under `latest_payment_attempt_record`. For historical payments using the Charges API, use the Charge ID to retrieve the PaymentAttemptRecord. To list all attempts, filter by PaymentRecord ID. See [[#Payment Attempt Records API family]] for the dated API family contract.
- For preview access, list PaymentAttemptRecordEntries by PaymentAttemptRecord ID. Stripe describes a webhook with the entry object each time an entry is created, for example `payment_attempt_record_entry.initiated`. The Dashboard is another viewing route.

- [[source-stripe-api-invoices-attach-payment]] — Attach a supported payment to an Invoice. Payment records retain their own workflow.

- [[source-stripe-api-payment-attempt-record-object]] — Payment Attempt Record object and retrieval fields.

### Related raw API references

The November 7 Payment Attempt Records family lists these read routes (Payment Attempt Records API raw lines 7–15):

- [[raw/stripe-api-payment-attempt-record-retrieve-2026-11-07|Retrieve a Payment Attempt Record — GET /v1/payment_attempt_records/{id}]].
- [[raw/stripe-api-payment-attempt-record-list-2026-11-07|List Payment Attempt Records — GET /v1/payment_attempt_records]].

## November custom PayPal Checkout entry outcomes

This preview entry guidance applies to Checkout Sessions using a custom payment method through Stripe's merchant-hosted PayPal adapter. Find the entries through the Checkout Session's `payment_record`.

| Customer or processor action | Entry outcome |
| --- | --- |
| Customer abandons Checkout before entering PayPal or leaves the Session until it expires | `canceled`. Stripe waits for an open Session to expire before treating it as abandoned. |
| Customer enters PayPal and returns to Checkout without approving | `failed` with `failure_details.code=payment_method_customer_decline`. |
| Customer attempts payment and PayPal declines | `failed` with `failure_details.code=payment_method_provider_decline`, regardless of the PayPal reason. |

The [custom PayPal adapter guide](https://docs.stripe.com/payments/payment-methods/custom-payment-methods/paypal) separately describes access during its preview and the merchant-hosted adapter. The above entry classifications describe that integration.

## Detail locators

| Topic | April raw lines | November raw lines |
| --- | --- | --- |
| PaymentIntent relationship, hierarchy and examples | 16–46 | 17–133 |
| Report payment, attempt, retry and refund | 48–143 | 135–187 |
| Retrieve PaymentRecord and attempts | 145–195 | 189–230 |
| Entry preview and list examples | 216–265 | 251–310 |
| Custom PayPal Checkout outcomes | — | 255–263 |

## Related Pages

- [[stripe]] — Stripe company page
- [[stripe-orchestration]] — Stripe Orchestration concept and Payment Records routes
- [[source-stripe-orchestration]] — Separate overview and processor responsibilities
- [[source-stripe-payment-intents]] — PaymentIntents lifecycle
- [[source-stripe-paypal]] — Standard Stripe PayPal payment method
- [[payment-reconciliation-reporting]] — Generic reconciliation concept

## Raw Sources

- [[raw/stripe-api-payment-record-report-payment-attempt-report-2026-11-07|Report a payment attempt API, 2026-11-07]]
- [[raw/stripe-api-payment-attempt-record-2026-11-07|Payment Attempt Records API family, captured 2026-11-07]]
- [[raw/stripe-payments-payment-records-2026-11-07|November 7, 2026 full Payment Records guide]]
- [[raw/stripe-payment-records-api-2025|April 19, 2026 full Payment Records guide]]
