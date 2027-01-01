<!-- Source URL: https://docs.stripe.com/treasury/transfer -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Transfer funds

Move money between accounts you own.

A transfer moves money between a *financial account* (You can use a financial account to store, transfer, convert, or spend funds) and another account you own, including another financial account. You can:

- [Transfer funds to your other Stripe balances](https://docs.stripe.com/treasury/transfer.md#transfer-to-other-balance)
- [Transfer between financial accounts](https://docs.stripe.com/treasury/transfer.md#transfer-between-financial-accounts)
- [Transfer money to your external bank account](https://docs.stripe.com/treasury/transfer.md#transfer-money)
- [Move money from a stablecoin balance](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts) to a bank account or a [crypto wallet you own](https://docs.stripe.com/treasury/transfer.md#transfer-crypto-wallet)
- [Set up recurring transfers](https://docs.stripe.com/treasury/transfer.md#recurring-transfers) from your payments balance to a financial account

To pay a third party, such as a contractor, supplier, or another business, see [Send money with Global Payouts](https://docs.stripe.com/global-payouts.md).

## Transfer funds to your other Stripe balances 

You can transfer funds from a financial account to your Stripe payments balance. This lets you use funds stored in your financial accounts to fund refunds, disputes, and transfers to connected accounts.

#### Dashboard

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click **Transfer**.
2. For **From**, choose the financial account to transfer from.
3. For **To**, select **Payments balance**.
4. Enter the amount to transfer.
5. Click **Continue** to review your selections, then click **Transfer**.

#### API

Create a top-up using the [Top-ups API](https://docs.stripe.com/api/topups/create.md) to transfer funds from a financial account to a payments balance.

> For US accounts, a single USD transfer from a financial account to a Stripe balance can’t exceed 99,999,999 USD. To transfer a larger amount, split it across multiple requests.

```curl
curl https://api.stripe.com/v1/topups \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=usd \
  -d "financial_account_source={{FINANCIAL_ACCOUNT_ID}}" \
  -d "description=Top-up to cover negative balance" \
  -d statement_descriptor=Top-up
```

The top-up object tracks the status of the transfer. You can retrieve it using the [Top-ups API](https://docs.stripe.com/api/topups/retrieve.md).

## Transfer between financial accounts 

If you have [more than one financial account](https://docs.stripe.com/treasury.md#multiple-accounts), you can transfer funds between them in the same currency or between different currencies. For example, you can transfer USD from one financial account to a EUR balance in another financial account.

Use **Transfer** to move funds between financial accounts, including when the transfer converts currencies. To exchange currencies within the same financial account, [convert the funds](https://docs.stripe.com/treasury/convert-funds.md).

## Transfer money to your external bank account 

If you have funds in a financial account that you don’t want to send as payouts, you can transfer them to your linked bank account. Transfers to your own linked bank account in the same currency are free and typically take 1–2 business days. If the transfer involves a currency conversion, Stripe applies the current exchange rate.

#### Dashboard

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click **Transfer**.
2. Click **Pay out to external bank account**.
3. Choose the financial account to transfer from, and the bank account to transfer to.
4. Enter the amount to transfer.
5. Click **Review** to view the transfer details and cost breakdown, then click **Transfer**.

#### API

Use the [Outbound Transfers API v2](https://docs.stripe.com/api/v2/money-management/outbound-transfers.md?api-version=preview) to transfer money to an external account that you own.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_transfers \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "payout_method": "{{PAYOUT_METHOD_ID}}",
        "currency": "usd"
    },
    "amount": {
        "value": 50,
        "currency": "usd"
    },
    "description": "Paying out Stripe earnings"
  }'
```

### Minimum transfer amounts by sending currency 

The following minimum amounts apply based on your sending currency.

| Sending currency | Minimum transfer amount | Minimum transfer amount ([minor units](https://docs.stripe.com/currencies.md#minor-units) for the API) |
| --- | --- | --- |
| USD | 0.01 USD | 1 |
| GBP | 0.01 GBP | 1 |
| EUR | 0.01 EUR | 1 |

### Maximum transfer amounts by sending currency 

The following maximum amounts apply based on your sending currency and transfer method.

| Sending currency | Transfer method | Maximum transfer amount | Maximum transfer amount ([minor units](https://docs.stripe.com/currencies.md#minor-units) for the API) |
| --- | --- | --- | --- |
| USD | Local | 1,000,000 USD | 100000000 |
| Wire | 10,000,000 USD | 1000000000 |
| GBP | Local | 1,000,000 GBP | 100000000 |
| EUR | Local | 1,000,000 EUR | 100000000 |

## Move money from a stablecoin balance 

Moving money from a stablecoin balance is in [public preview](https://docs.stripe.com/release-phases.md) in the United States, and in [private preview](https://docs.stripe.com/release-phases.md) in the other [eligible countries](https://docs.stripe.com/treasury/stablecoins.md#availability).

If a financial account holds a [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances), you can transfer funds from it to:

- **A bank account**: Stripe converts your stablecoin balance to the payout currency and sends it over a local bank rail. See [Payout currencies and bank rails](https://docs.stripe.com/treasury/transfer.md#stablecoin-payout-currencies).
- **A crypto wallet**: The recipient receives a stablecoin asset over a blockchain network. See [Stablecoin assets and networks](https://docs.stripe.com/treasury/transfer.md#stablecoin-assets).

To send to a third-party recipient instead of an account you own, use [Global Payouts](https://docs.stripe.com/global-payouts.md).

If a payout or transfer from your stablecoin balance involves a currency conversion, you’ll see an estimate of the amount that we’ll deposit in the recipient currency. This estimate isn’t guaranteed, and the completed transaction amount might change based on the current exchange rate.

### Country coverage by destination 

Country coverage isn’t the same for every destination, and these lists aren’t directly comparable. Check the list that matches what you’re doing:

| What you’re doing | Where it’s supported |
| --- | --- |
| Paying out a stablecoin balance to a bank account | [Countries for stablecoin payouts to bank accounts](https://docs.stripe.com/treasury/transfer.md#bank-payout-regions) |
| Sending a stablecoin balance to a crypto wallet | [Countries for stablecoin payouts to crypto wallets](https://docs.stripe.com/treasury/transfer.md#pay-out-regions) |
| Sending to third-party recipients with Global Payouts | [Global Payouts recipient countries](https://docs.stripe.com/global-payouts.md) |

Where you can *hold* a stablecoin balance is a separate list again. See [Stablecoin availability](https://docs.stripe.com/treasury/stablecoins.md#availability).

### Stablecoin assets and networks 

Stripe supports the following stablecoin assets and blockchain networks for adding funds to a stablecoin balance and for paying out or transferring from one. For the stablecoins and networks you can use to send [Global Payouts](https://docs.stripe.com/global-payouts.md) to recipients’ crypto wallets, see [Send payouts to crypto wallets](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#send-payouts-to-crypto-wallets).

| Network | Supported asset |
| --- | --- |
| Arbitrum | USDC |
| Avalanche C-Chain | USDC |
| Base | USDC |
| Ethereum | USDC |
| Optimism | USDC |
| Polygon | USDC |
| Solana | USDC |
| Stellar | USDC |
| Tempo | USDC.e |

### Payout currencies and bank rails 

When you pay out to a bank account, Stripe converts your stablecoin balance to the payout currency and sends it over a local bank rail:

| Payout currency | Bank rail |
| --- | --- |
| USD | - *ACH* (Automated Clearing House (ACH) is a US financial network used for electronic payments and money transfers that doesn't rely on paper checks, credit card networks, wire transfers, or cash) - *Wire transfer* (Also called a bank transfer or credit transfer, wire transfers are a method of electronic funds transfers that move money from a payer to a payee) |
| EUR | - *SEPA* (Single Euro Payments Area (SEPA) is a payment-integration initiative to simplify bank transfers involving euros. Several dozen countries comprise SEPA. Most of the participating countries are in the European Union and have euro-based economies, but this is not a requirement) |
| MXN | - *SPEI* (Sistema de Pagos Electrónicos Interbancarios (SPEI) is Mexico's interbank electronic payment system for domestic bank transfers) |
| BRL (Private preview) | - *PIX* (PIX is an instant payment platform created and managed by the Central Bank of Brazil) |
| GBP (Private preview) | - *FPS* (Faster Payments Service (FPS) is the United Kingdom's system for real-time electronic payments between bank accounts) |
| ARS (Private preview) | - Local Bank Transfer |
| COP (Private preview) | - Local Bank Transfer |
| PHP (Private preview) | - SWIFT |
| NGN (Private preview) | - *NIP* (NIBSS Instant Payment (NIP) is Nigeria's real-time electronic fund transfer system operated by NIBSS) |

### Supported countries and regions for stablecoin payouts to bank accounts

You can transfer or pay out from your stablecoin balance to a bank account in the following countries. Stripe converts your stablecoin balance to the destination’s local currency at the current exchange rate.

- AR
- AT
- BE
- BR
- CO
- CY
- DE
- EC
- EE
- ES
- FI
- FR
- GB
- GR
- IE
- IT
- LT
- LU
- LV
- MT
- MX
- NG
- NL
- PE
- PH
- PT
- SI
- SK
- US

### Supported countries and regions for stablecoin payouts to crypto wallets

You send a stablecoin balance to a recipient’s crypto wallet with [Global Payouts](https://docs.stripe.com/global-payouts.md), and this coverage differs from [payouts to bank accounts](https://docs.stripe.com/treasury/transfer.md#bank-payout-regions) and from where you can [hold a stablecoin balance](https://docs.stripe.com/treasury/stablecoins.md#availability). To check the payout methods available for a recipient’s country, see [Supported countries and requirements](https://docs.stripe.com/global-payouts/recipient-requirements.md#requirements).

### Transfer to a crypto wallet you own 

Transfer funds from your stablecoin balance to a crypto wallet that you own.

Before sending funds, confirm that the receiving wallet or exchange accepts the selected stablecoin on the selected network. Unsupported deposits might not be credited or recoverable.

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click **Transfer**.
2. Select the external account to transfer to or create a new one.
3. Click **Review** to check the details and cost breakdown of the transfer, then click **Transfer**.

## Set up recurring transfers 

You can set up automatic recurring transfers from your [payments balance](https://docs.stripe.com/payments/balances.md#balance-types) to a financial account, on a daily, weekly, or monthly basis.

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click the financial account you want to receive the funds.

2. Click **Recurring transfers**.

3. Under **Payout schedule**, click **Automatic payouts**, then select a daily, weekly, or monthly schedule.

4. Click **Save**.

5. Under **Payout destinations**, select **Transfer all revenue to your financial account**.

   You can opt to **Transfer a percentage to your financial account** instead. If you select this option, enter the percentage of each payout to transfer. Stripe sends the rest to your external bank account.

6. Click **Save**.

In that financial account, the **Recurring transfers** status changes to **On**. It takes 1-2 business days for the changes to take effect.
