---
title: "November 2026 programmatic Stripe credit notes"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration/programmatic-credit-notes"
raw_files:
  - "stripe-invoicing-integration-programmatic-credit-notes-2026-12-29.md"
  - "stripe-invoicing-integration-programmatic-credit-notes-2026-11-07.md"
tags: [stripe, invoicing, credit-notes, api]
---

## December 29, 2026 · Generate credit notes programmatically

Use Stripe’s Invoicing API to issue credit notes against finalized `open`, `paid` or `uncollectible` invoices. An open invoice becomes `paid` if the credit reduces its amount due to zero, while a paid invoice’s amount due stays unchanged.

- For paid invoices, create or link a refund, credit the customer’s invoice balance or record an external adjustment. The sum of `refund_amount`, `credit_amount` and `out_of_band_amount` must equal `post_payment_amount`.
- A credit note does not restore applied billing credit grants. Create a separate grant to restore them. For line-based credits on invoices with grants, preview `pretax_credit_amounts` and `total` before allocating a refund or invoice balance credit.

Keep the original amount or quantity basis for subsequent credits on the same line. Only notes on open invoices can be voided. Voiding adds the note amount back to the amount due. The cumulative amount credited to each negative invoice line must be negative and greater than or equal to that line’s original amount. The credit note total must remain positive. Custom lines cannot carry negative credits.

On November 7, 2026, the guide described an outside credit as the remainder of the invoice `amount` after refunds and balance credits, although its example explicitly supplied `out_of_band_amount` (lines 97–109). On December 29, 2026, it directs readers to record external credits with that parameter and requires the three allocations to sum to `post_payment_amount` (lines 101–113). December also distinguishes invoice balance from billing credit grants and adds grant restoration and preview guidance (November lines 23–37, December lines 23–41). The open and paid invoice outcomes and cumulative negative-line limits remain unchanged (November lines 39, 64–71 and 159–163, December lines 43, 68–75 and 163–167).

Evidence — [[raw/stripe-invoicing-integration-programmatic-credit-notes-2026-12-29|Generate credit notes programmatically, December 29]] · Lines 13–25 cover credit basis and grants, 27–64 open invoices, 66–113 paid allocations, 115–122 voiding and 124–167 negative lines, including cumulative limits at 163–167.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-invoicing-integration-programmatic-credit-notes-2026-12-29|December 29, 2026 · Generate credit notes programmatically]]

- [[raw/stripe-invoicing-integration-programmatic-credit-notes-2026-11-07|November 2026 programmatic credit note guide]]
