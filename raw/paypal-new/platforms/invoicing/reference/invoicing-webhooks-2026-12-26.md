<!-- Source URL: https://developer.paypal.com/platforms/invoicing/reference/invoicing-webhooks.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Invoicing webhooks
---

# Invoicing webhooks (/platforms/invoicing/reference/invoicing-webhooks)



A webhook is an HTTP callback that receives notification messages for events. See [configure webhooks](/api/rest/webhooks/) for more details.

PayPal APIs use webhooks for event notification. Most invoice-related actions, including invoice payments, trigger invoicing webhook events:

| Event                         | Trigger                                                                | Related method                                |
| ----------------------------- | ---------------------------------------------------------------------- | --------------------------------------------- |
| `INVOICING.INVOICE.CANCELLED` | A merchant or customer cancels an invoice.                             | [Cancel invoice](/api/invoicing/v2)           |
| `INVOICING.INVOICE.CREATED`   | An invoice is created.                                                 | [Create draft invoice](/api/invoicing/v2)     |
| `INVOICING.INVOICE.PAID`      | An invoice is paid, partially paid, or payment is made and is pending. | [Mark invoice as paid](/api/invoicing/v2)     |
| `INVOICING.INVOICE.REFUNDED`  | An invoice is refunded or partially refunded.                          | [Mark invoice as refunded](/api/invoicing/v2) |
| `INVOICING.INVOICE.SCHEDULED` | An invoice is scheduled.                                               | [Schedule invoice](/api/invoicing/v2)         |
| `INVOICING.INVOICE.UPDATED`   | An invoice is updated.                                                 | [Update invoice](/api/invoicing/v2)           |
