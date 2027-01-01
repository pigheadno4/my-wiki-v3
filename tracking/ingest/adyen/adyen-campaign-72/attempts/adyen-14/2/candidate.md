---
title: "Configure your invoice settings | Adyen Docs"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/account/invoice-settings"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/invoice-settings/2026-12-27.md"
  - "adyen/docs/account/invoice-settings/2026-09-15.md"
tags: [adyen, invoice-settings, company-account, merchant-account, customer-area]
---

## Overview

Adyen’s Customer Area guide covers invoices for payment processing, terminal orders and other services. Users need Merchant admin or Merchant financial to configure invoice settings. Updating the invoice-specific email address requires Merchant financial (2026-12-27, lines 19–31 and 72).

## Key takeaways

Select the merchant account in Customer Area, then open Reconciliation > Invoices > Settings. Merchant invoicing provides invoice-type toggles. You cannot disable these invoices if the merchant and company accounts have different legal entities (lines 33–49).

One currency applies across all invoice types. EUROPEAN decimal formatting uses a comma and is the default. AMERICAN uses a point. Attn optionally names the addressee. Some internal settings are visible but cannot be edited in Customer Area. Contact Support to change the merchant account’s alternative charged account, the company account’s charged merchant account or the invoice address (lines 29–31 and 51–63).

Enable general month-end email delivery to use the invoice-specific email address. Contact your Adyen representative to change how you pay invoice charges. The optional reference number applies only to payment processing and terminal services invoices (lines 59 and 65–73).

For multiple accounts, switch to the company account and select Batch edit under invoice settings. Choose an invoice type or General, confirm accounts and settings separately with Set, then select Apply changes (lines 75–103).

> [!info] Documentation changes
> The 2026-09-15 guide described account selection and conditional email delivery without specifying user roles (lines 21–37 and 52–60). The 2026-12-27 guide requires Merchant admin or Merchant financial for configuration and specifically Merchant financial to update the invoice email address. It explicitly limits all invoice types to one currency and identifies visible internal settings that users cannot edit in Customer Area (lines 21–31 and 71–72). The earlier General table already applied across invoice types (2026-09-15, lines 39–45).
> 
> The 2026-09-15 table offered Point and Comma without identifying a default and described an optional alphanumeric Order number without a purchase order example (lines 45–50 and 58–60). The 2026-12-27 table identifies EUROPEAN with a comma as the default and AMERICAN with a point as the alternative, adds optional Attn and lists an optional alphanumeric Reference number for the same two invoice types. It gives a terminal purchase order number as an example (lines 57–63 and 71–73). The labels alone do not establish a field migration or removal.
> 
> The legal-entity restriction, Support and Adyen contact routes, month-end email condition and company-account batch workflow remain materially unchanged (2026-09-15, lines 33–37, 47–50, 58–59 and 62–90, compared with 2026-12-27, lines 45–49, 59–62, 71–72 and 75–103). Neither capture establishes when the documented permissions took effect.

## Related

- [[adyen]] · [[adyen-account-structure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 snapshot of an Adyen page last modified 2021-12-29 explains Customer Area settings for **Adyen invoices** for payment processing, terminal orders, and other Adyen services. It covers a selected merchant account or batch editing from a company account. Invoice currency, delivery contact, charged merchant account, and invoice-payment-method labels here concern charges on Adyen invoices; the page does not define the seller or merchant of record, customer-payment funds flow, settlement, payout routing, or a completed financial outcome. See [[adyen]] and [[adyen-account-structure]].

### Key takeaways · 2026-09-15

- For one merchant account, switch to that merchant account and open **Reconciliation > Invoices > Settings**. The **Merchant invoicing** section is visible in a merchant account and provides invoice-type toggles; if the merchant account's legal entity differs from the company account's legal entity, the page says those invoices cannot be disabled. The guide does not state a Customer Area user role for making these changes.
- General settings apply across invoice types: invoice currency and decimal display, month-end email delivery, an optional alternative charged merchant account on a merchant account, a charged merchant account on a company account, and invoice address. The charged-account and address changes are directed to Adyen Support; changing an invoice setting is not evidence that a payout or shopper payment moved accounts.
- Invoice-type-specific settings cover the method used to pay invoice charges, an invoice email address conditional on general email delivery being enabled, and an optional order number for payment-processing and terminal-services invoices. The invoice-payment method change goes through the Adyen contact. The email field is an invoice-delivery contact, not a shopper payment or identity field.
- To edit more than one account, switch to the company account and use **Batch edit**. Select an invoice type, choose accounts, set general or type-specific values, then **Apply changes**. This bulk settings path does not establish a shared legal entity or combined balances among selected merchant accounts.

### Detail locators · 2026-09-15

- `## Configure settings for one account`: merchant-account selection and Customer Area navigation.
- `### Merchant invoicing`: invoice-type toggles and different-legal-entity disablement limit.
- `### General`: invoice currency/display/email, charged merchant account, and invoice address with Support qualifications.
- `### Invoice-specific settings`: invoice-payment method, conditional email delivery address, and optional order number.
- `## Configure settings for multiple accounts`: company-account Batch edit, account selection, setting selection, and final Apply changes action.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-account-structure]]

## Raw Sources

- [[raw/adyen/docs/account/invoice-settings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/invoice-settings/2026-09-15|Adyen invoice settings guide, 2026-09-15]]
