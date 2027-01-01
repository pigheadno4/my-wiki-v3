---
title: "Stripe — Transfer funds between accounts you own"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/transfer"
raw_files:
  - "stripe-treasury-transfer-2026-12-29.md"
  - "stripe-treasury-transfer-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Transfer funds

Stripe’s December 29, 2026 Treasury guide explains how to move funds between accounts you own, including financial accounts in different currencies, and schedule transfers from your payments balance. It directs third-party payments to Global Payouts.

- Use **Transfer** between financial accounts, even across currencies. For an exchange within one financial account, use the conversion flow. To fund a payments balance, use the Dashboard or `/v1/topups` with `financial_account_source`. US accounts must split USD transfers above 99,999,999 USD across requests (L19–53).
- Same-currency transfers to your own linked bank account are free and typically take 1–2 business days. Stripe applies the current exchange rate for conversions. The minimum is 0.01 USD, GBP or EUR, one API minor unit. Local transfers are capped at 1,000,000 in each sending currency and USD wires at 10,000,000 USD (L55–111).
- Moving a stablecoin balance was in US public preview and private preview in other eligible countries. Bank conversion estimates can change. Before sending to your own wallet, verify that the wallet or exchange accepts the asset on the chosen network. Unsupported deposits might never be credited or recovered. The Treasury table lists USDC.e on Tempo and USDC on eight other networks. Check Global Payouts separately for recipient wallets (L113–152, L170–216).

November 7, 2026 described a recurring target amount with remaining funds sent to an external account if linked. December 29, 2026 describes a percentage of each payout with the rest sent to your external bank account. Both retain the all-revenue option, daily, weekly or monthly schedules and a 1–2 business day delay for changes (Nov L209–227, Dec L218–236). December adds instructions for transfers between financial accounts and a wallet compatibility warning, and directs readers to separate Global Payouts asset guidance where November applied the same table (Nov L7–16, L132–146, L199–207, Dec L7–17, L49–53, L138–152, L204–216). The `/v1/topups` example drops the `2026-10-28.endive` header and the `/v2/money_management/outbound_transfers` example moves from `2026-10-28.preview` to `2026-12-16.preview` (Nov L36–45, L65–84, Dec L37–45, L71–90). These example edits establish no migration requirement.

Evidence — [[raw/stripe-treasury-transfer-2026-12-29|Transfer funds, December 29]] · December 29, 2026 L33–53 covers top-ups and transfers between financial accounts, L55–111 covers linked-bank transfers and limits, L113–216 covers stablecoin destinations, rails and wallet checks, and L218–236 covers recurring payout allocation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury guide described how businesses could move funds from their financial account to their own Stripe payments balance, linked bank account or crypto wallet, and schedule recurring transfers from their payments balance into their financial account. It directed businesses paying third parties to Global Payouts (L7–L16).

## Key takeaways and detail locators

- Businesses could fund refunds, disputes and connected-account transfers by moving funds from their financial account to their payments balance through the Dashboard or the Top-ups API. The example used `/v1/topups` with `2026-10-28.endive` and `financial_account_source`. The top-up object tracked transfer status. For US accounts, the single-transfer limit was 99,999,999 USD, with larger amounts split across requests (L20–L47).
- Same-currency transfers to the business’s own linked bank account were free and typically took 1–2 business days. Stripe applied the current exchange rate when converting currencies. The guide showed Dashboard steps and a `/v2/money_management/outbound_transfers` example using `2026-10-28.preview`, with the financial account as the source and a payout method as the destination (L49–L84).
- External bank transfers had a minimum of 0.01 in USD, GBP or EUR, equivalent to one API minor unit. Local transfers had a maximum of 1,000,000 in each sending currency. The USD wire maximum was 10,000,000 USD (L86–L105).
- Moving funds from a stablecoin balance was in public preview in the US and private preview in other eligible countries. Stripe converted bank payouts to local currency at the current exchange rate. Conversion estimates could differ from the completed amount. Wallet transfers delivered a stablecoin over a blockchain network. The asset table listed USDC.e on Tempo and USDC on the other eight listed networks (L109–L118, L132–L146, L165–L167).
- The bank payout table listed USD via ACH or wire, EUR via SEPA and MXN via SPEI. It marked BRL via PIX, GBP via FPS, ARS and COP via local bank transfer, PHP via SWIFT and NGN via NIP as private previews. The bank destination country list appeared separately (L148–L197).
- For an owned wallet, the Dashboard instructions used **Transfer**, selection or creation of an external account, review of details and costs, then confirmation. The wallet coverage section referred to third-party Global Payouts recipients and supplied no country list for owned wallets. Bank destinations, recipient coverage and eligibility to hold a stablecoin balance were separate questions (L120–L130, L199–L207).
- To schedule transfers into a financial account, the business selected that account, saved daily, weekly or monthly automatic payouts, then selected and saved the destination. It could transfer all revenue or specify a recurring target amount. With a target, remaining funds went to an external account if linked. **On** indicated an enabled schedule. Changes took 1–2 business days to take effect, and the status did not establish that funds had moved (L209–L227).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-transfer-2026-12-29|December 29, 2026 · Transfer funds]]

- [[raw/stripe-treasury-transfer-2026-11-07|treasury/transfer · 2026-11-07]]
