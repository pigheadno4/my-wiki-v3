---
title: "Stripe — Multiple financial accounts and external funding"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/examples/multi-financial-accounts"
raw_files:
  - "stripe-treasury-connect-examples-multi-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 Treasury for platforms example showed how a SaaS platform onboarded a US restaurant through Connect, created separate USD storage accounts for operations and tips, simulated external funding and initiated a transfer between the restaurant’s accounts in a sandbox using API version `2026-06-24.preview` (L9–L20, L24–L38, L139–L155, L181–L199, L263–L275, L289–L311).

## Key takeaways and detail locators

- The example required a sandbox with Treasury for platforms access and its test API keys for every request. It did not establish live eligibility (L18–L20, L119–L121).
- The platform applied the `merchant` and `money_manager` configurations and requested their associated capabilities. It selected no Dashboard access and assigned fee and loss collection to the application. The initial response showed that the platform had requested inbound USD business storage and that its status was `restricted` (L24–L32, L40–L91, L99–L115).
- The platform could collect the required information and update the connected account using `Stripe-Context`, or send a Stripe-hosted onboarding link before it expired. It listened for `v2.core.account[configuration.money_manager].capability_status_updated` to confirm activation (L125–L135).
- The platform used the restaurant’s account context for both US storage accounts. Both creation responses showed `pending` status and zero USD balances (L137–L177, L181–L221).
- The platform created a US bank financial address for operations. The sandbox credit helper simulated an ACH credit with USD value `5000` and returned `accepted`. The guide separately linked to live funding through an external bank account (L225–L240, L256–L285).
- The outbound transfer specified operations as `from.financial_account` and tips as `to.payout_method`, with USD value `1000`. Both accounts belonged to the restaurant. The sample transfer was cancelable and `processing`, with no posting timestamp (L289–L311, L318–L340).
- Listing the connected account’s financial accounts showed both as `open`, with available USD values of `4000` for operations and `1000` for tips and zero pending balances. These balances did not establish a final transfer status (L328–L335, L344–L350, L353–L383).
- Routing card revenue to operations and funding periodic employee payouts from tips were proposed uses beyond the demonstrated workflow (L9–L16, L390).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-examples-multi-financial-accounts-2026-11-07|treasury/connect/examples/multi-financial-accounts · 2026-11-07]]
