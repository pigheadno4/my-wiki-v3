---
title: "Stripe — Financial accounts for connected accounts"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/account-management/financial-accounts"
raw_files:
  - "stripe-treasury-connect-account-management-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-financial-accounts]
---

## Overview

The November 7, 2026 Treasury for platforms v2 guide described how platforms could manage connected accounts’ financial balances, capabilities, money movements and permanent closure. It covered storage accounts and a private preview of payments financial accounts for US platforms using Prebuilt embedded finance (L7–L19, L39–L65, L95–L120, L153–L175).

## Key takeaways and detail locators

- Financial accounts could hold separate balances. The total included settled and pending transactions. Only `available` represented immediately spendable funds. `inbound_pending` represented funds awaiting availability, while `outbound_pending` represented funds held for outbound flows (L9–L19).
- For a negative connected-account financial balance, Stripe held an equivalent reserve on the platform’s connected reserve balance, funded from its payments balance. The reserve released automatically when the deficit resolved. After 180 days, Stripe used the platform reserve to bring an outstanding negative balance to zero. The guide advised monitoring deficits and said Stripe would contact the platform if individual or aggregate balances exceeded risk limits (L23–L29).
- Storage accounts could separate funds by purpose and currency and specify `consumer` or `business` funds usage. For each supported currency, the connected account needed active `money_manager.business_storage.inbound.{currency}` to create accounts and receive funds, and `money_manager.business_storage.outbound.{currency}` to send funds. The guide described storage accounts for US businesses as FDIC-eligible, without establishing actual coverage (L41–L54).
- In the US private preview for platforms using Prebuilt embedded finance, Stripe automatically created one `payments` financial account per user and prohibited additional accounts of that type. Its funds were ineligible for FDIC coverage. It shared the existing v1 Account payments balance. Integrations could continue using that v1 balance, but money management operations required the financial account ID and applicable active `money_manager` capabilities (L56–L65).
- The retrieval example used `GET /v2/money_management/financial_accounts` with `type=payments` as a query filter to obtain the connected account’s payments financial account ID. Both retrieval and closure examples supplied `Stripe-Context` and used `Stripe-Version: 2026-10-28.preview` (L67–L93, L160–L171).
- With the applicable capabilities, payments accounts supported outbound payments to recipients, outbound transfers to the account’s own external bank account, inbound transfers from that bank account, credits received through a financial address, transfers between payments and storage accounts, and funding for prepaid or credit cards (L95–L106).
- The guide listed account creation, updates, retrieval, listing and closure, plus statement and transaction listing and retrieval. Actions depended on the corresponding capabilities being enabled for the connected account (L108–L120, L173–L175).
- The `v2.money_management` webhook table distinguished financial address activation from failure, and outbound payment and transfer creation from cancellation before completion, failure to post, posting, return and updates. It also listed account, payout method and transaction events (L124–L145, L150–L151).
- For received credits, `succeeded` indicated payment success and `available` indicated settled, usable funds. The guide directed readers to `status_details` for failures. A `returned` credit was reversed, returned to the originator and deducted from the balance (L146–L149).
- Permanent closure required `open` status and either a zero balance or forwarding settings to redirect incoming transactions after closure. The example sent `forwarding_settings` in the JSON body of a POST to the financial account’s `/close` endpoint, specifying an alternative financial account for both `payout_method` and `payment_method` (L155–L171).

## Related

- [[stripe]]
- [[stripe-treasury-financial-accounts]]

## Raw Sources

- [[raw/stripe-treasury-connect-account-management-financial-accounts-2026-11-07|treasury/connect/account-management/financial-accounts · 2026-11-07]]
