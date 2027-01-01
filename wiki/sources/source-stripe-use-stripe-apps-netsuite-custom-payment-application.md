---
title: "Stripe — Custom payment application with the Stripe Connector for NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/custom-payment-application"
raw_files:
  - "stripe-use-stripe-apps-netsuite-custom-payment-application-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how businesses using custom or prebuilt third-party Stripe integrations could control how the Stripe Connector for NetSuite recorded and reconciled payments through metadata, invoices generated from charges and optional NetSuite add-ons. (L7–L15)

## Key takeaways and detail locators

- **Linking existing records.** Integrations could supply NetSuite internal IDs in Stripe metadata before or during sync, including when delaying sync. A charge could identify an invoice or customer. A refund could identify a credit memo through `netsuite_credit_memo_id` only if its charge was linked to a Stripe-created invoice. The metadata table listed the supported record pairs and limited discount item mappings on prices and invoice line items to negative line amounts. (L23–L29, L81–L115)
- **Overriding record creation.** Linking an existing record prevented the connector from creating that record. The price matching setting took precedence over `netsuite_service_sale_item_id` on a price. Stripe warned that accounts receivable overrides could introduce inaccuracies and that it could guarantee accuracy only for records its system created. (L69–L79)
- **Delaying sync.** The guide directed businesses to review accounting and technical implications with their implementation partner and have the partner enable **Denylist payments and refunds** in Stripe app settings. Setting `netsuite_block_integration` to `true` temporarily blocked sync. Replacing `true` with `nil` released the record. After two days, the connector attempted to create the payout’s bank deposit. That attempt did not release the record. Deposit automation failed and the record remained unsynced until the block was removed. (L35–L45)
- **Requiring permission to sync.** After the implementation partner enabled **Allowlist payments**, `netsuite_allow_integration` set to `true` granted a record permission to sync. The guide advised against allowlisting for Stripe Billing users because automatically generated invoices could be missed. It suggested denylisting payments unrelated to Billing instead. It also advised against allowlisting unless a custom system accounted for every payment in the Stripe account. Any unsynced payment caused deposit automation to fail until it synced. (L55–L67)
- **Creating invoices from charges.** For Stripe payments without an associated invoice, businesses could ask their implementation partner to enable **Create invoices for payments**. The connector created a NetSuite invoice per charge, applied a customer payment, reconciled it to a bank deposit and recorded fees. It represented refunds and disputes with a credit memo and refund. This workflow did not support discounts, multiple line items or other complex integrations. A Stripe invoice could sync multiple line items. (L119–L134, L140–L147)
- **Choosing the invoice item.** The entire charge went to one item. Businesses could configure corresponding fields on the Stripe `Charge` and NetSuite item to match charge metadata or a standard field without regard to case. The Stripe Generic Line Item was both the default and the fallback when no match was found. Charge metadata could not split revenue across items. (L132–L147)
- **NetSuite add-ons.** These optional bundles ran exclusively in NetSuite and could be customized with an official implementation partner. Autopay billed a customer’s saved payment method for open NetSuite invoices. NetSuite Initiated Refunds let users trigger Stripe refunds from NetSuite. The guide mentioned automatic NetSuite record linking or creation in multiple refund scenarios without specifying those scenarios. (L149–L163)
- **Payment Linker.** For third-party integrations, this add-on could sync Stripe payments as customer deposits applied to NetSuite sales orders or as payments applied to NetSuite invoices. The guide covered total upfront capture and authorization followed by capture. (L165–L167)

> [!warning] Contradiction
> The November 7, 2026 custom payment application guide (L77) and [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite|prices and coupons guide]] (L48, L54) say price matching overrides `netsuite_service_sale_item_id` on a price. The latter also rules out metadata for one-time prices. The [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation|Invoice Automation setup guide]] (L180–L185) describes metadata links for both recurring and one-time prices and gives them priority over dynamic linking. The captures leave precedence and one-time metadata support unresolved where these workflows overlap.

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-custom-payment-application-2026-11-07|use-stripe-apps/netsuite/custom-payment-application · 2026-11-07]]
