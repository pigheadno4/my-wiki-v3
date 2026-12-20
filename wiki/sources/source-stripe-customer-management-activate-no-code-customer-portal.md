---
title: "Activate the No-Code Stripe Customer Portal"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/customer-management/activate-no-code-customer-portal"
raw_files:
  - "stripe-customer-management-activate-no-code-customer-portal-2026-11-07.md"
tags: [stripe, customer-portal, billing, connect]
---

## November 2026 activating the no-code Customer Portal

The November 7 [[stripe|Stripe]] guide activates a hosted portal login link under **Ways to get started** in Dashboard Customer Portal configuration. Select the portal options and share the activated link directly or on your site. The customer enters their email, and Stripe emails a login link that opens the portal session. Branding settings and public business information are optional customization steps. [Setup and branding](../../raw/stripe-customer-management-activate-no-code-customer-portal-2026-11-07.md#L9-L37)

Set `contact_email` for Accounts v2 or `email` for Customers v1. If an email belongs to multiple customer records, the guide says Stripe selects the most recently created customer with both that email and an active subscription. The capture gives no fallback for duplicates without an active subscription. The customer cannot update their stored email through the link. If no login email arrives, check that the address matches an existing customer. [Identity and login behavior](../../raw/stripe-customer-management-activate-no-code-customer-portal-2026-11-07.md#L21-L30)

Optionally add a URL-encoded `prefilled_email` query parameter. It fills the editable login input, and an invalid value is silently dropped while the link remains usable. Editing the login input leaves the stored customer email unchanged. For Connect indirect charges with `on_behalf_of` set, the guide requires the API-based Customer Portal. [Connect and prefill scope](../../raw/stripe-customer-management-activate-no-code-customer-portal-2026-11-07.md#L39-L55)

- [[source-stripe-get-started-use-cases-invoices#November 2026 Stripe Dashboard invoicing use case]] — Dashboard invoice use case and US hosted payment scheduling scope.

- [[source-stripe-invoicing-no-code-guide#November 2026 no-code Stripe Invoicing]] — No-code invoice setup and separate collection, retries and reconciliation paths.

## Related Pages

- [[stripe-subscriptions#Customer Portal]]
- [[source-stripe-customer-management#November 2026 Customer Portal overview]]
- [[source-stripe-customer-management-integrate-customer-portal#November 2026 Customer Portal integration]]

## Raw Sources

- [[raw/stripe-customer-management-activate-no-code-customer-portal-2026-11-07|No-code Customer Portal activation guide]]
