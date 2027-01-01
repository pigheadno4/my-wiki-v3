<!-- Source URL: https://docs.stripe.com/treasury/cashback -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Cashback on card spend

Earn cashback on eligible transactions when you spend with your card.

Earn 2% cashback (US cards) or 1% cashback (UK and EU cards) on eligible card purchases. Stripe credits cashback to the *financial account* (You can use a financial account to store, transfer, convert, or spend funds) that funds the card when the transaction settles. Cashback doesn’t apply to holding funds or to sending and receiving money through a financial account. For rewards on held balances, see [Balance rewards](https://docs.stripe.com/treasury/balance-rewards.md). Cashback is reversed if an eligible transaction is refunded or returned.

In the US and EU, you only earn cashback on cards issued on the Mastercard network. In the UK, you only earn cashback on cards issued on the Visa network. To learn where cashback is available, see [Availability](https://stripe.com/money-management/availability#explore).

For more information, review the [terms and conditions](https://stripe.com/legal/issuing/rewards).

## Cashback on stablecoin-backed cards  (Private preview)

Cashback on [stablecoin-backed cards](https://docs.stripe.com/treasury/cards.md#stablecoin-cards) is in private preview. Earn 2% cashback on eligible transactions. Stripe credits it to your [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances).

## View cashback

You can view your total earned cashback on the [Treasury](https://dashboard.stripe.com/treasury) page and the [Cards](https://dashboard.stripe.com/cards) page. You can view cashback earned per transaction on each transaction’s details page.

## Ineligible transactions

The following Merchant Category Codes (MCC) aren’t eligible to earn cashback. These categories represent cash-like, gambling, and government payment transactions.

### Cash-like transactions

| MCC | Description |
| --- | --- |
| 4829 | Wire Transfers and Money Orders |
| 6010 | Financial Institutions — Manual Cash Disbursements |
| 6011 | Financial Institutions — Automated Cash Disbursements/ATM |
| 6012 | Financial Institutions — Merchandise and Services |
| 6051 | Non-FI — Foreign Currency, Money Orders, Travelers Cheques |
| 6211 | Securities Brokers and Dealers |
| 6513 | Real Estate Agents and Managers Rentals |
| 6540 | Funding Transactions |

### Precious goods and high-risk resale

| MCC | Description |
| --- | --- |
| 5094 | Precious Stones/Metals, Watches, Jewelry |
| 5933 | Pawn Shops |
| 5944 | Jewelry Stores |
| 5972 | Stamp and Coin Stores |

### Gambling

| MCC | Description |
| --- | --- |
| 7800 | Government-Owned Lotteries, U.S. |
| 7801 | Government-Licensed Online Casinos |
| 7802 | Government-Licensed Horse/Dog Racing, U.S. |
| 7995 | Betting, Lottery Tickets, Casino Chips, Off-Track Betting |
| 9406 | Government-Owned Lotteries, Global |

### Government payments

| MCC | Description |
| --- | --- |
| 9222 | Fines |
| 9311 | Tax Payments |
| 9399 | Government Services |

## See also

- [Create and manage cards](https://docs.stripe.com/treasury/cards.md)
