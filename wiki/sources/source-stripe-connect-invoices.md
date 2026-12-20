---
title: "November 2026 Connect invoicing"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/invoices"
raw_files:
  - "stripe-connect-invoices-2026-11-07.md"
tags: [stripe, connect, invoicing]
---

## November 2026 Connect invoicing

This [[stripe|Stripe]] Connect capture describes direct and destination charge invoices, application fees, invoice presentation and settlement setup.

### Account context and application fees

For a direct charge invoice, create the invoice in the connected account context with a Customer defined on that account. The request shows the `Stripe-Account` header. The guide assigns Stripe fees, refunds and chargebacks to the connected account in its direct-invoicing description. For a destination charge invoice, use a Customer defined on the platform, the token path using the platform publishable key, and `transfer_data[destination]` for automatic transfer. The baseline automatic-transfer example identifies the platform as the business of record.

Both routes illustrate `application_fee_amount`. The destination-charge fee examples at lines 153–160 and 196–204 use a placeholder secret key and omit the `Stripe-Account` header. The separate November [[source-stripe-api-invoices-create#Pending items and Connect|Invoice Create reference]] says an OAuth key or `Stripe-Account` is required to take an application fee. The examples do not identify an OAuth key or document an accepted request. The captures leave that request-context difference unresolved.

- [[source-stripe-connect-subscriptions#November 2026 subscriptions with Connect]] — Connect direct and destination subscriptions, fee behavior and billing connected businesses.

### Issuer and tax IDs at finalization

At invoice finalization, Stripe fills the invoice's default tax IDs from its issuer unless `account_tax_ids` is already set. The guide shows setting the connected account as issuer and overriding tax IDs on invoices or subscriptions, and also describes schedules. A separate tax-ID example stores the ID on the platform using `owner[type]=account` and `owner[account]` for the connected account.

### Settlement merchant and payment methods

Set `on_behalf_of` through the API before finalization to make the connected account the settlement merchant. It applies that account's branding, contact information and tax ID to the invoice email, PDF, hosted invoice page and receipt. The relevant payment method capabilities must be enabled. The capture says invoices on behalf of a connected account exclude bank transfer methods such as ACH Credit Transfer and paper checks. It also says the sandbox sends no invoice email for this route and points to the Dashboard to verify invoice creation.

The guide handles invoice payment method defaults and custom configurations separately. Issuer and presentation, settlement merchant, transfer destination and the entity liable for tax are distinct decisions.

## Related Pages

- [[source-stripe-api-invoices-create#Pending items and Connect]]
- [[source-stripe-api-invoices-object#Finalization and customer snapshot]]
- [[source-stripe-connect-charges#Settlement and payment methods]]

## Raw Sources

- [[raw/stripe-connect-invoices-2026-11-07|Create invoices with Connect]]
