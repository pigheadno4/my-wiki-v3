<!-- Source URL: https://docs.stripe.com/revenue-recognition/examples/subscriptions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Subscription examples

Learn about revenue recognition with subscription examples.

Unless stated otherwise, these subscription examples recognize revenue in whole-day increments, which matches the default [amortization granularity](https://docs.stripe.com/revenue-recognition/revenue-settings.md#amortization-granularity) in your settings. You can change that setting to recognize revenue by the second or by the month.

## Monthly subscription 

This example uses the following assumptions:

- On January 15, at 00:00:00 UTC, a customer starts a monthly subscription that costs 31 USD.
- The subscription generates an *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice).
- The invoice finalizes and the customer pays 31 USD.

In this example, the invoice and revenue periods are from January 15, 2026 to February 14, 2026. The 31 USD is recognized across 17 days in January and 14 days in February. If you looked at the summary after January ends, you might see something like:

| Account | Jan |
| --- | --- |
| Revenue | +17.00 |
| DeferredRevenue | +14.00 |

This means that recognized revenue increased by 17 USD for the days in January, and deferred revenue increased by 14 USD for revenue you expect to recognize in February.

## Annual subscription 

This example uses the following assumptions:

- On January 1, at 00:00:00 UTC, a customer starts an annual subscription that costs 365 USD.
- The subscription generates an invoice.
- The invoice finalizes and the customer pays 365 USD.

In this example, the invoice and revenue periods are from January 1, 2026 to December 31, 2026. The 365 USD is recognized daily throughout the year. If you looked at the summary after March ends, you might see something like:

| Account | Jan 2026 | Feb 2026 | Mar  2026 |
| --- | --- | --- | --- |
| Revenue | +31.00 | +28.00 | +31.00 |
| DeferredRevenue | +334.00 | -28.00 | -31.00 |

## Upgrade 

This example uses the following assumptions:

- On April 1, at 00:00 UTC, a customer starts a monthly subscription that costs 90 USD.
- The subscription generates an invoice.
- The invoice finalizes on April 1 and the customer pays 90 USD.
- On April 21 at 00:00 UTC, they upgrade to a monthly subscription that costs 120 USD.
  - Two unbilled invoice items are created to represent (1) -30 USD for the unused time of the previous plan and (2) 40 USD for the remaining time of the new plan.
- The next invoice includes the two unbilled invoice items and is finalized on May 1, at 00:00:00 UTC with 3 line items:
  - -30 USD for the unused time of the previous plan with the service period from April 21 at 00:00 UTC to May 1 at 00:00 UTC.
  - 40 USD for the remaining time of the new plan with the service period from April 21 at 00:00 UTC to May 1 at 00:00 UTC.
  - 120 USD for the service in May with the service period from May 1 at 00:00 UTC to June 1 at 00:00 UTC.

If you looked at the summary after May ends, you might see something like:

| Account | Apr | May |
| --- | --- | --- |
| Revenue | +100.00 | +120.00 |
| AccountsReceivable | +90.00 | +130.00 |
| UnbilledAccountsReceivable | +10.00 | -10.00 |

## Downgrade 

This example uses the following assumptions:

- On April 1, at 00:00 UTC, a customer starts a monthly subscription that costs 90 USD.
- The subscription generates an invoice.
- The invoice finalizes on April 1 and the customer pays 90 USD.
- On April 21 at 00:00 UTC, they downgrade to a monthly subscription that costs 30 USD.
  - Two unbilled invoice items are created to represent (1) -30 USD for the unused time of the previous plan and (2) 10 USD for the remaining time of the new plan.
- The next invoice includes the two unbilled invoice items and is finalized on May 1, at 00:00:00 UTC with 3 line items:
  - -30 USD for the unused time of the previous plan with the service period from April 21 at 00:00 UTC to May 1 at 00:00 UTC.
  - 10 USD for the remaining time of the new plan with the service period from April 21 at 00:00 UTC to May 1 at 00:00 UTC.
  - 30 USD for the service in May with the service period from May 1 at 00:00 UTC to June 1 at 00:00 UTC.

If you looked at the summary after May ends, you might see something like:

| Account | Apr | May |
| --- | --- | --- |
| Revenue | +70.00 | +30.00 |
| AccountsReceivable | +90.00 | +10.00 |
| UnbilledAccountsReceivable | -20.00 | +20.00 |
