---
title: "Stripe — Collect customer tax IDs with Checkout"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout/tax-ids"
raw_files:
  - "stripe-tax-checkout-tax-ids-2026-12-29.md"
  - "stripe-tax-checkout-tax-ids-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Collect customer tax IDs with Checkout

Checkout collects one business tax ID and the legal business name in supported locations. The December 29, 2026 guide explains how to retrieve tax IDs for Accounts v2 and Customers v1 and marks Uzbekistan’s `uz_tin` as affecting Stripe Tax calculations.

- Enable `tax_id_collection[enabled]=true` on the server. Checkout uses shipping location first, then billing, and hides the form for customers with saved IDs. Optional `tax_id_collection[required]=if_supported` requires the information for payment in supported billing countries. The guide leaves differing shipping and billing countries unresolved. (L13–21, L37, L82)
- Read `customer_details.tax_ids` after checkout. For saved tax IDs, list with `owner.type=customer` and either `owner.customer_account` for Accounts v2 or `owner.customer` for Customers v1. Guest Sessions provide no verification result or tax ID update event. (L101–159, L178)

> [!warning] Contradiction
> The December guide places the existing v2 Account’s business name in `identity` during setup (L50) but names `display_name` and `registered_name` during retrieval (L130). It does not explain how these storage descriptions fit together.

On November 7, 2026, the guide grouped hosted and embedded pages together, showed only a Customer retrieval example and marked `uz_tin` as having no calculation impact (L9, L97, L101–128, L267–268). On December 29, 2026, it explicitly included embedded forms in automatic rendering, added an Account Session response example and tax ID retrieval instructions, and changed `uz_tin` to Yes. `uz_vat` remained Yes (L9, L97, L101–159, L298–299). Both captures used `customer_account` in the Session creation request and retained the same collection conditions and law-dependent tax treatment regardless of government verification (November L17, L37, L55, L82, L151, L274 and December L17, L37, L55, L82, L182, L305).

Evidence — [[raw/stripe-tax-checkout-tax-ids-2026-12-29|Collect customer tax IDs with Checkout, December 29]] · L13–46, L48–97, L99–159, L165–182, L298–305

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how hosted, embedded and elements-mode Checkout Sessions collected business tax IDs and legal business names, where Checkout saved them, and how verification results differed from Stripe Tax calculation decisions.

## Key takeaways and detail locators

- Merchants had to ensure that customers supplied business tax IDs only, even where personal IDs had similar formats. Enabling `tax_id_collection[enabled]=true` on the server allowed entry of one ID and a legal business name in supported locations. Hosted and embedded pages rendered the form automatically. Elements mode offered the Tax ID Element for client-side rendering. (L9–21, L95–97)
- Form eligibility used the shipping address when available and otherwise the billing address. The optional `tax_id_collection[required]=if_supported` setting required tax ID information for payment in supported billing countries. The guide did not explain how these rules interacted when shipping and billing locations differed. (L17, L80–93)
- For new customers, `customer_creation` could create a customer-configured Account or Customer and save the collected information there. Without creation, the ID remained available in the Session’s `customer_details.tax_ids`. Existing customers with any saved tax ID did not see the form. (L33–37)
- For existing customers, `customer_update.name=auto` updated the name from the Session. Setting `customer_update.address=auto` replaced saved addresses with the entered billing address. Setting `customer_update.shipping=auto` replaced saved shipping addresses and required `shipping_address_collection`. (L39–46)
- For Accounts v2, `customer_account` identified the Account. Checkout stored the business name in `identity` and associated a Tax ID resource with the Account. For Customers v1, `customer` identified the Customer. Checkout stored the ID in `customer.tax_ids` and the business name in `name` and `business_name`. Subscription invoices displayed the collected legal business name. (L48–78, L128)
- Checkout checked formatting during the Session. Stripe separately performed asynchronous government checks for Australian ABNs, EU VAT numbers and GB VAT numbers. `checkout.session.completed` could arrive before verification finished. Guest Sessions exposed the ID type and value without a verification result or tax ID update event. Merchants had to save the ID to a Customer or customer-configured Account to receive the result, or verify it independently. (L99–101, L136–147)
- When verification finished for a saved Customer ID, the `customer.tax_id.updated` snapshot event carried `data.object.verification.status`. For a customer-configured Account, the `v1.customer.tax_id.updated` thin event referenced the Tax ID through `related_object`. Retrieving that resource exposed `verification.status`. The documented statuses were `pending`, `verified`, `unverified` and `unavailable`. (L140–147)
- Merchants remained responsible for customer information validity, decided how to handle `unverified` under their compliance requirements and had to verify manually when validation was `unavailable`. (L136, L149)
- Stripe Tax applied reverse charge or a zero rate where applicable law allowed it based on the required number format, regardless of government verification. The country and type table distinguished IDs that affected calculation from those that did not. Its footnote qualified non-application of tax by the relevant laws. (L151–274)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-checkout-tax-ids-2026-12-29|December 29, 2026 · Collect customer tax IDs with Checkout]]

- [[raw/stripe-tax-checkout-tax-ids-2026-11-07|tax/checkout/tax-ids · 2026-11-07]]
