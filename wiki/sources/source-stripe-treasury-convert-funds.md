---
title: "Stripe — Convert funds"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/convert-funds"
raw_files:
  - "stripe-treasury-convert-funds-2026-12-29.md"
  - "stripe-treasury-convert-funds-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Convert funds between currencies

Stripe converts funds within a payments balance or one financial account. It debits the source currency, applies the mid-market exchange rate and a conversion fee, then credits the destination currency, which becomes available immediately upon completion (L9–L11).

- Use **Balances > Convert**, select a supported currency pair, enter the amount and click **Submit**. Use **Transfer funds** to move money between financial accounts even when currencies differ (L13, L29–L40).
- The source funds must have settled. Some available payments balance funds may still be ineligible. Switching to manual payouts can keep funds available for conversion. To retain daily automatic payouts, consider setting a minimum balance (L50–L52).
- Stablecoin and fiat conversions require supported currencies held in a financial account. USD conversions with OUSD or USDC involve no foreign exchange. Other supported stablecoin and fiat pairs use the current exchange rate (L54–L58).

On November 7, 2026, the guide directed users to **Treasury > Convert**, listed pricing and limits inline and described private previews for the API and embedded currency management (L9, L27–L39, L41–L817, L823–L839). On December 29, 2026, it directed users to **Balances > Convert**, distinguished conversion from transfers between accounts and warned that some available payments balance funds may be ineligible. It linked to separate pricing, API, connected-account and agent guidance without establishing a change in rates, limits or preview access (L9–L13, L29–L52). The listed regions and stablecoin exchange-rate rules stayed the same (November 7 L13–L25, L843–L845 and December 29 L15–L27, L54–L58).

Evidence — [[raw/stripe-treasury-convert-funds-2026-12-29|Convert funds between currencies, December 29]] · L9–L13 for conversion versus transfer, L15–L40 for regions, prerequisites and Dashboard steps, L42–L58 for other routes, eligibility and stablecoin conversions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury guide described instant conversion of balances accrued through multi-currency settlement or financial account funding. Businesses could convert funds in the Dashboard or through a private-preview API, with converted funds immediately available in their balance (L5–L11).

## Key takeaways and detail locators

- The guide listed instant currency conversion in AU, CA, CH, EU, GB, LI, NO, SG and US. These locations described conversion availability only (L13–L25).
- In the Dashboard, users opened Treasury, selected **Convert**, chose the currencies and amount, then clicked **Submit** (L27–L35).
- Only settled, available funds qualified. Daily automatic payouts affected the amount available. The guide suggested switching to manual payouts or setting a minimum balance to retain daily payouts (L819–L821).
- Stripe applied the higher applicable rate for the currency pair. The country tables listed 0.5% of the converted amount except in Singapore, where most listed currencies carried 0.35% and DKK, NOK and SEK carried 0.5% (L37–L39, L41–L642, L644–L660, L662–L811).
- Daily limits depended on the destination currency, country and balance type. Financial account limits were 1,000,000 USD or equivalent. Many payments balance limits were 50,000 USD or equivalent, with higher limits for specific destinations (L41–L811, L815–L817).
- Payments balance examples included 1,450,000 AUD in Australia, 1,400,000 CAD in Canada, 900,000 EUR in Austria and 1,300,000 SGD in Singapore (L41–L45, L59–L68, L128–L136, L644–L660). Switzerland and the UK each listed 750,000 GBP for conversion into GBP. The US listed 1,000,000 USD for conversion into USD (L754–L764, L777–L787, L800–L811).
- The minimum depended on the source currency. Most required one major currency unit, with minimums of 5 HUF and 200 JPY. The guide provided a contact for higher daily limits or additional currencies (L813–L817).
- A separate Connect private preview covered embedded currency management. Platforms could allow connected accounts to receive, settle and convert currencies through the Express Dashboard or Balances embedded component. The registration example showed an email request for preview access only (L823–L839).
- Stablecoin-to-fiat conversion in either direction required a financial account that supported both balances. USD conversions with OUSD or USDC involved no foreign exchange because both stablecoins were pegged to USD. Other supported stablecoin and fiat pairs used the prevailing exchange rate (L841–L845). The Dashboard steps appear at L849–L853.
- A financial account held only one stablecoin as its storage currency at a time. Direct OUSD-to-USDC conversion in either direction was unavailable through this flow. Stripe automatically converted a different stablecoin used for funding or payout at transfer time. Stripe also converted stablecoin payouts to bank accounts denominated in another currency (L847, L855).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-convert-funds-2026-12-29|December 29, 2026 · Convert funds between currencies]]

- [[raw/stripe-treasury-convert-funds-2026-11-07|treasury/convert-funds · 2026-11-07]]
