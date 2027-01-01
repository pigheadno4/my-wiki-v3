<!-- Source URL: https://developer.paypal.com/invoicing/choose-solution.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Choose between Invoicing solutions
description: Compare PayPal invoicing in the Dashboard and the Invoicing API to
  choose the right option for your business.
badges:
  - type: neutral
    text: REST APIs
---

# Choose between Invoicing solutions (/invoicing/choose-solution)



PayPal Invoicing supports two ways to create and manage invoices:

### [Quick Start using Invoicing API](/api/invoicing)

The Invoicing API lets you create, update, send, and manage invoices programmatically from your backend systems.

### [Quick Start using Dashboard](/invoicing/dashboard)

Create and send an invoice from your Dashboard using just the essential fields—no code required.

The key difference between these options is how invoices are created, sent, and tracked: either manually in the Dashboard, programmatically in your application, or a mix of both.

### PayPal Invoicing (Dashboard) [#paypal-invoicing-dashboard]

The PayPal Invoicing (Dashboard) lets you create, send, and manage invoices directly from your PayPal Business account without writing code.

Use this option if you prefer a no‑code solution and mainly work in the PayPal dashboard.

### Invoicing API [#invoicing-api]

The Invoicing REST API lets you create, update, send, and manage invoices programmatically from your backend systems.

Use this option if you need automation, higher invoice volume support, or tight integration with existing business systems.

All invoices, regardless of how they are created, are accessible in the PayPal dashboard for tracking and management. The primary difference between these options is how invoices are created and updated: manually in the dashboard or programmatically through your application.

## Comparison [#comparison]

| Category                     | PayPal Invoicing (Dashboard)                                                                                                                              | Invoicing REST API                                                                                                                                        |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Who should use it            | Businesses that want a no-code solution and manually create invoices from the PayPal dashboard. Ideal for low to moderate invoice volume                  | Businesses that need automated invoicing, higher invoice volumes, or integration with backend systems such as ERP, CRM, or SaaS platforms                 |
| How invoices are created     | Manually in the PayPal dashboard                                                                                                                          | Programmatically via REST API calls from your backend                                                                                                     |
| Technical requirements       | No development required                                                                                                                                   | Requires backend development and REST API integration. Uses OAuth 2.0 authentication                                                                      |
| Automation                   | Limited to dashboard-based workflows                                                                                                                      | Full automation of invoice creation, sending, reminders, and reconciliation                                                                               |
| Invoice lifecycle management | Manage invoices in the PayPal dashboard (status tracking, reminders, refunds, offline payments)                                                           | Manage invoices via API and webhooks. Invoices are also visible in the PayPal dashboard for operational support                                           |
| Payer experience             | PayPal-managed payment workflow with multiple payment methods such as PayPal, debit and credit cards, digital wallets, and eligible local payment methods | PayPal-managed payment workflow with multiple payment methods such as PayPal, debit and credit cards, digital wallets, and eligible local payment methods |
