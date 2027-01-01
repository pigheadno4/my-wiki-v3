---
title: "November 2026 Dashboard invoice credit notes"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/dashboard/credit-notes"
raw_files:
  - "stripe-invoicing-dashboard-credit-notes-2026-12-29.md"
  - "stripe-invoicing-dashboard-credit-notes-2026-11-07.md"
tags: [stripe, invoicing, credit-notes, dashboard]
---

## December 29, 2026 · Issue credit notes

A Dashboard credit note reduces a finalized `open` or `paid` invoice without replacing it or recording a payment. An open invoice becomes `paid` if its balance reaches zero, but issuing the note doesn’t automatically refund the customer’s payment method.

- Wait until no payment is pending on an open invoice. All credit notes together can’t exceed the invoice total. For a paid invoice, allocate the full note among a Stripe refund, customer invoice balance credit and any refund recorded outside Stripe.
- Applied billing credit grants are separate from the customer’s invoice balance. For line-based credits, the grant-funded share reduces the note total. Preview the note before choosing a refund or invoice balance credit and create a separate grant to restore that share.

On November 7, 2026, the introduction omitted the card refund listed in the Dashboard steps, the warning named a pending `payment_intent`, and the example described refunding up to 50 USD and automatically carrying excess credit to the next invoice (lines 21–23, 55–59, 66). On December 29, 2026, the guide explicitly lists all three allocations, warns about any pending payment on the open invoice, distinguishes billing grants from invoice balance and explains that refunds require a choice (lines 19–27, 59–63, 70–74). The invoice cap and paid-invoice allocation equality remain unchanged (November line 23, December line 27).

Evidence — [[raw/stripe-invoicing-dashboard-credit-notes-2026-12-29|Issue credit notes, December 29]] · December 29, 2026, lines 7–15, 19–27, 35–37, 43–63 and 68–80. See lines 82–104 for voiding, negative credits and custom lines.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Dashboard invoice credit notes

The November 7, 2026 guide uses credit notes to reduce the amount on finalized open or paid invoices while keeping the original invoice. A credit note records no payment. An open invoice can nevertheless move to `paid` if the credit reduces the remaining balance to zero. The guide caps all credit notes for an invoice at its total, requires the paid-invoice refund, credit and out-of-band allocations to equal the credit note, and excludes issuance on an open invoice with a pending PaymentIntent (raw lines 5–23 and 35–59).

### Issue the note and allocate credit

Open **More actions** > **Issue a credit note**, select a reason and adjust a credited line by amount or quantity. The guide recommends tying credits to original invoice lines for reporting. If a line was discounted using one basis, later credit notes on that line must use the same basis. For a paid invoice, the Dashboard steps list a card refund, credit to customer balance and a refund outside Stripe (raw lines 25–59).

The guide's example applies USD 150 of credit balance against a USD 200 invoice. It describes refunding to the payment method up to USD 50 and adding any credit beyond that amount to the customer's credit balance for the next invoice. Percentage and fixed invoice discounts are apportioned across lines, so a line credit reflects that share. The guide illustrates making up the difference with a custom line where eligible (raw lines 64–72).

### Void and line-item restrictions

- Void only while the invoice is open. Voiding reverses the credit adjustment and increases the amount due by the credit note amount (raw lines 74–78).
- For an original negative invoice line, the credit must itself be negative, no less than the original line amount, and leave the credit note total positive. Negative amounts are limited to credits tied to original invoice lines (raw lines 80–90).
- Automatic tax excludes custom credit note lines. Where a custom line is supported, provide `unit_amount` or `unit_amount_decimal` and quantity, and supply `tax_rates` or `tax_amounts` if applicable. Those tax inputs are mutually exclusive (raw lines 92–96).

## Related Pages

- [[stripe]] and [[stripe-index#Credit Notes|Credit Notes index]]
- [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note API allocation and existing refunds]]
- [[source-stripe-api-credit-notes-object#Allocation and type|Credit Note object fields and types]]
- [Programmatic credit notes guide](https://docs.stripe.com/invoicing/integration/programmatic-credit-notes.md) and [Stripe data](https://docs.stripe.com/data.md)

## Raw Sources

- [[raw/stripe-invoicing-dashboard-credit-notes-2026-12-29|December 29, 2026 · Issue credit notes]]

- [[raw/stripe-invoicing-dashboard-credit-notes-2026-11-07|November 2026 Dashboard credit note guide]]
