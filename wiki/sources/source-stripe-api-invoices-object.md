---
title: "Stripe — Invoice object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-invoice-uncollectible-status-detail-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-invoice-object-amount-paid-off-stripe-property-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-adds-expandable-tax-rate-property-to-tax-rate-details-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-detach-payment-from-invoice-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-invoice-tax-configurations-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-partial-payments-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-billing-credits-invoice-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-add-disabled-reason-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-add-support-for-multiple-partial-payments-on-invoices-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-adds-new-parent-field-to-invoicing-objects-2026-11-07.md"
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

### September 2026 Endive Invoice uncollectible status detail

The September 30, 2026 Endive release adds `status_details.uncollectible.reason` to the Invoice response when `status=uncollectible` and a supported reason is available. The field is an open enum (changelog raw lines 9–29).

| Value | Meaning |
| --- | --- |
| `max_payment_attempts` | The payment attempt limit was reached. |
| `payment_not_received` | The invoice payment was not received. |
| `subscription_canceled` | The associated Subscription was canceled. |
| `subscription_paused` | The associated Subscription had `pause_collection` set. |
| `user_forgiven` | The user marked the invoice uncollectible. |

`status_details` is specific to uncollectible invoices. `status_transitions` separately records the timestamps at which status changed. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 17–21 and 75–82). The release leaves unsupported-reason encoding, reason precedence and historical coverage unspecified. See [[source-stripe-subscriptions-overview#Status Resolution and Payment Outcomes|Subscription status and payment outcomes]] for the separate flow.

## Amounts and retry tracking

`amount_due` is the amount currently due. It can be zero because of a minimum charge or applicable customer credit, and it takes a positive starting balance into account. `amount_paid` is the amount actually paid and `amount_remaining` is the difference between due and paid. An overpayment is credited to the customer's credit balance. Request the includable `amount_paid_off_stripe` with `expand` to see the amount paid outside Stripe. Keep these separate from `total`, which is after discounts and taxes (raw lines 130–143 and 356–375).

- [[source-stripe-subscriptions-billing-mode#September 2025 Clover itemized proration discounts]] — 2025-09-30.clover reference. Dated Invoice subtotal and total_discount_amounts changes for itemized prorations.

`attempt_count` tracks the retry schedule. Any payment attempt can count as the first attempt; subsequent manual attempts do not advance the schedule. After a non-retryable failure, automatic retries can remain scheduled and the counter can increase, while execution requires a new payment method. `attempted` separately says whether a payment attempt occurred, and `next_payment_attempt` is null for `send_invoice` (raw lines 151–155 and 293–294).

- [[raw/stripe-changelog-2019-10-17-invoice-due-date-null-2026-11-07]] — October 2019 archived null Invoice due date with `billing=charge_automatically`.

### October 2024 Acacia pre-tax credit reporting

The `2024-10-28.acacia` REST changelog adds `total_pretax_credit_amounts` to the Invoice object and `pretax_credit_amounts` to the [[source-stripe-api-invoice-line-item-object#Discounts, metadata and period|Invoice Line Item object]]. The fields report Billing Credits and other credits such as discounts applied before invoice tax calculations. The Impact text mentions credit notes. For their specific response fields, see the separate [[source-stripe-api-credit-notes-object#October 2024 Acacia Credit Note pre-tax credits|Credit Note release note]] (changelog raw lines 5–22, 72–79).

### March 2025 Basil invoice and credit note tax migration

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It adds `taxes` to Invoice Line Item and Credit Note Line Item responses and `total_taxes` to Invoice and Credit Note responses. For a line’s Tax Rate ID, check `taxes[].type=tax_rate_details` before reading `taxes[].tax_rate_details.tax_rate`. The published examples read the line amount from `taxes[].amount` and replace `invoice.total_tax_amounts[].amount` with `invoice.total_taxes[].amount` after checking `total_taxes[].type=tax_rate_details` (changelog raw lines 9–27, 112–119).

| Response object | REST removals |
| --- | --- |
| Invoice | `tax`, `total_tax_amounts`. |
| Credit Note | `tax_amounts`. |
| Invoice Line Item | `tax_amounts`, `amount_excluding_tax`, `unit_amount_excluding_tax`, `tax_rates`. |
| Credit Note Line Item | `tax_amounts`, `amount_excluding_tax`, `unit_amount_excluding_tax`. |

> [!warning] Contradiction
> The breaking-change prose names both line item objects for the `tax_rates` removal. The REST table names Invoice Line Item alone for that field and leaves the Credit Note Line Item wire scope unresolved (changelog raw lines 13–16, 33–40).

The REST table describes response fields. It does not give a replacement for every removed field or specify changes to invoice tax calculation. For the separate manual tax request additions, see [[source-stripe-subscriptions-invoices#March 2025 Basil manual invoice line tax fields]]. See the [[source-stripe-api-invoice-line-item-object|Invoice Line Item]], [[source-stripe-api-credit-notes-object|Credit Note]] and [[source-stripe-api-credit-notes-line-item|Credit Note Line Item]] references for their own schemas and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### April 2026 Dahlia expandable invoicing Tax Rates

The April 22, 2026 Dahlia changelog makes `tax_rate_details.tax_rate` expandable on invoicing responses. It previously returned an ID string. With `expand` on retrieval, the caller can request the full Tax Rate inline and read details such as the percentage and display name.

The REST matrix names `total_taxes[].tax_rate_details.tax_rate` on Invoice and [[source-stripe-api-credit-notes-object#Detail locators|Credit Note]], plus `taxes[].tax_rate_details.tax_rate` on Invoice Line Item and Credit Note Line Item. The prose also names Invoice `lines.data[].taxes[].tax_rate_details.tax_rate`. That embedded path appears in the prose rather than as a separate REST matrix entry.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The changelog leaves complete per-endpoint array expansion syntax and default expansion unspecified. See [[source-stripe-api-expanding-objects#Paths and limits|v1 expansion paths and limits]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### May 2026 Dahlia Invoice amount paid off Stripe

The May 27, 2026 Dahlia release adds the Invoice property `amount_paid_off_stripe`. It reports the integer total paid outside Stripe in the invoice’s currency, whether the off-Stripe payment was full or partial. Stripe computes the total dynamically from [[source-stripe-api-payment-record-object#Overview|Payment Records]] whose payment processor is other than Stripe.

The Retrieve example requests `expand[]=amount_paid_off_stripe`. The field is unavailable in event payloads and Sigma. Stripe describes it as the reconciliation successor to the deprecated `paid_out_of_band` boolean. See [[#March 2025 Basil multiple partial payments on invoices|March 2025 Basil multiple partial payments]] for the separately dated migration and fallback heuristics. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The changelog gives no example returned amount or endpoint-by-endpoint inclusion matrix.

## Finalization and customer snapshot

- `auto_advance=false` requires an explicit action for state advancement. The nullable `automatically_finalizes_at` is a future schedule for a draft. Use the `finalized_at` transition for the actual finalization time (raw lines 157–164 and 353–354).
- Customer address, email, name, phone, shipping and tax details mirror the Customer until the invoice is finalized, after which the object reference says they stop updating. `hosted_invoice_url` and `invoice_pdf` are null before finalization (raw lines 214–237 and 269–273). See [[source-stripe-invoicing-link#Hosted URL and Invoice Status]].
- `last_finalization_error` describes the prior finalization attempt and clears on successful finalization (raw lines 278–279). See [[source-stripe-api-invoices#Collection and customer credit]] for the family timing scope and [[stripe-subscriptions-invoices#Working with the draft window]] for the subscription workflow.

- [[raw/stripe-changelog-2020-03-02-sequentially-number-invoices-2026-11-07]] — March 2020 archived optional account-level invoice numbering instead of per-customer numbering. Drafts receive their number at finalization.

- [[raw/stripe-changelog-acacia-2024-09-30-automatically-finalizes-at-invoice-2026-11-07]] — 2024-09-30.acacia reference. Acacia invoice automatically_finalizes_at scheduling.

- [[source-stripe-connect-invoices#November 2026 Connect invoicing]] — Dated Connect invoicing, account context and payment routes.

- [[source-stripe-invoicing-customize#November 2026 Stripe invoice customization]] — Invoice branding, customization and rendering context.

- [[source-stripe-invoicing-integration-workflow-transitions#After finalization]] — Dated workflow guidance on finalized customer fields and subsequent corrections.

- [[source-stripe-invoicing-overview#November 2026 Stripe Invoicing lifecycle]] — Invoice lifecycle, open-state dependencies and collection scope.

- [[source-stripe-api-invoices-create#November 2026 scheduled invoice finalization]] — Scheduled invoice finalization, send and charge controls and webhook exceptions.

### December 2024 Acacia automatic tax disabled reason

The `2024-12-18.acacia` changelog adds `automatic_tax.disabled_reason` to the Invoice and [[source-stripe-api-subscriptions-object|Subscription]] objects. It also adds `default_settings.automatic_tax.disabled_reason` and `phases[].automatic_tax.disabled_reason` to the [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Object|Subscription Schedule object]]. The Impact section describes diagnosing automatic tax disabled during invoice finalization because the customer's location was missing or incomplete. The table is scoped to object fields and supplies no enum values, write parameters or independent subscription or schedule transition rules (changelog raw lines 5–21, 63–70).

## November 2018 invoice automatic collection change

The [November 8, 2018 changelog note](https://docs.stripe.com/changelog/2018-11-08/invoices-specify-auto-advance-field), captured November 7, 2026, deprecates the Invoice `closed` Boolean in favor of `auto_advance`. To prevent automatic collection, the documented replacement for `closed=true` is `auto_advance=false` (raw lines 9–13).

The REST matrix lists `closed` as removed on both the Invoice object and Invoice Update. Those links point to `2024-06-20` references, while the historical REST upgrade example uses `Stripe-Version: 2018-11-08` (raw lines 17–22 and 75–82). The dated mapping concerns automatic collection. See [[source-stripe-subscriptions-invoices#Update an Invoice|Update an Invoice]] for the separate current request and finalization scope, and [[source-stripe-api-changelog#2018|Stripe API Changelog for 2018]] for release navigation.

## March 2025 Basil invoicing parent migration

The `2025-03-31.basil` changelog adds `parent` to the Invoice, Invoice Item and Invoice Line Item objects to identify the upstream resource that generated each object. The prose calls the old fields deprecated. The REST table lists their removal at this version, with separate field lists for the three objects. (Changelog raw lines 5–19, 43–52 and 114–121.)

| Object | Removed top-level fields | Exact replacement example |
| --- | --- | --- |
| Invoice | `quote`, `subscription`, `subscription_details`, `subscription_proration_date` | Use `invoice.parent.subscription_details.subscription` for the old `invoice.subscription` when `invoice.parent.type` is `subscription_details`. |
| [[source-stripe-api-invoiceitems-object#Overview\|Invoice Item]] | `subscription`, `subscription_item` | Use `invoiceitem.parent.subscription_details.subscription` for the old `invoice_item.subscription` when `invoiceitem.parent.type` is `subscription_details`. |
| [[source-stripe-api-invoice-line-item-object#Overview\|Invoice Line Item]] | `invoice_item`, `proration`, `proration_details`, `subscription`, `subscription_item`, `type` | Use `line_item.parent.subscription_item_details.subscription_item` for the old `line_item.subscription_item` when `line_item.parent.type` is `subscription_item_details`. |

The prose directs readers toward `parent` for the other named fields but does not give a complete old-to-new path table. It does not give a direct replacement example for Invoice Line Item’s old `type`. These REST rows cover the three response objects. They do not list a Credit Note change or add a request parameter. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 19–52.)

> [!warning] Invoice Line Item metadata wording
> The November 7, 2026 [[source-stripe-api-invoice-line-item-object#Discounts, metadata and period|Invoice Line Item object reference]] still uses `type=subscription` in its subscription metadata description (Object raw lines 82–83). The March Basil REST table removes the old top-level `type`; the separate `parent.type` checks guard reads of the originating resource (changelog raw lines 34–52). The captures leave metadata propagation under the new discriminator unresolved.

## Payments and line collections

Both `payments` and the nullable `confirmation_secret` are includable through `expand`. The latter is described as currently containing the client secret of the PaymentIntent created during invoice finalization. That field description does not resolve the PaymentIntent-creation scope documented at [[source-stripe-billing-apis#Billing object chain]]. The non-live draft fixture includes an empty `payments` collection, while the field schema says it is not returned by default. Use [[source-stripe-api-invoice-payment-list]] for the separate allocation collection and [[source-stripe-api-invoices-attach-payment]] for attaching a payment (raw lines 60–99, 196–197 and 305–309).

- [[source-stripe-invoicing-integration#Collect payment with Stripe Elements]] — Dated manual Stripe Elements integration and its expanded confirmation-secret readback.

`lines` lists pending Invoice Items, including prorations, in reverse chronological order, then subscription items in reverse chronological order, then items added after invoice creation in chronological order. See [[source-stripe-subscriptions-invoices#Retrieve all invoice line items]] for the full line collection (raw lines 284–285).

- [[raw/stripe-changelog-2012-10-26-invoices-include-invoice-line-items-sublist-2026-11-07]] — 2012-10-26 historical Stripe API change. Invoices now include a sublist of invoice line items.

- [[raw/stripe-changelog-2015-04-07-changes-sorting-order-lines-invoices-2026-11-07]] — 2015-04-07 historical Stripe API note. Changes the sorting order of lines for invoices.

- [[raw/stripe-changelog-2015-09-23-invoice-charge-field-reflect-latest-charge-2026-11-07]] — 2015-09-23 historical Stripe API note. The charge field now always reflects the latest charge on invoices.

- [[raw/stripe-changelog-2015-09-23-invoices-no-longer-include-payment-field-2026-11-07]] — 2015-09-23 historical Stripe API note. Invoices no longer include the payment property.

- [[source-stripe-upi-autopay#July 2025 preview UPI mandates on Invoices and Subscriptions]] — 2025-07-30.preview reference. Preview UPI mandate options and readback on Invoices and Subscriptions.

- [[source-stripe-blik#April 2026 preview BLIK recurring Billing payments]] — 2026-04-22.preview reference. Dated BLIK recurring support and exact Checkout, Subscription and Invoice settings.

- [[source-stripe-alipay#July 2026 Dahlia Alipay send_invoice support]] — 2026-07-29.dahlia reference. Dated Alipay payment method settings for send_invoice collection.

### March 2025 Basil multiple partial payments on invoices

The breaking `2025-03-31.basil` change supports multiple partial payments on invoices and introduces [[source-stripe-api-invoice-payment#Read routes|Invoice Payment]] to represent the payment-to-invoice relationship. Expand `payments` on the Invoice to inspect allocations and payment status. The separate Invoice Payment Retrieve and List operations read relationship records. The List example uses `GET /v1/invoice_payments` with `payment[type]=payment_intent` and `payment[payment_intent]={PAYMENT_INTENT_ID}` to find invoice links for a PaymentIntent. (Changelog raw lines 5–43 and 88–96.)

- **Invoice fields.** Basil removes `payment_intent`, `charge`, `paid`, `paid_out_of_band`, `application_fee_amount` and `transfer_data`. It adds `amount_overpaid`, `payments` and `confirmation_secret`. `amount_paid` now reflects out-of-band payments. PaymentIntent and Charge lose their reverse `invoice` field. The REST event rows add `invoice.overpaid` to `Event.type` and the Create and Update Webhook Endpoint `enabled_events`. (Changelog raw lines 11–17 and 98–108.)
- **Payment Element and Connect amounts.** Expand `confirmation_secret` and read `invoice.confirmation_secret.client_secret` for the Payment Element migration. Expand `payments.data.payment.payment_intent` to recover `application_fee_amount` and `transfer_data` from the underlying PaymentIntent for a payment made on Stripe of type `payment_intent`. (Changelog raw lines 46–66.)
- **Out-of-band payments.** For API versions with expandable `amount_paid_off_stripe`, the note links `2026-05-27.dahlia` and says a positive value indicates some out-of-band payment. If the positive value equals `amount_paid`, all of the paid amount was outside Stripe. For versions without the field, the fully out-of-band test uses `status=paid`, `amount_due > 0` and a zero sum for PaymentIntent-type entries in `invoice.payments`. The partial-payment test uses `amount_due > 0` and a PaymentIntent-type sum below `amount_paid`. These are the published fallback conditions. (Changelog raw lines 68–84.)

> [!warning] Embedded payment collection scope
> The March 2025 Basil narrative describes expanded `invoice.payments` as all associated payments (changelog raw line 33). The November 7, 2026 [[source-stripe-api-invoice-payment-list#Overview|Invoice Payment List reference]] says the embedded property contains the first handful and documents a separate full paginated list (List raw lines 5–7 and 59–93). The captures leave the exact version boundary unresolved. The November description means that an embedded subset alone cannot establish the full aggregate.
- **Credit Notes.** The prose describes deprecating `refund` in favor of `refunds`. The REST table lists `refund` removed and `refunds` added on the [[source-stripe-api-credit-notes-object#Allocation and type|Credit Note object]], Create, Preview Lines and Preview. (Changelog raw lines 13–17 and 98–104.)

See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. The late `amount_paid_off_stripe` lookup is version-gated separately from the Basil removal and addition rows.

- [[#May 2026 Dahlia Invoice amount paid off Stripe|Dahlia amount paid off Stripe]] — May 2026 calculation basis, retrieval expansion and event/Sigma scope.

- [[source-stripe-api-invoices-object#May 2026 Dahlia Invoice amount paid off Stripe]] — 2026-05-27.dahlia reference. Dated Invoice amount_paid_off_stripe readback and separate partial payment evidence.

- [[source-stripe-invoicing-integration-workflow-transitions#After finalization]] — Dated workflow text for the older invoice-level payment path and its separately versioned Basil replacement.

## May 2025 Basil attachment of invoice payments

The `2025-05-28.basil` changelog adds [[source-stripe-api-invoices-attach-payment#Overview|Attach Payment]] for attaching multiple PaymentIntents to one invoice. The example posts to `/v1/invoices/{INVOICE_ID}/attach_payment` with one `payment_intent` per illustrated call and `expand[]=payments`. This is the attachment operation that follows the March allocation and read changes above. (May raw lines 7–22 and 32–36.)

`invoice_payment.paid` tracks an attached payment’s transition to `paid`, which does not by itself establish that the entire invoice is paid. The REST table adds it to `Event.type` and separately to Webhook Endpoint Create and Update `enabled_events`, and names InvoicePayment as the associated event resource. See [[source-stripe-api-invoice-payment#Event scope|Invoice Payment event scope]]. (May raw lines 9 and 42–50.)

For a credit note on a partially paid invoice, the release says its `pre_payment_amount` first reduces `amount_remaining` and `amount_due` to a floor of zero. Any remainder is `post_payment_amount`. The [[source-stripe-api-credit-notes-object#Allocation and type|Credit Note]] has `type=mixed` when both portions are nonzero. The direct REST upgrade header was `Stripe-Version: 2025-05-28.basil`. (May raw lines 24–28, 38–46 and 154–163.)

## January 2026 preview Invoice payment detachment

The January 28, 2026 preview changelog adds the Invoice `detach_payment` operation. It says Stripe emits `invoice_payment.detached` when a payment is detached and makes the detached PaymentIntent available for use with other invoices or payment flows. See [[source-stripe-api-invoice-payment#Event scope|Invoice Payment event scope]] for the resource’s separate event reference.

The changelog’s detailed behavior conditions the change from `paid` to `open` on detachment creating an unpaid balance. In that case, Stripe generates a new default PaymentIntent for the remaining amount. The original detached PaymentIntent and the new default PaymentIntent have different roles.

The REST upgrade instruction pins `Stripe-Version: 2026-01-28.preview`. The REST change table names Invoice, InvoicePayment and the event. Language-specific tables identify the detach operation and, where listed, the corresponding SDK event symbol or string.

- [[source-stripe-invoicing-apply-payments#November 2026 applying payments to a Stripe invoice]] — Applying and detaching invoice payments, allocation and state effects.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-invoice-uncollectible-status-detail-2026-11-07|September 2026 Endive Invoice uncollectible status detail]]
- [[raw/stripe-changelog-dahlia-2026-05-27-invoice-object-amount-paid-off-stripe-property-2026-11-07|May 2026 Invoice amount paid off Stripe changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-adds-expandable-tax-rate-property-to-tax-rate-details-2026-11-07|April 2026 Dahlia expandable invoicing Tax Rates changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-detach-payment-from-invoice-2026-11-07|January 2026 preview detaching a payment from an invoice changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-invoice-tax-configurations-2026-11-07|March 31, 2025 Basil invoicing tax response changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-partial-payments-2026-11-07|May 28, 2025 Basil attachment of invoice payments changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-billing-credits-invoice-2026-11-07|Invoice and Invoice Line Item pre-tax credits, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-12-18-add-disabled-reason-2026-11-07|Automatic tax disabled reason, 2024-12-18.acacia]]
- [[raw/stripe-changelog-basil-2025-03-31-add-support-for-multiple-partial-payments-on-invoices-2026-11-07|March 2025 Basil multiple partial payments on invoices changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-adds-new-parent-field-to-invoicing-objects-2026-11-07|March 2025 Basil invoicing parent migration changelog]]
- [[raw/stripe-changelog-2024-04-10-renames-rendering-options-invoicing-2026-11-07|Invoice rendering field migration, API 2024-04-10]]
- [[raw/stripe-changelog-2018-11-08-invoices-specify-auto-advance-field-2026-11-07|November 8, 2018 Invoice automatic collection change, captured November 7, 2026]]
- [[raw/stripe-api-invoices-object-2026-11-07|Invoice object, captured 2026-11-07]]
