---
title: "November 2026 Stripe invoicing in Australia"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/australia-invoicing"
raw_files:
  - "stripe-invoicing-australia-invoicing-2026-11-07.md"
tags: [stripe, invoicing, australia, gst]
---

## November 2026 Stripe invoicing in Australia

The guide captured November 7, 2026 identifies February 6, 2025 as its last update. Stripe presents general guidance for preparing Australian tax invoices and warns that it does not automatically populate every field (raw lines 5–26).

### Required and recommended invoice fields

- For tax invoices to Australian businesses, the guide shows adding **Tax Invoice** as a custom subtitle beneath the default **Invoice** title. The seller name comes from the business profile. Add the seller's Australian Business Number in [Invoice settings](https://dashboard.stripe.com/settings/billing/invoice) so it appears by default. Stripe says it populates issue date, item description and invoice total by default (raw lines 28–39).
- At AUD 1,000 or more, the table calls for the exact GST amount if applicable, GST per line item and the customer's identity. Below AUD 1,000, the table permits saying “Total price includes GST” when GST is exactly one-eleventh of the total price. It points to [Stripe Tax](https://docs.stripe.com/tax/invoicing.md) or a manual item tax rate to set the GST and to the Customer view or [Create Customer Tax ID](https://docs.stripe.com/api/tax_ids/customer_create.md) for customer information (raw lines 35–42).
- The guide recommends the pre-GST total, invoice number, due date and company address. The address can come from the public Support address or the business address in account settings. Enable item supply dates in **Item options** where they differ from the invoice send date. Additional custom fields can carry a PO number or indicate GST inclusion (raw lines 41–50).

### Payment methods and payment plans

The guide points to [BECS Direct Debit](https://docs.stripe.com/payments/au-becs-debit.md), [PayTo](https://docs.stripe.com/payments/payto.md) and the [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md). [Invoice payment plans](https://docs.stripe.com/invoicing/payment-plans.md) support multiple due dates and deposits. Stripe states that the feature itself provides no credit and carries no additional feature fee. The guide separately flags possible Australian regulation of credit, lending or buy-now-pay-later offered by the business (raw lines 52–64).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-billing-customer-tax-ids#Key takeaways|Customer tax IDs and ABN verification]]
- [[source-stripe-get-started-account-branding#November 2026 Stripe account branding|Separate invoice branding settings]]
- [Account tax IDs](https://docs.stripe.com/invoicing/taxes/account-tax-ids.md) and [tax rates and IDs](https://docs.stripe.com/invoicing/taxes/tax-rates.md)

## Raw Sources

- [[raw/stripe-invoicing-australia-invoicing-2026-11-07|Australia invoice setup, updated February 2025 and captured November 2026]]
