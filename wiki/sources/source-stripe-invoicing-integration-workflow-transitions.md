---
title: "Stripe Invoice Workflow Transitions"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration/workflow-transitions"
raw_files:
  - "stripe-invoicing-integration-workflow-transitions-2026-12-29.md"
  - "stripe-invoicing-integration-workflow-transitions-2026-11-07.md"
tags: [stripe, invoicing, invoices, webhooks]
---

## December 29, 2026 · Status transitions and finalization

Finalization moves a draft Stripe invoice to `open` and makes it payable. For asynchronous payments, retrieve the invoice, expand `payments.data.payment.payment_intent` and check the PaymentIntent’s `status`.

- With automatic collection enabled, Stripe waits 1 hour after all listening webhooks acknowledge `invoice.created` successfully before attempting payment. Without a successful response within 72 hours, Stripe attempts to finalize and send the invoice. You can configure a longer grace period. Account endpoints include those of Connect applications and third-party services. Stripe retries failed webhook delivery with exponential backoff for up to 3 days in live mode or three times over a few hours in a sandbox, withholding charge attempts during retries until acknowledgment succeeds.
- Finalization locks most details, including amount and customer fields and usually `description`. Changes affecting the total could invalidate an invoice in some jurisdictions. Use credit notes for amount adjustments on `open` or `paid` invoices. To correct customer details, void the invoice, duplicate it and update the replacement only if the invoice is `open` or `uncollectible`, has no `open` or `paid` payments and has had no payment applied. A partially paid invoice can remain `open` but cannot be edited or voided. Use a credit note to reduce the remaining balance (December 29, 2026, Status transitions and finalization, lines 60–78, How invoicing works, lines 27 and 121, and Accept partial payments for invoices, lines 118–121 and 134).

On November 7, 2026, the guide directed readers to the invoice’s `payment_intent` and used `success`. On December 29, 2026, it directs readers to expand `payments.data.payment.payment_intent` and check the PaymentIntent’s `status` for `succeeded` or `requires_action` (both captures, line 96). The Dashboard label changed from **Email finalized invoices to customers** to **Send finalized invoices to customers**. Turning it off still suppresses sending on both automatic and manual finalization (both captures, lines 82–88).

Evidence — [[raw/stripe-invoicing-integration-workflow-transitions-2026-12-29|Status transitions and finalization, December 29]] · Transitions and endpoints, lines 18–29. Finalize draft invoices, lines 33–44. Post-finalization, lines 48–88. Asynchronous payments, lines 94–100.

Related December 29 guidance — [[source-stripe-invoicing-overview#December 29, 2026 · How invoicing works|How invoicing works]] · [[source-stripe-invoicing-partial-payments#December 29, 2026 · Accept partial payments for invoices|Accept partial payments for invoices]]

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-invoicing-integration-workflow-transitions-2026-12-29|December 29, 2026 · Status transitions and finalization]]

- [[raw/stripe-invoicing-integration-workflow-transitions-2026-11-07|November 2026 workflow transitions capture]]
