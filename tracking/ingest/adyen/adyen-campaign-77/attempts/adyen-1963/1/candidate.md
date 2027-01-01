---
title: "Adyen · Rolling reserves"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/managed-risk/rolling-reserve"
raw_files:
  - "adyen/docs/platforms/managed-risk/rolling-reserve/2026-12-27.md"
tags: [adyen, managed-risk, docs]
---

## Overview

Adyen’s Managed Risk guide explains how Adyen applies rolling reserves to higher-risk platform users’ daily sales, how you can track withheld and released funds through webhooks and the Customer Area, and when you can pay out available funds.

## Key takeaways

If your user is considered higher risk because of their industry or behavior, Adyen withholds a percentage of daily sales from each sales day’s settlement batch. At the end of the rolling cycle, Adyen releases the funds to the user’s balance account. Once available, you can pay them out manually or on a preconfigured schedule. If you already have the Managed Risk roles and permissions, the guide lists no additional requirements, limitations or preparations (December 27, lines 19–25).

To receive configuration updates, subscribe to Configuration webhooks, Managed Risk webhooks and the release blocked balance webhook (lines 51–57). Adyen sends balancePlatform.managedRisk.rollingReserve.applied when it applies a reserve, .updated when terms change and .lifted when it removes the configuration. The applied and updated events report data.rollingReservePercentage and data.withHoldingPeriodInDays. Changes affect only future payments and leave previous reserves unchanged (lines 59–72, 93–106 and 127–138).

Adyen sends balancePlatform.transfer.updated for each transaction when it allocates funds to the reserve. The example places blockedAmount, expectedReleaseDate and batchReference under data.categoryData.managedRisk. The expected date is a schedule. Adyen reports actual release into the current sales day’s settlement batch with one balancePlatform.balanceAccount.balance.block.released webhook per settlement batch. Its data includes the total amount released, valueDate and the release batch reference (lines 155–171, 245–253, 279–291 and 297–318). The paired examples show different batchReference values, so the guide does not establish that these references can be matched directly (lines 251, 291 and 313). The test transfer example includes sequenceNumber, but the guide prescribes neither a mandatory nor an optional ordering check (lines 270–275).

In the Customer Area, open Balance account and select Rolling reserves to see the current configuration, additions, releases and total held. The tab appears only when a reserve is applied to that balance account (lines 322–330). You can also enable the Managed Risk Blocked Amount column in the Balance Platform Accounting and Payout reports (line 173).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 example. With a 10% reserve, a 30-day cycle and a two-day settlement delay, the prose describes day 33 availability, but the formula labels it D31. Using the stated sales figures, the formula gives $2,800, while the day 33 row shows $2,700 available and $300 released. The example does not establish a consistent calculation for day 33 (lines 29–33, 39–43 and 46–48).

## Related

- [[adyen]] · [[adyen-managed-risk]]

## Raw Sources

- [[raw/adyen/docs/platforms/managed-risk/rolling-reserve/2026-12-27|December 27, 2026 snapshot]]
