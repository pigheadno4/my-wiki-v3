---
title: "Stripe — Convert funds"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/convert-funds"
raw_files:
  - "stripe-treasury-convert-funds-2026-11-07.md"
tags: [stripe, treasury]
---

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

- [[raw/stripe-treasury-convert-funds-2026-11-07|treasury/convert-funds · 2026-11-07]]
