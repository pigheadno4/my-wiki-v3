---
title: "Stripe — Fund your financial account"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/add-funds"
raw_files:
  - "stripe-treasury-add-funds-2026-11-07.md"
tags: [stripe, treasury]
---

## Overview

The November 7, 2026 guide described how a business could fund its own financial account from settled Stripe payments, its crypto wallet or an external bank account. It covered Dashboard and API procedures, regional eligibility, transfer timing and reconciliation. Adding funds required administrator access, and funding options depended on business location (L5–L24, L290–L317, L321–L355).

## Key takeaways and detail locators

- **Payments balance.** After the first successful live payment, the guide allowed 7–14 days for the first transfer, depending on industry, country and risk. Subsequent transfers were described as instant. The Dashboard supported one-time transfers and, with an automatic payout schedule, recurring transfers of a target amount or all settled funds (L26–L38, L79–L91).
- **One-time API transfer.** The example checked available funds with `/v1/balance`, selected a financial account using the v2 API or Dashboard, then created a `/v1/payouts` payout with the account ID in `payout_method` and an amount no greater than the available payments balance. The v2 examples used `2026-10-28.preview`. Global Payouts required an account of type `storage`. A `balance_transfer` ReceivedCredit linked back to the payout through `balance_transfer.payout` (L40–L77).
- **Crypto wallet.** Eligible businesses could fund their stablecoin balance from their own wallet. Moving funds to fiat required a separate conversion. The deposit address and asset had to match the selected network, with USDC.e on Tempo and USDC on the other supported networks. The guide estimated minutes for wallet transfers (L19–L22, L93–L108).
- **Bank push.** The business initiated the transfer at its bank using details obtained from the Dashboard or API. Mismatched personal, business or contact information could delay or prevent funding. The preview v2 API used the destination account ID and receiving currency to create a bank financial address. Each currency supported one domicile, used by default if omitted. The guide placed EUR addresses in Germany (L110–L138).
- **Financial addresses.** The default limit was one active address per financial account per currency, including addresses being created. At the limit, the guide directed readers to retrieve an existing active or pending address. Activation changed `pending` to `active` and triggered `v2.money_management.financial_address.activated` (L139–L162). Retrieval returned the full account number or IBAN by default. The guide distinguished receiving and settlement currencies and said they matched at capture. It listed the USD, GBP and EUR credential fields at L164–L172.
- **Bank pull.** Pulls initiated by the business through Stripe required a verified bank account and did not support recurring transfers. The instructions covered US ACH debit. UK Bacs Direct Debit required contacting a Stripe representative to confirm eligibility and request private preview access. US ACH debit limits were USD 50,000 per transfer and USD 100,000 per rolling seven days, with potentially higher account-specific limits. Multiple transfers in a day could exceed the individual transfer limit in aggregate if each transfer and the rolling total stayed within the account’s limits (L180–L192).
- **Verification and settlement.** The guide recommended instant verification through Financial Connections. Manual `ACCTVERIFY` microdeposits appeared within 1–2 business days, separate from the estimated 3–5 business days for a pull. The Dashboard used a linked account. The preview v2 InboundTransfer request body used the verified US bank account ID in `from.payment_method` and the destination account ID in `to.financial_account` (L21–L22, L194–L216, L218–L269).
- **Debit lifecycle.** The guide distinguished queued and processing debits, bank confirmation (`bank_debit_succeeded`), funds availability (`available`) and failure (`bank_debit_failed`). A bank could return a debit days after initial success (`bank_debit_returned`). The Dashboard timeline and webhook event table covered tracking these stages (L271–L288).
- **Reconciliation.** The Dashboard showed transaction timelines, IDs and itemized receipts. The API exposed funding status and a receipt URL on the InboundTransfer or ReceivedCredit. The Transactions GET request used the funding ID as the `flow` query parameter. One attempt could produce separate funds and fee transactions, each `pending`, `posted` and available, or `void`. For bank pushes, `amount` recorded the credit and `amount_received` recorded what the bank sent. The ReceivedCredit also identified the originating bank account and network (L290–L317).
- **Currency eligibility.** The table listed USD, USDC, GBP and EUR for US entities with US representatives. It listed only USDC for US entities with international representatives and for international entities in eligible countries. UK entities with UK representatives supported USD, GBP and EUR. Australian entities supported those three currencies plus AUD. This guide’s USDC footnote described general availability in the US and private preview elsewhere (L321–L335).
- **Typical bank timing.** The network table qualified the general 0–2 business day push estimate. USD ACH Credit took 0–2 business days and international ACH took 0–3. Fedwire was same day and US-only RTP took minutes. The listed ET cutoffs were 8:30 p.m. for ACH, 1:00 p.m. for same-day ACH and 5:00 p.m. for Fedwire. GBP, EUR and AUD network estimates ranged from seconds for SEPA Instant to 0–1 business days for BECS (L21–L24, L337–L355).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-add-funds-2026-11-07|treasury/add-funds · 2026-11-07]]
