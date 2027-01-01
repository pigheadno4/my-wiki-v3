---
title: "Stripe Global Payouts Recipient Countries and Currencies"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/recipient-countries"
raw_files:
  - "stripe-global-payouts-recipient-countries-2026-12-29.md"
  - "stripe-global-payouts-recipient-countries-2026-11-07.md"
tags: [stripe, global-payouts, recipient-countries, currencies]
---

## December 29, 2026 · Supported recipient countries

Stripe’s December 29 Global Payouts table adds 14 recipient countries in private preview and adds BDT for Bangladesh. It specifies that only US senders can use Pix for Brazil.

- US and UK senders can look up the recipient country and currency. Request access to send currencies in the **Private preview currencies** column through the API.
- Payout methods, arrival times and limits depend on both countries and the currency. Consult the separate recipient requirements guide for information to collect. Crypto-wallet payouts use a different country list.

> [!warning] Contradiction
> On December 29, 2026, Recipient requirements lists Bangladesh BDT for local bank and wire payouts and Brazil BRL for Pix without private-preview markers (lines 15, 35–36 and 44). Supported recipient countries places both currencies in private preview (lines 17, 44 and 51). The discrepancy remains unresolved. Request API preview access for both currencies. Only US senders can use Pix for Brazil.

The November 7, 2026 table listed 107 countries, with USD alone in private preview for Bangladesh and BRL in private preview for Brazil without a Pix qualification (lines 31–139, especially 42 and 48). The December 29, 2026 table lists 121 countries. All 14 additions are private preview only. Bangladesh adds BDT alongside USD, and Brazil’s BRL entry specifies US senders only for Pix (lines 31–153, especially 44 and 51). Both captures retain the US and UK sender scope and API preview access instructions (lines 9–21 in each).

Evidence — [[raw/stripe-global-payouts-recipient-countries-2026-12-29|Supported recipient countries, December 29]] · December 29, 2026, Supported recipient countries lines 9–21 for scope and access, 31–153 for the country and currency table, especially 44 for Bangladesh and 51 for Brazil. Compare Recipient requirements on December 29, 2026, lines 15, 35–36 and 44.

Related December 29 guidance — [[source-stripe-global-payouts-recipient-requirements#December 29, 2026 · Recipient requirements|Recipient requirements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 recipient countries and currencies

The November 7 Global Payouts country table lists recipient countries and receiving currencies for both US and UK senders. Use the [dated recipient table](../../raw/stripe-global-payouts-recipient-countries-2026-11-07.md#L31-L139) for an exact country and currency lookup. The table separates **Currencies** and **Private preview currencies**. Australia, for example, lists AUD in the first column and USD in private preview. Finland lists EUR and USD in the first column. China's listed CNY and USD and Argentina's listed ARS appear only in the preview column (raw lines 9–17, 31–53 and 67–68).

## Private preview and related payout scopes

The guide says currencies in the private-preview column are available through the API and directs interested businesses to request access. The email form is an access request. The guide gives no account-specific approval or eligibility result (raw lines 15–29).

For a specific sender, recipient and currency, use the separate guides for available methods, arrival and limits, and the information to collect from recipients. Crypto-wallet payouts have a separate recipient country set (raw lines 9–13).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-global-payouts#November 2026 Stripe Global Payouts overview]]
- [[source-stripe-global-payouts-payout-methods#November 2026 sender rails and capabilities]]
- [[source-stripe-global-payouts-recipient-requirements#November 2026 Global Payouts recipient requirements]]
- [[source-stripe-global-payouts-send-money-stablecoins#Public preview crypto wallet payouts]]
- [[source-stripe-api-v2-core-accounts-object#May 2026 preview Global Payouts recipient expansion]]

## Raw Sources

- [[raw/stripe-global-payouts-recipient-countries-2026-12-29|December 29, 2026 · Supported recipient countries]]

- [[raw/stripe-global-payouts-recipient-countries-2026-11-07|November 2026 recipient country and currency table]]
