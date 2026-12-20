---
title: "Stripe — Invoice object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/object"
raw_files:
  - "stripe-changelog-basil-2025-03-31-add-support-for-multiple-partial-payments-on-invoices-2026-11-07.md"
  - "stripe-changelog-2024-04-10-renames-rendering-options-invoicing-2026-11-07.md"
  - "stripe-changelog-2018-11-08-invoices-specify-auto-advance-field-2026-11-07.md"
  - "stripe-api-invoices-object-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection, invoice-payments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] invoice object has `status` values `draft`, `open`, `paid`, `uncollectible`, and `void`, with timestamps in `status_transitions`. The Create Preview endpoint's response uses an `upcoming_in` ID prefix. See [[source-stripe-api-invoices-create-preview]] for the separate preview contract (raw lines 113–119 and 341–354).

- [[raw/stripe-changelog-2018-10-31-first-invoice-subscription-billing-reason-subscription-create-2026-11-07]] — 2018-10-31 archived Stripe API reference. First subscription invoice billing_reason.

- [[raw/stripe-changelog-2018-11-08-mark-invoice-uncollectible-instead-forgiven-2026-11-07]] — 2018-11-08 archived Stripe API reference. Invoice uncollectible operation and legacy forgiveness.

- [[raw/stripe-changelog-2018-11-08-one-off-invoices-no-longer-auto-collect-payment-2026-11-07]] — November 2018 archived `auto_advance=false` default for one-off invoices.

- [[raw/stripe-changelog-2018-11-08-renames-invoice-error-code-invoice-already-finalized-2026-11-07]] — 2018-11-08 archived Stripe API reference. Invoice finalization error code.

- [[raw/stripe-changelog-2019-03-14-invoices-provide-timestamps-state-transitions-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice status-transition timestamps.

- [[raw/stripe-changelog-2019-03-14-invoices-specify-finalized-alongside-status-transitions-2026-11-07]] — March 2019 archived move of Invoice root `finalized_at` into `status_transitions.finalized_at`.

- [[raw/stripe-changelog-2019-03-14-renames-application-fee-invoices-application-fee-amount-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice application-fee amount field.

- [[raw/stripe-changelog-2019-03-14-renames-date-field-invoices-created-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice date versus creation timestamp.

### April 2024 Invoice rendering field migration

The `2024-04-10` changelog renames the Invoice's `rendering_options` attribute to `rendering` and directs integrations to use the new structure when reading or changing rendering settings. The REST change table describes the old nullable string-to-string map changing to `InvoiceSettingRenderingOptions`. The REST table links to the `2024-06-20` Invoice object, while the upgrade instructions use `2024-04-10` (Changelog raw lines 5–25 and 69–78).

The SDK change tables report their respective binding names and representations. Use those rows for SDK-specific details (Changelog raw lines 27–67). The note gives no individual write-endpoint mapping or nested member and nullability contract. See [[source-stripe-api-invoice-rendering-template-object|Invoice Rendering Template object]] for the separate template resource.

## Amounts and retry tracking

`amount_due` is the amount currently due. It can be zero because of a minimum charge or applicable customer credit, and it takes a positive starting balance into account. `amount_paid` is the amount actually paid and `amount_remaining` is the difference between due and paid. An overpayment is credited to the customer's credit balance. Request the includable `amount_paid_off_stripe` with `expand` to see the amount paid outside Stripe. Keep these separate from `total`, which is after discounts and taxes (raw lines 130–143 and 356–375).

`attempt_count` tracks the retry schedule. Any payment attempt can count as the first attempt; subsequent manual attempts do not advance the schedule. After a non-retryable failure, automatic retries can remain scheduled and the counter can increase, while execution requires a new payment method. `attempted` separately says whether a payment attempt occurred, and `next_payment_attempt` is null for `send_invoice` (raw lines 151–155 and 293–294).

- [[raw/stripe-changelog-2019-10-17-invoice-due-date-null-2026-11-07]] — October 2019 archived null Invoice due date with `billing=charge_automatically`.

## Finalization and customer snapshot

- `auto_advance=false` requires an explicit action for state advancement. The nullable `automatically_finalizes_at` is a future schedule for a draft. Use the `finalized_at` transition for the actual finalization time (raw lines 157–164 and 353–354).
- Customer address, email, name, phone, shipping and tax details mirror the Customer until the invoice is finalized, after which the object reference says they stop updating. `hosted_invoice_url` and `invoice_pdf` are null before finalization (raw lines 214–237 and 269–273). See [[source-stripe-invoicing-link#Hosted URL and Invoice Status]].
- `last_finalization_error` describes the prior finalization attempt and clears on successful finalization (raw lines 278–279). See [[source-stripe-api-invoices#Collection and customer credit]] for the family timing scope and [[stripe-subscriptions-invoices#Working with the draft window]] for the subscription workflow.

- [[raw/stripe-changelog-2020-03-02-sequentially-number-invoices-2026-11-07]] — March 2020 archived optional account-level invoice numbering instead of per-customer numbering. Drafts receive their number at finalization.

- [[raw/stripe-changelog-acacia-2024-09-30-automatically-finalizes-at-invoice-2026-11-07]] — 2024-09-30.acacia reference. Acacia invoice automatically_finalizes_at scheduling.

## November 2018 invoice automatic collection change

The [November 8, 2018 changelog note](https://docs.stripe.com/changelog/2018-11-08/invoices-specify-auto-advance-field), captured November 7, 2026, deprecates the Invoice `closed` Boolean in favor of `auto_advance`. To prevent automatic collection, the documented replacement for `closed=true` is `auto_advance=false` (raw lines 9–13).

The REST matrix lists `closed` as removed on both the Invoice object and Invoice Update. Those links point to `2024-06-20` references, while the historical REST upgrade example uses `Stripe-Version: 2018-11-08` (raw lines 17–22 and 75–82). The dated mapping concerns automatic collection. See [[source-stripe-subscriptions-invoices#Update an Invoice|Update an Invoice]] for the separate current request and finalization scope, and [[source-stripe-api-changelog#2018|Stripe API Changelog for 2018]] for release navigation.

## Payments and line collections

Both `payments` and the nullable `confirmation_secret` are includable through `expand`. The latter is described as currently containing the client secret of the PaymentIntent created during invoice finalization. That field description does not resolve the PaymentIntent-creation scope documented at [[source-stripe-billing-apis#Billing object chain]]. The non-live draft fixture includes an empty `payments` collection, while the field schema says it is not returned by default. Use [[source-stripe-api-invoice-payment-list]] for the separate allocation collection and [[source-stripe-api-invoices-attach-payment]] for attaching a payment (raw lines 60–99, 196–197 and 305–309).

`lines` lists pending Invoice Items, including prorations, in reverse chronological order, then subscription items in reverse chronological order, then items added after invoice creation in chronological order. See [[source-stripe-subscriptions-invoices#Retrieve all invoice line items]] for the full line collection (raw lines 284–285).

- [[raw/stripe-changelog-2012-10-26-invoices-include-invoice-line-items-sublist-2026-11-07]] — 2012-10-26 historical Stripe API change. Invoices now include a sublist of invoice line items.

- [[raw/stripe-changelog-2015-04-07-changes-sorting-order-lines-invoices-2026-11-07]] — 2015-04-07 historical Stripe API note. Changes the sorting order of lines for invoices.

- [[raw/stripe-changelog-2015-09-23-invoice-charge-field-reflect-latest-charge-2026-11-07]] — 2015-09-23 historical Stripe API note. The charge field now always reflects the latest charge on invoices.

- [[raw/stripe-changelog-2015-09-23-invoices-no-longer-include-payment-field-2026-11-07]] — 2015-09-23 historical Stripe API note. Invoices no longer include the payment property.

### March 2025 Basil multiple partial payments on invoices

The breaking `2025-03-31.basil` change supports multiple partial payments on invoices and introduces [[source-stripe-api-invoice-payment#Read routes|Invoice Payment]] to represent the payment-to-invoice relationship. Expand `payments` on the Invoice to inspect allocations and payment status. The separate Invoice Payment Retrieve and List operations read relationship records. The List example uses `GET /v1/invoice_payments` with `payment[type]=payment_intent` and `payment[payment_intent]={PAYMENT_INTENT_ID}` to find invoice links for a PaymentIntent. (Changelog raw lines 5–43 and 88–96.)

- **Invoice fields.** Basil removes `payment_intent`, `charge`, `paid`, `paid_out_of_band`, `application_fee_amount` and `transfer_data`. It adds `amount_overpaid`, `payments` and `confirmation_secret`. `amount_paid` now reflects out-of-band payments. PaymentIntent and Charge lose their reverse `invoice` field. The REST event rows add `invoice.overpaid` to `Event.type` and the Create and Update Webhook Endpoint `enabled_events`. (Changelog raw lines 11–17 and 98–108.)
- **Payment Element and Connect amounts.** Expand `confirmation_secret` and read `invoice.confirmation_secret.client_secret` for the Payment Element migration. Expand `payments.data.payment.payment_intent` to recover `application_fee_amount` and `transfer_data` from the underlying PaymentIntent for a payment made on Stripe of type `payment_intent`. (Changelog raw lines 46–66.)
- **Out-of-band payments.** For API versions with expandable `amount_paid_off_stripe`, the note links `2026-05-27.dahlia` and says a positive value indicates some out-of-band payment. If the positive value equals `amount_paid`, all of the paid amount was outside Stripe. For versions without the field, the fully out-of-band test uses `status=paid`, `amount_due > 0` and a zero sum for PaymentIntent-type entries in `invoice.payments`. The partial-payment test uses `amount_due > 0` and a PaymentIntent-type sum below `amount_paid`. These are the published fallback conditions. (Changelog raw lines 68–84.)

> [!warning] Embedded payment collection scope
> The March 2025 Basil narrative describes expanded `invoice.payments` as all associated payments (changelog raw line 33). The November 7, 2026 [[source-stripe-api-invoice-payment-list#Overview|Invoice Payment List reference]] says the embedded property contains the first handful and documents a separate full paginated list (List raw lines 5–7 and 59–93). The captures leave the exact version boundary unresolved. The November description means that an embedded subset alone cannot establish the full aggregate.
- **Credit Notes.** The prose describes deprecating `refund` in favor of `refunds`. The REST table lists `refund` removed and `refunds` added on the [[source-stripe-api-credit-notes-object#Allocation and type|Credit Note object]], Create, Preview Lines and Preview. (Changelog raw lines 13–17 and 98–104.)

See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. The late `amount_paid_off_stripe` lookup is version-gated separately from the Basil removal and addition rows.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-add-support-for-multiple-partial-payments-on-invoices-2026-11-07|March 2025 Basil multiple partial payments on invoices changelog]]
- [[raw/stripe-changelog-2024-04-10-renames-rendering-options-invoicing-2026-11-07|Invoice rendering field migration, API 2024-04-10]]
- [[raw/stripe-changelog-2018-11-08-invoices-specify-auto-advance-field-2026-11-07|November 8, 2018 Invoice automatic collection change, captured November 7, 2026]]
- [[raw/stripe-api-invoices-object-2026-11-07|Invoice object, captured 2026-11-07]]
