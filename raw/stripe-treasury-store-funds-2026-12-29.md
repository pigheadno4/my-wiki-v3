<!-- Source URL: https://docs.stripe.com/treasury/store-funds -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Store funds

Learn about the fiat and stablecoin balances available in your financial accounts.

A *financial account* (You can use a financial account to store, transfer, convert, or spend funds) stores funds in multiple currencies, and you can have [more than one financial account](https://docs.stripe.com/treasury.md#multiple-accounts). Each financial account can hold two kinds of balance:

- **Fiat balances**, such as USD, EUR, and GBP. See [Manage currencies](https://docs.stripe.com/treasury/store-funds.md#manage-currencies).
- **A stablecoin balance**, held in OUSD or USDC. Eligible businesses can hold a [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) in the [countries where it’s available](https://docs.stripe.com/treasury/stablecoins.md#availability), including markets where fiat Treasury isn’t available.

To learn where this is available, see [Availability](https://stripe.com/money-management/availability#explore).

This page covers what a financial account can hold. To add funds, see [Add funds](https://docs.stripe.com/treasury/add-funds.md). To convert between balances, see [Convert funds](https://docs.stripe.com/treasury/convert-funds.md). To move money out, see [Transfer funds](https://docs.stripe.com/treasury/transfer.md). For an overview of stablecoins across Treasury, see [Stablecoins in Treasury](https://docs.stripe.com/treasury/stablecoins.md).

## Balance types

A [bank account](https://docs.stripe.com/treasury.md#checking-account)\* is available only in the US and holds only USD in a demand deposit account (DDA).

Your Balances page includes a payments balance and one or more financial accounts, which serve different purposes. For eligible businesses, payment proceeds settle in a financial account.

| Balance type | Supported features |
| --- | --- |
| Payments balance | - Pay out earnings to your external bank account - Track incoming transactions - Manage transaction reconciliation - Initiate refunds or handle disputes - Instantly convert multi-currency settled funds |
| Financial account | - Add funds from an external bank account or transfer funds from your payments balance, and transfer funds back to your payments balance - [Send payouts](https://docs.stripe.com/global-payouts.md) to anyone (using the Dashboard or API) - Create a virtual or physical [card](https://docs.stripe.com/treasury/cards.md) to spend funds - Instantly [convert currencies](https://docs.stripe.com/treasury/convert-funds.md) - Hold an OUSD or USDC [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) - Access [business financing](https://docs.stripe.com/capital.md) - Integrate accounting software from the Stripe Dashboard with [Xero](https://marketplace.stripe.com/apps/xero) and [QuickBooks Sync by Acodei](https://marketplace.stripe.com/apps/quickbooks-sync-by-acodei) |

## Manage currencies 

You can add and remove currencies on each of your financial accounts. Financial accounts support the following currencies:

- USD
- EUR
- GBP

This list covers fiat currencies. A [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) is enabled separately and isn’t limited to these currencies.

### Add a currency 

If a financial account already holds every currency available to it, you can’t add another currency.

To add a currency to a financial account in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page.
2. Click **Add account or currency**.
3. Under **New currency**, select **Add currency**, then click **Continue**.
4. In the **Financial account** dropdown, select the account to add the currency to.
5. Select the currencies to add, then click **Add**.

You can also add a currency from the overflow menu (⋯) on a financial account by selecting **Add currency**.

### Remove a currency 

You can remove a currency from a financial account that holds more than one currency. You can’t remove:

- The account’s primary currency while the account holds other currencies. Remove the other currencies first.
- A [stablecoin](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances).
- Currencies from a bank account.

Before you remove a currency from a financial account:

- Zero out the currency balance by [converting](https://docs.stripe.com/treasury/convert-funds.md) any remaining funds to another currency or by [transferring them to another account](https://docs.stripe.com/treasury/transfer.md).
- Update or cancel any scheduled or recurring payments in that currency. Otherwise, they fail.

To remove a currency from a financial account in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page and open the financial account.
2. Select the tab for the currency you want to remove.
3. Select **More**, then **Remove currency**.
4. Review the details, then select **Remove currency** to confirm.

If you remove a currency and later add it again to the same financial account, you get the same financial address back.

### Close a financial account 

To close a financial account, first [remove](https://docs.stripe.com/treasury/store-funds.md#remove-currency) every currency except one. Then transfer the remaining funds to [another account](https://docs.stripe.com/treasury/transfer.md) so the account balance is zero.

To close a financial account in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page and open the financial account.
2. Select **More**, then **Close account**.
3. Review the details, then select **Delete account** to confirm.

You can’t close a financial account that holds a stablecoin balance. If it’s your only open financial account, you might not be able to close it.

## Stablecoin balances 

A stablecoin balance can hold OUSD or USDC. USDC transfers on the Tempo blockchain network use USDC.e. Each financial account supports only one stablecoin storage currency at a time, so you can’t hold OUSD and USDC in the same financial account. However, you can combine a stablecoin balance with multiple fiat balances, such as USD, EUR, and GBP.

You add funds to a stablecoin balance from a [crypto wallet](https://docs.stripe.com/treasury/add-funds.md#add-from-a-crypto-wallet), and you can pay out from it to a bank account or to a crypto wallet.

You can have only one financial account with a stablecoin balance per Stripe account. After you add a stablecoin to a financial account, you can’t remove the stablecoin from that account or close the account, even if the stablecoin balance is zero.

To enable a stablecoin balance, [add a currency](https://docs.stripe.com/treasury/store-funds.md#add-currency) and select **OUSD** or **USDC**.

Your stablecoin balance then appears on the [Treasury](https://dashboard.stripe.com/treasury) page.

### Convert between stablecoins and fiat 

Money moves into and out of a stablecoin balance directly from a crypto wallet, or by converting to and from a fiat balance:

- **Funding in**: USDC or USDC.e received from a crypto wallet, or funds converted from a supported fiat balance, add to your stablecoin balance. If the incoming stablecoin doesn’t match your account’s storage currency (for example, sending USDC to an OUSD-enabled account), Stripe converts it to your storage currency first.
- **Storing**: Funds held as a stablecoin balance remain in whichever stablecoin you enabled (OUSD or USDC). Stripe doesn’t automatically convert between the two.
- **Paying out**: To send funds as fiat, Stripe converts your stablecoin balance (OUSD or USDC) to the destination currency at the time of payout.

For an overview of how funds move in and out of a stablecoin balance, see [How funds move](https://docs.stripe.com/treasury/stablecoins.md#how-funds-move).

To convert between stablecoin and a fiat currency, the financial account must support holding balances in both currencies.

To convert between a stablecoin balance and a fiat balance in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page, then click **Convert**.
2. Select the balances to convert between and enter the amount.
3. Click **Submit**.

For where stablecoin balances are available, see [Stablecoin availability](https://docs.stripe.com/treasury/stablecoins.md#availability). For what else you can do with the balance, see:

- [Add funds from a crypto wallet](https://docs.stripe.com/treasury/add-funds.md#add-from-a-crypto-wallet)
- [Pay out or transfer a stablecoin balance](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts), including the supported assets, blockchain networks, payout currencies, bank rails, and destination countries

### Supported countries 

For the countries where you can hold a stablecoin balance, and the release phase in each, see [Stablecoin availability](https://docs.stripe.com/treasury/stablecoins.md#availability). Outside the United States, stablecoin balances are in private preview. [Request access](https://docs.stripe.com/treasury/stablecoins.md#request-access).

### Stablecoin assets and networks 

For the stablecoin assets and blockchain networks that Stripe supports, see [Stablecoin assets and networks](https://docs.stripe.com/treasury/transfer.md#stablecoin-assets). The same assets and networks apply to funding a stablecoin balance and to paying out from one.

### Move money from a stablecoin balance 

For supported payout currencies, bank rails, and destination countries, see [Move money from a stablecoin balance](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts). Country coverage differs depending on whether you’re paying out to a bank account or a crypto wallet.

### Custody of stablecoin balances 

Bridge custodies USDC and OUSD. Both are pegged 1:1 to USD.

## Third-party accounting integrations 

Stripe supports third-party accounting integrations through the [Stripe App Marketplace](https://marketplace.stripe.com/).

Some third-party accounting integrations don’t support OUSD or USDC transactions. If yours doesn’t, you might still be able to [export your financial account transactions as a CSV](https://docs.stripe.com/treasury/store-funds.md#export-transactions-csv) and import them into your accounting software.

### Export transactions as CSV 

1. In the Dashboard, click **Transactions** in the left navigation.
2. Click **All activity**, then select **Financial account**.
3. Click the **Currency** filter and select the currency you want, such as **OUSD** or **USDC**.
4. Add any other filters you want to apply.
5. Click **Export**.

\* Stripe Treasury includes various distinct Stripe products. See applicable [product terms](https://stripe.com/legal/ssa). Stripe is not a bank. Bank accounts are provided exclusively by Fifth Third Bank, National Association, Member FDIC.
