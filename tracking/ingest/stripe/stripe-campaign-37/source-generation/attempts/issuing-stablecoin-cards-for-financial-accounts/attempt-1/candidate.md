---
title: "Stripe Issuing — Stablecoin-backed cards for financial accounts"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards-for-financial-accounts"
raw_files:
  - "stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md"
tags: [stripe, issuing, stablecoins, financial-accounts, connect]
---

## Private-preview architecture

The November 7, 2026 [[stripe|Stripe]] guide describes prepaid or debit cards that draw from a stablecoin balance in each connected account’s own financial account. The private preview requires a Connect platform based in the United States or Europe and connected accounts in markets approved during platform onboarding. Contact Stripe Sales for access. The guide uses USDC in examples and USD for the cards. See the distinct [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|Bridge wallet architecture]], [[source-stripe-issuing-how-issuing-works#Card funding architectures|Issuing funding architectures]] and [[source-stripe-api-treasury-financial-accounts#Treasury v1 and v2 scope|Treasury API family scope]]. [November guide, lines 7–41](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L7-L41)

## Onboard and verify the account

Use Accounts v2 with `money_manager` and `card_creator`. The guide says to use `2026-09-30.preview` or later for this account flow. Request the storage capabilities for the selected stablecoin, outbound wallet transfers and commercial prepaid cards. Request the bank or crypto `received_credits` capability when using that respective direct deposit route. Collect the required information through API or Stripe-hosted onboarding. Stripe and Bridge verify it. Monitor `v2.core.account[configuration.money_manager].capability_status_updated` and `v2.core.account[configuration.card_creator].capability_status_updated`, or retrieve requirements and configurations. The readiness check in the USDC example requires empty `requirements.entries` and active inbound and outbound USDC storage, outbound crypto-wallet transfers and commercial Lead prepaid-card capabilities. Once active, create the v2 `storage` financial account for the intended currency. Set `Stripe-Context` to the connected account for financial-account creation. [November guide, lines 43–57](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L43-L57) · [Verification and storage, lines 136–174](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L136-L174)

## Fund and transfer

| Funding route | Operation in the USDC example |
| --- | --- |
| Platform funds | Fund the platform financial account with USD and make a v2 outbound payment to the connected financial account. Stripe converts the USD to USDC. |
| Direct connected-account bank transfer | Enable `received_credits.bank_accounts`, create a bank-account financial address in the connected-account context with `settlement_currency=usdc`, and receive USD transfers converted to USDC. |
| Direct connected-account wallet | Enable `received_credits.crypto_wallets`, create a crypto-wallet financial address in the connected-account context, then send USDC on the same network. |

The guide permits combining these paths and directs verifying the resulting balance in the connected-account context. For the first transfer to an owned external wallet, use a v2 Outbound Setup Intent to create the payout method, then a v2 Outbound Transfer from the connected storage balance. The guide also routes local-bank payouts to these API families and directs confirming available payout currencies. [Funding, lines 177–288](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L177-L288) · [Outbound transfer, lines 290–337](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L290-L337) · [Local payout scope, lines 38–41](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L38-L41)

## Issue cards and monitor changes

Use v1 Issuing with the previously provisioned v2 resources. Stripe supplies the platform program value after onboarding. The v1 Program example uses `2026-10-28.preview; issuing_program_beta=v2` and `Stripe-Account` for the connected account. The v1 Cardholder and Card examples likewise use `Stripe-Account`. For an individual, the guide lists full name, date of birth, authorized user terms acceptance, and a valid phone or email for digital wallets. Create the USD Card with `financial_account_v2` to choose the balance it draws from. Physical cards ship from the US. [November guide, lines 339–409](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L339-L409)

The guide specifies USD spending controls, no Stripe default daily limit for this integration, a fixed per-authorization limit and the most restrictive overlapping control. Confirm Apple Pay and Google Pay availability by market. The guide separately lists prerequisites for push provisioning. [November guide, lines 411–434](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L411-L434)

Use Transactions v2 to monitor card payments and transfers, and Received Debits v2 for spending. The examples use `Stripe-Context` and `2026-09-30.preview` for those v2 reads. The documented sandbox setup uses a **US platform account** configured through Stripe Sales and supports both API families. Purchases, refunds and disputes there are simulated. See [[stripe-issuing#Funding|Issuing funding]] for related models. [November guide, lines 436–466](../../raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07.md#L436-L466)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-for-financial-accounts-2026-11-07|November 7, 2026 stablecoin-backed cards for financial accounts]]
