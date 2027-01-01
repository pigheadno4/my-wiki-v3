---
title: "Stripe — Send an Invoice for manual payment"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/send"
raw_files:
  - "stripe-api-invoices-send-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection, events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/send` for manually sending an invoice outside the normal schedule configured in subscription settings. It requires an Invoice ID and returns the Invoice. If the invoice is already paid, the email omits any reference to the payment (raw lines 5–9 and 20–26, 125–132).

- [[source-stripe-klarna#March 2025 Basil Klarna on the Hosted Invoice Page]] — 2025-03-31.basil reference. Klarna for hosted send-invoice collection and scoped Invoice and Subscription settings.

- [[source-stripe-invoicing-send-email#November 2026 invoicing emails and recipients]] — Invoice email controls, recipients, PDF attachments and delivery evidence scope.

## Test-mode event and email

The Send reference says a test-mode request emits `invoice.sent` without sending an email. The [[source-stripe-api-invoices#Invoice events|Invoice family event list]] describes the ordinary invoice-email trigger separately. Receiving the event does not establish that an email was sent or delivered (Send raw line 9).

The example sets up a Customer and Invoice, then calls Send on `2026-10-28.endive` without a separate Finalize or Pay step. The non-live response shows a zero-total `send_invoice` Invoice with `status=paid`. The capture does not show how the fixture became paid or establish that sending changes payment status, a general starting-state requirement, or live delivery (raw lines 11–52 and 87–121).

- [[raw/stripe-invoicing-integration-testing-2026-11-07]] — Dated invoice sandbox and lifecycle testing guide.

## Related

- [[source-stripe-billing-collection-method]] — collection modes and scheduled payment context.
- [[source-stripe-api-events-types#Trigger distinctions]] — public v1 snapshot event taxonomy.
- [[source-stripe-api-invoices-finalize]] and [[source-stripe-api-invoices-pay]] — separate finalization and payment operations.
- [[stripe-subscriptions-invoices]] — subscription invoice workflows.

- [[raw/stripe-invoicing-integration-quickstart-2026-11-07]] — Dated invoice API quickstart, with the item and send example at raw lines 63–94.

## Raw Sources

- [[raw/stripe-api-invoices-send-2026-11-07|Send an Invoice for manual payment, captured 2026-11-07]]
