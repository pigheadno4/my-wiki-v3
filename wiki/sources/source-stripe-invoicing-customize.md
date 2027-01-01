---
title: "November 2026 Stripe invoice customization"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/customize"
raw_files:
  - "stripe-invoicing-customize-2026-12-29.md"
  - "stripe-invoicing-customize-2026-11-07.md"
tags: [stripe, invoicing, branding, rendering]
---

## December 29, 2026 · Customize invoices

You can use a Dashboard invoice rendering template to reorder supported PDF sections and add plain-text blocks with static text or dynamic Common Expression Language (CEL) expressions. Changes to your public business name appear on drafts, but Stripe saves the name at finalization.

- Update the business name, support email or support address in Public business information. Stripe uses the business address if no support address is set. The finalization rule specifically covers the business name (lines 256–260).
- Finalization also locks the footer and custom fields, but you can still change the PDF page size to A4 or Letter (lines 109–113, 126–138 and 148–160).

On November 7, 2026, the guide listed templates and described line grouping and public support information (lines 9–17, 181–185 and 251–253). On December 29, 2026, it also links to combined proration line items, describes PDF section ordering and text blocks, and explains the support address fallback and business name at finalization (lines 9–18, 182–188 and 256–260). The Accounts v2 general availability statement adds Global Payouts alongside Connect. Other users remain in public preview and must specify a preview version (November lines 19–25, December lines 20–26). The revised A4 example placeholder and create-invoice link fragments leave the documented parameters and limits unchanged (November lines 127, 157–169 and 249, December lines 128, 158–170 and 254).

Evidence — [[raw/stripe-invoicing-customize-2026-12-29|Customize invoices, December 29]] · December 29, 2026, lines 20–26, 182–188 and 256–260

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe invoice customization

The November 7, 2026 guide describes customization through the API, invoice editor, subscription editor, [invoice templates](https://docs.stripe.com/invoicing/invoice-rendering-template.md) and account Invoice settings. Account branding uses JPG or PNG icons and logos under 512 KB and at least 128 × 128 pixels. The dated surface table applies the icon to all listed surfaces, but the logo to Checkout and Payment Links, Customer Portal and invoice PDFs only. Brand color excludes Checkout and Payment Links, and accent color excludes invoice PDFs (raw lines 5–47).

- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page]] — The dated Hosted Invoice Page guide lists logo among customization options. The customization table describes a different logo scope, and the captures leave rendering unresolved.

### Numbering and Connect

Customer-level numbering uses a unique customer prefix and per-customer sequence. Account-level numbering uses one account prefix and sequence, with full numbers unique across the account in either scheme. Stripe describes country-dependent defaults, with account-level sequencing typical for EU and UK requirements and customer-level as its default elsewhere. Scheme and prefix changes affect future invoices only (raw lines 49–58).

- A prefix uses 1–12 uppercase letters or digits and cannot reuse a current or retired customer prefix. An account-level override requires default API version `2020-03-02` or later. A next sequence must exceed the numbers already used and cannot exceed 1,000,000,000 (raw lines 60–76 and 86–94).
- For classic Customers, use `invoice_prefix` and `next_invoice_sequence`. For customer-configured Accounts, use `configuration.customer.billing.invoice.prefix` and `configuration.customer.billing.invoice.next_sequence`. Set the account-level next sequence in Invoice settings (raw lines 68 and 86–94).
- With Connect `on_behalf_of`, the connected merchant of record determines the sequence. Separate merchant sequences start at `0001` and can produce the same full number for the same customer across different connected accounts (raw lines 78–84).

### Memo, footer, custom fields and PDF layout

An invoice template can replace the default memo from account Invoice settings. Set a specific invoice memo with `description`. Footer defaults can also be set at account or template level, and the invoice footer is editable in draft. Up to four header custom field pairs can be configured via the editor, API or template. Customer-level custom fields are inherited on drafts and editable until finalization. The guide says the footer and custom fields freeze on finalization (raw lines 96–112 and 125–137).

For inclusive tax, the PDF can show line item prices excluding tax while the hosted page and email still show inclusive prices. Customer defaults outrank account defaults for that setting. The guide allows changing the PDF page size even on a finalized invoice. Set `rendering.pdf.page_size` to A4 or Letter. With `auto`, Japanese locales use A4 and other locales use Letter. Line groups can display subtotals without item details on PDFs, hosted invoices and emails (raw lines 114–123 and 147–183).

- [[source-stripe-invoicing-taxes]] — November 2026 Stripe guide — Taxes.

### Tax IDs, customer language and addresses

Default Tax IDs can be included on invoices, with per-invoice selection available. To edit an added ID or its type, replace the Tax ID. Ordered `preferred_locales` on Customers or `defaults.locales` on customer-configured Accounts localize invoice and receipt emails and PDFs, and credit note PDFs. The captured list covers the supported languages (raw lines 139–145 and 189–237).

For PDF billing address, Stripe uses `address` on the Customer or `identity.individual.address` on the customer-configured Account. Without a billing address, the PDF uses its customer's shipping address as billing. For PDF shipping, invoice `shipping_details` takes precedence over the buyer object's shipping address. Invoice settings also control payment terms and the email payment-page link. Public business information can supply the displayed support details (raw lines 185–187 and 239–253).

- [[source-stripe-invoicing-taxes-account-tax-ids]] — November 2026 Stripe guide — Account tax IDs.

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-api-invoices-object#Finalization and customer snapshot|Invoice finalization and customer snapshot]]
- [[source-stripe-api-invoice-rendering-template-object#Related|Invoice rendering template API]]
- [Dashboard invoicing](https://docs.stripe.com/invoicing/dashboard.md), [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md) and [customer emails](https://docs.stripe.com/invoicing/send-email.md)

## Raw Sources

- [[raw/stripe-invoicing-customize-2026-12-29|December 29, 2026 · Customize invoices]]

- [[raw/stripe-invoicing-customize-2026-11-07|November 2026 Stripe invoice customization guide]]
