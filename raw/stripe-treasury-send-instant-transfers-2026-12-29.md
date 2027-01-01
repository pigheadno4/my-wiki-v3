<!-- Source URL: https://docs.stripe.com/treasury/send/instant-transfers -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Send money to other financial accounts

Send money instantly to another business's financial account on Stripe.

If you have a [Stripe profile](https://docs.stripe.com/get-started/account/profile.md), you can send money from your *financial account* (You can use a financial account to store, transfer, convert, or spend funds) to another business’s financial account if that business also has a Stripe profile. The money transfers instantly. To learn where this is available, see [Availability](https://stripe.com/money-management/availability#explore).

## Send an instant transfer

To send money to another business’s financial account:

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click **Send**.
2. Enter the profile, or click **Add recipient** and enter the business’s email and country. If that business has a Stripe profile, you can select it from the field’s dropdown menu.
3. Choose the amount you want to send and click **Review**.
4. Review the transfer details and click **Send**.

You can also initiate these transfers from a business’s [Stripe profile](https://dashboard.stripe.com/profiles) page in the Dashboard.

To send instant transfers between financial accounts from the command line, use the `stripe pay` command in the [Stripe CLI](https://docs.stripe.com/cli/pay/send-transfer). Other payment routes supported by `stripe pay` can have different delivery times and fees. Review the returned fee and delivery timing before confirming a transfer.

## Transfer limits

Each instant transfer has a minimum and maximum amount based on the transfer currency.

| Currency | Minimum transfer amount | Maximum transfer amount |
| --- | --- | --- |
| USD | 1 USD | 50,000 USD |
| USDC | 1 USDC | 50,000 USDC |
| GBP | 1 GBP | 50,000 GBP |
