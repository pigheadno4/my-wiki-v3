---
title: "Stripe — Create a Revenue Recognition rule"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/rules/create-a-rule"
raw_files:
  - "stripe-revenue-recognition-rules-create-a-rule-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Dashboard guide described how to create Revenue Recognition rules that match transactions by conditions and effective period, allocate amounts across accounting treatments, and apply changes retroactively.

## Key takeaways and detail locators

- A rule required all targeting conditions and the effective period to match. Invoice line items used the invoice finalization time. Charges used the creation time of the corresponding balance transaction. The guide listed credit note line items as possible targets but did not specify their timing test. (L18–28)
- Updating the effective period applied the rule retroactively. Changes affecting closed periods appeared in the first open accounting period. The guide said reopening previous periods could avoid corrections. (L28)
- Each treatment specified a type and allocation percentage. The compatibility table listed tax for every target category. For credit notes, the only other supported treatment was booking refunds to customer balance adjustment. Amortization over an invoice line item's service period excluded other payments and credit notes. (L30–42)
- Products could be combined with invoices. Customers could not be used alone. The footnote named Invoices and Other payments without clearly specifying the permitted combinations. The examples paired Customers with Other payments alone, while the table also marked Customers as supported for credit note refund adjustments without explaining how to target them. (L42–46, L87–99, L119–127)
- In the April tax example, a 10 USD invoice line containing `AvaTax` was allocated entirely to tax, producing 10 USD each in AccountsReceivable and TaxLiability. In the passthrough example, a 100 USD invoice line without a service period finalized in April, producing 100 USD in AccountsReceivable, 90 USD in Revenue and 10 USD in PassthroughFees. (L52–85)
- The exclusion examples applied 100% exclusion to standalone payments from a test customer or to all standalone payments. The latter retained recurring payments and one-time invoice payments in the reports. (L87–111)
- In the ordered amortization example, the first rule covered other payments from `cus_AAA` or `cus_BBB` for one year. The second covered all other payments and yielded one month for the remaining customers. Both allocated 100% starting at payment time and ran from all past dates indefinitely. The guide illustrated this ordering without stating a general precedence rule. (L113–137)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-rules-create-a-rule-2026-11-07|revenue-recognition/rules/create-a-rule · 2026-11-07]]
