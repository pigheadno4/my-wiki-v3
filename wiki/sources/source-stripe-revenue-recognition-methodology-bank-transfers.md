---
title: "Stripe — Revenue Recognition with bank transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/methodology/bank-transfers"
raw_files:
  - "stripe-revenue-recognition-methodology-bank-transfers-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Revenue Recognition accounted for customer cash balances funded by bank transfers, including invoice payments, reversals, withdrawals, balance transfers, overdrafts and foreign exchange differences.

## Key takeaways and detail locators

- Stripe held customer funds before applying them to payments. At the customer level, CustomerCashBalance was a debit asset and CustomerCashAdjustment was a credit liability representing unused funds. Revenue amortization ran by the second, although the examples used daily intervals (L9–21).
- Funding increased both accounts. Automatic or manual application to a PaymentIntent and customer-initiated funding reversals reduced both. Modifying or canceling a partially funded PaymentIntent returned funds to the customer’s available balance (L23–25, L42–44, L61–79).
- In the January 15 subscription example, the USD 31 invoice produced January revenue of +17 and deferred revenue of +14, followed by February revenue of +14 and deferred revenue of −14. The March payment table showed receivables of −31, cash of +31 and −31 in each customer account. The separate April 1 unapplication example reversed those payment entries without reversing recognized revenue (L29–40, L48–59, L83–97).
- Initiating a withdrawal reduced both accounts. Cancellation reversed it. The guide described possible cancellation if the business canceled the refund before the customer supplied bank details or Stripe could not collect them. The example showed −10 USD in both accounts on March 1 and +10 USD on April 1 (L99–133).
- If funds remained unused for more than 90 days **and** could not be refunded to the customer’s bank account, the guide said they transferred to the business’s Stripe balance. The business then became responsible for returning them and could record repayment with manual journal entries. The June 1 example showed Cash +10 USD and CustomerCashBalance −10 USD after failed refund attempts (L135–159).
- An overdraft adjustment drew from the business’s balance to cover a negative customer balance, typically after reversal of funding already applied to a payment. Both overdraft tables showed Cash −31 USD and CustomerCashBalance +31 USD in the adjustment month, April before funding and May after reversal (L161–204).
- When the cash and settlement currencies differed, the guide described regular FX checkpoints. Entries for the two accounts normally offset while funds remained unconverted. The EUR 100 funding example valued the deposit at USD 105 and showed offsetting +2/−2 USD entries. The guide attributed net FX exposure during transfers and overdraft adjustments to unequal account values (L206–235).

> [!warning] Contradiction
> The March 1 payment timeline applied USD 100, but the table applied USD 31 and left USD 69 in each customer account (L48–59). The unapplication example described February funding of USD 100 but posted +31 (L83–97). The balance transfer timeline described USD 110 funded and USD 100 applied, but the table posted +41 and −31. CustomerCashAdjustment showed no June movement yet reported a zero total despite entries summing to +10 USD (L141–157).
>
> Both overdraft timelines used USD 100 amounts where the tables used USD 31. After reversal, CustomerCashBalance also omitted the March reduction and reported a zero total despite entries summing to +31 USD (L169–204).
>
> The FX explanation said CustomerCashAdjustment reached zero, while the March transfer example showed CustomerCashBalance at zero and CustomerCashAdjustment at USD 106. The narrative called the March change a USD 3 gain, but the table recorded FxLoss +3 USD. The January 1 funding and March 15 transfer did not demonstrate more than 90 days of inactivity. The example also placed the first checkpoint in January while the table showed the −2 USD entries in February (L137, L235–251). These discrepancies remain unresolved.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-methodology-bank-transfers-2026-11-07|revenue-recognition/methodology/bank-transfers · 2026-11-07]]
