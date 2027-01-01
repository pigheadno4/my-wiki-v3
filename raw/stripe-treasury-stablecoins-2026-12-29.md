<!-- Source URL: https://docs.stripe.com/treasury/stablecoins -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stablecoins in Treasury

Receive, store, and send stablecoins using a financial account.

Your [financial account](https://docs.stripe.com/treasury.md) can hold a *stablecoin balance* (A Stripe balance held in OUSD or USDC stablecoin) in OUSD or USDC, both US dollar-backed stablecoins. It supports funding and money movement, including in markets where a *fiat balance* (A balance in a government-issued currency, such as USD, EUR, or GBP) isn’t available. With a stablecoin balance, you can [receive](https://docs.stripe.com/treasury/add-funds.md#add-from-a-crypto-wallet), [store](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances), [convert](https://docs.stripe.com/treasury/convert-funds.md#stablecoin-conversions), and [send](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts) funds.

## Availability 

Where you can send stablecoin funds depends on the destination:

- [Countries for stablecoin payouts to bank accounts](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#bank-payout-regions)
- [Countries for stablecoin payouts to crypto wallets](https://docs.stripe.com/treasury/transfer.md#pay-out-regions)

### United States  (Public preview)

In the United States, stablecoin balances are in [public preview](https://docs.stripe.com/release-phases.md). See [Stablecoin balances](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances).

### Other eligible countries  (Private preview)

Outside the United States, stablecoin balances are in [private preview](https://docs.stripe.com/release-phases.md) in the eligible business countries below. For the currencies you can add and hold in each case, see [Currency support](https://docs.stripe.com/treasury/add-funds.md#regional-availability). To request access to the preview, [use the request form](https://docs.stripe.com/treasury/stablecoins.md#request-access).

- AD
- AG
- AI
- AM
- AO
- AR
- AZ
- BA
- BB
- BH
- BJ
- BM
- BN
- BO
- BS
- BT
- BW
- BZ
- CL
- CM
- CO
- CR
- CV
- DJ
- DM
- DO
- EC
- FJ
- FM
- GA
- GG
- GM
- GN
- GQ
- GT
- GW
- GY
- HN
- IM
- JM
- JO
- KG
- KI
- KM
- KN
- KY
- KZ
- LC
- LK
- LR
- LS
- MC
- MD
- ME
- MG
- MH
- MN
- MR
- MS
- MU
- MV
- MW
- NA
- NR
- OM
- PA
- PE
- PG
- PW
- PY
- QA
- RS
- SA
- SB
- SC
- SL
- SM
- SN
- SR
- ST
- SV
- SZ
- TC
- TG
- TJ
- TL
- TM
- TO
- TR
- TT
- TV
- TZ
- UG
- UZ
- VA
- VC
- VG
- VN
- VU
- WS
- ZM

## Enable a stablecoin balance 

If your business is in an [eligible country](https://docs.stripe.com/treasury/stablecoins.md#availability), you can enable a stablecoin balance by adding OUSD or USDC as a currency on a financial account. In the Dashboard, go to the [Treasury](https://dashboard.stripe.com/treasury) page, [add a currency](https://docs.stripe.com/treasury/store-funds.md#add-currency) to the financial account, and select **OUSD** or **USDC**.

You can have only one financial account with a stablecoin balance per Stripe account. After you add a stablecoin to a financial account, you can’t remove the stablecoin from that account or close the account, even if the stablecoin balance is zero.

## How funds move 

Funds can move in and out of a stablecoin balance in the following ways:

- Inbound
  - Stablecoin funds directly from an external OUSD, USDC or USDC.e crypto wallet
  - Converted from a supported Stripe fiat balance, which you can fund from an external bank account or your Stripe payments balance
- Outbound
  - Stablecoin funds directly to an external OUSD, USDC or USDC.e crypto wallet
  - [As fiat to a bank account](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#bank-payout-regions) (Stripe converts your stablecoin to the local currency)
  - [Converted to a supported Stripe fiat balance](https://docs.stripe.com/treasury/convert-funds.md#stablecoin-conversions)
  - To fund card spend

You can’t move funds from an external fiat account directly to your Stripe stablecoin balance. You need to first move them to a Stripe fiat balance, then convert them to stablecoin. For how funds convert between OUSD and USDC, see [Stablecoin balances](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances).

An external bank account or Stripe payments balance funds a fiat balance, which a user can convert into an OUSD or USDC stablecoin balance. USDC or USDC.e from a crypto wallet funds the stablecoin balance. The user can send the balance as USDC or USDC.e to a crypto wallet, pay it out as fiat to a bank account, convert it to a supported fiat balance, or fund card spend. (See full diagram at https://docs.stripe.com/treasury/stablecoins)

```text
[External bank account] --> [Supported fiat balance]
[Stripe payments balance] --> [Supported fiat balance]
[Supported fiat balance] -- Convert --> [Stablecoin balance (OUSD or USDC)]
[Crypto wallet (OUSD, USDC or USDC.e)] --> [Stablecoin balance (OUSD or USDC)]
[Stablecoin balance (OUSD or USDC)] -- Convert --> [Supported fiat balance]
[Stablecoin balance (OUSD or USDC)] --> [Bank account (local currency)]
[Stablecoin balance (OUSD or USDC)] --> [Crypto wallet (OUSD, USDC or USDC.e)]
[Stablecoin balance (OUSD or USDC)] --> [Cards]
```

## Stablecoin functionality 

Support for specific stablecoin functionality varies by country, stablecoin type, and *blockchain network* (A network that moves cryptocurrency such as stablecoin. Stripe supports several networks, including Ethereum, Solana, and Tempo):

| Capability | Availability details |
| --- | --- |
| [Hold an OUSD or USDC balance in a financial account](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) | [Availability](https://docs.stripe.com/treasury/stablecoins.md#availability) |
| [Add funds from a crypto wallet](https://docs.stripe.com/treasury/add-funds.md#add-from-a-crypto-wallet) | [Currency support](https://docs.stripe.com/treasury/add-funds.md#regional-availability) |
| [Convert between a stablecoin balance and a fiat balance](https://docs.stripe.com/treasury/convert-funds.md#stablecoin-conversions) | Both balances in the same account |
| [Pay out a stablecoin balance to a bank account](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#bank-payout-regions) | [Bank payout countries](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#bank-payout-regions) |
| [Send a stablecoin balance to a crypto wallet](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts) | [Crypto wallet payout countries](https://docs.stripe.com/treasury/transfer.md#pay-out-regions) |
| [Issue cards backed by your stablecoin balance](https://docs.stripe.com/treasury/cards.md#stablecoin-cards) | Country-specific |
| [Earn rewards on a stablecoin balance](https://docs.stripe.com/treasury/balance-rewards.md) | United States |
| [Earn cashback on a stablecoin-backed card](https://docs.stripe.com/treasury/cashback.md#stablecoin-cashback) | United States |

Learn more about [availability](https://docs.stripe.com/treasury/stablecoins.md#availability) and [access](https://docs.stripe.com/treasury/stablecoins.md#request-access).

## Request access 

Use the form below if your business is in an [eligible country](https://docs.stripe.com/treasury/stablecoins.md#availability-other-countries) where stablecoin balances are in private preview. 

### Request access to stablecoin balances and stablecoin payouts

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/treasury/stablecoins" \
  -d '{"email": "EMAIL", "preview": "crypto_borderless_payouts_preview"}'
```
