---
title: "Stripe — Revenue Recognition contra examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/contra"
raw_files:
  - "stripe-revenue-recognition-examples-contra-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide illustrated how Revenue Recognition accounted for customer balances, refunds, voids, uncollectible invoices, disputes, other losses and subscription cancellations. The examples used whole-day recognition by default unless otherwise stated. The guide also described configurable recognition by the second or month. These illustrative accounting entries did not establish live transaction outcomes.

## Key takeaways and detail locators

- **Customer balances.** For a 31 USD monthly subscription covering January 15–February 14, 2026, applying a −11 USD credit left 20 USD payable on February 9. Revenue was +17 USD in January and +14 USD in February. In the separate −31 USD invoice example, the line debited DeferredRevenue and credited AccountsReceivable. Crediting the customer balance then debited AccountsReceivable and credited CustomerBalance. Net revenue was −31 USD. (L9–47)
- **Refunds.** The January 1 three-month subscription cost 90 USD. By February 1, 31 USD had been recognized and 59 USD remained deferred. The full-refund table showed Cash −90 USD, Refunds +31 USD and DeferredRevenue −59 USD. A separate 9 USD partial refund reduced cash by 9 USD and allocated 10% of each balance to Refunds +3.10 USD and a 5.90 USD reduction in deferred revenue. (L49–95)

> [!warning] Contradiction
> The full-refund example described a 90 USD payment and a full refund, but said the customer received 31 USD. The same passage and table showed cash decreasing by 90 USD. The guide did not reconcile these amounts. (L55–71)

- **Voids and bad debt.** For an unpaid 90 USD three-month invoice finalized on January 1, voiding it or marking it uncollectible on February 1 cleared AccountsReceivable −90 USD and DeferredRevenue −59 USD. The offset to recognized revenue was Voids +31 USD or BadDebt +31 USD respectively. Subsequent payment in April produced Cash +90 USD, BadDebt −31 USD and Recoverables +59 USD. Subsequent voiding instead moved 31 USD from BadDebt to Void. (L97–164)
- **Uncollectible invoices with customer balances.** For the 31 USD January 15 invoice with −11 USD credit applied, the guide allocated 6 USD of the credit to recognized revenue and 5 USD to deferred revenue. The February 15 uncollectible example showed BadDebt +11 USD and Recoverables +5 USD. In the separate case where the customer owed another 10 USD, adding it to the invoice debited AccountsReceivable and credited CustomerBalance. The uncollected balance produced Recoverables −10 USD. (L166–210)

> [!warning] Contradiction
> The applied-credit example described recognition across 17 days in January and 14 days in February, with the invoice marked uncollectible on February 15. Its table showed only +17 USD of January revenue, no February revenue and a −14 USD February adjustment to deferred revenue. The guide did not reconcile the schedule with the table. (L174–189)

- **Dispute or refund after recovery.** When the 90 USD invoice marked uncollectible on February 1 was paid on April 1 and disputed on May 1, the May entries were Cash −90 USD, Disputes +31 USD and Recoverables −59 USD. A subsequent refund used Refunds in place of Disputes. (L212–242)
- **Winning a dispute.** In the separate paid January 1 subscription example, the February 1 dispute produced Cash −90 USD, Disputes +31 USD and DeferredRevenue −59 USD. Winning on April 1 produced Cash +90 USD and Recoverables +90 USD without changing recognized or deferred revenue. (L244–278)
- **Other loss.** A paid 100 USD ten-month subscription starting January 1 had 10 USD recognized in January. An 80 USD refund on February 1 followed by an 80 USD dispute on March 1 produced March entries of Cash −80 USD, DeferredRevenue −16 USD, Dispute +4 USD and OtherLoss +60 USD. (L280–297)
- **Cancellation timing.** For a paid 90 USD three-month subscription starting January 1, cancellation requested February 1 effective March 31 allowed service and amortization to continue through March without a refund or contra revenue. Immediate February 1 cancellation with a full 90 USD refund cleared 59 USD deferred and recorded Refunds +31 USD. With a 45 USD refund, Refunds increased by 15.50 USD, deferred revenue fell by 29.50 USD for the refund and the remaining 29.50 USD amortized over February and March. Without a refund, the example recognized the remaining 59 USD immediately because the performance obligation was considered fulfilled, with no contra revenue. (L299–391)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

> [!warning] Contradiction
> **Cancellation without a refund.** The November 7, 2026 [[source-stripe-revenue-recognition-methodology-subscriptions-and-invoicing|subscriptions and invoicing methodology]] says cancellation alone leaves a finalized invoice on its original revenue schedule. In the contra example, immediate cancellation without a refund causes immediate recognition of the remaining deferred revenue because the example treats the performance obligation as fulfilled. The guides do not establish when that assumption applies.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-contra-2026-11-07|revenue-recognition/examples/contra · 2026-11-07]]
