---
title: "Stripe — Create an Invoice"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/create"
raw_files:
  - "stripe-invoicing-scheduled-finalization-2026-11-07.md"
  - "stripe-api-invoices-create-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices` for creating a draft Invoice. Finalization makes it possible to pay or send the invoice through separate operations. Success returns the Invoice. An invalid Customer ID raises an unspecified API error. The `2026-10-28.endive` request example first creates a Customer and then illustrates a non-live draft with no payment attempt (raw lines 5–23, 39–49, 84–110 and 233–235).

## Automatic advancement and collection

`auto_advance` defaults to false. With it disabled, the invoice state does not advance automatically without explicit action. `collection_method` separately defaults to `charge_automatically`. With `send_invoice`, Stripe emails payment instructions, and `days_until_due` and `due_date` are valid only for that collection method. Specified default payment methods must belong to the invoice customer, and a specified default source must also be chargeable (raw lines 130–143, 157–164 and 175–176).

`automatically_finalizes_at` can schedule finalization up to five years ahead if the invoice is still draft at that time. The separate [scheduled finalization guide](https://docs.stripe.com/invoicing/scheduled-finalization) requires automatic advancement to be enabled and says `invoice.created` webhook failures do not delay a custom schedule (Create raw lines 136–137 and scheduled finalization capture lines 11–15 and 31–41). See [[source-stripe-billing-collection-method]] for collection workflows and [[source-stripe-billing-apis#Billing object chain]] for the separately scoped PaymentIntent relationship.

- [[raw/stripe-changelog-2018-11-08-one-off-invoices-no-longer-auto-collect-payment-2026-11-07]] — November 2018 archived `auto_advance=false` default for one-off invoices.

- [[raw/stripe-changelog-acacia-2024-09-30-automatically-finalizes-at-invoice-2026-11-07]] — Acacia invoice finalization scheduling.

- [[raw/stripe-changelog-acacia-2024-10-28-schedule-invoice-finalization-2026-11-07]] — 2024-10-28.acacia reference. Invoice Create and Update automatically_finalizes_at scheduling input.

- [[source-stripe-api-invoices#November 2026 automatic charging for invoices]] — Invoice automatic charging and separate collection and advancement controls.

- [[source-stripe-invoicing-integration-automatic-advancement-collection#November 2026 automatic invoice advancement]] — Automatic invoice advancement controls and separate payment collection.

- [[raw/stripe-invoicing-integration-quickstart-2026-11-07]] — Dated invoice API quickstart, with the item and send example at raw lines 63–94.

- [[source-stripe-api-invoices-create#November 2026 scheduled invoice finalization]] — Scheduled invoice finalization, send and charge controls and webhook exceptions.

## November 2026 scheduled invoice finalization

The November 7, 2026 Invoicing guide schedules a draft invoice's automatic finalization up to five years ahead. Automatic advancement must be enabled. The Dashboard enables it when scheduling. Via API, supply `automatically_finalizes_at` and enable `auto_advance` if necessary. With advancement enabled and no timestamp supplied, Stripe calculates the time from the configured grace period. Turning advancement off disables automatic send or charge. The abbreviated request illustrates a timestamp and omits the other inputs needed to configure the draft and advancement. [Guide raw lines 5–15](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L5-L15) [Guide raw lines 31–41](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L31-L41)

- In a one-off draft's **Review** step, use **Finalize and send** with **Schedule send date**, or **Finalize only** with **Schedule finalization date**. Select **Schedule invoice**, then use **Edit draft** to change the draft or **Unschedule** to cancel its scheduled finalization. On an automatic-charge invoice, **Schedule charge date** is in the editor. [Guide raw lines 17–29](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L17-L29)
- Find scheduled invoices via the **Scheduled finalization date** filter or column, or the invoice's **Finalizes at** property. The actual completion timestamp is covered in [[source-stripe-api-invoices-object#Finalization and customer snapshot]]. [Guide raw lines 43–49](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L43-L49)
- Subscription invoices start with their configured finalization grace period. Postponement keeps the invoice in draft longer and can leave the subscription active longer before sending or charging. A custom finalization time bypasses the delay caused by `invoice.created` webhook failures. Leave `automatically_finalizes_at` unchanged if relying on that delay. See [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery]] for the general webhook guidance. [Guide raw lines 9–15](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L9-L15) [Guide raw lines 51–56](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L51-L56)
- With `automatic_tax.enabled=true`, insufficient customer tax information can make automatic finalization fail. Automatic email delivery of finalized invoices requires **Send finalized invoices to customers** and live mode. [Guide raw lines 58–64](../../raw/stripe-invoicing-scheduled-finalization-2026-11-07.md#L58-L64)

## Customer identity and revisions

The Create parameter table labels `customer` required unless `from_invoice` is provided, and `from_invoice` required unless `customer` is provided. A revision creates a new draft. The same table labels `customer_account` optional. A separate November [invoice rendering template example](https://docs.stripe.com/invoicing/invoice-rendering-template) creates a draft using `customer_account` without `customer`. The example does not resolve validation for all selector combinations. See [[source-stripe-accounts-v2-use-accounts-as-customers]] (Create raw lines 151–155 and 184–185, rendering template capture lines 45–66).

- [[raw/stripe-changelog-acacia-2024-09-30-invoice-rendering-template-parameter-2026-11-07]] — Acacia template field support.

## Pending items and Connect

- Use the plural request field `pending_invoice_items_behavior=include` to include pending Invoice Items. It defaults to `exclude`. `include` still creates an empty draft if there are no pending items. Supplying `subscription` limits pending item inclusion to that subscription without changing its billing cycle or regular events (raw lines 204–211 and 227–228). The [[source-stripe-subscriptions-invoices#Create an Invoice Item|Create Invoice Item reference]] uses a singular spelling in separate prose.
- `application_fee_amount` is in the smallest currency unit and requires an OAuth key or the `Stripe-Account` header to take the fee. `issuer` identifies the connected account issuing the invoice and its presentation, `on_behalf_of` identifies the intended account for payment funds and its presentation, and `transfer_data` controls a destination transfer (raw lines 127–128, 187–188, 198–199 and 230–231).

- [[source-stripe-connect-invoices#Account context and application fees]] — The separate November Connect invoicing destination examples omit the OAuth key or Stripe-Account header in the shown request.

- Omitted `discounts` inherits the customer discount. An empty string prevents inheritance (raw lines 172–173). See raw lines 122–231 for tax, rendering, numbering and other fields.

- [[raw/stripe-changelog-2019-03-14-renames-application-fee-invoices-application-fee-amount-2026-11-07]] — 2019-03-14 archived Stripe API reference. Invoice application-fee amount field.

- [[raw/stripe-changelog-2022-08-01-removes-include-require-value-invoices-2026-11-07]] — 2022-08-01 reference. Create Invoice pending item enum removal and historical exclude default.

- [[source-stripe-invoicing-multi-currency-customers#November 2026 multi-currency invoicing]] — Currency-scoped invoice credits, pending items and subscription limits.

## Related

- [[source-stripe-api-invoices]] — family events and endpoint map.
- [[source-stripe-api-invoices-finalize]], [[source-stripe-api-invoices-pay]] and [[source-stripe-api-invoices-send]] — distinct follow-up actions.
- [[stripe-subscriptions-invoices#Working with the draft window]] — subscription invoice draft context.

- [[source-stripe-invoicing-dashboard#November 2026 Stripe Invoicing in Dashboard]] — Dashboard invoice authoring and send workflow.

## Raw Sources

- [[raw/stripe-invoicing-scheduled-finalization-2026-11-07|Scheduled invoice finalization guide, captured 2026-11-07]]
- [[raw/stripe-api-invoices-create-2026-11-07|Create an Invoice, captured 2026-11-07]]
