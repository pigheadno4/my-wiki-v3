---
title: "Manage a reserve account | Adyen for Platforms"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/manage-reserve-account"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/manage-reserve-account/2026-12-27.md"
  - "adyen/docs/platforms/manage-reserve-account/2026-09-15.md"
tags: [adyen, platforms, reserve-account, balance-accounts, transfers, collateral]
---

## Overview

The platform’s reserve account is a balance account linked to the liable account holder. It provides collateral for negative user balances caused by transfers initiated by the platform or its users. The reserved compensation account covers negative balances caused by processing refunds or chargebacks (2026-12-27, lines 19–21).

A platform configured to pay out users’ current balances needs a reserve account because later negative balance changes may leave users’ accounts below zero (2026-12-27, line 23).

## Key takeaways

When a requested transfer would leave a user’s balance account negative, Adyen checks the platform’s available reserve funds. If they cannot cover the shortfall, Adyen cannot authorize the transfer and the request fails. If sufficient funds are available, Adyen blocks collateral equal to the shortfall and processes the transfer. Adyen releases the collateral when the user’s balance account receives enough funds to cover the negative balance (2026-12-27, lines 27–32 and 41).

Adyen recommends regularly monitoring the available reserve balance through manual Customer Area checks or automatic updates from configured balance webhooks. The platform can increase available reserve funds through an internal transfer from another balance account, split payment receipts or a top-up (2026-12-27, lines 36–39 and 43–47).

> [!info] Documentation changes
> On 2026-09-15, Adyen recommended constantly checking the available reserve balance (line 36). On 2026-12-27, Adyen recommends regular monitoring and describes manual Customer Area checks and automatic updates through configured balance webhooks (lines 36–39). The revised guidance prescribes no checking interval and makes neither method mandatory. Both guides retain the same account roles and current-balance payout example (2026-09-15 and 2026-12-27, lines 19–23). Insufficient available reserve funds still prevent authorization and cause the request to fail. With sufficient funds, Adyen still blocks collateral equal to the shortfall, processes the transfer and releases the collateral when the user’s balance account receives enough funds to cover the deficit (2026-09-15, lines 27–32 and 36, and 2026-12-27, lines 27–32 and 41). The three funding routes remain unchanged (2026-09-15, lines 38–42, and 2026-12-27, lines 43–47).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] for Platforms guide defines the platform **reserve account** as a type of balance account linked to the **liable account holder**. Its funds serve as collateral for negative user-balance amounts caused by transfers initiated by the platform or its users. This is distinct from a user's balance account and from the **reserved compensation account**, which the page says covers negatives from refunds or chargebacks. [[adyen-platforms]]

### Transfer and collateral sequence · 2026-09-15

- A reserve account allows transfer requests that would create a negative balance on a user's balance account, subject to enough available reserve funds. The page gives paying out a user's **current balance** as an example because later negative balance changes can leave that user's account below zero; this example is not a rule that every payout becomes negative.
- When such a transfer is requested, Adyen checks the reserve-account balance. If insufficient, the **transfer request fails**. If sufficient, Adyen blocks collateral equal to the negative balance caused by the transfer request, then processes the transfer. The collateral is unblocked when the user's balance account receives enough funds to compensate for the negative balance. A request, authorization or collateral block alone does not prove completed transfer, bank payout or immediate release of collateral; the page gives no fixed release time.
- Adyen recommends constantly checking **available** reserve balance. If it is insufficient, Adyen cannot authorize transfers that create negative balances. The guide lists ways to increase available reserve balance: an internal transfer from another balance account, receiving funds through split payments, or topping up the reserve account. These are available funding routes, not evidence that any top-up, split or transfer has occurred.
- This short page does not specify role grants, minimum reserve percentages, country/currency limits or an API request schema. Follow the linked operation guides and actual account state before taking action; this snapshot does not establish current enablement.

### Detail locators · 2026-09-15

- **Reserve, liable-holder and reserved-compensation distinctions; current-balance example:** raw lines 15–23.
- **Sufficient-balance check, equal collateral block, processing and unblock condition:** raw lines 25–32.
- **Available-balance recommendation and three funding routes:** raw lines 34–42.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-payouts]] — separate payout outcome

## Raw Sources

- [[raw/adyen/docs/platforms/manage-reserve-account/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/manage-reserve-account/2026-09-15|Adyen Platforms reserve-account guide — collected 2026-09-15]]
