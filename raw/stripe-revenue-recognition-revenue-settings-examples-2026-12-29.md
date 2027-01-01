<!-- Source URL: https://docs.stripe.com/revenue-recognition/revenue-settings/examples -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Revenue Recognition settings examples

Learn about revenue settings through examples.

## Amortization granularity  

This example uses the following assumptions:

- On June 15, 2026 at 12:00:00 pm UTC, a customer starts a 4-month subscription that costs 120 USD.
- The subscription generates an *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice).
- The invoice finalizes and the customer pays 120 USD.

In this example, the invoice and revenue periods are from June 15, 2026 12:00:00 pm UTC to October 13, 2026 12:00:00 pm UTC. The 120 USD is recognized across 15.5 days in June, 31 days in July, 31 days in August, 30 days in September and 12.5 days in October. We can use this example to demonstrate the differences between our supported amortization methods.

If you look at the summary after October ends, with amortization by second applied, you might see something like:

| Account | Jun | Jul | Aug | Sep | Oct |
| --- | --- | --- | --- | --- | --- |
| Revenue | +15.50 | +31.00 | +31.00 | +30.00 | +12.50 |
| Deferred revenue | +104.50 | -31.00 | -31.00 | -30.00 | -12.50 |

If you looked at the summary after October ends, amortization by day applied, you might see something like:

| Account | Jun | Jul | Aug | Sep | Oct |
| --- | --- | --- | --- | --- | --- |
| Revenue | +16.00 | +31.00 | +31.00 | +30.00 | +12.00 |
| Deferred revenue | +104.00 | -31.00 | -31.00 | -30.00 | -12.00 |

If you looked at the summary after October ends, amortization by month evenly applied, you might see something like:

| Account | Jun | Jul | Aug | Sep |
| --- | --- | --- | --- | --- |
| Revenue | +30.00 | +30.00 | +30.00 | +30.00 |
| Deferred revenue | +90.00 | -30.00 | -30.00 | -30.00 |

If you looked at the summary after October ends, amortization by month evenly, first and last month prorated applied, you might see something like:

| Account | Jun | Jul | Aug | Sep | Oct |
| --- | --- | --- | --- | --- | --- |
| Revenue | +15.50 | +30.66 | +30.66 | +30.68 | +12.50 |
| Deferred revenue | +104.50 | -30.66 | -30.66 | -30.68 | -12.50 |

## Record recovered revenue as gains

By default, Stripe Revenue Recognition recognizes recovered revenue as gains. Revenue recovered from events such as uncollectible invoices paid, disputes won, or refunds failed is booked to the Recoverables account (gains). This example uses the following assumptions:

- On January 1, 2026 at 00:00:00 pm UTC, a customer starts a 4-month subscription that costs 120 USD.
- The subscription generates an invoice.
- The invoice is marked as uncollectible on February 1.
- On March 1, the invoice is paid and a recovery occurs.

| Account | January | February | March |
| --- | --- | --- | --- |
| Accounts receivable | +120.00 | -120.00 |  |
| Revenue | +31.00 |  |  |
| Deferred revenue | +89.00 | -89.00 |  |
| Bad debt |  | +31.00 |  |
| Recoverables |  |  | +120.00 |
| Cash |  |  | +120.00 |

When you disable this setting, revenue recognition resumes from the original revenue recognition schedule. This applies to two scenarios: when recovery occurs before the service period ends, or when recovery occurs after the service period ends.

If you receive cash before the service period ends, then the original revenue recognition schedule resumes. Using the example above, cash is received in March, which is before the service period ends. Rather than booking a gain in March, Stripe Revenue Recognition reverses the bad debt, recognizes revenue immediately for February and March, and adds the remaining deferred revenue back for the remainder of the subscription life. Revenue continues to be recognized until the end of the original service period. The summary might look like this:

| Account | January | February | March | April |
| --- | --- | --- | --- | --- |
| Accounts receivable | +120.00 | -120.00 |  |  |
| Revenue | +31.00 |  | +59.00 | +30.00 |
| Deferred revenue | +89.00 | -89.00 | +30.00 | -30.00 |
| Bad debt |  | +31.00 | -31.00 |  |
| Cash |  |  | +120.00 |  |

If you receive cash after the original service period ends, revenue is recognized in the period cash is received. Using the previous example, if you don’t receive cash until May, Stripe Revenue Recognition reverses the bad debt and recognizes revenue immediately in May. The summary might look like this:

| Account | January | February | March | April | May |
| --- | --- | --- | --- | --- | --- |
| Accounts receivable | +120.00 | -120.00 |  |  |  |
| Revenue | +31.00 |  |  |  | +89.00 |
| Deferred revenue | +89.00 | -89.00 |  |  |  |
| Bad debt |  | +31.00 |  |  | -31.00 |
| Cash |  |  |  |  | +120.00 |

Stripe handles refunds failed and disputes won in a similar manner, but the recovered revenue goes to different accounts. For refunds failed, the recovered revenue goes to the Refunds account. For disputes won, the recovered revenue goes to the Disputes account.

## Catch-up revenue

This example uses the following assumptions:

- On November 1, 2026, at 00:00:00 UTC, a customer is billed for an *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice) that costs 92 USD.
- The invoice has service periods from Oct 1, 2026 to Jan 1, 2027 for all of its line items.
- The invoice finalizes and the customer pays 92 USD.

In this example, the service period for the transaction begins prior to the invoice finalization, triggering the catch-up revenue effect. We can use this example to demonstrate the differences between enabling and disabling catch-up revenue.

After December ends, with catch-up revenue enabled, the summary might look like:

| Account | Nov | Dec |
| --- | --- | --- |
| Revenue | +61.00 | +31.00 |
| Deferred revenue | +31.00 | -31.00 |

After December ends, with catch-up revenue disabled, the summary might look like:

| Account | Oct | Nov | Dec |
| --- | --- | --- | --- |
| Revenue | +31.00 | +30.00 | +31.00 |
| Deferred revenue |  | +31.00 (= +61.00 + -30.00) | -31.00 |
| Unbilled accounts receivable | +31.00 | -31.00 |  |
| Accounts receivable |  | +92.00 |  |

## Long-term deferred revenue

This example uses the following assumptions:

- On January 1, 2026 at 00:00:00 UTC, a customer starts a two-year subscription that costs 730 USD.
- The subscription generates an *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice) with a service period from January 1, 2026 to January 1, 2028 (730 days).
- The invoice finalizes and the customer pays 730 USD.
- Revenue is recognized at 1 USD per day.

In this example, the invoice service period extends beyond 12 accounting periods, triggering the long-term deferred revenue classification.

At invoice finalization in January 2026:

| Account | Debit | Credit |
| --- | --- | --- |
| Accounts receivable | +730.00 |  |
| Deferred revenue (first 12 months) |  | +365.00 |
| Long-term deferred revenue (remaining 12 months) |  | +365.00 |

Monthly recognition in January 2026:

| Account | Debit | Credit |
| --- | --- | --- |
| Deferred revenue | +31.00 |  |
| Revenue |  | +31.00 |

Monthly reclassification in January 2027:

As periods enter the 12-period horizon, the system automatically reclassifies the corresponding amount:

| Account | Debit | Credit |
| --- | --- | --- |
| Long-term deferred revenue | +31.00 |  |
| Deferred revenue |  | +31.00 |

After January 2026 ends, you might see something like:

| Account | Total recognized | Deferred revenue balance | Long-term deferred revenue balance |
| --- | --- | --- | --- |
| After month 1 | +31.00 | +334.00 | +365.00 |
| After month 6 | +181.00 | +365.00 | +184.00 |
| After month 13 | +396.00 | +334.00 | 0 |

If a refund occurs in month 6 on the invoice above, the contra entry reverses the 181.00 of recognized revenue and cancels both the remaining deferred revenue (365.00) and long-term deferred revenue (184.00).

## Functional currency  

This example uses the following scenario:

- Your functional currency is EUR.
- On January 1, 2026 at 00:00:00 UTC, you create a 300 CAD invoice for a three-month subscription and settle in USD. When you finalize the invoice, 1 CAD = 0.60 EUR, so 300 CAD = 180 EUR.
- On February 1, 2026, the customer pays the invoice in full, which settles to your account as 204 USD. At payment, 1 USD = 0.80 EUR, so 204 USD = 163.20 EUR. You book the difference between the billed functional amount and the paid functional amount as a foreign exchange loss.

| Account | January | February | March |
| --- | --- | --- | --- |
| Revenue | +60.00 | +60.00 | +60.00 |
| Deferred revenue | +120.00 | -60.00 | -60.00 |
| Accounts receivable | +180.00 | -180.00 |  |
| Cash |  | +163.20 |  |
| Fx loss |  | +16.80 (+180.00 + -163.20) |  |

## Record discounts as contra revenue

The example below makes the following assumptions:

- The invoice has a service period from October 1, 2025 to December 1, 2025 for all line items.
- The full price is 122.00 USD with a 30.50 USD discount.
- The invoice finalizes and the customer pays 91.50 USD.

By default, discounts are subtracted from the revenue account. Only the net amount (91.50 USD) is recognized as revenue.

| Account | Total | October (31 days) | November (30 days) |
| --- | --- | --- | --- |
| Cash | 91.50 | +91.50 | 0 |
| Deferred revenue | 0 | +45.00 | -45.00 |
| Revenue | 91.50 | +46.50 | +45.00 |

When enabled, the full price and the discount are booked separately.

| Account | Total | October (31 days) | November (30 days) |
| --- | --- | --- | --- |
| Cash | 91.50 | +91.50 | 0 |
| Deferred revenue | 0 | +60.00 | -60.00 |
| Revenue | 122.00 | +62.00 | +60.00 |
| Deferred discounts | 0 | +15.00 | -15.00 |
| Discounts | 30.50 | +15.50 | +15.00 |

## Record refunds separately 

In this example, the default behavior leaves no revenue in February, the accounting period when the refund occurs. Stripe Revenue Recognition books the part of the refund that covers revenue recognized in earlier periods to the Refunds account and clears the remaining deferred revenue.

This example uses the following assumptions:

- On January 1, 2025, at 00:00:00 UTC, a customer starts a 3-month subscription that costs 300 USD.
- The subscription generates an invoice with a service period from January 1, 2025 to April 1, 2025 (90 days).
- The invoice finalizes and the customer pays 300 USD.
- Revenue Recognition schedules 103.33 USD of revenue for January (31 days), 93.33 USD for February (28 days), and 103.34 USD for March (31 days).
- On February 15, you refund the full 300 USD.

In February, Revenue Recognition books 103.33 USD of the refund to the Refunds account to offset the revenue recognized in January and uses the remaining 196.67 USD to clear deferred revenue. February and March show no revenue. After March ends, the summary might look like this:

| Account | January | February | March |
| --- | --- | --- | --- |
| Revenue | +103.33 |  |  |
| Deferred revenue | +196.67 | -196.67 |  |
| Refunds |  | +103.33 |  |
| Cash | +300.00 | -300.00 |  |

When you enable **Record refunds separately**, Revenue Recognition recognizes revenue through the end of the accounting period when the refund occurs. In this example, February shows the full 93.33 USD of revenue even though the refund occurs on February 15. Revenue Recognition books 196.66 USD to the Refunds account to offset the revenue recognized in January and February. The summary might look like this:

| Account | January | February | March |
| --- | --- | --- | --- |
| Revenue | +103.33 | +93.33 |  |
| Deferred revenue | +196.67 | -196.67 |  |
| Refunds |  | +196.66 |  |
| Cash | +300.00 | -300.00 |  |

In this example, revenue minus refunds is the same each month with either setting and totals 0 USD over the subscription. Enabling the setting reports February’s revenue and an offsetting refund separately in the Revenue and Refunds accounts.
