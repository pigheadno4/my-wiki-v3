<!-- Source URL: https://docs.stripe.com/global-payouts/send-money/stablecoins -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Send payouts with stablecoins

Send payouts to your recipients' crypto wallets, or send payouts from your stablecoin balance to bank accounts in local currency.

Use your financial account in [Stripe Treasury](https://docs.stripe.com/treasury.md) to send payouts with *stablecoins* (A cryptocurrency pegged to a fiat currency or other asset to limit volatility. Stripe supports OUSD and USDC for stablecoin balances, although transfers on the Tempo network use USDC.e) in the following ways:

- **Send payouts to crypto wallets**: Pay recipients from your financial account over a supported blockchain network.
- **Send your stablecoin balance to bank accounts**: Pay recipients from your stablecoin balance. Stripe converts the funds to a supported fiat currency and sends them to the recipient’s bank account.

> #### Availability for businesses in the US
> 
> Payouts with stablecoins are available only to businesses located in the US. If your business is in another country, see [Payout methods and limits](https://docs.stripe.com/global-payouts/payout-methods.md) for the payout methods available to you.

## Send payouts to crypto wallets (Public preview)

Send payouts from your financial account to your recipients’ external crypto wallets in [more than 160 markets](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#recipient-countries). Recipients receive stablecoins over a supported blockchain network. You can fund payouts from a USD, USDC or OUSD balance in your financial account.

### Get access to crypto wallet payouts for businesses located in New York.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/global-payouts/send-money/stablecoins" \
  -d '{"email": "EMAIL", "preview": "global_payouts_stablecoin_preview"}'
```

You can send the following stablecoins over these blockchain networks:

| Stablecoin | Supported networks |
| --- | --- |
| USDC | Arbitrum, Avalanche C-Chain, Base, Ethereum, Optimism, Polygon, Solana, Stellar, and Tempo |
| OUSD | Base, Ethereum, Solana, and Tempo |

> #### Availability for businesses in New York
> 
> Crypto wallet payouts are available to businesses in the US, except businesses located in New York. If your business is in New York, [sign up to get notified when it’s available](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#global_payouts_stablecoin_preview).

### Confirm stablecoin and network support

Before sending funds, confirm that the receiving wallet or exchange accepts the selected stablecoin on the selected network. Unsupported deposits might not be credited or recoverable.

#### Dashboard

### Add the recipient’s wallet 

Create a recipient and add their crypto wallet as a payout method:

1. Go to [Recipients](https://dashboard.stripe.com/global-payouts/recipients).
2. Click **Add recipient**.
3. Enter the recipient’s email and country.
4. Enter the required recipient information and add their crypto wallet details.

You can reuse the recipient’s information for future payouts. To learn which information you need to collect, see [recipient requirements](https://docs.stripe.com/global-payouts/recipient-requirements.md#stablecoin-payouts).

### Send the payout 

After you create the recipient and add their wallet address:

1. Go to [Payouts](https://dashboard.stripe.com/global-payouts/payouts).

2. Click **Send**.

3. Select the recipient.

4. Enter the amount you want to send.

5. Choose the recipient’s crypto wallet payout method and destination currency.

6. Click **Continue** and confirm the payout details.

   > #### Confirm stablecoin and network support
   > 
   > Confirm that the receiving wallet or exchange accepts the selected stablecoin on the selected network. Unsupported deposits might not be credited or recoverable.

7. Click **Submit**.

Before you submit the payout, check that the destination wallet, stablecoin, and blockchain network match the recipient’s intended destination. Stripe charges you in your balance’s currency.

### Track the payout 

Crypto wallet payouts typically arrive within minutes, but network conditions can delay final receipt. Track the payout’s status on the [Payouts](https://dashboard.stripe.com/global-payouts/payouts) page. See [Monitor and manage payouts](https://docs.stripe.com/global-payouts/manage-payouts.md#view-payout-status).

#### API

You can use either the [Payout Intents API](https://docs.stripe.com/api/v2/money-management/payout-intents.md) or the [Outbound Payments API](https://docs.stripe.com/api/v2/money-management/outbound-payments.md) to send funds from your financial account to a recipient’s crypto wallet.

Choose the API based on the payout lifecycle you need:

- **Payout Intents API (recommended)**: A PayoutIntent guides the payout from review to sending, and handles failed payout attempts on the same object. To review each payout before Stripe sends it, set `confirmation_method` to `manual`.
- **Outbound Payments API**: Each OutboundPayment is a single payout attempt. Use it if you handle retries and rerouting yourself.

Both APIs use the same financial account, recipient, and crypto wallet payout method setup.

### Use API keys

Sandbox secret keys work with the Global Payouts APIs, but full-access keys don’t work in live mode. For live requests, use a secret key with limited permissions. To get started, [create a secret key](https://dashboard.stripe.com/apikeys/create) and in **Start with a template**, under **Money movement**, select **Send payouts to recipients**.

The key needs these permissions. If you build a custom key, or the template doesn’t include one of them, add it before you create the key:

- `Recipient Configuration: Write`
- `Money Management Financial Accounts: Read`
- `Money Management Payout Methods: Write`
- `Money Management Outbound Payments: Write`
- `Money Management Payout Intents: Write`

### Send the payout with the API 

Set the `Stripe-Version` header to the latest preview API version (2026-12-16.preview) for requests in this flow. Amounts in the `amount.value` property use the currency’s minor unit. For example, `100` represents 1.00 USD, and `1000000` represents 1.00 USDC.

1. Retrieve the funding [FinancialAccount](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) and save its `fa_` ID.
2. Create a recipient [Account](https://docs.stripe.com/api/v2/core/accounts.md) with the `crypto_wallets` capability requested.
3. Add the recipient’s wallet. Use Stripe-hosted onboarding with an [AccountLink](https://docs.stripe.com/api/v2/core/account-links.md), or create an [OutboundSetupIntent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents.md?api-version=preview) if you collect the wallet address in your own flow. For recipient-scoped requests, set the `Stripe-Context` header to the recipient’s `acct_` ID.
4. Confirm that `configuration.recipient.capabilities.crypto_wallets.status` is `active`. The capability can’t become active until you provide the recipient’s name and address. See [recipient requirements](https://docs.stripe.com/global-payouts/recipient-requirements.md#stablecoin-payouts). Stripe verifies capabilities asynchronously, so listen for the [v2.core.account[configuration.recipient].capability_status_updated](https://docs.stripe.com/api/v2/core/accounts/event-types.md#v2_accounts_event_types-v2.core.account%5Bconfiguration.recipient%5D.capability_status_updated) webhook to learn when the status changes.
5. List the recipient’s [payout methods](https://docs.stripe.com/api/v2/money-management/payout-methods.md?api-version=preview). Select a crypto wallet payout method with `usage_status.payments` set to `eligible`, and save its `cwa_` ID.
6. Send the payout using one of the following APIs:
   - **Payout Intents API**: Create a PayoutIntent with the funding financial account, recipient, crypto wallet payout method, and destination currency. To review the payout before Stripe sends it, set `confirmation_method` to `manual`, then [confirm the PayoutIntent](https://docs.stripe.com/global-payouts/send-money.md?dashboard-or-api=api#review-payout-intent-details-and-fees) when you’re ready to send it.
   - **Outbound Payments API**: Create an OutboundPayment. Set `amount.currency` and `from.currency` to the currency of the balance you’re paying from (`usd` or `usdc` or `ousd`), set `to.currency` to the stablecoin the recipient receives (`usdc` or `ousd`), and provide the funding financial account, recipient, and payout method IDs.
7. Save the returned object’s ID to monitor the payout.

If the funding currency differs from the stablecoin the recipient receives, Stripe converts the funds. Stripe then submits the payout to the selected blockchain network. Before you create or confirm the payout, verify the wallet address and blockchain network with the recipient.

### Track the payout with the API 

Crypto wallet payouts typically arrive within minutes, but network conditions can delay final receipt. To track a payout, retrieve the object you created:

- **Payout Intents API**: Retrieve the PayoutIntent and inspect its latest payout in `latest_payout.outbound_payment`.
- **Outbound Payments API**: Retrieve the OutboundPayment.

The OutboundPayment can have the following statuses:

| Status | Description |
| --- | --- |
| `processing` | Stripe accepted the payout and holds the funds in the outbound pending balance. |
| `posted` | The funds left the financial account and Stripe submitted the payout on-chain. The recipient’s wallet or network might still delay availability. |
| `failed` | The payout failed before funds left the financial account. Stripe returns the funds to the available balance. |
| `returned` | The payout posted but didn’t reach the destination. Stripe returns the funds in a separate transaction. |

Use [webhooks](https://docs.stripe.com/webhooks.md) to monitor status changes instead of polling. If you use the Payout Intents API, listen for the PayoutIntent events described in [Send payouts](https://docs.stripe.com/global-payouts/send-money.md?dashboard-or-api=api&payout-api=payout-intents#payout-intent-events). If you use the Outbound Payments API, listen for at least the following events:

- `v2.money_management.outbound_payment.posted`
- `v2.money_management.outbound_payment.failed`
- `v2.money_management.outbound_payment.returned`
- `v2.money_management.outbound_payment.under_review`

If you cancel payouts, also listen for `v2.money_management.outbound_payment.canceled`. The `v2.money_management.outbound_payment.created` and `v2.money_management.outbound_payment.updated` events are optional.

V2 APIs send thin events, so retrieve the related API resource to get the complete object. See [V2 events](https://docs.stripe.com/api/v2/core/events.md). Verify webhook signatures to confirm that events came from Stripe. See [verify events](https://docs.stripe.com/webhooks.md#verify-events).

### Test payouts to crypto wallets 

Use the sandbox wallet addresses in [Test payouts](https://docs.stripe.com/global-payouts/testing.md) to simulate successful and failed payouts to crypto wallets.

### Supported recipient countries 

You can send payouts to the crypto wallets of recipients in the following countries and regions:

- AD
- AE
- AG
- AM
- AO
- AR
- AT
- AU
- AZ
- BA
- BB
- BE
- BG
- BH
- BJ
- BN
- BO
- BR
- BS
- BT
- BW
- BZ
- CA
- CH
- CI
- CL
- CM
- CO
- CR
- CV
- CY
- CZ
- DE
- DJ
- DK
- DM
- DO
- EC
- EE
- EG
- ES
- FI
- FJ
- FM
- FR
- GA
- GB
- GE
- GG
- GH
- GI
- GM
- GN
- GQ
- GR
- GT
- GW
- GY
- HK
- HN
- HR
- HT
- HU
- ID
- IE
- IL
- IM
- IN
- IS
- IT
- JE
- JM
- JO
- JP
- KE
- KG
- KH
- KI
- KM
- KN
- KR
- KW
- KY
- KZ
- LA
- LC
- LI
- LK
- LR
- LS
- LT
- LU
- LV
- MA
- MC
- MD
- ME
- MG
- MN
- MR
- MT
- MU
- MV
- MW
- MX
- MY
- MZ
- NA
- NG
- NL
- NO
- NR
- NZ
- OM
- PA
- PE
- PG
- PH
- PL
- PT
- PW
- PY
- QA
- RO
- RS
- RW
- SA
- SB
- SC
- SE
- SG
- SI
- SK
- SL
- SM
- SN
- SR
- ST
- SV
- SZ
- TG
- TH
- TJ
- TL
- TM
- TO
- TR
- TT
- TV
- TZ
- UG
- US
- UY
- UZ
- VA
- VC
- VN
- VU
- WS
- ZA
- ZM

## Send your stablecoin balance to bank accounts (Private preview) 

Send funds from your stablecoin balance to a recipient’s external bank account in local currency. Stripe converts your stablecoins to the payout currency and sends the payout over local bank networks. This feature is in private preview. [Request access](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#global_payouts_stablecoin_bank_payouts_preview).

### Get access to stablecoin balance payouts to bank accounts with Global Payouts.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/global-payouts/send-money/stablecoins" \
  -d '{"email": "EMAIL", "preview": "global_payouts_stablecoin_bank_payouts_preview"}'
```

### Supported countries and regions for stablecoin payouts to bank accounts

- AE
- AG
- AR
- AT
- AU
- BD
- BE
- BO
- BR
- BZ
- CA
- CH
- CL
- CO
- CR
- CY
- DE
- DK
- EC
- EE
- EG
- ES
- FI
- FJ
- FR
- GB
- GR
- GT
- HK
- HN
- ID
- IE
- IL
- IN
- IT
- JM
- KR
- KY
- LC
- LI
- LK
- LT
- LU
- LV
- MT
- MX
- MY
- NG
- NI
- NL
- NO
- NZ
- PE
- PH
- PK
- PL
- PT
- RO
- SA
- SE
- SG
- SI
- SK
- SV
- TH
- TR
- US
- UY
- UZ

Availability depends on your account’s access and the recipient’s country. Before you send a payout, confirm that the destination supports the payout method you intend to use.

### Currency conversion and exchange rates

When a payout requires currency conversion, Stripe shows an estimate of the amount the recipient receives in their currency when you start the payout. The final amount might change based on the exchange rate when the payout completes. Review the payout details before you send the payout. For fees, see [Global Payouts pricing](https://stripe.com/pricing#global-payouts).

### Add the recipient’s bank account

Create a recipient and add their bank account as a payout method:

1. Go to [Recipients](https://dashboard.stripe.com/global-payouts/recipients).
2. Click **Add recipient**.
3. Enter the recipient’s email and destination country.
4. Select **Company** or **Individual** as the recipient type.
5. Enter the required recipient information and bank account details.

Required information and available payout methods depend on the recipient’s country and business type. See [Create recipients](https://docs.stripe.com/global-payouts/recipient-creation.md).

### Send the payout 

After you create the recipient and add their bank account:

1. Go to [Payouts](https://dashboard.stripe.com/global-payouts/payouts).
2. Click **Send**.
3. Select the recipient.
4. Enter the amount you want to send.
5. Choose the recipient’s bank account payout method.
6. Click **Continue** and check the payout details.
7. Click **Submit**.

Stripe converts your stablecoin funds as part of the payout, so you don’t need to convert your balance to fiat before you send it. Stripe charges you in your balance’s currency.

### Track the payout 

Track the payout’s status on the [Payouts](https://dashboard.stripe.com/global-payouts/payouts) page. Arrival time depends on the destination and bank network, and differs from the timing for payouts to crypto wallets. See [Payout methods and limits](https://docs.stripe.com/global-payouts/payout-methods.md).

## See also

- [Stablecoin payout recipient requirements](https://docs.stripe.com/global-payouts/recipient-requirements.md#stablecoin-payouts)
- [Monitor and manage payouts](https://docs.stripe.com/global-payouts/manage-payouts.md)
