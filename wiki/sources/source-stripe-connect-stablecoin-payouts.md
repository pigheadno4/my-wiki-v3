---
title: "Connect Stablecoin Payouts"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/stablecoin-payouts"
raw_files:
  - "stripe-connect-stablecoin-payouts-2026-12-29.md"
  - "stripe-connect-stablecoin-payouts-2026-11-07.md"
tags: [stripe, connect, stablecoins, usdc, payouts, private-preview]
---

## December 29, 2026 · Stablecoin payouts for Connect

Stripe converts USD sent by an eligible US Connect platform into USDC that connected accounts can hold or pay out to a compatible wallet or supported local bank account. The December 29, 2026 guide describes a private preview with manual access review.

- Submit your email to request access. Submission does not enable the preview. Confirm supported destinations and complete any required onboarding with Stripe before going live. Ask Stripe to enable starred countries for onboarding and local currency for bank payouts. The bank column covers Stripe-hosted onboarding, Connect embedded components and the Express Dashboard. If using the API, confirm country coverage and enablement with Stripe even for a “Yes” entry.
- Express and Custom accounts require the full service agreement. Use separate charges and transfers or destination charges without `on_behalf_of`. Direct charges and Instant Payouts are unsupported. For manual payouts, the platform can initiate through the API for Custom accounts and the holder can initiate through the Express Dashboard or an embedded payouts component for Express accounts. Before a wallet payout, verify that the address and network match the intended destination. Stripe converts USDC to local currency for supported bank payouts.

Both captures describe a US Connect private preview with Stripe handling conversion. November 7, 2026 specified a sales request, Dashboard application and approval, wallet linking, mandatory Transfers API use and a country roster for individuals or sole proprietors excluding New York and Hawaii (lines 9–19, 23–38, 40–106). December 29, 2026 describes manually reviewed email requests, Express and Custom account rules, supported charge types and separate wallet and bank coverage with enablement conditions (lines 9–15, 19–36, 40–146, 148–150). The revised guide does not establish that earlier recipient restrictions were lifted.

Evidence — [[raw/stripe-connect-stablecoin-payouts-2026-12-29|Stablecoin payouts for Connect, December 29]] · December 29, 2026 lines 9–22 for onboarding and conversion, 24–36 for charge types and manual payout initiation, 40–146 for destination coverage and 148–158 for preview requests.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-stablecoin-payouts-2026-12-29|December 29, 2026 · Stablecoin payouts for Connect]]

- [[raw/stripe-connect-stablecoin-payouts-2026-11-07|November 7, 2026 Connect stablecoin payouts private-preview capture]]
