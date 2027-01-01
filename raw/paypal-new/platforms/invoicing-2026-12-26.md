<!-- Source URL: https://developer.paypal.com/platforms/invoicing.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Create and send multiparty invoices
description: Use the PayPal Invoicing API to create and send multiparty
  invoices, manage refunds, reminders, templates, or QR codes.
---

# Create and send multiparty invoices (/platforms/invoicing)



Integrate Invoicing API to your product UI to create invoices that resonate with your brand.

You can create, send, and manage invoices using the invoicing API. It also supports refund requests, QR payment options, and customer reminders.

## How it works [#how-it-works]

<img src="https://www.paypalobjects.com/ppdevdocs/v1/img/docs/invoicing/how-paypal-invoicing-works.svg" />

1. The merchant creates a draft invoice.
2. The merchant sends a draft invoice and PayPal emails the customer an invoice link. Optionally, merchants can share the invoice link in an email they send to their customers.
3. To view the invoice, the customer clicks the invoice link in the email.
4. The customer securely pays with a credit card, debit card, PayPal, or PayPal Credit.

## Eligibility [#eligibility]

Invoicing is available in [multiple countries](/api/codes/country-region).

## Choose an Invoicing solution [#choose-an-invoicing-solution]

> **Info:**
>
> ### Invoicing REST API [#invoicing-rest-api]
>
> [Customize Invoicing to fit into your product UI](/platforms/invoicing/integrate)
>
> If you have your product UI, you can customize the Invoicing API and integrate it into your product.

> **Info:**
>
> ### No-code invoicing dashboard [#no-code-invoicing-dashboard]
>
> [Manage Invoicing from your PayPal Business account dashboard](https://www.paypal.com/business/accept-payments/invoice)
>
> Recommended if you don't need to integrate Invoicing into your product UI.
