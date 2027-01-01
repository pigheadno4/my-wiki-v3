---
title: "November 2026 programmatic Stripe credit notes"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration/programmatic-credit-notes"
raw_files:
  - "stripe-invoicing-integration-programmatic-credit-notes-2026-11-07.md"
tags: [stripe, invoicing, credit-notes, api]
---

## Credit basis and invoice status

The November 7, 2026 guide describes credit notes for finalized `open`, `paid` and `uncollectible` invoices. Its worked flows cover open and paid invoices. Apply a fixed amount or a quantity times the price against an existing invoice line, or add a custom line with description, quantity and unit price. The guide recommends existing lines for reporting, and requires later credits for the same line to keep the original amount or quantity basis (raw lines 5–21).

For an open invoice, Stripe applies credits to the gross amount due after invoice discounts, taxes and customer credit balance. A credit taking the amount due to zero moves the invoice to `paid` without demonstrating collection. The open-invoice instructions say to credit by quantity where the existing line has both quantity and amount, and by amount otherwise. A custom line uses `unit_amount` or `unit_amount_decimal` and quantity. If taxes are supplied, choose `tax_rates` or `tax_amounts` (raw lines 23–60).

## Paid-invoice allocation and voiding

For a paid invoice, the guide says the amount due stays unchanged. A note can create a refund, link an existing refund, credit the customer credit balance for future invoices or record an adjustment outside Stripe. The combined example explicitly passes `refund_amount`, `credit_amount` and `out_of_band_amount`. It gives no evidence of automatically disbursing a remainder (raw lines 62–108).

Use `POST /v1/credit_notes/{id}/void` only for a note on an open invoice. Voiding reverses the adjustment and adds the note amount back to the invoice amount due (raw lines 111–118).

## Negative invoice line items

A credit against an existing negative `invoice_line_item` must be negative and greater than or equal to that line's original amount, while the note total must remain positive. The examples separately use an explicit `amount=-5000` or a positive `quantity=1` against an original line priced at `-5000`, alongside a positive line credit. These examples concern negative original lines. Negative amounts are unavailable on custom credit lines (raw lines 120–163).

## Related Pages

- [[stripe]] and [[stripe-index#Credit Notes|Credit Notes index]]
- [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note creation and refund allocation]]
- [[source-stripe-api-credit-notes-object#Allocation and type|Credit Note object allocation and type]]
- [[source-stripe-invoicing-dashboard-credit-notes#November 2026 Dashboard invoice credit notes|Separate Dashboard credit note workflow]]

## Raw Sources

- [[raw/stripe-invoicing-integration-programmatic-credit-notes-2026-11-07|November 2026 programmatic credit note guide]]
