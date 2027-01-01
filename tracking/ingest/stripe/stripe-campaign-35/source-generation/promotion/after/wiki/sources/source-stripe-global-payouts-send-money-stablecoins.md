---
title: "November 2026 Global Payouts with stablecoins"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/send-money/stablecoins"
raw_files:
  - "stripe-global-payouts-send-money-stablecoins-2026-11-07.md"
tags: [stripe, global-payouts, stablecoins, money-management]
---

The November 7, 2026 guide describes two Stripe Treasury financial-account payout paths for US businesses, with separate wallet and bank preview access (raw lines 5–20 and 310–324).

## Public preview crypto wallet payouts

Pay an external wallet in one of more than 160 listed recipient markets using a USD or USDC funding balance. The guide excludes New York businesses from this availability statement and directs them to request access or a notification. Check the recipient's wallet, asset and network before submitting. The guide lists USDC over Arbitrum, Avalanche C-Chain, Base, Ethereum, Optimism, Polygon, Solana, Stellar and Tempo, and OUSD over Base, Ethereum, Solana and Tempo. It separately notes that Tempo transfers use USDC.e. The Dashboard path adds or reuses the recipient and their wallet, then selects that wallet and reviews the payout before submission (raw lines 9–76 and 144–308).

## API prerequisites and payout states

- The dated wallet walkthrough uses `Stripe-Version: 2026-10-28.preview` and minor units for `amount.value`. The API accepts sandbox secret keys in the guide. Live use requires a restricted key with Recipient Configuration, Money Management Payout Methods, Outbound Payments and Payout Intents **Write**, and Money Management Financial Accounts **Read** permissions for the standard integration (raw lines 89–101).
- Retrieve the funding FinancialAccount and request the recipient's `crypto_wallets` capability. Add a wallet using a hosted AccountLink or an OutboundSetupIntent when collecting the address yourself. Use the recipient's `acct_` ID in `Stripe-Context` for recipient-scoped calls. Provide name and address for asynchronous activation, observe the `v2.core.account[configuration.recipient].capability_status_updated` event, confirm the capability is `active`, and select a `cwa_` wallet method with `usage_status.payments=eligible` (raw lines 103–107).
- A PayoutIntent handles failed attempts on the same object and can be reviewed before sending with `confirmation_method=manual`. Each OutboundPayment is one attempt, with the caller handling retries and rerouting. For OutboundPayment, set `amount.currency` and `from.currency` to `usd` or `usdc` according to the funding balance and `to.currency` to `usdc` or `ousd` according to the recipient's asset. Stripe converts if these currencies differ (raw lines 78–87 and 108–113).
- Retrieve `latest_payout.outbound_payment` from the PayoutIntent or retrieve the OutboundPayment directly. `processing` holds funds in outbound pending balance. `posted` means funds left and Stripe submitted the payout on-chain, with wallet or network delays still possible. `failed` restores available funds before they leave. `returned` follows posting and returns funds in a separate transaction. The guide recommends monitoring signed `v2.money_management.outbound_payment` thin events with suffixes `.created`, `.posted`, `.failed` and `.returned`, then retrieving the complete API resource (raw lines 115–142).

## Private preview stablecoin-funded bank payouts

In the separate Dashboard path, select the recipient's external bank account and send from the stablecoin balance. Stripe converts the balance into supported fiat during payout and charges in the balance currency. The captured currency-to-network table includes ARS and COP via local bank transfer, BRL via Pix, EUR via SEPA, GBP via Faster Payments, MXN via SPEI, NGN via NIP, PHP via SWIFT and USD via ACH or Fedwire. Availability depends on account access and recipient country. The estimate can change at the exchange rate when the payout completes, and arrival depends on the destination and bank network. The bank section leaves the API sequence and any New York-specific access rule open (raw lines 310–376).

## Related Pages

- [[stripe]] and [[stripe-index#Money Management Outbound Payments API (v2)|Money Management v2 Outbound Payments index]]
- [[stripe-money-management-v2#Outbound Payments|Outbound Payments resources and states]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#Timing, risk and recipient setup|Global Payouts and Connect comparison]]

## Raw Sources

- [[raw/stripe-global-payouts-send-money-stablecoins-2026-11-07|November 2026 stablecoin payout guide]]
