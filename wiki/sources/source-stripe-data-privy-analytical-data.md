---
title: "November 2026 Stripe Privy Analytical Data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/privy-analytical-data"
raw_files:
  - "stripe-data-privy-analytical-data-2026-11-07.md"
tags: [stripe, privy, sigma, data-pipeline]
---

## November 2026 Privy analytical data

The November 7, 2026 [[stripe|Stripe]] guide describes Privy analytical data in Sigma and Data Pipeline for Privy accounts and apps associated with an eligible Stripe account approved for private preview. The daily batch is typically about 24 hours delayed and can take longer depending on source and delivery destination. Both Stripe live and test modes contain the same production Privy data. The guide says test mode provides no separate development-app dataset. Its examples use Sigma SQL and may need adaptation for a destination warehouse. [Access, timing and mode scope](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L5-L25)

### Choose the correct table and grain

All three tables carry Privy account and app IDs and their current names. [Table overview](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L27-L37)

- `privy_external_users` is the current non-deleted user snapshot, keyed by `app_id` and `user_id`. Linked authentication flags describe active links. Use `last_active_at` for an activity window and account for delivery delay. Direct email and phone values are excluded. `has_wallet` refers to embedded wallets, while `has_any_wallet_linked_account` covers embedded, external and smart wallets. [User fields and activity example](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L39-L66)
- `privy_external_wallets` gives current profiles keyed by `app_id`, `wallet_address` and `chain_type`, including custody and classification plus import/export fields. The table has no user-to-wallet mapping. Joining by app alone pairs every user with every wallet in the app. [Wallet profile and join boundary](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L68-L93)
- `privy_external_wallet_assets` gives UTC daily closing balances by `app_id`, `wallet_address`, `balance_date`, `chain` and `token_address`. It includes token quantities, USD values and position and valuation metadata. [Balance grain and columns](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L95-L121)

### Interpret the historical balance rows

Only positive balances that pass Privy's asset filters appear. Missing rows leave the balance unknown, and recent dates may lag. Historical balances use current wallet and app attribution and omit ownership history. For `yield_wrapper_share`, underlying token and curator vault fields describe the position. Count the position's balance once. Bridge-owned wallets can appear when registered with Privy. Coverage is limited to supported assets in Privy-tracked wallets. [Balance interpretation and Bridge coverage](../../raw/stripe-data-privy-analytical-data-2026-11-07.md#L124-L130)

## Related Pages

- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works|Sigma Dashboard SQL]]
- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access|Data Pipeline destinations]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Sigma scheduled query routes]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-privy-analytical-data-2026-11-07|November 7, 2026 Stripe Privy analytical data]]
