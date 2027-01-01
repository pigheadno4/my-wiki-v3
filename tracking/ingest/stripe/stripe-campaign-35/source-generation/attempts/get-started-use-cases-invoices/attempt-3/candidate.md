---
title: "Stripe Dashboard Invoicing Use Case"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/use-cases/invoices"
raw_files:
  - "stripe-get-started-use-cases-invoices-2026-11-07.md"
tags: [stripe, invoicing, dashboard, customer-portal, saas]
---

## November 2026 Stripe Dashboard invoicing use case

The November 7 walkthrough uses a fictional B2B SaaS startup collecting enterprise invoice payments. It assumes hosted Checkout for subscriptions, while creating and sending invoices can be done in the Dashboard without a separate integration. Bank transfer motivates the walkthrough. Payment-method eligibility and settlement belong to the dedicated guides (raw lines 5–11).

### Sandbox invoices and customer portal

Create a test invoice in the Dashboard sandbox with a test customer and item. Choose **Request Payment** and a due term. Preview the PDF, email and payment page, and optionally adjust branding, add recipients or a Hosted Invoice Page link, or schedule the invoice send at review. The separate sent-test-invoice example adds a purchase order number as a custom field and selects the option to notify the customer of the update (raw lines 24–63 and 90–109).

The no-code Customer Portal uses a shareable login link. Stripe sends a session link to the address on file: `contact_email` for a customer-configured Accounts v2 Account, or `email` for a Customers v1 Customer. If records share an address, the guide says Stripe selects the most recently created one with that email and an active subscription. Customers cannot change their email through the login link (raw lines 65–88).

### Collection settings and US customer scheduling

The guide describes enabling payment methods, setting reminders for unpaid one-off invoices and enabling ACH Direct Debit retries for failures caused by insufficient funds. Checkout and Payment Element use dynamic payment methods by default. Stripe selects eligible methods based on factors such as product support and customer location (raw lines 111–136).

In the **US-only** customer scheduling path, enable **Allow customer to schedule a payment** next to **Default payment terms** in Dashboard Invoicing settings. The guide says the setting applies to all invoices, including outstanding invoices. Customers choose a future payment date from the Hosted Invoice Page. The invoice appears under **Scheduled**, and hovering over its badge shows scheduling and estimated delivery dates. This is the customer's payment scheduling workflow. Merchant scheduling of the invoice send occurs at invoice review (raw lines 57–63 and 138–145).

Use the Dashboard invoice list for status, filters, CSV export, details and document actions. The guide points to Accounts Receivable Aging for aged balances and ordinary account activation before live use (raw lines 147–169).

## Related Pages

- [[stripe]]
- [[source-stripe-api-invoices#Collection and customer credit]]
- [[source-stripe-customer-management-activate-no-code-customer-portal#November 2026 activating the no-code Customer Portal]]
- [[source-stripe-billing-revenue-recovery-smart-retries#Outcomes and local debit]]
- [[source-stripe-invoicing-hosted-invoice-page-scheduled-payments#November 2026 Hosted Invoice Page scheduled payments]]

## Raw Sources

- [[raw/stripe-get-started-use-cases-invoices-2026-11-07|November 2026 Dashboard invoicing use-case guide]]
