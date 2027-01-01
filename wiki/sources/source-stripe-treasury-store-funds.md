---
title: "Stripe — Store funds"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/store-funds"
raw_files:
  - "stripe-treasury-store-funds-2026-12-29.md"
  - "stripe-treasury-store-funds-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Store funds

Businesses can manage currencies separately for each Stripe financial account. Only one financial account per Stripe account can hold a stablecoin balance, and enabling it prevents both stablecoin removal and account closure even at zero balance.

- In Treasury, choose **Add account or currency** → **New currency** → **Add currency** → **Continue**, select the financial account and currencies, then click **Add**. Fiat choices are USD, EUR and GBP. Eligible businesses in supported countries can separately enable OUSD or USDC. Outside the US, stablecoin balances were in private preview (L29–L51, L87–L97, L122–L124).
- Removal requires multiple currencies. Remove other currencies before the primary currency. Bank account currencies and stablecoins cannot be removed. Convert or transfer remaining funds to zero the currency balance and update or cancel scheduled or recurring payments in that currency or they fail. Adding the currency back to the same account restores its financial address (L53–L73).
- To close an eligible financial account, remove all but one currency, transfer remaining funds to another account, then choose **More** → **Close account** and confirm with **Delete account**. Closure may be unavailable for the only open financial account (L75–L85).

November 7, 2026 directed readers to **Settlement and transfer rules** to add fiat currencies or enable a stablecoin and linked elsewhere for direct conversions (L37–L77). December 29, 2026 documents multiple financial accounts, moves currency selection to Treasury, adds removal and closure instructions, specifies the Stripe-wide account limit and permanent effects of enabling a stablecoin, and gives the two-currency prerequisite and Dashboard conversion steps (L9–L22, L29–L97, L109–L115). Both captures allow one stablecoin storage currency per financial account alongside multiple fiat balances and describe the same funding, storage and fiat payout conversion rules (November L57–L75, December L89–L105).

Evidence — [[raw/stripe-treasury-store-funds-2026-12-29|Store funds, December 29]] · Manage currencies, L29–L85. Stablecoin balances and direct conversion, L87–L115. Country restrictions, networks, payout destinations and custody, L122–L136. Accounting compatibility and CSV export, L138–L150.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-store-funds-2026-12-29|December 29, 2026 · Store funds]]

- [[raw/stripe-treasury-store-funds-2026-11-07|treasury/store-funds · 2026-11-07]]
