---
title: "Connect Stablecoin Payouts"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/stablecoin-payouts"
raw_files:
  - "stripe-connect-stablecoin-payouts-2026-11-07.md"
tags: [stripe, connect, stablecoins, usdc, payouts, private-preview]
---

## November 2026 Connect stablecoin payouts

The November 7, 2026 [[stripe|Stripe]] guide describes stablecoin payouts in private preview for US-based Connect platforms, starting with USDC. The platform balance stays in fiat. Stripe handles conversion and payout. The glossary’s other stablecoins and network terms do not establish rollout of those options for this payout flow. [Raw lines 5–11.](../../raw/stripe-connect-stablecoin-payouts-2026-11-07.md#L5-L11)

### Preview access

Set up Connect, request preview access and wait for Stripe to respond before requesting the feature in the Dashboard. Complete the due-diligence questionnaire and additional requirements. The guide allows payouts after Stripe reviews and approves the information and uses **Crypto** active in Connect payment-method settings as a support signal. Its approximate two-business-day figure concerns hearing back on the initial request. It supplies no approval or payout interval. [Raw lines 13–19.](../../raw/stripe-connect-stablecoin-payouts-2026-11-07.md#L13-L19)

### Connected-account transfer and wallet payout

After platform opt-in and Express Dashboard enablement, a recipient can link a crypto wallet and set their default currency to USDC. Linking creates a USDC balance on the connected account, and funds paid out from that balance go to the linked wallet. The guide requires the Transfers API and describes USD transfers automatically converting to the recipient’s preferred currency. It gives no transfer request example, payout network matrix or processing result. [Raw lines 21–34.](../../raw/stripe-connect-stablecoin-payouts-2026-11-07.md#L21-L34)

The capture restricts recipients to individuals or sole proprietors in supported locations and excludes companies and nonprofits. It says individuals need Express Dashboard access and excludes New York and Hawaii from its dated roster. [Raw lines 27–106.](../../raw/stripe-connect-stablecoin-payouts-2026-11-07.md#L27-L106)

- [[source-stripe-global-payouts-send-money-link#November 2026 Stripe Global Payouts to Link]] — Link payout preview, recipient capability and grant scope.

## Related Pages

- [[stripe-stablecoin-payments#Connect|Stablecoins and Connect]]
- [[stripe-connect-transfers#Transfers|Connect Transfers API]]

## Raw Sources

- [[raw/stripe-connect-stablecoin-payouts-2026-11-07|November 7, 2026 Connect stablecoin payouts private-preview capture]]
