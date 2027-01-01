---
title: "Stripe — Account and customer tax IDs with Invoicing"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/invoicing/tax-ids"
raw_files:
  - "stripe-tax-invoicing-tax-ids-2026-12-29.md"
  - "stripe-tax-invoicing-tax-ids-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Account and customer tax IDs with Invoicing

Choose which account tax IDs appear on invoices before finalization and manage customer tax IDs for invoice and credit note PDFs. The December 29, 2026 guide marks Uzbekistan TIN (`uz_tin`) as affecting Stripe Tax calculations under applicable laws.

- Store up to 100 IDs per account and five per customer. Saved account ID countries and values are immutable. API updates to either kind require deleting the old ID and creating a replacement. Explicit `account_tax_ids` take priority over automatic display, then defaults. Automatic display requires `automatic_tax[enabled]=true` on the invoice and is unavailable in the Dashboard Invoice Editor. At finalization, Stripe uses head-office IDs if none match the taxable location. Finalization locks the invoice’s account IDs. (L17–26, L43, L71–81, L155, L404)
- Stripe displays customer IDs regardless of validity. Only AU ABN, EU VAT and GB VAT receive asynchronous government checks. For a Customer, inspect `data.object.verification.status` in the `customer.tax_id.updated` snapshot event. For a customer-configured Account, the guide links to the preview reference for the `v1.customer.tax_id.updated` thin event. Retrieve the Tax ID identified by `related_object` and inspect `verification.status`. Check government results against the customer’s name and address, handle `unverified` according to your compliance requirements and manually verify `unavailable` IDs. (L338–353, L377–389)

On November 7, 2026, the calculation impact column marked `uz_tin` No and `uz_vat` Yes (L334–335, L342). On December 29, 2026, both were marked Yes under the same applicable-law footnote (L326–327, L334). For account ID management, the November Tax tab and **Set as default** instructions (L34, L63) became **General** → **Invoice tax information** → **Add to defaults**, followed by **Save** and a **Default** badge in December (L34–37, L63–67). The display priority, automatic tax prerequisite and finalization lock remained unchanged (November L22, L75–85, December L22, L71–81).

Evidence — [[raw/stripe-tax-invoicing-tax-ids-2026-12-29|Account and customer tax IDs with Invoicing, December 29]] · Account ID settings and display L30–37, L61–99. Uzbekistan calculation impact and footnote L326–334. Customer validation and verification events L338–389. Accounts v2 and Customers v1 customer ID examples L406–437.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Invoicing guide covered account and customer tax ID storage, invoice and credit note PDF display, customer verification events and the distinction between government validation and Stripe Tax treatment.

## Key takeaways and detail locators

- Both kinds of tax ID appeared in invoice and credit note PDF headers. The guide allowed up to 100 IDs per account and five per customer. Saved account IDs had immutable countries and values. Updating either kind through the API required deleting the old ID and creating a replacement. (L11–28, L41–43, L161–169, L410–412)
- Explicit `account_tax_ids` took priority over automatic location-based display, with default IDs as the fallback. Automatic display required `automatic_tax[enabled]=true` on the invoice and was unavailable in the Dashboard Invoice Editor. At finalization, Stripe selected IDs for the taxable location or used head-office IDs if none matched. Account IDs on a finalized invoice could no longer be added, changed or removed. (L22, L73–104)
- The Accounts v2 and Customers v1 examples showed how to select account IDs for invoices and subscriptions. For customer VAT ID creation through `/v1/tax_ids`, both examples used `owner[type]=customer`, with `owner[customer_account]` for Accounts v2 and `owner[customer]` for Customers v1. (L109–159, L414–438)
- The dated invoice display matrix listed country codes, ID types, examples and tax calculation impact. Its footnote qualified the entries marked Yes according to applicable laws. Checkout could collect only a subset of the displayed types. (L175–342)
- Stripe checked all formats and asynchronously checked Australian ABNs against the ABR, EU VAT numbers against VIES and GB VAT numbers against HMRC. Other types received format checks only. Stripe attempted retries during VIES and HMRC downtime. A confirmed valid or invalid ID received no further automatic validation. (L346–381)
- Invoice display did not depend on validity. Merchants remained responsible for customer information accuracy and for comparing government results with the customer's name and address in the Dashboard. ABN validation also did not establish a match for GST registration status. (L348, L365–375, L397)
- For a Customer, the `customer.tax_id.updated` snapshot event carried `data.object.verification.status`. For a customer-configured Account, the guide linked to the [preview thin event reference](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=preview#v2_event_types-v1.customer.tax_id.updated) for `v1.customer.tax_id.updated`. The merchant had to retrieve the Tax ID identified by `related_object` and inspect `verification.status`. (L385–388)
- The documented statuses were `pending`, `verified`, `unverified` and `unavailable`. Merchants determined how to handle `unverified` under their compliance requirements and had to verify IDs manually when validation was `unavailable`. For IDs with the required number format, Stripe Tax applied reverse charge or a zero rate according to applicable laws regardless of the government verification result. (L390–394)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-invoicing-tax-ids-2026-12-29|December 29, 2026 · Account and customer tax IDs with Invoicing]]

- [[raw/stripe-tax-invoicing-tax-ids-2026-11-07|tax/invoicing/tax-ids · 2026-11-07]]
