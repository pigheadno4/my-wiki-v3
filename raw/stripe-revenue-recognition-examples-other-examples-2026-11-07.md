<!-- Source URL: https://docs.stripe.com/revenue-recognition/examples/other-examples -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Other examples

Learn about revenue recognition with other examples.

Unless stated otherwise, these examples recognize revenue in whole-day increments, which matches the default [amortization granularity](https://docs.stripe.com/revenue-recognition/revenue-settings.md#amortization-granularity) in your settings. You can change that setting to recognize revenue by the second or by the month.

## External asset 

When you manually mark invoices as paid outside of Stripe, the external asset account increases. All other accounts operate as if the invoice is paid, but the cash account doesn’t change. You can import third party transaction data and consolidate all your revenue sources into your Stripe reporting by using the [Data Import feature](https://docs.stripe.com/revenue-recognition/data-import.md).

This example involving the external asset account uses the following assumptions:

- On January 1, at 00:00:00 UTC, a customer starts a monthly subscription that costs 31 USD.
- The subscription generates an invoice, and the invoice finalizes on the same day.
- The invoice is manually marked as paid outside of Stripe on February 5.

| Account | Jan | Feb |
| --- | --- | --- |
| AccountsReceivable | +31.00 | -31.00 |
| Revenue | +31.00 |  |
| Cash |  |  |
| ExternalAsset |  | +31.00 |

### External asset refund 

When you refund an invoice that was originally marked as paid outside of Stripe, the external asset account decreases and the previously recognized revenue is offset by external asset refunds (contra revenue).

This example uses the following assumptions:

- On January 1, at 00:00:00 UTC, a customer starts a monthly subscription that costs 31 USD.
- The subscription generates an invoice, and the invoice finalizes on the same day.
- The invoice is manually marked as paid outside of Stripe on January 5.
- On February 10, the invoice is fully refunded.

| Account | Jan | Feb |
| --- | --- | --- |
| AccountsReceivable | +31.00, -31.00 |  |
| Revenue | +31.00 |  |
| ExternalAsset | +31.00 | -31.00 |
| ExternalAssetRefunds |  | +31.00 |

## Fees 

Stripe Revenue Recognition books [Stripe fees](https://stripe.com/en-ca/pricing) starting March 1, 2025. To show fees for prior periods, [create a ticket](https://support.stripe.com/contact/email?topic=financial_reports) on our support page.

You can reconcile Stripe Revenue Recognition fees with the [Balance change from activity report](https://docs.stripe.com/reports/balance.md) by following the steps from [data reconciliation](https://docs.stripe.com/revenue-recognition/data-reconciliation.md#reconcile-fees). We don’t display Stripe fees for charges paid before March to prevent showing only a portion of the total fee. As a result, discrepancies might arise when these fees are associated with charges in later periods, such as during disputes.

Stripe fees are booked against the Fees account on a cash basis.

This example uses the following assumptions:

- On January 1, at 00:00:00 UTC, a customer starts a three month subscription that costs 90 USD.
- The subscription generates an invoice.
- The invoice finalizes and the customer pays 90 USD.
- This payment has a Stripe processing fee of 0.02 USD.

If you view the summary after March ends, you’ll see something like this:

| Account | Jan | Feb | Mar |
| --- | --- | --- | --- |
| Revenue | +31.00 | +28.00 | +31.00 |
| DeferredRevenue | +59.00 | -28.00 | -31.00 |
| Cash | +89.98 |  |  |
| Fees | +0.02 |  |  |
