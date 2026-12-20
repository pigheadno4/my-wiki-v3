---
title: "Stripe Subscriptions — Subscription Invoices"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/invoices/subscription"
raw_files:
  - "stripe-changelog-basil-2025-03-31-invoice-manual-tax-amount-fields-2026-11-07.md"
  - "stripe-changelog-2019-12-03-customer-balances-returned-voided-invoices-2026-11-07.md"
  - "stripe-api-invoiceitems-create-2026-11-07.md"
  - "stripe-api-invoiceitems-update-2026-11-07.md"
  - "stripe-api-invoices-delete-2026-11-07.md"
  - "stripe-api-invoices-update-2026-11-07.md"
  - "stripe-api-invoices-void-2026-11-07.md"
  - "stripe-api-invoice-line-item-bulk-2026-11-07.md"
  - "stripe-api-invoice-line-item-invoices-update-lines-bulk-2026-11-07.md"
  - "stripe-api-invoice-line-item-retrieve-2026-11-07.md"
  - "stripe-api-invoice-line-item-update-2026-11-07.md"
  - "stripe-billing-invoices-subscription-2026-11-07.md"
  - "stripe-subscriptions-invoices-2026.md"
tags: [stripe, billing, subscriptions, invoices, payment-collection, draft-invoice, metadata]
---

## Summary

Stripe's subscription-invoice guide covers first invoices, renewals, saved-default payment-method fallback, draft invoice changes, voiding, and metadata propagation. The 2026-11-07 capture adds preview-qualified finalized-invoice editing, customer-configured Account payment-method fallback, optional saving of a successful payment method, Dashboard payment-update links, and API-version-specific subscription expansion.

## Lifecycle — new subscription invoices

- `charge_automatically` → invoice finalized immediately; payment attempted immediately.
- `send_invoice` → invoice finalized about one hour after creation; emailed to the customer.
- Until payment succeeds, the first invoice is `open` with `auto_advance=false`, and the subscription is `incomplete`. If payment succeeds or no payment is required, the invoice becomes `paid` and the subscription becomes `active`.
- Upgrade/downgrade invoices can also be created with `auto_advance=false` from the outset.
- **`billing_mode=flexible` with metered-only items**: no invoice at creation, and the subscription becomes active immediately, except when backdated accrued usage or pending invoice items exist.
- Ordinarily, a finalized invoice cannot receive invoice items or other changes affecting the amount due; new customer invoice items apply to the next invoice.

- [[raw/stripe-changelog-2018-10-31-first-invoice-subscription-billing-reason-subscription-create-2026-11-07]] — 2018-10-31 archived Stripe API reference. First subscription invoice billing_reason.

### Finalized-invoice editing preview (2026-11-07)

The November page labels the ability to edit finalized subscription invoices **preview** and offers a registration example. It does not establish account eligibility or which revisions an enrolled account can make. The ordinary post-finalization amount restriction above remains the stated general rule. See new raw lines 30–42.

## Lifecycle — renewal invoices

1. Invoice created → status `draft` → `invoice.created` event fires.
2. About one hour of draft editing.
3. Stripe attempts finalization and payment with the saved default payment method.
4. If payment succeeds, invoice status becomes `paid`.

- [[source-stripe-api-invoices-object]] — Invoice status, retry accounting, and frozen customer details.

- [[source-stripe-api-invoices-pay]] — Invoice payment attempt and explicitly out-of-band payment input.

## Saved-default payment method fallback (2026-11-07)

When collecting an invoice payment, Stripe uses the first available saved method in this order:

| Priority | Saved default | API attribute |
|---|---|---|
| 1 | Invoice | `invoice.default_payment_method` |
| 2 | Subscription | `subscription.default_payment_method` |
| 3 | Customer or customer-configured Account | `customer.invoice_settings.default_payment_method` or `configuration.customer.billing.default_payment_method`, respectively |
| 4 | Legacy customer source | `customer.default_source` |

This fallback order differs from `payment_settings.payment_method_types`, which controls the payment method **types** a subscription's invoices can accept. A subscription can explicitly set `default_payment_method` or legacy `default_source`. See new raw lines 62–71; the May capture's third fallback listed the Customer field alone (old lines 51–58).

Set `payment_settings.save_default_payment_method=on_subscription` to save the method from a **successful subscription payment** as `subscription.default_payment_method`. It defaults to `off` and is separate from the Dashboard **Save customer payment information** setting. See new raw lines 73–77.

### Dashboard payment-update links (2026-11-07)

The Dashboard can generate a single-use payment-update link for a subscription with Billing set to `Auto`, not `Send`. It changes only that associated subscription's payment method, not the customer default. The subscription must be `active`, `past_due`, or `trialing`; the new method must be a card. Each link works once and expires after 30 days if unused. The Dashboard can deactivate a subscription's existing links. These are documented link constraints, not evidence of eligibility for any particular account. See new raw lines 79–98.

## Draft window usage

During the approximately one-hour draft period after `invoice.created`:
- Add items with an invoice item create request specifying `invoice` for that draft invoice.
- Omitting the `invoice` parameter makes the item pending for a future invoice instead. See [[source-stripe-subscriptions-invoices#Create an Invoice Item]] for the next scheduled subscription invoice scope and the separate standalone Invoice Create option.
- Up to 250 invoice items can be added to an invoice.

**Pause for review**: within one hour of `invoice.created`, set `auto_advance=false` to prevent automatic payment attempts and emailing while reviewing; resume automatic collection with `auto_advance=true` when ready. The cited passage does not separately establish whether finalization is prevented (old lines 234–242; new lines 263–271).

- [[source-stripe-api-invoices-create]] — Standalone Invoice creation including draft fields and pending-item behavior.

- [[source-stripe-api-invoices-finalize]] — Manual draft Invoice finalization and its documented preconditions.

- [[source-stripe-api-invoices-object]] — Invoice object fields for draft scheduling and automatic state advancement.

### Update an Invoice

The [November 7, 2026 Update Invoice reference](https://docs.stripe.com/api/invoices/update) documents `POST /v1/invoices/{id}` with a required Invoice ID and an Invoice result. It describes drafts as fully editable. After finalization, monetary values and `collection_method` cannot be changed through the ordinary flow, and for most invoices this also applies to `description`. `days_until_due` and `due_date` are editable only for `send_invoice` drafts. See the separate [[#Finalized-invoice editing preview (2026-11-07)|finalized-invoice editing preview]] for its own scope (Update Invoice raw lines 5–9, 130–134, 148–158, 175–176 and 218–220).

The Update reference states that `auto_advance=false` stops automatic finalization, payment reattempts, reminders, and automatic reconciliation. `automatically_finalizes_at` can schedule finalization up to five years ahead if the invoice remains a draft. Passing `auto_advance=false` disables automatic finalization (Update Invoice raw lines 9 and 139–146). See [[source-stripe-api-invoices]] for the family-level timing and [[source-stripe-billing-apis#Billing object chain]] for separately scoped PaymentIntent creation guidance.

The reference requires an OAuth key or `Stripe-Account` header for an application fee. A specified default payment method or source must belong to the invoice customer, and a source must be chargeable. `effective_at` overrides the displayed issue date. Updating an invoice number leaves the caller responsible for any required numbering consistency across their invoicing systems. See raw lines 136–137, 160–164, 178–199 and 215–216 for the field-level conditions, including connected-account presentation and destination transfers.

The `2026-10-28.endive` example applies metadata and returns a non-live draft. It does not demonstrate a finalization or a change to automatic advancement (Update Invoice raw lines 11–27 and 88–116).

- [[source-stripe-api-invoices-object#November 2018 invoice automatic collection change]] — 2018-11-08 archived Stripe API reference. Invoice closed and auto_advance field migration.

- [[raw/stripe-changelog-2018-11-08-renames-invoice-error-code-invoice-already-finalized-2026-11-07]] — 2018-11-08 archived Stripe API reference. Invoice finalization error code.

- [[raw/stripe-changelog-acacia-2024-10-28-schedule-invoice-finalization-2026-11-07]] — 2024-10-28.acacia reference. Invoice Create and Update automatically_finalizes_at scheduling input.

### Bulk update draft invoice line items

For the historical manual tax input additions, see [[#March 2025 Basil manual invoice line tax fields]].

The [November 7, 2026 Bulk update invoice line items reference](https://docs.stripe.com/api/invoice-line-item/invoices/update-lines/bulk) documents `POST /v1/invoices/{id}/update_lines` for editing existing lines on a draft invoice. The invoice ID and `lines` array are required. Success returns an updated Invoice. Otherwise the operation raises an error. The capture gives no batch atomicity or specific error code (Bulk Update raw lines 5–7, 20–26 and 196–209).

The optional `invoice_metadata` entry says the incoming metadata sets the value for `type=subscription` lines and merges with existing line metadata for `type=invoiceitem` lines. This wording appears under `invoice_metadata` and remains scoped to the bulk endpoint. The `2026-10-28.endive` example changes an existing line description and returns a non-live draft Invoice. It does not exercise either metadata case or demonstrate eligibility under the separate finalized-invoice preview (Bulk Update raw lines 20–26, 82–96, 153–184 and 204–205).

- [[raw/stripe-changelog-acacia-2024-09-30-invoicing-bulk-line-item-operations-2026-11-07]] — Acacia archived bulk Invoice Line Item operations.

- [[source-stripe-subscriptions-invoices#March 2025 Basil manual invoice line tax fields]] — 2025-03-31.basil reference. Manual invoice line taxability_reason and jurisdiction_level on single and bulk requests.

### Update a single draft invoice line item

The [November 7, 2026 Update invoice line item reference](https://docs.stripe.com/api/invoice-line-item/update) documents `POST /v1/invoices/{invoice_id}/lines/{id}` before invoice finalization. Both Invoice and line item IDs are required. `tax_amounts` lives only on the invoice line, while a shared field such as `amount` propagates to the underlying Invoice Item when updated here. The separate finalized-invoice editing preview above does not establish an exception for this endpoint (Single Line Update raw lines 5–7 and 69–78).

- **Tax:** `tax_amounts` accepts up to 20 line amounts. It cannot be set if any invoice line has `tax_rates`, or if the Invoice has `default_tax_rates` or uses automatic tax. Setting line `tax_rates` overrides invoice default rates for that line. An empty string clears previously defined values for either field (Single Line Update raw lines 107–111). See [[source-stripe-billing-taxes-collect]] for the separate Billing tax routes.
- **Metadata and quantity:** The optional `metadata` sets the value directly for `type=subscription` lines and merges with existing line metadata for `type=invoiceitem` lines. The capture describes future deprecation of integer `quantity` in favor of non-negative `quantity_decimal` with up to 12 decimal places (Single Line Update raw lines 89–90 and 101–105).

Success returns the updated line object. Other outcomes raise an error. The `2026-10-28.endive` versioned POST sends no update fields and shows a non-live line. It does not demonstrate a mutation (Single Line Update raw lines 20–67 and 113–115).

#### March 2025 Basil manual invoice line tax fields

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It makes `taxability_reason` and `tax_rate_data.jurisdiction_level` available for manual invoice tax amounts. The changelog says the fields had been reserved for amounts automatically calculated by Stripe Tax (changelog raw lines 9–13, 69–76).

The REST table places `taxability_reason` directly in each `tax_amounts[]` entry and `jurisdiction_level` in that entry’s `tax_rate_data`. Single Invoice Line Item Update takes these under `tax_amounts[]`. Invoice Add Lines and Update Lines place the same entries under `lines[].tax_amounts[]`. The SDK binding tables are separate and mark Ruby and PHP unaffected (changelog raw lines 17–65). The release leaves enum values, validations, interactions with other tax settings and calculation outcomes unspecified. See [[#Bulk add invoice line items]], [[#Bulk update draft invoice line items]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## First invoice edit window

| `collection_method` | Draft window? | Documented way to obtain a draft window |
|---|---|---|
| `send_invoice` | About one hour | Already present |
| `charge_automatically` | No; first invoice finalizes immediately | Set `trial_end` several seconds ahead, or create through a subscription schedule |

The `trial_end` example generates a zero-amount first invoice; a later nonzero invoice has an approximately one-hour draft period. The schedule example also yields a first invoice with a one-hour draft period. These are documented paths, not a guarantee of payment outcome. See new raw lines 164–185.

## Adding items to invoices

- **Future invoice**: create an invoice item for a customer; the item goes to the next invoice. The optional `subscription` parameter targets a specific subscription. See [[source-stripe-subscriptions-invoices#Create an Invoice Item]] for the next scheduled subscription invoice scope and the separate standalone Invoice Create option.
- **First invoice one-time charge**: use `add_invoice_items` on subscription creation.
- **Draft invoice**: create an invoice item with the `invoice` parameter to attach it to that invoice.
- **Recurring pending items**: `pending_invoice_item_interval` creates recurring one-off invoices for pending items.
- Pending invoice items can still cause invoicing and a billing attempt after subscription cancellation. They are not prorated on a subscription change.
- A manually generated one-off invoice does not automatically inherit subscription tax rates; add applicable tax rates explicitly.

The 2026-05-13 capture renders the invoice-item, invoice-create, and subscription-create examples in Node SDK form (old lines 88–115, 152–167, 181–204). The 2026-11-07 capture renders corresponding examples as curl (new lines 145–162, 199–208, 222–235). The format change does not establish SDK deprecation.

- [[source-stripe-api-invoiceitems-object]] — Invoice Item object and its relationship to invoice lines.

- [[source-stripe-api-invoiceitems-list]] — List Invoice Items and pending-item filters.

- [[raw/stripe-api-invoiceitems-retrieve-2026-11-07]] — Invoice Item retrieval by ID. Use the separate invoice-scoped line collection to list lines.

- [[source-stripe-billing-scripts-item-handling]] — Separate Billing Scripts preview for item handling and invoice routing.

- [[raw/stripe-changelog-2016-02-22-no-more-than-250-invoice-items-2026-11-07]] — 2016-02-22 historical Stripe API note. You can no longer add more than 250 invoice items to an invoice.

- [[source-stripe-api-checkout-sessions-create#March 2026 Dahlia Checkout pending invoice item interval]] — 2026-03-25.dahlia reference. Dated subscription-mode Checkout pending invoice item interval.

### Create an Invoice Item

The [November 7, 2026 Create Invoice Item reference](https://docs.stripe.com/api/invoiceitems/create) documents `POST /v1/invoiceitems`. To attach the new item immediately, provide the ID of an existing draft invoice. An invoice can have up to 250 invoice items. Without an invoice ID, subscription billing adds the pending item to the next applicable scheduled invoice. Setting `subscription` makes other subscriptions' scheduled invoices ignore it. For standalone invoices, the Invoice Item reference uses the singular `pending_invoice_item_behavior` in its `invoice` description (Create Invoice Item raw line 89). The separate November 7 [[source-stripe-api-invoices-create|Invoice Create reference]] documents the plural `pending_invoice_items_behavior` request parameter. It defaults to `exclude`. Use `include` to add pending items when creating the standalone invoice (`raw/stripe-api-invoices-create-2026-11-07.md`, lines 204–211). The Create Invoice Item call returns the new Invoice Item on success and otherwise raises an error (Create Invoice Item raw lines 5–7, 88–89, 109–110, and 128–130).

Negative `amount` or `unit_amount_decimal` reduces the invoice’s `amount_due`. Integer `quantity` is marked for future deprecation in favor of the non-negative decimal-string `quantity_decimal`, which supports up to 12 decimal places. `unit_amount_decimal` also supports up to 12 decimal places. When calculating taxes, `tax_behavior` is required if Stripe Tax has no configured default. Once it is set to inclusive or exclusive, it cannot be changed. Explicit item `tax_rates` override invoice defaults for that item. See [[source-stripe-billing-taxes-collect]] for Billing tax collection and [[source-stripe-api-invoice-line-item-object]] for the separate invoice line object. For edits to an existing draft line, see [[#Update a single draft invoice line item|single invoice line item update]] (Create Invoice Item raw lines 67–68 and 103–126).

The versioned request example uses `2026-10-28.endive` and supplies a Customer and an existing Price through `pricing[price]`. Its setup illustrates a recurring 1,000-unit Price, while the separate non-live response shows a pending item with amount 1,099. See raw lines 9–63 for those examples and lines 65–126 for Customer versus Account, pricing, period, and other parameters.

- [[source-stripe-api-invoiceitems-object#March 2026 Dahlia Invoice Item decimal quantity]] — 2026-03-25.dahlia reference. Dated Invoice Item decimal-quantity inputs and readback compatibility.

### Update an Invoice Item

The [November 7, 2026 Update Invoice Item reference](https://docs.stripe.com/api/invoiceitems/update) documents `POST /v1/invoiceitems/{id}` for an item on an upcoming invoice. Stripe says the item can only be updated before its attached invoice is closed. The call takes a required Invoice Item ID and returns the updated item on success, otherwise raising an error. See [[#Update a single draft invoice line item|Update a single draft invoice line item]] for the separate invoice line endpoint and its own pre-finalization restriction (Update Invoice Item raw lines 5–7, 20–27, 68–70 and 120–122).

The reference documents a negative `amount` as a way to apply a credit to the customer’s account. Separately, it says `unit_amount_decimal` is multiplied by quantity and a negative value reduces the invoice’s `amount_due`. These parameter descriptions do not establish accounting equivalence or show an observed balance change (Update Invoice Item raw lines 71–72 and 117–118).

An empty string clears previously defined `invoicing_rules`; this endpoint does not set those rules. An empty string also clears previously defined discounts or tax rates in their respective parameters. Item discounts apply before invoice discounts and prorations cannot be set to `discountable=true`. For field-level constraints, see raw lines 70–118 and [[source-stripe-api-invoiceitems-object#Eligibility and frozen fields]] (Update Invoice Item raw lines 77–87 and 114–115).

The `2026-10-28.endive` request example updates metadata and illustrates a non-live Invoice Item whose invoice is null. The sample does not test the closed-invoice restriction or the rule-clearing operation (Update Invoice Item raw lines 9–66).

- [[source-stripe-billing-subscriptions-credit-proration-deferral]] — Separate preview guide for clearing credit deferral rules on pending, unattached items.

### Bulk add invoice line items

The [November 7, 2026 Bulk add invoice line items reference](https://docs.stripe.com/api/invoice-line-item/bulk) documents `POST /v1/invoices/{id}/add_lines` for adding multiple lines while the invoice is still a draft. It requires the invoice ID and a `lines` array and accepts optional `invoice_metadata`. Success returns the updated Invoice with newly added lines. Otherwise it raises an error. The capture does not state a maximum batch size or how partial failures are handled (Bulk Add raw lines 5–7 and 209–222).

The `2026-10-28.endive` example submits one line by amount and description and references an existing Invoice Item for another. The non-live response illustrates a draft Invoice. Its nested `lines.url` points to an upcoming-lines path, while the request targets the draft Invoice's `add_lines` action (Bulk Add raw lines 9–31, 86–169 and 191–197). The separate finalized-invoice editing preview above does not establish eligibility for this draft-only endpoint.

- [[raw/stripe-changelog-acacia-2024-09-30-invoicing-bulk-line-item-operations-2026-11-07]] — Acacia archived bulk Invoice Line Item operations.

- [[source-stripe-subscriptions-invoices#March 2025 Basil manual invoice line tax fields]] — 2025-03-31.basil reference. Manual invoice line taxability_reason and jurisdiction_level on single and bulk requests.

## Retrieve the full subscription from an invoice (2026-11-07)

Retrieving an invoice returns the Subscription ID by default. To expand the full Subscription object, use `expand[]=parent.subscription_details.subscription` on **API version 2025-03-31.basil or later**; on earlier API versions, use `expand[]=subscription`. See new raw lines 125–143.

## Retrieve all invoice line items

The [November 7, 2026 invoice line item retrieval reference](https://docs.stripe.com/api/invoice-line-item/retrieve) says retrieving an Invoice gives a `lines` property with the total count, an initial subset of items and a URL for the full paginated collection. To read all entries, use that collection at `GET /v1/invoices/{id}/lines` with the required Invoice ID (Line retrieval raw lines 5–7, 20–24 and 76–79).

The endpoint returns `line_item` objects. Use `ending_before` or `starting_after` as object-ID cursors. Page size is 1–100, defaulting to 10. The `2026-10-28.endive` example shows one non-live line with an invoice item parent and `has_more=false`; it does not establish the size of the initial subset in an Invoice response (Line retrieval raw lines 20–74 and 81–92). See [[source-stripe-api-invoice-line-item-object]] for the line item schema.

- [[raw/stripe-api-invoice-line-item-2026-11-07]] — November 2026 raw navigation reference for the related invoice-line endpoints.

## Delete a draft invoice

The [November 7, 2026 Delete Invoice reference](https://docs.stripe.com/api/invoices/delete) documents `DELETE /v1/invoices/{id}` with a required Invoice ID. It permanently deletes a one-off draft and cannot be undone. Attempts to delete a non-draft fail. For finalized invoices and subscription invoices, the reference directs callers to [[#Voiding invoices|void the invoice]], subject to that operation's separate eligibility (Delete Invoice raw lines 5–7 and 18–39).

The `2026-10-28.endive` request example creates a Customer and an Invoice, then illustrates a success response with `deleted=true`. A failed call raises an error, including when the invoice was already deleted (Delete Invoice raw lines 9–34 and 41–43).

## Voiding invoices

### Void an invoice through the API

The [November 7, 2026 Void Invoice reference](https://docs.stripe.com/api/invoices/void) documents `POST /v1/invoices/{id}/void` with a required Invoice ID. The operation irreversibly marks a finalized invoice void and returns the voided Invoice. It retains the Invoice for a paper trail. Stripe advises assessing the local rules for amendments or cancellation and points to [[source-stripe-api-invoices-create|issuing another invoice]] and [[source-stripe-api-credit-notes-create|credit notes]] as possible alternatives (Void Invoice raw lines 5–9, 20–26 and 127–134).

The `2026-10-28.endive` example lists Customer and Invoice creation in its setup, without a separate finalization step. Its non-live response shows `status=void` and null `finalized_at` and `voided_at`. This does not demonstrate an exception to the finalized-invoice prerequisite or establish timestamp behavior (Void Invoice raw lines 11–26, 87 and 108–114). The subscription status guidance below concerns the separate effect on the subscription.

### Void first invoice

| Subscription status | Result after void |
|---|---|
| `incomplete` | `incomplete_expired` |
| `past_due` | `active` |
| `active` | No change |

### Void most recent invoice (non-first)

Stripe walks back through invoices from most recent to oldest:
- First `paid` or `uncollectible` invoice → subscription `active`.
- `charge_automatically` with dunning stopped after retry limits → `canceled`, `unpaid`, or `past_due` according to automatic collection settings.
- `send_invoice` past the due date → `past_due`.
- If none match → `active`.

See old raw lines 255–274 and new raw lines 284–303.

### December 2019 applied customer balance on invoice void

The [December 3, 2019 changelog note](https://docs.stripe.com/changelog/2019-12-03/customer-balances-returned-voided-invoices), captured November 7, 2026, says voiding an invoice debits or credits the previously applied customer balance back to the customer. Earlier versions consumed the applied balance by default (raw lines 9–17). The note describes a customer balance adjustment and leaves cash movement outside its scope.

For earlier API versions, the note specifies these three ways to restore the applied balance (raw lines 11–13).

| Earlier-version operation | Set to `false` |
| --- | --- |
| Void an invoice directly through `/v1/invoices/:id/void` | `consume_applied_balance` |
| Create or update a Subscription for invoices voided by that Subscription | `invoice_customer_balance_settings[consume_applied_balance_on_void]` |
| Create a Checkout Session for invoices voided by its Subscription | `subscription_data[invoice_customer_balance_settings][consume_applied_balance_on_void]` |

The linked operation references use `2024-06-20`, while the historical REST upgrade header uses `Stripe-Version: 2019-12-03` (raw lines 11–13, 21–31 and 71–78). The table describes earlier-version flags. For the separate present-day reference routes, see [[#Void an invoice through the API|Void an invoice through the API]] and [[source-stripe-customer-balance#Invoice Balance Transaction API object|Invoice Balance Transaction object]]. See the [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive]] for release navigation.

## Metadata propagation

| Location | Behavior |
|---|---|
| `invoice.subscription_details.metadata` | Contains subscription metadata from invoice creation, even if subscription metadata changes later |
| Invoice line items with `parent.type=subscription_item_details` | Reflect most recent subscription metadata when the invoice is retrieved |
| Invoice line items with `parent.type=invoice_item_details` | Do not carry subscription metadata |

Direct line-item metadata updates replace the line item's metadata declaration; inherited subscription metadata is not preserved implicitly. Subscription item metadata does not propagate automatically to other Stripe objects. See old raw lines 276–286 and new raw lines 305–315.

The guide's statement above concerns inherited subscription metadata. The dated [[#Bulk update draft invoice line items|bulk draft line update reference]] separately describes a merge with existing metadata on `type=invoiceitem` lines in its `invoice_metadata` entry. Its description-only example does not show how to supply that metadata (Bulk Update raw lines 20–26 and 204–205).

For direct updates, the guide's statement above concerns inherited subscription metadata. The dated [[#Update a single draft invoice line item|single line update reference]] documents separate set and merge behavior for the `metadata` parameter depending on the line type (Single Line Update raw lines 89–90).

- [[source-stripe-api-metadata]] — General API metadata limits and visibility. Subscription invoice copying rules are specific to the objects above.

- [[raw/stripe-changelog-2014-11-20-invoice-items-reflect-subscription-metadata-2026-11-07]] — November 2014 archived Subscription metadata on an Invoice Item of `type=subscription`.

## Historical Accounts v2 note (2026-05-13)

The May capture instructs integrations using customer-configured Accounts to replace `Customer` and event references in its code examples with equivalent Accounts v2 API references (old line 8). The November capture omits that broader instruction but explicitly includes a customer-configured Account default-payment-method field in fallback position 3 (new line 68). Omission alone does not establish withdrawal of the May guidance; verify current Accounts v2 mappings with dedicated authority before applying them.

## Related pages

- [[stripe-subscriptions-invoices]] — concept route
- [[stripe-subscriptions]] — subscription concept
- [[stripe-subscriptions-prorations]] — proration behavior
- [[source-stripe-subscriptions-payment-methods-setting]] — accepted payment method types and payment-update-link context
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-invoice-manual-tax-amount-fields-2026-11-07|March 31, 2025 Basil manual invoice line tax changelog]]
- [[raw/stripe-changelog-2019-12-03-customer-balances-returned-voided-invoices-2026-11-07|December 3, 2019 applied customer balance on invoice void, captured November 7, 2026]]
- [[raw/stripe-api-invoiceitems-create-2026-11-07|Create an Invoice Item, captured 2026-11-07]]
- [[raw/stripe-api-invoiceitems-update-2026-11-07|Update an Invoice Item, captured 2026-11-07]]
- [[raw/stripe-api-invoices-delete-2026-11-07|Delete a draft invoice, captured 2026-11-07]]
- [[raw/stripe-api-invoices-update-2026-11-07|Update an Invoice, captured 2026-11-07]]
- [[raw/stripe-api-invoices-void-2026-11-07|Void an Invoice, captured 2026-11-07]]
- [[raw/stripe-api-invoice-line-item-bulk-2026-11-07|Bulk add invoice line items, captured 2026-11-07]]
- [[raw/stripe-api-invoice-line-item-invoices-update-lines-bulk-2026-11-07|Bulk update invoice line items, captured 2026-11-07]]
- [[raw/stripe-api-invoice-line-item-retrieve-2026-11-07|Retrieve an invoice's line items, captured 2026-11-07]]
- [[raw/stripe-api-invoice-line-item-update-2026-11-07|Update an invoice's line item, captured 2026-11-07]]
- [[raw/stripe-billing-invoices-subscription-2026-11-07|2026-11-07 Stripe subscription invoices capture]]
- [[raw/stripe-subscriptions-invoices-2026|2026-05-13 Stripe subscription invoices capture]]
