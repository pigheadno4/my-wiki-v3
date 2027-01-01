---
title: "Stripe Payment Records API"
type: source
date_ingested: 2026-04-19
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-records"
raw_files:
  - "stripe-api-payment-record-report-refund-report-2026-12-29.md"
  - "stripe-payments-payment-records-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-reporting-canceled-payments-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-list-payment-records-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-payment-records-2026-11-07.md"
  - "stripe-api-payment-record-list-2026-11-07.md"
  - "stripe-api-payment-record-report-2026-11-07.md"
  - "stripe-api-payment-record-report-payment-attempt-canceled-report-2026-11-07.md"
  - "stripe-api-payment-record-report-payment-attempt-failed-report-2026-11-07.md"
  - "stripe-api-payment-record-report-payment-attempt-guaranteed-report-2026-11-07.md"
  - "stripe-api-payment-record-report-payment-attempt-report-2026-11-07.md"
  - "stripe-api-payment-record-report-refund-report-2026-11-07.md"
  - "stripe-api-payment-attempt-record-2026-11-07.md"
  - "stripe-payments-payment-records-2026-11-07.md"
  - "stripe-payment-records-api-2025.md"
tags: [stripe, payment-records, orchestration, multi-processor, off-stripe, reconciliation]
---

## December 29, 2026 · Report a refund

Use `POST /v1/payment_records/{id}/report_refund` to report a refund of the most recent attempt on an existing Payment Record. Stripe returns the updated Payment Record with that attempt marked refunded.

Supply the Payment Record ID and `processor_details` for the refund. If you include `amount`, provide `currency` and a positive integer `value` in the smallest currency unit, capped at the payment’s remaining unrefunded amount. The endpoint leaves the effect of omitting `amount` after a partial refund unspecified. Optional `initiated_at` uses Unix seconds. The only listed `outcome` is `refunded`. Reporting the refund does not establish that the processor moved funds.

On November 7, 2026, the parameter list labeled `amount` an optional object but described it as a positive integer. On December 29, 2026, the description explicitly places the integer in `amount.value` alongside `amount.currency`. Both examples already sent those fields, and the smallest-unit rule and remaining unrefunded limit stayed the same (both captures, lines 19–20 and 84–85). The curl example changed from `2026-10-28.endive` to `2026-12-16.endive`, added a trailing colon to the secret-key argument and revised both refund timestamps (both captures, lines 13–21). The response example changed `amount_guaranteed.value` from `0` to `1000` while `amount_refunded.value` remained `1000` (both captures, lines 38–45). These examples establish neither a new version requirement nor a general rule for how refunds affect guaranteed amounts.

Evidence — [[raw/stripe-api-payment-record-report-refund-report-2026-12-29|Report a refund, December 29]] · December 29, 2026, lines 5–7, 11–22, 38–45, 76–100 and 102–104.

## December 29, 2026 · The Payment Records API

Stripe’s Payment Records API keeps a unified history of on-Stripe and off-Stripe payments. Each `PaymentRecord` groups processing attempts and outcomes, with an append-only event log for each attempt available to preview users.

- With Orchestration enabled, Stripe automatically creates a `PaymentRecord` for each on-Stripe `PaymentIntent`. Report external payments manually and use the existing record to report failures, retries and refunds already processed by your processor.
- List attempts by `PaymentRecord` ID. Preview users can list entries by `PaymentAttemptRecord` ID and subscribe to webhook events containing each newly created entry.

The November 7, 2026 attempt-list example showed `amount_requested`, `amount_guaranteed` and `amount_failed` as integers. The December 29, 2026 example wraps the same values in objects with `currency` set to `usd` and a numeric `value` (both captures, lines 232–247). Placeholder spelling and curl argument quoting also changed (both captures, lines 31, 147, 169, 229 and 272). Neither capture documents a change to reporting requirements or preview access (lines 21–24, 137, 153–187 and 253).

Evidence — [[raw/stripe-payments-payment-records-2026-12-29|The Payment Records API, December 29]] · December 29, 2026, lines 21–41, 135–187, 222–249 and 251–272.

Related — [[stripe]] · [[stripe-payment-records]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April 19 and November 7, 2026 guides describe a unified ledger for on-Stripe and external payments. The combined [[stripe-orchestration|Orchestration]] example says Stripe automatically creates a PaymentRecord for each on-Stripe PaymentIntent and the merchant reports external payments. Orchestration is the condition for that automation example. The guide separately describes Checkout entries for Stripe's custom PayPal adapter.

Payment Records support tracking multi-capture and third-party and partner-initiated payments, including Stripe-instructed card transactions. The guide names Subscriptions smart retries, out-of-band Invoice payments and Radar as related uses.

## Three-level history

- **PaymentRecord** tracks a payment across attempts and outcomes. `latest_payment_attempt_record` points to the most recent attempt.
- **PaymentAttemptRecord** represents an individual processing attempt. One PaymentRecord may have several.
- **PaymentAttemptRecordEntry** records an individual event in an append-only attempt log. Entries are limited to preview users in both captures. April illustrates `initiated`, `authenticated`, `authorized` and `guaranteed`. The November diagram illustrates declined attempts and a subsequent successful retry. These are examples of event histories, with ordering depending on the attempt. A guaranteed outcome or amount records the reported payment state.

- [[source-stripe-api-payment-record-object]] — Payment Record object fields, amount and outcome context, and linkage to its attempts.

- [[source-stripe-api-payment-record-object#December 2025 Clover Payment Record card details]] — 2025-12-15.clover reference. Dated Payment Record card details and separately scoped Payment Attempt Record.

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

- [[raw/stripe-api-payment-record-report-payment-attempt-informational-report-2026-11-07]] — Update customer, shipping, description or metadata on the existing Payment Record.

- [[raw/stripe-changelog-clover-2025-10-29-custom-payment-methods-2026-11-07]] — 2025-10-29.clover reference. Dated custom payment method creation and response schema and separate reporting route.

- [[raw/stripe-changelog-clover-2025-10-29-payment-records-2026-11-07]] — 2025-10-29.clover reference. Dated external payment reporting launch and separate record and attempt operations.

### Report a new Payment Record

The November 7, 2026 [Report a payment API reference](https://docs.stripe.com/api/payment-record/report) documents `POST /v1/payment_records/report_payment`. Report a payment when initialized and use the other `report_*` methods for later updates, or report a terminal outcome directly. The endpoint returns a newly created Payment Record (raw lines 5–7, 11–24 and 134–136).

The required top-level fields are `amount_requested`, `initiated_at` in Unix seconds, `payment_method_details`, and `processor_details`. The optional `outcome` accepts `canceled`, `failed`, or `guaranteed`. The reference separately lists objects for cancellation, failure and guarantee details and links to their request schemas (raw lines 78–111 and 116–129).

The `2026-10-28.endive` request illustrates initialization without an explicit outcome, using inline custom method and processor details. Its response is labeled live mode, with zero guaranteed and a latest-attempt ID. The fixture does not establish account availability, external execution or settlement. The separate [[source-stripe-payment-element-custom-payment-methods|custom payment method integration]] gives the web integration context (raw lines 11–76).

See [[#September 2026 Endive canceled payment reporting|the dated Endive canceled outcome change]].

- [[source-stripe-payment-records#September 2026 Endive canceled payment reporting]] — 2026-09-30.endive reference. Dated cancellation reporting scopes and nested canceled timestamp.

### Report cancellation of the latest payment attempt

The November 7, 2026 [Report payment attempt canceled reference](https://docs.stripe.com/api/payment-record/report-payment-attempt-canceled/report) documents `POST /v1/payment_records/{id}/report_payment_attempt_canceled`. Supply the Payment Record ID to report that its most recent attempt was canceled. The optional `canceled_at` is in Unix seconds. Optional metadata supports empty-value unsets for a key or the whole map (raw lines 5–16 and 70–79).

Success returns the updated Payment Record with its latest attempt marked canceled. The reference gives an already-guaranteed latest attempt as an example error (raw lines 81–83). The `2026-10-28.endive` example response labels itself live mode and shows a canceled amount with zero refunded. It describes reported history without establishing an external cancellation or refund action. See [[source-stripe-api-payment-attempt-record-object]] for the separate attempt fields (raw lines 11–68).

See [[#September 2026 Endive canceled payment reporting|the dated Endive canceled outcome change]].

- [[source-stripe-payment-records#September 2026 Endive canceled payment reporting]] — 2026-09-30.endive reference. Dated cancellation reporting scopes and nested canceled timestamp.

### Report failure of the latest payment attempt

The November 7, 2026 [Report payment attempt failed reference](https://docs.stripe.com/api/payment-record/report-payment-attempt-failed/report) documents `POST /v1/payment_records/{id}/report_payment_attempt_failed`. Supply the Payment Record ID to report that its most recent attempt failed or errored. The optional `failed_at` uses Unix seconds. Optional metadata supports clearing a key or the whole map with an empty value (raw lines 5–16 and 70–79).

The response is the updated Payment Record with its most recent attempt failed. An already-guaranteed latest attempt is an example error. Reporting failure updates the existing attempt history; use the separate attempt operation above to record a new attempt (raw lines 5–7 and 81–83). The `2026-10-28.endive` example response labels itself live mode and shows a failed amount and zero guaranteed. It does not establish the omitted timestamp default, error code or concurrent-report behavior (raw lines 11–68 and 70–83).

### Report guarantee of the latest payment attempt

The November 7, 2026 [Report payment attempt guaranteed reference](https://docs.stripe.com/api/payment-record/report-payment-attempt-guaranteed/report) documents `POST /v1/payment_records/{id}/report_payment_attempt_guaranteed`. The required ID belongs to the parent Payment Record. The operation targets its most recent attempt. The optional `guaranteed_at` is in Unix seconds, and optional metadata can be cleared by key or as a whole with an empty value (raw lines 5–16 and 70–79).

The response is the updated Payment Record with its latest attempt guaranteed. An already-guaranteed latest attempt is an example error. See [[#Three-level history]] for the separate one-guaranteed-attempt rule. The [Report a payment API](https://docs.stripe.com/api/payment-record/report) is the separate operation for reporting a new Payment Record (raw lines 81–83). The `2026-10-28.endive` response fixture labels itself live mode and shows requested and guaranteed amounts of the same value. A reported guarantee does not establish settlement (raw lines 11–68).

### Report a new attempt on an existing Payment Record

The November 7, 2026 [Report a payment attempt reference](https://docs.stripe.com/api/payment-record/report-payment-attempt/report) documents `POST /v1/payment_records/{id}/report_payment_attempt`. A new attempt can be reported only if all other attempts on the record are canceled or failed. Supply the Payment Record ID and `initiated_at` in Unix seconds (raw lines 5–16 and 70–76).

The optional `outcome` accepts `canceled`, `failed`, or `guaranteed`, with separate detail objects. Success returns the updated Payment Record with a new `latest_payment_attempt_record`. An existing guarantee on the Payment Record is an example error (raw lines 78–113).

The April 19 and November 7 guides describe retrying with the same or a different payment method and processor. Their retry examples show changing the method through `payment_method_details`. This November 7 endpoint also lists `payment_method_details`, but supplies no top-level `processor_details` input or documented way to select a different processor here. Processor selection remains unresolved for this call (April guide lines 93–111, November guide lines 161–170, endpoint raw lines 70–109).

The `2026-10-28.endive` request shows a new attempt with only `initiated_at` in its body. The response fixture is labeled live mode and shows zero guaranteed. The capture leaves omitted-outcome defaults, replay behavior and actual funds movement unresolved (raw lines 11–68).

See [[#September 2026 Endive canceled payment reporting|the dated Endive canceled outcome change]].

- [[source-stripe-payment-records#September 2026 Endive canceled payment reporting]] — 2026-09-30.endive reference. Dated cancellation reporting scopes and nested canceled timestamp.

### Report a refund for the latest payment attempt

The November 7, 2026 [Report a refund API reference](https://docs.stripe.com/api/payment-record/report-refund/report) documents `POST /v1/payment_records/{id}/report_refund`. It records a refund against the most recent attempt and returns the updated Payment Record. Supply the Payment Record ID and `processor_details` (raw lines 5–7, 11–22 and 76–104).

If specified, the amount value is a positive integer in the smallest currency unit and cannot exceed the payment's remaining unrefunded amount. `initiated_at` is optional and uses Unix seconds. The only listed `outcome` value is `refunded` (raw lines 84–100). The guides above describe the omitted-amount path. This endpoint does not specify the result of omitting `amount` after a partial refund report (April guide lines 113–143, November guide lines 172–187 and endpoint raw lines 84–85).

The `2026-10-28.endive` example specifies a custom processor's refund reference and timestamps. The response fixture labels itself live mode and includes a refunded amount. It illustrates the returned record, without establishing movement of funds at the processor (raw lines 11–74).

### September 2026 Endive canceled payment reporting

The September 30, 2026 Endive changelog adds `outcome=canceled` to [[#Report a new Payment Record|Report Payment]] and [[#Report a new attempt on an existing Payment Record|Report Payment Attempt]], alongside the previous `guaranteed` and `failed` outcomes. When reporting `canceled`, include `canceled.canceled_at` with the cancellation timestamp. Report Payment creates a canceled Payment Record in one call. Report Payment Attempt records a canceled attempt on an existing Payment Record without a separate cancellation report. The REST table adds both the details parameter and outcome enum on each operation (changelog raw lines 9–27).

The [[#Report cancellation of the latest payment attempt|separate latest-attempt cancellation operation]] has its own request contract. Use the nested timestamp for the new canceled outcome on the two reporting operations. The direct REST upgrade uses `Stripe-Version: 2026-09-30.endive`. The release describes reporting an existing outcome and leaves timestamp format, omission errors, retry or eligibility rules, and processor execution unspecified (changelog raw lines 9–15 and 83–92).

### August 2025 preview Payment Records field migration

The August 27, 2025 preview changelog changes the [[source-stripe-api-payment-record-object#Amounts and reporting|PaymentRecord]] and [[source-stripe-api-payment-attempt-record-object#Attempt amounts|PaymentAttemptRecord]] schema. The REST table adds `amount`, `amount_authorized`, `amount_refunded` and `application` on both objects. It adds `processor_details` and removes top-level `payment_reference` on those objects and on the `report_payment` request. The prose identifies `processor_details.custom.payment_reference` as the replacement. For the two resource properties, it says the `payment_records_beta=v1` header still allows use of top-level `payment_reference`. The note leaves whether that header restores the `report_payment` request parameter unspecified. The direct upgrade header is `Stripe-Version: 2025-08-27.preview`. The note gives no beta-header sunset, conversion guarantee or settlement result. (Changelog raw lines 9–36 and 95–102.)

PHP lists the object bindings only. The other SDK tables include `report_payment` bindings for the processor and payment-reference changes. The current reporting operations above have their own versioned contracts. (Changelog raw lines 38–91.)

## Retrieve records, attempts and entries

- Retrieve a PaymentRecord by its own ID, which is returned in the orchestrated PaymentIntent response. For historical payments, the guide also documents lookup by PaymentIntent ID.
- Retrieve the latest PaymentAttemptRecord using the ID under `latest_payment_attempt_record`. For historical payments using the Charges API, use the Charge ID to retrieve the PaymentAttemptRecord. To list all attempts, filter by PaymentRecord ID. See [[#Payment Attempt Records API family]] for the dated API family contract.
- For preview access, list PaymentAttemptRecordEntries by PaymentAttemptRecord ID. Stripe describes a webhook with the entry object each time an entry is created, for example `payment_attempt_record_entry.initiated`. The Dashboard is another viewing route.

- [[source-stripe-api-payment-intents-object]] — PaymentIntent object reference for the nullable expandable Payment Record ID.

- [[raw/stripe-api-payment-attempt-record-retrieve-2026-11-07]] — Retrieve an attempt by ID. The reviewed Payment Attempt Record object describes its schema.

- [[source-stripe-api-invoices-attach-payment]] — Attach a supported payment to an Invoice. Payment records retain their own workflow.

- [[source-stripe-api-payment-attempt-record-object]] — Payment Attempt Record object and retrieval fields.

- [[raw/stripe-api-payment-record-2026-11-07]] — Payment Records API overview for retrieve, list and report operations.

- [[raw/stripe-api-payment-record-retrieve-2026-11-07]] — Retrieve a Payment Record by its own ID.

- [[source-stripe-subscriptions-third-party]] — Separate third-party processor guidance for marking an Invoice paid and a Subscription active.

- [[raw/stripe-changelog-clover-2025-10-29-payment-records-updates-2026-11-07]] — 2025-10-29.preview reference. Dated Payment Records preview operation and readback updates.

- [[raw/stripe-changelog-endive-2026-09-30-payment-records-on-payment-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent Payment Record response reference.

### List Payment Records for a merchant

The November 7, 2026 [List Payment Records reference](https://docs.stripe.com/api/payment-record/list) documents `GET /v1/payment_records` for a merchant. Filter by creation time with `created_after` or `created_before`, which take Unix timestamps. Use `starting_after` or `ending_before` to page by object ID, with a `limit` from 1 to 100 (default 10). The `data` array contains Payment Records. For attempts and entries, use the separate routes above (raw lines 5–7, 11–16 and 77–96).

The `2026-10-28.endive` example asks for up to two records. Its response fixture has `has_more=true` and shows one record labeled live mode (raw lines 11–75).

#### July 2026 Dahlia Payment Records merchant listing

The July 29, 2026 changelog adds `GET /v1/payment_records` for an account, with results in reverse chronological order. It lists pagination through `starting_after` and `ending_before`, creation-time filtering through `created_after` and `created_before`, and processor-type filtering through `processor_details_type`. Stripe describes listing on-Stripe and off-Stripe records directly without expanding a PaymentIntent. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. Ruby, Python, Java and Node.js list `list`, PHP lists `all`, and Go and .NET list `List`. (Changelog raw lines 9–63 and 65–76.)

The [[raw/stripe-api-payment-record-list-2026-11-07|November List reference]] gives creation and cursor parameters but omits `processor_details_type` in its parameter list and gives no sort rule. Those omissions leave later filter support and ordering unresolved. The July note gives no processor-filter values, sort tie-breaker, error payload or cross-account completeness guarantee. (November List raw lines 5–7 and 77–96, July changelog raw lines 9–21.)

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

- [[raw/stripe-api-payment-record-report-refund-report-2026-12-29|December 29, 2026 · Report a refund]]

- [[raw/stripe-payments-payment-records-2026-12-29|December 29, 2026 · The Payment Records API]]

- [[raw/stripe-changelog-endive-2026-09-30-reporting-canceled-payments-2026-11-07|September 30, 2026 Endive canceled payment reporting changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-list-payment-records-2026-11-07|July 29, 2026 Dahlia Payment Records merchant listing changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-payment-records-2026-11-07|August 27, 2025 preview Payment Records field migration changelog]]
- [[raw/stripe-api-payment-record-list-2026-11-07|List Payment Records API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-2026-11-07|Report a payment API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-payment-attempt-canceled-report-2026-11-07|Report payment attempt canceled API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-payment-attempt-failed-report-2026-11-07|Report payment attempt failed API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-payment-attempt-guaranteed-report-2026-11-07|Report payment attempt guaranteed API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-payment-attempt-report-2026-11-07|Report a payment attempt API, 2026-11-07]]
- [[raw/stripe-api-payment-record-report-refund-report-2026-11-07|Report a refund API, 2026-11-07]]
- [[raw/stripe-api-payment-attempt-record-2026-11-07|Payment Attempt Records API family, captured 2026-11-07]]
- [[raw/stripe-payments-payment-records-2026-11-07|November 7, 2026 full Payment Records guide]]
- [[raw/stripe-payment-records-api-2025|April 19, 2026 full Payment Records guide]]
