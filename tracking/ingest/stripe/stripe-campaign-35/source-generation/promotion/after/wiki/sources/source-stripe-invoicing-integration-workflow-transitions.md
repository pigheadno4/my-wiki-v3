---
title: "Stripe Invoice Workflow Transitions"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration/workflow-transitions"
raw_files:
  - "stripe-invoicing-integration-workflow-transitions-2026-11-07.md"
tags: [stripe, invoicing, invoices, webhooks]
---

The November 2026 [[stripe]] integration guide maps invoice operations to events and resulting states. It also describes when webhook responses affect automatic finalization and payment attempts, and what changes after finalization.

## Invoice actions, events and resulting states

| Starting state | Action | Event and resulting state |
| --- | --- | --- |
| `draft` | Delete | `invoice.deleted` → deleted |
| `draft` | Finalize | `invoice.finalized` → `open` |
| `open` | Pay | `invoice.paid` → `paid`, or `invoice.payment_failed` → `open` |
| `open` | Send | `invoice.sent` → `open` |
| `open` | Void | `invoice.voided` → `void` |
| `open` | Mark uncollectible | `invoice.marked_uncollectible` → `uncollectible` |
| `uncollectible` | Pay | `invoice.paid` → `paid`, or `invoice.payment_failed` → `uncollectible` |
| `uncollectible` | Void | `invoice.voided` → `void` |

The table describes the guide's workflow. The separately captured [[source-stripe-api-invoices-finalize#Return status|Finalize Invoice API]] says a successful return is `open`. Its non-live `2026-10-28.endive` sample shows status `paid` with zero totals. The prose and fixture differ, and the sample gives no general rule for when that happens.

## Automatic finalization and acknowledgment timing

When automatic collection is enabled, the guide says Stripe waits one hour after all listening webhooks successfully acknowledge `invoice.created` before attempting payment. The guide includes account endpoints and endpoints of connected platforms or other apps. If no successful response arrives within 72 hours, Stripe attempts to finalize and send the invoice. A longer grace period can apply. For failed webhook deliveries the guide describes exponential retries for up to three days in live mode and three retries over a few hours in a sandbox. The guide says Stripe emails about the endpoint failure and holds the charge attempt without a successful acknowledgment during the retry window.

The separately scoped [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery|Subscription Webhooks guide]] distinguishes account and connected-platform endpoints from organization endpoints. It says a successful response from an organization endpoint does not influence automatic finalization. It also distinguishes custom scheduled finalization and subscription flows that attempt payment synchronously, including initial invoices in applicable flows and some updates.

## After finalization

- Finalization makes the invoice payable, ensures an invoice number is present, generates a unique payment URL and provides a PDF download link. The guide describes creating an incomplete PaymentIntent in this workflow.
- Finalization makes fields such as `customer_address`, `customer_email`, `customer_name`, `customer_phone`, `customer_shipping`, `customer_tax_exempt` and `customer_tax_ids` immutable on the invoice. To correct a customer-related property after finalization, the guide describes voiding and duplicating the invoice and updating the customer information on the replacement. It describes credit notes for amount adjustments on `open` or `paid` invoices.
- For the guide's default `send_invoice` path, Stripe emails the invoice after finalization. Automatic charging, disabled automatic collection, or turning off **Email finalized invoices to customers** suppresses sending in the guide's scenarios. With that Dashboard option off, neither automatic nor manual finalization sends the invoice.
- The November guide's asynchronous payment discussion references top-level `Invoice.payment_intent` without pinning an API version and uses the wording `success` and `requires_action`. In its 3DS path, `requires_action` means the customer must authenticate and the guide describes an optional reminder with the hosted invoice link. For API version `2025-03-31.basil`, the [[source-stripe-api-invoices-object#March 2025 Basil multiple partial payments on invoices|Basil changelog]] documents removal of the top-level `Invoice.payment_intent` field. It routes invoice-to-payment lookup through `payments` and Invoice Payment, and Payment Element client secrets through expanded `confirmation_secret`.

## Related Pages

- [[stripe-index#api/invoices|Invoices API index]]
- [[source-stripe-api-invoices#Invoice events|Invoice events]]
- [[source-stripe-api-invoices-object#Finalization and customer snapshot|Invoice object finalization and customer snapshot]]
- [[source-stripe-api-invoices-finalize#Return status|Finalize Invoice API return status]]
- [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery|Subscription invoice finalization and delivery]]

## Raw Sources

- [[raw/stripe-invoicing-integration-workflow-transitions-2026-11-07|November 2026 workflow transitions capture]]
