---
title: "Stripe Account Branding"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/branding"
raw_files:
  - "stripe-get-started-account-branding-2026-11-07.md"
tags: [stripe, dashboard, branding, checkout, connect]
---

## November 2026 Stripe account branding

Dashboard Branding settings apply account-wide to customer-facing surfaces. Use JPG or PNG icons and logos below 512kb and at least 128×128 pixels. The guide describes a square icon and a non-square logo for supported overrides.

| Setting | Emails | Checkout and Payment Links | Customer portal | Hosted invoice page | Invoice PDFs |
| --- | --- | --- | --- | --- | --- |
| Icon | Yes | Yes | Yes | Yes | Yes |
| Logo | No | Yes | Yes | No | Yes |
| Brand color | Yes | No | Yes | Yes | Yes |
| Accent color | Email background | Yes | Yes | Yes | No |

- [[source-stripe-invoicing-australia-invoicing#November 2026 Stripe invoicing in Australia]] — Australian tax invoice presentation and Dashboard setup scope.

### Branding in Connect

A platform can set connected-account branding through Accounts v2 `configuration.merchant.branding` or Accounts v1 `settings.branding`. Platforms and non-Connect users use the Dashboard for their own branding.

Most direct-charge interfaces use connected-account branding. Indirect-charge interfaces use platform branding without `on_behalf_of`, unless explicitly overridden. With `on_behalf_of`, most use connected-account branding, also subject to overrides such as Checkout Session settings. Connect communications sent to connected accounts, such as onboarding and risk emails, use the platform’s branding. Set `on_behalf_of` on the CustomerPortalSession itself for that portal scope. It shows only subscriptions and invoices with a matching value.

### Checkout policies and contact details

Enter contact information and legal policy links in Public Detail Settings. Then enable **Contact information** and **Legal policies** in Checkout Settings to show those details. A merchant can select **Display agreement to legal terms** to display the agreement for implicit consent when the customer completes checkout.

Checkout can display return and refund policies together, including accepted actions, time limits, fees, return methods, policy links and an optional message. The guide says Checkout highlights free returns, refunds or exchanges. Hosted Checkout, Payment Links and portal custom domains are separate from the domain used to send invoices, receipts and failed payment emails.

- [[source-stripe-get-started-checklist-website#November 2026 Stripe business website checklist]] — Business website requirements, customer policies and contact information.

## Related Pages

- [[stripe]]
- [[source-stripe-checkout-appearance#Dated Dashboard and Session branding]]
- [[source-stripe-checkout-appearance#Connect, invoices and business name]]
- [[source-stripe-api-customer-portal-sessions-create#Session visibility and branding]]

## Raw Sources

- [[raw/stripe-get-started-account-branding-2026-11-07|November 2026 capture]]
