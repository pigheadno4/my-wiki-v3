---
title: "Stripe — Store funds"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/store-funds"
raw_files:
  - "stripe-treasury-store-funds-2026-11-07.md"
tags: [stripe, treasury]
---

## Overview

The November 7, 2026 Treasury guide described how a business could configure fiat balances and, where eligible, store OUSD or USDC in its own financial account. It covered conversion rules, custody and accounting limitations (L7–L16, L37–L75, L97–L113).

## Key takeaways and detail locators

- The guide distinguished the payments balance from the financial account. For eligible businesses, payment proceeds settled in the financial account (L18–L35).
- The listed fiat currencies were USD, EUR and GBP. In Dashboard settings, businesses could select currencies under **Linked accounts and payouts** → **Settlement and transfer rules** → **Manage financial account currencies** and save. The option to add another currency disappeared once all available currencies were configured (L37–L53).
- Eligible businesses in supported countries could hold stablecoins even in some markets without fiat Treasury. Outside the United States, stablecoin balances were in private preview, with a link to request access. The guide referred readers elsewhere for country-specific release phases and did not specify the US phase (L12–L16, L85–L87).
- Businesses enabled OUSD or USDC separately in the same Dashboard settings. A financial account could combine multiple fiat balances with only one stablecoin storage currency at a time. USDC transfers on Tempo used USDC.e (L45, L55–L67).
- Funding could come from USDC or USDC.e received from a crypto wallet or from converting a supported fiat balance. Stripe converted mismatched incoming stablecoins to the selected storage currency first. Stored balances remained in the selected stablecoin without automatic conversion between OUSD and USDC. For fiat payouts, Stripe converted funds to the destination currency at payout time (L69–L75).
- The same supported assets and blockchain networks applied to funding and payouts. Country coverage differed for bank account and crypto wallet payouts. The guide linked to the transfer guide for asset, network, payout currency, bank rail and destination lists (L79–L95).
- Bridge had custody of both OUSD and USDC. The guide described both as pegged 1:1 to USD (L97–L99).
- Some third-party accounting integrations lacked OUSD or USDC transaction support. Exporting filtered financial account transactions as a CSV for import into accounting software was a possible workaround. The Dashboard export steps appear at L107–L113 (L101–L113).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-store-funds-2026-11-07|treasury/store-funds · 2026-11-07]]
