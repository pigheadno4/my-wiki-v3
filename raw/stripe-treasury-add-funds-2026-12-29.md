<!-- Source URL: https://docs.stripe.com/treasury/add-funds -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Fund your financial account

Add funds to your financial accounts from a crypto wallet or bank.

Adding funds to a [financial account](https://docs.stripe.com/treasury.md#account-types) lets you convert funds, send payouts, and earn rewards on your balance. Each currency in a financial account has its own account details and inbound payment methods.

To request payment from a customer and collect it in your Stripe financial account, see [Invoicing Lite with Treasury](https://docs.stripe.com/invoicing/lite.md).

## Funding sources 

You can transfer funds from several different sources. The [availability](https://docs.stripe.com/treasury/add-funds.md#regional-availability) of each funding source depends on your business’s location. You need [administrator access](https://docs.stripe.com/get-started/account/teams/roles.md) to add funds.

| Funding source | Transfer speed |
| --- | --- |
| [Stripe payments balance](https://docs.stripe.com/treasury/add-funds.md#transfer-funds-stripe-balance) | Instant after the initial transfer |
| [Crypto wallets](https://docs.stripe.com/treasury/add-funds.md#add-from-a-crypto-wallet) | Minutes |
| [Push from an external bank account](https://docs.stripe.com/treasury/add-funds.md#push-funds-external-bank-account) | 0–2 business days* |
| [Pull funds from your external bank account](https://docs.stripe.com/treasury/add-funds.md#pull-funds-external-bank-account) | 3–5 business days |

\* Varies by transfer method. See [typical transaction times](https://docs.stripe.com/treasury/add-funds.md#typical-transaction-times) for details.

## Transfer settled funds from your payments balance 

You can transfer settled funds from your Stripe [payments balance](https://docs.stripe.com/payments/balances.md) into a financial account.  After you successfully receive your first live payment, your first transfer completes within 7–14 days, depending on your industry, country of operation, and risk level. After that, transfers are instant.

### One-time transfers 

#### Dashboard

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Transfer**.
2. Select the payments balance to transfer from.
3. Select the financial account to transfer to.
4. Enter the amount to move.
5. Click **Review** to review your selections, then click **Transfer**.

#### API

Call the [Balance API](https://docs.stripe.com/api/balance/balance_retrieve.md) to determine your available funds.

```curl
curl https://api.stripe.com/v1/balance \
  -u "<<YOUR_SECRET_KEY>>:"
```

Call the [Financial Accounts API](https://docs.stripe.com/api/v2/money-management/financial-accounts/list.md) to get the ID of the financial account you want to fund, or find it in your Dashboard [Payout settings](https://dashboard.stripe.com/settings/payouts). Check each account’s `type` in the response. For Global Payouts, select an account with `type` set to `storage`.

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Call the [Payouts API](https://docs.stripe.com/api/payouts/create.md) to create a payout that transfers settled funds from your payments balance. Pass your financial account ID in the `payout_method` parameter, and set `amount` to an amount up to your available [payments balance](https://docs.stripe.com/api/balance/balance_object.md).

```curl
curl https://api.stripe.com/v1/payouts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payout_method={{FINANCIAL_ACCOUNT_ID}}" \
  -d amount=250 \
  -d currency=usd
```

Call the [Received Credits API](https://docs.stripe.com/api/v2/money-management/received-credits/list.md) to list your current and pending ReceivedCredits for funds into your financial accounts. A ReceivedCredit for a transfer from your payments balance has `type` set to `balance_transfer`, and `balance_transfer.payout` contains the ID of the Payout that sent the funds.

```curl
curl https://api.stripe.com/v2/money_management/received_credits \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

To review the transfer, [retrieve the Payout](https://docs.stripe.com/api/payouts/retrieve.md).

To confirm that the transfer completed, [review your financial account transactions](https://docs.stripe.com/treasury/add-funds.md#view-funding-status).

### Recurring transfers 

You can set up a recurring transfer from your payments balance to a financial account. You can set a target amount to transfer, or you can transfer all of your funds when they settle into your payments balance.

To configure a recurring transfer from your payments balance, you must be on an automatic payout schedule.

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Payments balance**.
2. Click **Recurring transfers**.
3. Choose the currency that you want to set up.
4. Select whether you want to transfer a target amount or all of your payments balance.
5. Click **Save**.

To confirm that the transfer completed, [review your financial account transactions](https://docs.stripe.com/treasury/add-funds.md#view-funding-status).

## Transfer from a crypto wallet 

If you’re eligible for a [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances), you can add funds from your own crypto wallet. Stripe credits the funds to your stablecoin balance instead of a fiat balance. To move them into a fiat balance, see [Convert funds](https://docs.stripe.com/treasury/convert-funds.md#stablecoin-conversions).

You generate a deposit address for one blockchain network, then send funds to it from your wallet.

1. On the [Balances](https://dashboard.stripe.com/balance/overview) overview, click **Add funds**.
2. Click **Crypto transfer**.
3. Select a blockchain network.
4. Copy the wallet address or scan the QR code with your crypto wallet.
5. Click **Done**.
6. From your crypto wallet, send the asset that the network you selected uses: USDC.e on Tempo, or USDC on the other supported networks.

> Send only the asset for the network you selected, and use the address that matches that network. For the full mapping, see [Stablecoin assets and networks](https://docs.stripe.com/treasury/transfer.md#stablecoin-assets).

To confirm that the transfer completed, [review your financial account transactions](https://docs.stripe.com/treasury/add-funds.md#view-funding-status).

## Push funds from your external bank account 

When you push funds, you initiate the transfer through your bank. While this process is different at each institution, it always requires your Stripe financial account information.

> Make sure that your name, business name, and contact information in Stripe match the information registered with your bank. Identification mismatches delay or prevent transfers.

### View your financial account details

#### Dashboard

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Add funds**.
2. Select the financial account to transfer funds into.
3. Select **Manually transfer from your bank** and click **Continue**.
4. Use the account details to send a supported transfer from your bank.

#### API

List your financial accounts using the [Financial Accounts API](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) and use the ID of the account you want to fund. Check each account’s `type` in the response. For Global Payouts, select an account with `type` set to `storage`.

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Create a financial address for a bank account by calling the [Financial Addresses API](https://docs.stripe.com/api/v2/money-management/financial-addresses/create.md). Include your financial account ID and the currency you want to receive. The following example creates a USD financial address.

You can optionally set `bank_account.country` to the country where you want the bank account to be domiciled. Each currency supports one country, and Stripe uses that country if you omit `bank_account.country`. Stripe provides EUR financial addresses domiciled in Germany.

By default, each financial account can have one active financial address per currency. Addresses that are still being created also count toward this limit. If you reach the creation limit for a currency, retrieve an existing active or pending financial address instead of creating another one.

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_addresses \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
    "type": "bank_account",
    "bank_account": {
        "currency": "usd"
    }
  }'
```

A new financial address has a `pending` status while Stripe sets up the bank account. When the bank account is ready, the status changes to `active`, and Stripe sends a `v2.money_management.financial_address.activated` event.

Use the ID from the create response to retrieve the financial address and its bank account credentials.

```curl
curl https://api.stripe.com/v2/money_management/financial_addresses/{{FINANCIAL_ADDRESS_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Each financial address returns its bank account details in the `bank_account` hash. The response includes the full account number or IBAN by default. The `bank_account.type` field identifies which details to give your bank:

| Currency | `bank_account.type` | Details to give your bank |
| --- | --- | --- |
| USD | `aba` | `aba.routing_number` and `aba.account_number` |
| GBP | `sort_code` | `sort_code.sort_code` and `sort_code.account_number` |
| EUR | `iban` | `iban.iban` |

The `bank_account.currency` field is the currency the financial address receives, and `settlement_currency` is the currency Stripe credits to the financial account. These currencies are always the same.

Submit a request to your bank to send funds using the bank account details you retrieved.

Funds that you send to these financial addresses add to your [financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) balance.

To confirm that the transfer completed, [review your financial account transactions](https://docs.stripe.com/treasury/add-funds.md#view-funding-status).

## Pull funds from your external bank account 
Available in: US, GB
> #### UK funding availability
> 
> The steps in this section describe US ACH debit transfers. Contact your Stripe representative to confirm eligibility and request private preview access to UK Bacs Direct Debit funding.

When you pull funds, you initiate the transfer through Stripe. You can only pull funds from verified bank accounts. This funding method doesn’t support recurring transfers.

### Transfer limits

US ACH debit has a 50,000 USD per transfer limit and 100,000 USD per rolling 7-day period limit.

Your account might have higher limits. Multiple transfers can exceed the per-transfer limit in a day as long as each transfer and the rolling weekly total stay within your account’s limits.

### Add and verify a bank account 

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Add funds**.
2. Select the financial account to add money to.
3. Select **Linked bank account** from payment method and click **Add new bank account**.

You have two options to add and verify your bank account:

- (Recommended) **Instant with [Financial Connections](https://docs.stripe.com/financial-connections.md):** Use your bank credentials with Financial Connections to verify and connect your bank account.
- **Manually with microdeposits:** Manually enter your bank account and routing numbers. Stripe sends microdeposit amounts that appear on your online banking statement within 1–2 business days, with the `ACCTVERIFY` statement description. Use these amounts to verify your account in the Dashboard. This manual verification timing is separate from any settlement timing for your funding transaction.

### Pull funds into your financial account balance

#### Dashboard

You can pull funds into your financial account directly from the Dashboard.

1. On the [Treasury](https://dashboard.stripe.com/treasury) page, click **Add funds**.
2. Select the financial account to add money to.
3. Enter the amount to add.
4. Select **Linked bank account**.
5. Choose the bank account you want to add funds from.
6. Click **Continue** to review your selections, then click **Top up**.

#### API

To make an [InboundTransfer](https://docs.stripe.com/api/v2/inbound-transfers.md), you need your verified bank account ID and `FinancialAccount` ID.

To retrieve your verified bank account ID:

```curl
curl https://api.stripe.com/v2/core/vault/us_bank_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Copy the ID of a verified bank account from the response.

List your financial accounts using the [Financial Accounts API](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) and use the ID of the account you want to fund. Check each account’s `type` in the response. For Global Payouts, select an account with `type` set to `storage`.

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

After you have the verified bank account ID and the FinancialAccount ID, initiate an InboundTransfer using the verified bank account ID in the `payment_method` field.

```curl
curl -X POST https://api.stripe.com/v2/money_management/inbound_transfers \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "payment_method": "{{VERIFIED_BANK_ACCOUNT_ID}}"
    },
    "to": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "amount": {
        "value": 300,
        "currency": "usd"
    }
  }'
```

Use the [Inbound Transfers API](https://docs.stripe.com/api/v2/money-management/inbound-transfers.md) to retrieve your current and pending InboundTransfers.

```curl
curl https://api.stripe.com/v2/money_management/inbound_transfers \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

To confirm that the transfer completed, [review your financial account transactions](https://docs.stripe.com/treasury/add-funds.md#view-funding-status).

### Transfer lifecycle

#### Dashboard

To track an inbound transfer in the Dashboard, go to **Treasury** > **Financial account**, then select the funding transaction. The transaction details show its timeline, transaction ID, and itemized receipt.

#### API

After creation, an inbound transfer moves through various states. Listen for and handle the following `v2.money_management.inbound_transfer` webhook events at each stage:

| Event | Description |
| --- | --- |
| `bank_debit_queued` | Transfer created, waiting to send to the bank network. |
| `bank_debit_processing` | Debit submitted, awaiting settlement. |
| `bank_debit_succeeded` | Bank confirmed the debit. |
| `available` | Funds available in the financial account. |
| `bank_debit_failed` | Debit failed, possibly because of insufficient funds or an invalid account. |
| `bank_debit_returned` | The bank returned the debit after initial success (can occur days later). |

## View funding status 

You can view the status of your funding attempts in the Dashboard or with the API.

#### Dashboard

1. Go to **Treasury** > [Overview](https://dashboard.stripe.com/treasury).
2. View the list of transactions into and out of the financial account.
3. Click a specific funding transaction to see a timeline view, the transaction ID, and an itemized receipt with details of the transaction.

#### API

To check the status of a funding attempt, retrieve the [InboundTransfer](https://docs.stripe.com/api/v2/money-management/inbound-transfers/retrieve.md) or [ReceivedCredit](https://docs.stripe.com/api/v2/money-management/received-credits/retrieve.md) and inspect its `status`.

To see how a funding attempt affects your balance, call the [Transactions API](https://docs.stripe.com/api/v2/money-management/transactions.md) and pass the InboundTransfer or ReceivedCredit ID in the `flow` parameter. A single funding attempt can have multiple transactions, for example, one transaction for the funds and one for the fees.

```curl
curl -G https://api.stripe.com/v2/money_management/transactions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "flow={{ID}}"
```

Each transaction’s `status` shows its balance impact: `pending`, `posted` and available for use, or `void`.

To retrieve an itemized receipt, use either the Inbound Transfers or Received Credits API to retrieve details of the funding attempt. The response includes a URL to an itemized receipt.

For funds you push from an external bank account, the [ReceivedCredit](https://docs.stripe.com/api/v2/money-management/received-credits/object.md) shows the amount Stripe credited to the financial account in `amount`, and the amount your bank sent in `amount_received`. The sender’s bank account details are in `bank_transfer.originating_bank_account`, and the payment network is in `bank_transfer.network`.

To move funds out of a financial account, see [Transfer funds](https://docs.stripe.com/treasury/transfer.md#transfer-money). If a financial account holds a stablecoin balance, see [Move money from a stablecoin balance](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts).

## Regional availability 

### Supported currencies 

Currency support for financial accounts depends on the location of both your business and your business representative:

| Business and representative location | USD | USDC1 | GBP | EUR | AUD |
| --- | --- | --- | --- | --- | --- |
| US legal entities with US representatives | ✓ Supported | ✓ Supported | ✓ Supported | ✓ Supported | - Unsupported |
| US legal entities with international representatives | - Unsupported | ✓ Supported | - Unsupported | - Unsupported | - Unsupported |
| UK legal entities with UK representatives | ✓ Supported | - Unsupported | ✓ Supported | ✓ Supported | - Unsupported |
| [EU legal entities](https://docs.stripe.com/treasury.md#eu-countries) | ✓ Supported | - Unsupported | ✓ Supported | ✓ Supported | - Unsupported |
| International legal entities in eligible countries | - Unsupported | ✓ Supported | - Unsupported | - Unsupported | - Unsupported |
| AU legal entities | ✓ Supported | - Unsupported | ✓ Supported | ✓ Supported | ✓ Supported |

1 USDC is *generally available* (A release phase for products or features that are fully available to all Stripe accounts. Functionality is feature-complete, and future changes are handled through standard API version releases) in the US, and *private preview* (A release phase for products or features that are available by invitation, usually through a waitlist. Functionality might be incomplete, and breaking changes are likely) in other countries and regions. Check [stablecoin availability](https://docs.stripe.com/treasury/stablecoins.md#availability) for full details.

### Typical transaction times 

The time to complete a transfer varies by the currency and payment network.

| Currency | Required account details | Payment network | Completion time |
| --- | --- | --- | --- |
| USD | Routing and account numbers | ACH Credit | 0–2 business days 1 |
| International ACH Transaction (IAT) | 0–3 business days 1 |
| Fedwire | Same day 2 |
| RTP (US-only) | Minutes |
| GBP | Sort code and account number | Faster Payments (FPS) | Minutes |
| CHAPS | Same day |
| EUR | IBAN | SEPA Credit Transfer | Same day |
| SEPA Instant | Seconds |
| AUD | BSB and account number | BECS | 0–1 business days |
| NPP | Minutes |
| RTGS | Same day |

1. ACH cutoff time: 8:30 p.m. ET. Same-day ACH cutoff time: 1:00 p.m. ET 2. Fedwire cutoff time: 5:00 pm ET
