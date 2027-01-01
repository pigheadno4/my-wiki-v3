---
title: "Adyen · Earn returns on balances of your business accounts"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/earn-returns"
raw_files:
  - "adyen/docs/business-accounts/earn-returns/2026-12-27.md"
tags: [adyen, business-accounts, docs]
---

## Overview

AdyenPremium lets platforms earn returns on funds held in users’ business accounts and share those returns with users in the EU and US. The UK permits only the platform share. The guide covers rate configuration, daily calculations, monthly settlement and reconciliation through transfer webhooks.

## Key takeaways

You need an Adyen for Platforms integration that supports business accounts and a subscription to transfer webhooks. AdyenPremium is available only in the EU, US and UK. Only balances in the relevant central bank’s local currency earn returns (lines 35–39).

The AdyenPremium rate is the daily regional benchmark minus the markup you agree with Adyen. In the EU and US, the user receives the lower of the platform’s configured business account rate and the AdyenPremium rate. The platform receives the difference. In the UK, the platform receives the full AdyenPremium rate (lines 47–55, 83–97). To configure or update rates, contact Adyen and complete the request with the information your contact specifies. Configuration takes effect within 24 hours of completion unless you specify a later date (lines 171–178).

Adyen calculates each applicable share daily per business account using the sales day’s closing balance. Weekends and bank holidays use the most recent business day’s closing balance. Multiply the balance by the applicable percentage rate and divide by the number of days in the year times 100. Adyen rounds to the nearest cent and sums platform shares across accounts (lines 101–142).

At month-end, Adyen settles accumulated daily platform shares in the liable balance account and applicable user shares in the respective business accounts. Sum daily shares to reconcile the monthly amounts against the Balance Platform Balance Report (lines 144–150). If an account earns returns and closes before month-end, Adyen redirects the user share to the account holder’s oldest active business account in the same currency. If none qualifies, Adyen uses the platform’s liable balance account (lines 152–169, 696–708).

Adyen sends multiple transfer webhooks to your server. Check data.balanceAccount.id for the destination and data.description for settlement details. The examples show data.type as interestPayout, data.category as interest and data.direction as incoming. Redirected descriptions also identify the closed account (lines 180–198, 442–452, 700–708, 864–889). The top-level event type balancePlatform.transfer.created with data.status received marks initiation. balancePlatform.transfer.updated with authorised marks authorization and with booked indicates credit (lines 206, 270, 348, 460, 524, 602, 716, 780, 858). The test examples show data.sequenceNumber values 1, 2 and 3. The guide specifies no mandatory or optional ordering check (lines 212–239, 276–303, 354–381).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 guide. The redirected user share booking text names the liable balance account, but its test example identifies a user’s balance account (lines 858–876). The routing instructions make the liable account a fallback when the holder has no active business account in the same currency (lines 162–169). Check the destination in data.balanceAccount.id before attributing the credit (lines 704–707, 874–889).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Raw Sources

- [[raw/adyen/docs/business-accounts/earn-returns/2026-12-27|December 27, 2026 snapshot]]
