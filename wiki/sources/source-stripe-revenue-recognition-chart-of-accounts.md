---
title: "Stripe — Revenue Recognition chart of accounts mapping"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/chart-of-accounts"
raw_files:
  - "stripe-revenue-recognition-chart-of-accounts-2026-12-29.md"
  - "stripe-revenue-recognition-chart-of-accounts-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · Map to your chart of accounts

Stripe Revenue Recognition maps transactions from default Stripe accounts to general ledger accounts for downloaded CSV reports and revenue audits. The December 29, 2026 guide distinguishes invoice balance credits, customer cash balances and billing credit grants when choosing accounts.

- Select a default Stripe account, a GL account and a time period. Adding a GL account requires at least a name or number. Each rule can use one condition attribute. Without a condition, it covers all transactions involving that Stripe account within the period. Do not import personally identifiable information or protected health information through invoice metadata. (L13–18, L71–85, L131)
- Invoice line items qualify by invoice finalization time and charges by the corresponding balance transaction’s creation time. Overlap with closed periods produces corrections in the current open period. Reopening the affected periods can avoid those corrections. The rule becomes active after processing. (L16–18, L73, L87)
- Use Customer balance for invoice credits that reduce accounts receivable. Customer balance adjustments covers manual invoice balance adjustments and exclusions associated with post-paid credit notes on that balance. Bank transfer underpayments involve customer cash balances. Billing credit grants are separate from both balances. (L38–41, L51, L59–61)

> [!warning] Contradiction
> The example uses GL account numbers `10001`, `10002` and `10003` in the rules but `1001`, `1002` and `1003` in the resulting journal. The guide does not explain the discrepancy. (L110–120)

On November 7, 2026, the Underpayments row associated transfers with the customer credit balance payment method, and the Customer balance row broadly described accrued credits (L44–47, L65). On December 29, 2026, the guide explicitly assigns bank transfer payments to the customer’s cash balance, identifies customer credit balance as invoice balance credits and distinguishes both from billing credit grants. It also clarifies the invoice balance treatment of overpayments and customer balance adjustments (L38–41, L59). The mapping steps and one-attribute limit remain unchanged (November 7 L77–93, L137 and December 29 L71–87, L131).

Evidence — [[raw/stripe-revenue-recognition-chart-of-accounts-2026-12-29|Map to your chart of accounts, December 29]] · Stripe chart of accounts, L38–41, L51 and L59–61. Configure a mapping rule, L67–87, with the time tests at L16 and restrictions at L131.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to map default Stripe Revenue Recognition accounts to general ledger accounts for downloaded CSV reports and revenue audits. It covered account classifications, mapping conditions and the effect of changes on closed accounting periods.

## Key takeaways and detail locators

- A rule selected a default Stripe account, a general ledger account and a time period. Adding a general ledger account required at least a name or a number. Invoice line items qualified by invoice finalization time and charges by the creation time of the corresponding balance transaction. Overlap with closed periods produced corrections in the current open period. Reopening the affected past periods could avoid those corrections. (L13–21, L77–79)
- Without a condition, the rule mapped all transactions involving the selected Stripe account within the applicable period. A rule could use only one attribute for a default account. Options included product, shipping region, invoice metadata, price, credit note details, coupon and external payment method. Shipping regions required ISO-compliant country and state codes. The invoice metadata instructions warned against importing any personally identifiable information or protected health information. (L21, L80–91, L137)
- Rules became active after processing. The guide also described bulk CSV uploads and the Dashboard’s **View activity** option for checking who changed accounts or mappings and when. (L22–24, L93, L129–135)
- The default account table classified revenue, gains and liabilities as credits and contra revenue, expenses, losses and assets as debits. The Discounts and Deferred discounts accounts required **Record discounts as contra revenue**. Deferred tax liability support was in private preview. (L26–71)
- Long-term deferred revenue was enabled by default. At month-end, Deferred revenue included amounts expected to be recognized within the next 12 accounting periods. Longer-term amounts moved into that account as they entered the 12-period window. Disabling the setting put all deferred revenue in Deferred revenue. (L63–64)
- In the January example, one annual subscription each for products A, B and C cost 1,200 USD, 2,400 USD and 3,600 USD respectively. The rules ran from January 2026 indefinitely. Mapping split the month-end Revenue entry of +600 USD into +100 USD, +200 USD and +300 USD respectively, leaving Deferred Revenue at +6,600 USD. (L95–127)
- The example used GL account numbers `10001`, `10002` and `10003` in the rules but `1001`, `1002` and `1003` in the resulting journal. The guide did not explain the discrepancy. (L116–126)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-chart-of-accounts-2026-12-29|December 29, 2026 · Map to your chart of accounts]]

- [[raw/stripe-revenue-recognition-chart-of-accounts-2026-11-07|revenue-recognition/chart-of-accounts · 2026-11-07]]
