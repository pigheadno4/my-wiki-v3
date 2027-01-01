---
title: "Stripe — How Revenue Recognition works"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/methodology"
raw_files:
  - "stripe-revenue-recognition-methodology-2026-12-29.md"
  - "stripe-revenue-recognition-methodology-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · How Revenue Recognition works

Use the customer’s cash balance when reconciling bank transfer underpayments. Stripe Revenue Recognition records invoice credits separately under Customer balance and distinguishes both balances from billing credit grants.

- Customer balance adjustments covers manual invoice balance adjustments and exclusions associated with post-paid credit notes on that balance. Customer balance credits reduce Accounts receivable. (L51, L74)
- Stripe treats each invoice line as a separate performance obligation. At finalization, it defers recognizable revenue for amortization over the line’s service period or recognizes the full line amount immediately if no period is set. (L91–95)
- The guide labels deferred tax liability support as private preview. (L79)

On November 7, 2026, the Underpayments row associated bank transfers with customer credit balance, and the Customer balance row described customer credits broadly (L51, L53, L74). On December 29, 2026, Stripe explicitly assigned bank transfers to customer cash balance and identified customer credit balance as invoice balance, separate from billing credit grants (L51, L53, L74, L76–77). The deferred tax liability label changed from private beta to private preview (November 7, L79 and December 29, L79). These edits clarify account selection and terminology without establishing a change in processing or access.

Evidence — [[raw/stripe-revenue-recognition-methodology-2026-12-29|How Revenue Recognition works, December 29]] · Chart of accounts → Income statement accounts, L51–53, and Balance sheet accounts, L74–79. See Subscriptions and Invoicing, L91–95, for recognition timing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 methodology guide described how Stripe Revenue Recognition used a double-entry ledger to recognize and defer revenue for accrual accounting. It explained how invoice service periods, payment channels, accounting settings and subsequent billing events affected recognition timing and journal entries.

## Key takeaways and detail locators

- The default chart classified revenue as a credit, contra revenue and expenses as debits, assets as debits and liabilities as credits. Accounts receivable could include taxes excluded from recognizable revenue. Cash excluded Stripe fees and payouts. Unconfirmed payments such as ACH debits went to Pending cash until confirmation. (L33–81)
- Long-term deferred revenue was enabled by default. At month-end, Deferred revenue covered amounts expected to be recognized within the next 12 accounting periods. Longer-term amounts moved into that account as they entered the 12-period window. Disabling the setting put all deferred amounts in Deferred revenue. Unbilled deferred revenue and Contract asset applied only to revenue contracts. (L67–72)
- Discounts and Deferred discounts required the **Record discounts as contra revenue** setting. Deferred tax liability support was in private beta. (L49, L79–80)
- Each subscription item supplied its period to the corresponding invoice line each cycle. At finalization, Stripe deferred the recognizable amount and amortized it evenly over each line’s period. A line without a period was recognized in full at finalization. Data imports and rules could customize recognition. (L91–95)
- Checkout one-time payments included product, price and tax information. The guide specified immediate recognition by default for one-time payments created in the Dashboard or through the Charges and Payment Intents APIs, which lacked invoice-level service or fulfillment details. Importing data could add a service period or split a payment across schedules. A fulfillment schedule required importing the data first. (L99–107)
- Refunds and disputes offset previously recognized amounts through contra revenue and adjusted the deferred balance for the remainder. With **Recover as gains** enabled, the table showed a Cash debit and Recoverables credit for cases including a won dispute, failed refund or payment of an uncollectible invoice. With it off, a failed refund credited Refunds instead. (L42–43, L55, L124–128, L169–175, L182–183)
- Merchants could mark an invoice paid outside Stripe in the Dashboard or through `paid_out_of_band` in the API. This debited External asset and credited Accounts receivable. A later refund reduced External asset and offset previously recognized revenue through External asset refunds. (L134–136, L184–185)
- Journal entries used the account’s settlement currencies. Stripe converted unsupported presentment currencies to the default settlement currency. Payments and paid invoices used the balance transaction’s exchange rate. Exchange-rate differences between billing and payment went to FxLoss. (L144–146)
- The guide’s journal table was incomplete and described positive amounts. Negative invoice lines reversed the corresponding activities. The Dashboard debits and credits report offered CSV export and reports by event type. (L152–199)
- In the 2025 downgrade example, the customer paid 90 USD on April 1 and switched to a 30 USD monthly plan on April 21. For the remaining service, the +10 USD new-plan line debited Unbilled accounts receivable and credited Revenue. The −30 USD old-plan line debited Revenue and credited Unbilled accounts receivable for 30 USD. (L205–217)
- On May 1, the example invoiced and settled both adjustments through Accounts receivable, with a 10 USD Cash debit and a 30 USD Cash credit. The new +30 USD May line was invoiced, paid and recognized through Deferred revenue that day. On May 4, the full refund debited Refunds and credited Cash for 10 USD, debited Cash and credited Refunds for 30 USD on the negative line, and debited Revenue and credited Cash for 30 USD on the May line. These dates and postings belonged to this example. (L211–227)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-methodology-2026-12-29|December 29, 2026 · How Revenue Recognition works]]

- [[raw/stripe-revenue-recognition-methodology-2026-11-07|revenue-recognition/methodology · 2026-11-07]]

## Related raw API references

- [[raw/stripe-revenue-recognition-2026-11-07|revenue-recognition · 2026-11-07]] — Stripe Revenue Recognition guides for accrual accounting, multiple currencies, rules, data management, reports, auditing, and Connect platforms and marketplaces with destination charges, direct charges, and separate charges and transfers.
