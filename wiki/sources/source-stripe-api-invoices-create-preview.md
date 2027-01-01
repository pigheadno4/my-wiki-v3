---
title: "Stripe — Create a preview invoice"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/create_preview"
raw_files:
  - "stripe-api-invoices-create-preview-2026-12-29.md"
  - "stripe-invoicing-preview-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-invoice-preview-api-deprecations-2026-11-07.md"
  - "stripe-api-invoices-create-preview-2026-11-07.md"
tags: [stripe, billing, invoices, api, preview, prorations]
---

## December 29, 2026 · Create a preview invoice

`POST /v1/invoices/create_preview` calculates upcoming charges, discounts and potential prorations for a subscription or schedule without creating an invoice. The caller cannot list, edit or pay the preview through the Invoice API.

- Use `subscription` to target an existing subscription or `subscription_details.items` alone to model creation. Keep schedule and subscription inputs separate. With neither subscription input, the `subscription` row describes selecting the next upcoming invoice among the customer’s subscriptions.
- `preview_mode=next` includes one-time and recurring items by default. `recurring` requires `subscription` or `subscription_details.items` and excludes prorations, cancellations, trials and pauses.

> [!warning] Contradiction
> With automatic tax enabled, the `customer` and `customer_details` rows require one of `customer`, `customer_details`, `subscription` or `schedule`. Only the `customer_account` row also lists `customer_account`. The reference leaves acceptance of `customer_account` alone unresolved.

On November 7, 2026, the `2026-10-28.endive` example created a customer and sent only `customer`. Its response showed `billing_reason=manual` and `parent=null` (lines 17–30, 56, 94). On December 29, 2026, the `2026-12-16.endive` example added payment method, product, price and subscription setup and sent both `customer` and `subscription`. Its response showed `billing_reason=upcoming` and a subscription parent (lines 17–39, 64, 102–109). The parameter and return rules stayed the same (November lines 127–181, December lines 142–196).

Evidence — [[raw/stripe-api-invoices-create-preview-2026-12-29|Create a preview invoice, December 29]] · December 29, 2026, lines 7–15, 17–39, 64, 102–109, 150–157, 171–196

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/create_preview`. It previews pending charges and applicable discounts for a subscription or schedule, and can model creating or updating either. A preview does not create a persistent Invoice and cannot be listed, edited or paid through the Invoice API. Currency conversion uses the latest exchange rates, so actual invoice conversion may differ (raw lines 5–15 and 24–31).

The `2026-10-28.endive` example supplies a Customer ID. Its non-live response shows an `upcoming_in_` identifier and `status=draft` in the preview representation. Those fields do not make it an editable draft invoice. The endpoint returns an invoice representation for valid customer information and otherwise raises an error (raw lines 17–38, 82–89, 109–125 and 179–181).

- [[raw/stripe-changelog-dahlia-2026-06-24-preview-invoices-before-pausing-subscription-2026-11-07]] — 2026-06-24.preview reference. Dated preview invoice input for planned subscription Pause.

## Next invoice or recurring estimate

| Mode | What it includes |
| --- | --- |
| `next` (default) | The next invoice calculation with one-time and recurring items. |
| `recurring` | An estimate of long-term recurring cost, with recurring subscription items, taxes and repeating or forever coupons. Requires `subscription` or `subscription_details.items`. Prorations, cancellations, trials and pauses are unsupported in this mode. |

The schedule and subscription parameter groups cannot be combined as described in their parameter rows. Within the subscription path, use `subscription_details.items` without an existing subscription to model creation. With neither field, the reference describes looking up the next upcoming invoice among the customer's subscriptions (raw lines 156–177).

- [[source-stripe-subscriptions-schedules#July 2025 Basil schedule phase duration]] — 2025-07-30.basil reference. Time-based phase duration and iterations deprecation across Schedule and Invoice Preview inputs.

- [[source-stripe-subscriptions-schedules#August 2025 preview schedule iterations removal]] — The separate August preview removes iterations on Schedule Create, Update and Invoice Create Preview.

- [[source-stripe-subscriptions-schedules#September 2025 Clover schedule iterations removal]] — The Clover release removes iterations on Schedule Create, Update and Invoice Create Preview.

- [[source-stripe-subscriptions-cancel#July 2025 Basil flexible billing cancellation enums]] — 2025-07-30.basil reference. Dated cancellation enum rollout and scope for flexible billing.

- [[source-stripe-subscriptions-schedules#August 2025 Basil schedule invoice item metadata and period]] — 2025-08-27.basil reference. Phase invoice-item metadata and service period inputs.

- [[source-stripe-subscriptions-trial-offers#March 2026 preview subscription item trial offers]] — 2026-03-25.preview reference. Dated trial offer fields across named subscription, invoice and schedule operations.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-subscription-metadata-support-to-invoice-preview-2026-11-07]] — 2026-07-29.dahlia reference. Dated invoice preview input for Subscription metadata.

- [[source-stripe-subscriptions-billing-cycle#September 2026 Endive polymorphic subscription billing cycle anchor]] — 2026-09-30.endive reference. Dated subscription Update and Invoice Preview billing cycle anchor inputs.

### March 2025 Basil migration from Upcoming Invoice

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and removes `GET /v1/invoices/upcoming` and `GET /v1/invoices/upcoming/lines`. Its migration target is Create Preview Invoice. The note describes equivalent functionality and parameters while putting an explicit limit on the migration: it says Create Preview cannot preview the next invoice across all of one customer’s subscriptions. It requires `customer` with one of `subscription`, `subscription_details.items`, `schedule`, `schedule_details.phases` or `invoice_items`. The SDK tables separately list the old methods removed (changelog raw lines 9–28, 30–70 and 74–81).

> [!warning] Version-specific documentation
> The November 7, 2026 Create Preview reference above separately illustrates a `2026-10-28.endive` request sending only `customer`, and its `subscription` parameter row describes a lookup among the customer’s subscriptions when neither `subscription` nor `subscription_details.items` is supplied (Create Preview raw lines 24–38, 173–177). The two captures leave the timing of any behavior change and the exact later runtime selection contract unresolved.

## Tax identity and proration

With automatic tax enabled, the `customer` and `customer_details` entries list `customer`, `customer_details`, `subscription` or `schedule` as qualifying inputs. The `customer_account` entry also includes `customer_account`. The difference leaves the complete validation rule unresolved in this capture (raw lines 129–142).

Use `parent.subscription_item_details.proration=true` to identify previewed prorations. The preview page names `subscription_details.proration_date` in its guidance about reproducing the result during the actual update. Use the separately scoped [[source-stripe-subscriptions-prorations#Preview a proration|Subscription Prorations guide]] for the actual update field and timestamp matching. The Preview page does not define the Update Subscription request schema (raw lines 9–11).

- [[source-stripe-subscriptions-pause#November 2026 Subscription Resume API]] — Subscription Resume documents matching `proration_date` to the preview calculation time.

## November 2026 invoice preview guide

The November 7, 2026 Invoicing guide describes `POST /v1/invoices/create_preview` as a way to calculate totals, lines, taxes and discounts before creating an Invoice. It says the preview ID can be retrieved through `GET /v1/invoices/{id}` for the following 72 hours, and shows the paginated `/v1/invoices/{id}/lines` collection for invoices with more than 10 lines. The window applies to retrieving the preview representation. A preview remains non-persistent and cannot be paid. The ordinary Invoice retrieval route is covered in [[source-stripe-api-invoices-retrieve#Overview]]. [Guide raw lines 5–11](../../raw/stripe-invoicing-preview-2026-11-07.md#L5-L11) [Guide raw lines 265–270](../../raw/stripe-invoicing-preview-2026-11-07.md#L265-L270) [Guide raw lines 333–340](../../raw/stripe-invoicing-preview-2026-11-07.md#L333-L340)

The one-time example sends two Price IDs and `promo_WINTERSALE`. While the guide says the promotion is applied, its non-live response shows line amounts of 9900 and 29900, a total of 39800, and empty discount arrays at both line and invoice level. The fixture leaves the promotion's application unresolved. [Guide raw lines 18–39](../../raw/stripe-invoicing-preview-2026-11-07.md#L18-L39) [Guide raw lines 73–102](../../raw/stripe-invoicing-preview-2026-11-07.md#L73-L102) [Guide raw lines 145–156](../../raw/stripe-invoicing-preview-2026-11-07.md#L145-L156) [Guide raw lines 199–208](../../raw/stripe-invoicing-preview-2026-11-07.md#L199-L208) [Guide raw lines 250–259](../../raw/stripe-invoicing-preview-2026-11-07.md#L250-L259)

To estimate Stripe Tax, set `automatic_tax.enabled` to true and pass the address in `customer_details.address`. When the address is unavailable, the guide allows `customer_details.tax.ip_address` for an initial estimate and cautions that IP geolocation can be imprecise. [Guide raw lines 272–292](../../raw/stripe-invoicing-preview-2026-11-07.md#L272-L292)

Use `subscription_details.items` to preview a first invoice with a recurring Price. The guide points to a subscription or schedule ID for changes to an existing subscription. Its `preview_mode=recurring` example includes recurring and one-time inputs and a one-time promotion. The guide describes the result as the USD 49 monthly support plan alone. For this mode the guide also mentions `subscription` or `subscription_schedule`, while the API reference above documents `subscription` or `subscription_details.items` for `recurring`. The guide gives no recurring-mode schedule request to resolve the difference. [Guide raw lines 294–331](../../raw/stripe-invoicing-preview-2026-11-07.md#L294-L331)

## Related

- [[stripe-subscriptions-invoices#Preview upcoming invoice]] — subscription preview context.
- [[source-stripe-api-invoices-create]] — create a persistent draft Invoice.
- [[source-stripe-api-invoices]] — Invoice endpoints and events.

## Raw Sources

- [[raw/stripe-api-invoices-create-preview-2026-12-29|December 29, 2026 · Create a preview invoice]]

- [[raw/stripe-invoicing-preview-2026-11-07|Preview an invoice guide, captured 2026-11-07]]
- [[raw/stripe-changelog-basil-2025-03-31-invoice-preview-api-deprecations-2026-11-07|March 31, 2025 Basil Upcoming Invoice migration changelog]]
- [[raw/stripe-api-invoices-create-preview-2026-11-07|Create a preview invoice, captured 2026-11-07]]
